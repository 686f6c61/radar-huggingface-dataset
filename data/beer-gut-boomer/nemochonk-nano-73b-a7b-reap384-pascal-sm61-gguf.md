# Beer-Gut-Boomer/NemoChonk-Nano-73B-A7B-REAP384-Pascal-sm61-GGUF

## Resumen

NemoChonk-Nano-73B-A7B-REAP384-Pascal-sm61-GGUF es una cuantización GGUF v3 del modelo multimodal `mistralai/NemoChonk-Nano-95B-A7B-Preview`, preparada por Beer_Gut_Boomer dentro de su proyecto Pascal Factory. El objetivo es doble: reducir el tamaño del modelo mediante poda estructurada de expertos (REAP, del 95B original a unos 72,7B conservando 384 de los 512 expertos por capa, el 75 %) y producir pesos ejecutables en GPU NVIDIA Pascal (`sm_61`) con instrucciones dp4a, sin cuantizaciones de tipo `IQ*`, `Q3_K`, `Q5_K`, `BF16` ni `F16`.

El modelo base emplea una arquitectura híbrida de recurrencia lineal y atención dispersa, con un núcleo denso de 5,034B parámetros que se conserva íntegro y una mezcla de expertos latente en 28 capas. El resultado es un MoE de unos 7B parámetros activos con ventana de contexto de 262.144 tokens y soporte de visión mediante un proyector mmproj separado. Es relevante porque permite servir un modelo de esta familia en hardware antiguo de 48 GB (dos Tesla P6000 o P40) íntegramente en VRAM, algo inviable con el modelo original.

La publicación es una versión preliminar ("hot off the press"): no se han publicado todavía resultados de la batería de evaluación Z420 (GSM8K, ARC-C, MMLU-Pro, HumanEval) para estos pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 29 capas Gated Delta Product (recurrencia lineal), 7 (+1 NextN) capas de DeepSeek Sparse Attention, 3 MLP densos `squared_relu`, 28 (+1) wrappers Latent-MoE, mixer Hyper-Connection de 3 flujos |
| Parametros totales | 75.127.448.079 (metadatos del Hub); ~72,7B en el checkpoint podado; 95,2B en el modelo base (100,2B incluyendo MTP y visión) |
| Parametros activos | ~7B (variante A7B del modelo base) |
| Longitud de contexto | 262.144 tokens (vocabulario de 262.144 entradas); KV+indexer cuantizados en Q8_0 con 8,50 KiB/token |
| Tipos de cuantizacion | Q4_K + Q6_K + Q8_0 + F32 (normas); sin IQ*, sin Q3_K, sin Q5_K, sin BF16/F16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other`) |
| Formato de pesos | GGUF v3 (archivo único de 42,22 GiB) + proyector de visión GGUF Q8_0 (1,70 GiB) + fichero imatrix (0,40 GiB) |

## Arquitectura y entrenamiento

El modelo base combina 29 capas de Gated Delta Product (recurrencia lineal con estado en F32, ~21,8 MiB en total) con 7 capas de DeepSeek Sparse Attention más 1 capa NextN de predicción especulativa (16 cabezas Q / 1 KV, topk=2048). El núcleo denso, de 5,034B parámetros, incluye 3 MLP densos con activación `squared_relu` (h=3072, ff=12288), un mixer Hyper-Connection de 3 flujos y embeddings de 262.144 entradas; este núcleo no se poda en ninguna variante. Sobre él se montan 28 wrappers Latent-MoE (3072 ↔ 768 más experto compartido) con 512 expertos por capa en el modelo original.

La poda REAP elimina 128 de los 512 expertos por capa (384 restantes, 75,0 %) seleccionados mediante una puntuación de saliencia dual OBQ/REAP calculada en FP64 a partir de las normas de las matrices `W_down` y las estadísticas del imatrix de 64 chunks. Se descartan primero 101 de 14.336 expertos con conteo cero. Según la model card, esta variante retiene el 97,22 % de energía media del imatrix (mínimo 91,91 %, 95,16 % de aciertos). Tras la poda se aplica un DoRA FP32 (r=16, alpha=32) con routers, sesgos, normas y logits residuales sin congelar, optimizado con un motor maestro FP64; la divergencia KL retenida frente al profesor de 95B baja de 0,09656 a 0,07797 (-19,26 %) y la perplejidad de 5,540 a 5,108 en 100 pasos. No se ha aplicado abliteration: los pesos base se declaran sin modificar.

## Capacidades

- Generación de texto conversacional multi-turno con razonamiento de varios pasos.
- Entrada de imagen y texto (pipeline `image-text-to-text`) mediante el proyector mmproj Q8_0 incluido en el repositorio.
- Contexto largo de hasta 262.144 tokens, con atención dispersa (topk=2048) para acotar el coste del KV.
- Mezcla de expertos con ~7B parámetros activos, lo que reduce el coste de cómputo por token frente a un modelo denso de 72,7B.
- Capa NextN de predicción especulativa (MTP) heredada del modelo base para decodificación especulativa.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y con el ecosistema GGUF (llama.cpp, Ollama).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Inferencia en servidores Pascal heredados: dos Tesla P6000 o dos P40 (48 GB en total) pueden cargar el archivo de 42,22 GiB al 100 % en VRAM, lo que permite reutilizar hardware de centro de datos antiguo para servir un MoE de 72,7B con 7B activos.
- Asistentes de contexto largo: con 262.144 tokens de ventana, el modelo puede resumir o consultar repositorios de documentación, expedientes o registros completos sin trocear el contenido en fragmentos.
- Análisis de documentos con imagen: el proyector mmproj Q8_0 habilita tareas de extracción de información de capturas, formularios o diagramas combinadas con texto.
- Sustitución de un modelo denso de 70B en un nodo de 48 GB: al activar solo ~7B parámetros por token, el throughput por token es mayor que el de un denso equivalente, útil en servicios de generación interactiva.
- Evaluación comparativa de técnicas de poda: la escalera de cuatro variantes (384, 256 y 192 expertos) permite medir la degradación de calidad frente a la energía del imatrix retenida en un mismo entorno de hardware.
- Prototipado de agentes con decodificación especulativa: la capa NextN incluida en el núcleo denso permite probar MTP en llama.cpp sobre GPUs sin tensor cores modernos.
- Investigación de cuantización en `sm_61`: el repositorio sirve como referencia auditable (`clean_z420: true`, ficheros `.audit.json`) para estudiar el impacto de excluir cuantizaciones IQ* y anchos de bit impares en hardware Pascal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la batería Z420 de N=200 (GSM8K, ARC-C, MMLU-Pro, HumanEval) no se ha ejecutado sobre estos pesos. Los únicos datos numéricos publicados son métricas de recuperación tras la poda y el DoRA:

| Metrica | Antes | Despues |
|---|---|---|
| Divergencia KL retenida vs profesor 95B | 0,09656 | 0,07797 (-19,26 %) |
| Perplejidad retenida | 5,540 | 5,108 |
| Energia imatrix retenida (poda 384/512) | 100 % | 97,22 % media (91,91 % min, 95,16 % hits) |

## Requisitos de hardware

- VRAM para inferencia: el archivo único ocupa 42,22 GiB; sumando el proyector de visión (1,70 GiB) se necesitan unos 44 GiB de VRAM para carga completa, o bien 24 GB de VRAM más RAM de host mediante el esquema PF-Strata de caché caliente.
- GPU recomendadas: dos Tesla P6000 o dos Tesla P40 (48 GB en total) para carga 100 % en VRAM; una única GPU de 24 GB (P6000, P40, RTX 3090/4090) con descarga parcial a RAM.
- Cabe en consumer GPU: en una RTX 4090 de 24 GB solo con caché parcial; la variante REAP192 del mismo escalón (22,50 GiB) sí cabe completa en 24 GB o en dos GTX 1080 Ti (22 GB).
- Opciones de despliegue: llama.cpp y Ollama (los nombres de archivo usan la etiqueta estándar Q4_K_M para autodetección); vLLM y TGI no están confirmados para este artefacto concreto.
- Latencia y throughput: no disponible; no se publican mediciones de tokens por segundo en la model card.
- Notas de plataforma: el build está dirigido a `sm_61` con instrucciones dp4a; no se incluyen tensores en BF16/F16 ni en disco en F64.

## Comparativa con modelos similares

| Modelo | Parametros | Expertos / capa | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (REAP384, Pascal sm_61) | ~72,7B (75,1B en Hub) | 384 / 512 (75 %) | 262.144 | Mistral 5 Ecosystem Open-Weight | GGUF v3, 42,22 GiB |
| NemoChonk-Nano-95B-A7B-Pascal-sm61-GGUF | 95,2B (100,2B con MTP y visión) | 512 / 512 (100 %) | 262.144 | Mistral 5 Ecosystem Open-Weight | GGUF v3, 54,91 GiB + DoRA |
| NemoChonk-Nano-50B-A7B-REAP256-Pascal-sm61-GGUF | ~50,1B | 256 / 512 (50 %) | 262.144 | Mistral 5 Ecosystem Open-Weight | GGUF v3, 29,57 GiB |
| NemoChonk-Nano-39B-A7B-REAP192-Pascal-sm61-GGUF | ~38,9B | 192 / 512 (37,5 %) | 262.144 | Mistral 5 Ecosystem Open-Weight | GGUF v3, 22,50 GiB |

Las cuatro variantes comparten arquitectura, núcleo denso y ventana de contexto; difieren en energía del imatrix retenida (100 %, 97,22 %, 87,28 % y 78,45 %), tamaño y hardware objetivo. El modelo base sin podar es `mistralai/NemoChonk-Nano-95B-A7B-Preview`. No se dispone de comparaciones con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Versión preliminar sin evaluación: no existe ninguna medida de calidad (GSM8K, ARC-C, MMLU-Pro, HumanEval) para estos pesos; la única evidencia de calidad son métricas de perplejidad y KL frente al profesor, que no equivalen a rendimiento en tareas.
- Podas agresiva: se elimina el 25 % de los expertos por capa; la model card reporta un mínimo de 91,91 % de energía retenida, lo que indica que algunas capas pierden más señal que la media.
- Riesgo de alucinación: inherente a un MoE de este tamaño tras poda y a un ajuste DoRA de solo 100 pasos; no hay datos sobre tasas de error.
- Idiomas: no se especifica la cobertura lingüística; el modelo base es de Mistral, pero no hay declaración de idiomas en el repositorio.
- Licencia AMPER condicional: `mistral-5-ecosystem-open-weight-license` con requisitos de atribución (aviso de atribución a Mistral 5 Nano) y políticas de uso en `USAGE_POLICY.md`; conviene revisar esas condiciones antes de cualquier uso comercial.
- Licencia del tooling: el software de construcción se distribuye bajo GNU AGPL-3.0-or-later, distinta de la licencia de los pesos.
- Compatibilidad restringida: el build está optimizado para `sm_61` (Pascal) con dp4a; no se declara soporte en GPUs Blackwell/Hopper más allá de la ejecución estándar de llama.cpp ni se ofrecen variantes IQ* o de ancho de bit impar.
- Detalles de arquitectura heredados del modelo base (capa NextN/MTD, atención dispersa con topk=2048) deben verificarse en el soporte de la versión de llama.cpp empleada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/NemoChonk-Nano-73B-A7B-REAP384-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante completa (512 expertos): https://huggingface.co/Beer-Gut-Boomer/NemoChonk-Nano-95B-A7B-Pascal-sm61-GGUF
- Variante REAP256: https://huggingface.co/Beer-Gut-Boomer/NemoChonk-Nano-50B-A7B-REAP256-Pascal-sm61-GGUF
- Variante REAP192: https://huggingface.co/Beer-Gut-Boomer/NemoChonk-Nano-39B-A7B-REAP192-Pascal-sm61-GGUF
- Licencia y política de uso: `LICENSE.md` y `USAGE_POLICY.md` dentro del repositorio.
