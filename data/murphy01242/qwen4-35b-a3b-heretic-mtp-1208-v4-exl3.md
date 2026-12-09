# murphy01242/Qwen4-35B-A3B-Heretic-MTP-1208-v4-EXL3

## Resumen

Qwen4-35B-A3B-Heretic-MTP-1208-v4-EXL3 es un cabezal de borrador (draft head) MTP (Multi-Token Prediction) destilado especificamente para acelerar la decodificacion especulativa del modelo objetivo `murphy01242/Qwen4-35B-A3B-Heretic-EXL3-4.5bpw-YAQA-ng6`, un derivado "heretic" del Qwen4-35B-A3B original. Lo publica el usuario murphy01242 bajo licencia Apache 2.0 y esta empaquetado en formato EXL3 para su uso con la libreria ExLlamaV3.

No se trata de un modelo generativo autonomo: es un componente auxiliar que propone tokens candidatos que el modelo objetivo verifica estrictamente. Por ese motivo, la generacion resultante es 100 % sin perdida (lossless) respecto al modelo objetivo. Su relevancia practica esta en el incremento de throughput que aporta al pipeline de inferencia, con ganancias medidas de hasta un 26 % en promedio de ocho tareas sobre el hardware de referencia.

El entrenamiento parte de los pesos MTP BF16 oficiales del Qwen4-35B-A3B (fecha 2026-12-08) y aplica una destilacion en cuatro pasos sobre 5.600 rollouts bilingues en ingles y chino. El repositorio ocupa 0,8 GB y el recuento de parametros reportado en safetensors es de 226.897.792, correspondiente al subconjunto MTP, no al modelo completo de 35B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MTP draft head (multi-token prediction) sobre base Qwen4 MoE, empaquetado EXL3 |
| Parametros totales | 226.897.792 (subconjunto MTP; el modelo objetivo es Qwen4-35B-A3B) |
| Parametros activos | no disponible (aplica al modelo objetivo, no al draft head) |
| Longitud de contexto | no disponible (el ejemplo de uso configura cache de 32.768 tokens) |
| Tipos de cuantizacion | EXL3 4bpw (raiz, recomendada) y EXL3 3bpw (subcarpeta `3bpw/`) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El componente es un cabezal MTP de decodificacion especulativa, no un transformer completo. Se inicializa con los pesos `mtp.*` BF16 oficiales del Qwen4-35B-A3B y se destila contra el modelo objetivo Heretic. El entrenamiento descongela la capa densa completa (52,0 M de parametros) y anade un LoRA de rango 32 sobre los 256 expertos enrutados del MTP (+62,9 M), lo que suma 114,9 M de parametros entrenables, fusionados sin perdida en BF16 antes de cuantizar.

La destilacion usa un esquema de cuatro pasos desenrollados (k=1..4) con una perdida combinada de KL, variacion total y entropia cruzada top-1, sobre 5.600 rollouts bilingues EN/ZH de chat, codigo, matematicas y JSON extraidos on-policy del modelo objetivo Heretic. La cuantizacion EXL3 usa una Hessiana real ajustada al objetivo: la raiz aplica 4bpw en capa densa y expertos con indexer a 8bpw (dense_err=0,00255, exp_err=0,00125); la variante `3bpw/` mantiene densa a 4bpw y baja expertos a 3bpw (exp_err=0,00484). Al ser un borrador verificado por el modelo objetivo, la salida final no introduce degradacion.

## Capacidades

- Decodificacion especulativa sin perdida: propone tokens candidatos que el modelo objetivo verifica, garantizando salida identica al objetivo.
- Aceleracion de generacion en tareas de chat, codigo, matematicas y JSON.
- Soporte bilingue EN/ZH en el borrador, alineado con los idiomas del objetivo.
- Integracion con ExLlamaV3 mediante el componente `mtp` y cache FP16.
- Ajuste de agresividad mediante parametros `num_draft` y umbral de confianza (por ejemplo 8/0,45 u 8/0,35).
- No realiza tool calling, agentes ni razonamiento propio: esas capacidades dependen del modelo objetivo.

## Casos de uso

- Aceleracion de inferencia local: emparejado con el objetivo `Qwen4-35B-A3B-Heretic-EXL3-4.5bpw-YAQA-ng6`, reduce el tiempo por token en despliegues con ExLlamaV3 en hardware consumer o estaciones de trabajo.
- Servicio de chat bilingue EN/ZH: mejora el throughput en conversaciones multi-turno manteniendo la calidad del objetivo, con ganancias medidas de 65,5 en ChatCN y 76,3 en EN Chat.
- Generacion de codigo en produccion: acelera completados y respuestas de codigo (99,1 de speedup medido) sin alterar la salida verificada.
- Razonamiento matematico interactivo: el mayor speedup se observa en tareas de matematicas (140,4), util para asistentes de resolucion paso a paso.
- Generacion de JSON estructurado: alcanza el mayor incremento (174,8) en tareas de salida JSON, adecuado para pipelines de extraccion de datos.
- Contextos largos (4K/12K): mantiene ganancias de 75,5/75,6, util para resumen y analisis de documentos extensos.
- Evaluacion e investigacion de decodificacion especulativa: sirve como referencia reproducible para medir aceptacion de borradores MTP en entornos ExLlamaV3.

## Benchmarks y rendimiento

Ganancias de aceptacion sobre 200 muestras bilingues de validacion contra el profesor Heretic:

| Metrica | MTP BF16 12/08 | MTP-1208-v4 destilado | Delta |
|---|---:|---:|---:|
| Chat_AL3 | 2,505 | 2,644 | +0,139 |
| cn_chat (k1/k2) | 2,48 (74 %/47 %) | 2,66 (78 %/53 %) | +0,18 |
| en_chat (k1/k2) | 2,53 (76 %/48 %) | 2,63 (78 %/52 %) | +0,10 |
| Code_AL3 (cn/en) | 3,077 (2,90/3,26) | 3,178 (2,99/3,36) | +0,101 |

Speedup en NVIDIA DGX Spark GB10 con objetivo Heretic 4.5bpw-YAQA-ng6:

| Borrador (num_draft/conf) | NoirCN | ChatCN | EN Chat | Code | Math | JSON | 4K/12K | Media 8 tareas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Raw 12/08 3bpw (7/0,35) | 48,2 | 58,2 | 65,3 | 84,9 | 107,0 | 134,8 | 50,4/62,7 | 76,4 |
| v4 4bpw (8/0,45) | 62,5 | 65,5 | 76,3 | 99,1 | 140,4 | 174,8 | 75,5/75,6 | 96,2 (+25,9 %) |
| v4 4bpw (8/0,35) | 60,7 | 63,7 | 74,5 | 101,2 | 141,0 | 187,7 | 72,6/72,4 | 96,7 (+26,6 %) |

## Requisitos de hardware

- El draft head ocupa 433,0 MiB en la variante 4bpw y 337,0 MiB en la variante 3bpw, ademas de la VRAM del modelo objetivo.
- Requiere el modelo objetivo `Qwen4-35B-A3B-Heretic-EXL3-4.5bpw-YAQA-ng6` cargado en memoria; la VRAM total depende de ese objetivo, no disponible en la informacion.
- Hardware de referencia validado: NVIDIA DGX Spark GB10.
- Despliegue exclusivamente mediante ExLlamaV3 (componente `mtp`, cache `CacheLayer_fp16`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Ejemplo de configuracion de cache: `max_num_tokens=32768`, `max_batch_size=2`, `max_history=16`.
- Latencia y throughput absolutos no disponibles; solo se reportan ratios de speedup relativos al borrador original.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Este modelo (MTP-1208-v4 EXL3) | Draft head MTP | 226,9 M (MTP) | no disponible | apache-2.0 | Hugging Face, ExLlamaV3 |
| Raw 12/08 MTP 3bpw | Draft head MTP | no disponible | no disponible | apache-2.0 (Qwen) | Hugging Face |
| Qwen4-35B-A3B-Heretic-EXL3-4.5bpw-YAQA-ng6 | Modelo objetivo MoE | 35B (A3B) | no disponible | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B | Modelo base MoE | 35B (A3B) | no disponible | apache-2.0 | Hugging Face |

No se dispone de datos de otros borradores especulativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como borrador junto al objetivo indicado; no genera respuestas por si mismo.
- La calidad y el speedup dependen del emparejamiento exacto con `Qwen4-35B-A3B-Heretic-EXL3-4.5bpw-YAQA-ng6`; otros objetivos pueden degradar la aceptacion.
- Soporte limitado a ingles y chino; sin capacidades multilingues adicionales.
- Dependencia exclusiva de ExLlamaV3; no hay soporte documentado para otros motores de inferencia.
- Al ser un derivado "heretic" del modelo base, puede heredar sesgos y comportamientos del ajuste heretico del objetivo.
- Aunque la salida es lossless respecto al objetivo, el objetivo puede alucinar; el borrador no corrige ese riesgo.
- Uso previsto para investigacion licita e inferencia local conforme a la licencia Apache 2.0 y los terminos de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/murphy01242/Qwen4-35B-A3B-Heretic-MTP-1208-v4-EXL3
- Modelo objetivo: https://huggingface.co/murphy01242/Qwen4-35B-A3B-Heretic-EXL3-4.5bpw-YAQA-ng6
- Modelo base heretic: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
