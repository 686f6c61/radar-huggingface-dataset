# kingjones777/Nex-N2.5-mini-ROCmFP4-GGUF

## Resumen

Nex-N2.5-mini-ROCmFP4-GGUF es una familia de cuantizaciones en formato GGUF del modelo multimodal nex-agi/Nex-N2.5-mini, publicada por el usuario kingjones777. El modelo base es un transformer MoE de 40 capas con arquitectura Qwen3.5, que combina 30 capas de atencion lineal Gated DeltaNet con 10 capas de atencion completa, 256 expertos enrutados con 8 activos, una ventana de contexto de 262.144 tokens y soporte de entrada de texto e imagen.

La aportacion principal de este repositorio es que ofrece pesos cuantizados con el formato ROCmFP4/ROCmFPX, disenado especificamente para la GPU integrada Radeon 8060S (gfx1151) de los procesadores AMD Ryzen AI Max+ 395 (Strix Halo). El autor indica que el proyecto upstream no publica versiones GGUF, por lo que esta es una de las pocas vias para ejecutar el modelo en hardware AMD de consumo o semi-profesional.

El repositorio incluye tres niveles de cuantizacion de 4 bits (STRIX_LEAN, COHERENT y FAST), el proyector de vision en BF16 y metricas de calidad (divergencia KL, perplejidad y coincidencia top-1) frente a la referencia BF16. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido tipo Qwen3.5: 30 capas Gated DeltaNet (atencion lineal) + 10 capas de atencion completa |
| Parametros totales | 34.660.610.688 en los pesos del GGUF (35.107.181.936 incluyendo la torre de vision de 446.571.248 parametros, que viaja en el archivo proyector) |
| Parametros activos | 8 expertos activos de 256 enrutados (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 262.144 tokens (en la prueba de rendimiento se cargo un contexto de 131.072 tokens) |
| Tipos de cuantizacion | ROCmFP4 / ROCmFPX de 4 bits en tres variantes: Q4_0-ROCmFP4-STRIX_LEAN (4,32 BPW), Q4_0-ROCmFP4-COHERENT (4,58 BPW), Q4_0-ROCmFP4-FAST (4,30 BPW); `output.weight` se mantiene en Q6_K; proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivo adicional mmproj en BF16 para vision |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3.5 en configuracion MoE: 40 capas en total, de las cuales 30 emplean Gated DeltaNet (mecanismo de atencion lineal) y 10 mantienen atencion completa. Dispone de 256 expertos enrutados con 8 activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. El checkpoint declara `mtp_num_hidden_layers: 1` en `config.json`, pero no incluye pesos `mtp.*`, por lo que no hay decodificacion especulativa disponible en estos archivos.

El proceso de cuantizacion parte de una conversion del checkpoint a BF16 (64,61 GiB, no publicada) y aplica formatos ROCmFP4/ROCmFPX desarrollados por la comunidad ROCmFPX y adaptados a llama.cpp. El autor mantiene ademas un repositorio separado con variantes construidas con matrices de importancia (imatrix). Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento activable por peticion mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Capacidad multimodal de imagen a texto: el repositorio incluye el proyector de vision en BF16 (`mmproj-Nex-N2.5-mini-BF16.gguf`), y la prueba de vision figura como superada.
- Soporte de tool calling / function calling: en las pruebas se registraron 7 de 8 llamadas correctas tanto en modo requerido como automatico.
- Generacion de codigo: se midio a 73,3 tokens/s con dos prompts de codigo.
- Conversacion multi-turno con cache de prompt: en el segundo turno se reutilizaron 6.962 de 6.986 tokens del prompt.
- Capacidades multilingues: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente de codigo local en un Ryzen AI Max+ 395: con 17-18 GiB por archivo de 4 bits y una ventana de 131.072 tokens cargada, el modelo cabe en los 128 GB de memoria unificada del sistema y permite autocompletado y generacion de codigo a unos 73 tokens/s sin depender de la nube.
- Analisis de documentos extensos con imagenes: la combinacion de contexto de 262.144 tokens y proyector de vision permite procesar informes, capturas o diagramas junto a texto largo en una sola sesion.
- Agentes con tool calling en local: las pruebas de llamadas a funciones (7/8 en modo requerido y automatico) lo hacen apto para flujos de agentes que consultan APIs o ejecutan herramientas, siempre con validacion de las llamadas en produccion.
- Chat multimodal de atencion al cliente: el soporte image-text-to-text permite recibir capturas o fotos del usuario y responder en conversaciones multi-turno con cache de prompt, reduciendo el coste de prefill en turnos sucesivos.
- Razonamiento con modo thinking bajo demanda: activando `enable_thinking` por peticion se pueden resolver tareas de matematicas o analisis complejo, manteniendolo desactivado para consultas simples y ahorrar latencia.
- Despliegue en estaciones de trabajo AMD con Lemonade o Super Roc: el autor documenta integracion con el motor Super Roc y con Lemonade (`lemonade pull Nex-N2.5-mini-ROCmFP4`), lo que facilita entornos de desarrollo locales en hardware Strix Halo.
- Evaluacion comparativa de cuantizaciones: las metricas publicadas (KLD, PPL y coincidencia top-1 frente a BF16) permiten elegir entre STRIX_LEAN (mas rapido), COHERENT (mejor calidad) y FAST segun el equilibrio deseado.

## Benchmarks y rendimiento

Metricas de calidad de las cuantizaciones frente a la referencia BF16 (medidas por el autor):

| Archivo | ftype | Tamano | BPW | KLD vs BF16 | Coincidencia top-1 | PPL (x BF16) | TG ROCm0 (tok/s) | TG Vulkan0 (tok/s) | PP ROCm0 (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q4_0-ROCmFP4-STRIX_LEAN | 106 | 17,46 GiB | 4,32 | 0,1044 ± 0,0014 | 86,66 % | 6,4740 ± 0,0798 (x1,0393) | 63,94 | 68,16 | 1158 |
| Q4_0-ROCmFP4-COHERENT | 102 | 18,48 GiB | 4,58 | 0,0971 ± 0,0013 | 87,29 % | 6,5617 ± 0,0812 (x1,0534) | 61,74 | 68,00 | 1187 |
| Q4_0-ROCmFP4-FAST | 103 | 17,37 GiB | 4,30 | 0,1088 ± 0,0014 | 86,41 % | 6,5498 ± 0,0809 (x1,0515) | 63,31 | 68,62 | 1157 |
| Referencia BF16 | 32 | 64,61 GiB | 16,01 | 0 | 100 % | 6,2290 ± 0,0753 | — | — | — |

Condiciones de medida: Ryzen AI Max+ 395, ROCm 7.2.4, `llama-server` sin parchear (commit d3ca537), `-c 65536`, una peticion a la vez, greedy, 256 tokens generados tras un prompt de codigo de 7.094-7.102 tokens, mediana de 3 ejecuciones.

Metricas de Super Roc 0.20.0 (Ryzen AI Max+ 395, 128 GB, una peticion a la vez, 2026-11-23):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 20 s |
| Prompt tok/s (p1k / p8k) | 1801,9 / 1883,0 |
| Generacion tok/s (p1k / p8k) | 73,98 / 67,45 |
| Generacion de codigo tok/s | 73,3 |
| Tool calls (requerido / automatico) | 7/8 / 7/8 |
| Cache de prompt turno 2 | 6962 / 6986 tokens |
| Contexto cargado | 131.072 tokens |
| Vision | superada |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: los archivos de 4 bits ocupan entre 17,37 y 18,48 GiB, mas el proyector de vision en BF16; el autor los ejecuta en un Ryzen AI Max+ 395 con 128 GB de memoria unificada.
- GPU objetivo: Radeon 8060S (gfx1151) integrada en Ryzen AI Max+ 395 / Ryzen AI Max 395. Las cuantizaciones ROCmFP4 estan orientadas a este hardware; el autor tambien reporta rendimiento en Vulkan0.
- Cabe en GPU de consumo: si, en equipos con memoria unificada amplia como Strix Halo; no hay datos para GPUs discretas de consumo (RTX 4090, etc.) en la informacion proporcionada.
- Opciones de despliegue: Super Roc (motor local para Strix Halo), llama.cpp (`llama-server`), Lemonade (integracion documentada), y en general cualquier runtime compatible con GGUF.
- Latencia y throughput: prefill de 1157-1187 tok/s en ROCm0 con llama-server y hasta 1801,9-1883,0 tok/s en Super Roc; generacion de 61,74-63,94 tok/s en ROCm0 y 68,00-68,62 tok/s en Vulkan0 con llama-server, y 73,98 tok/s en Super Roc. Tiempo de carga de 20 s en Super Roc.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nex-N2.5-mini-ROCmFP4-GGUF (este repo) | 34,66 B en pesos GGUF | 262.144 tokens | GGUF ROCmFP4 4 bits (3 variantes) + mmproj BF16 | Apache 2.0 | Publico en Hugging Face |
| julianmb/Nex-N2.5-mini-ROCmFP4-GGUF | Mismo modelo base | 262.144 tokens | GGUF ROCmFP4; `output.weight` en Q4_0_ROCMFP4_FAST, sin metadatos imatrix | Apache 2.0 (heredada) | Publico en Hugging Face |
| kingjones777/Nex-N2.5-mini-ROCmFP4-imatrix-GGUF | Mismo modelo base | 262.144 tokens | GGUF ROCmFP4 con matrices de importancia | Apache 2.0 (heredada) | Publico en Hugging Face |
| nex-agi/Nex-N2.5-mini (base) | 35,1 B (incluye vision) | 262.144 tokens | BF16, sin GGUF publicado | Apache 2.0 | Publico en Hugging Face |

La diferencia clave frente a la variante de julianmb es que este repositorio mantiene `output.weight` en Q6_K en todos los niveles y ofrece metricas de calidad detalladas; las variantes imatrix se distribuyen en un repositorio separado.

## Limitaciones y advertencias

- Sin decodificacion especulativa: aunque `config.json` declara `mtp_num_hidden_layers: 1`, el checkpoint no incluye pesos `mtp.*`, por lo que no hay cabezal MTP utilizable.
- Las cuantizaciones de 4 bits introducen perdida de calidad medible: coincidencia top-1 del 86,4-87,3 % frente a BF16 y perplejidad entre 1,039 y 1,053 veces la de referencia.
- El rendimiento reportado esta medido en un unico hardware (Ryzen AI Max+ 395, ROCm 7.2.4, una peticion a la vez); el throughput con concurrencia o en otras GPUs no esta documentado.
- Las cuantizaciones ROCmFP4 requieren soporte especifico en el runtime (Super Roc o builds de llama.cpp con ROCmFPX); en llama.cpp estandar pueden no funcionar o degradarse.
- La tasa de tool calling fue de 7/8 en las pruebas, por lo que en produccion conviene validar y reintentar las llamadas a funciones.
- Los idiomas soportados no estan documentados; no hay garantia de cobertura multilingue.
- Riesgo de alucinacion habitual en modelos generativos; no se han publicado evaluaciones de sesgo ni de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse en su repositorio original.
- El autor advierte de que el proyecto upstream no publica GGUF, por lo que estas conversiones son mantenidas por la comunidad y pueden quedar desactualizadas respecto al modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Nex-N2.5-mini-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/nex-agi/Nex-N2.5-mini
- Variante imatrix del mismo autor: https://huggingface.co/kingjones777/Nex-N2.5-mini-ROCmFP4-imatrix-GGUF
- Variante ROCmFP4 alternativa: https://huggingface.co/julianmb/Nex-N2.5-mini-ROCmFP4-GGUF
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentacion de integracion con Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Proyecto ROCmFPX: https://github.com/charlie12345/ROCmFPX
