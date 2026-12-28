# icefog72/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-MTP-DFlash2-Basalt

## Resumen

Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-MTP-DFlash2-Basalt es un empaquetado (`.basalt`) del modelo Qwen4-35B-A3B de Qwen, cuantizado por ISTA-DASLab mediante el esquema GSQ-RCO en formato IQ3_XXS, y redistribuido por el usuario icefog72 con el motor de inferencia Basalt. El pack reúne en un único archivo los pesos cuantizados del modelo, un proyector de visión (`vision/mmproj`), y dos cabezales de decodificación especulativa: DFlash2 y MTP (Multi-Token Prediction), seleccionables en tiempo de ejecución.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35B parámetros totales y 3B parámetros activos por token, según la nomenclatura A3B. Su relevancia reside en que demuestra empíricamente la viabilidad de servir modelos MoE de gran tamaño en GPUs consumer antiguas (Turing `sm_75`, como la RTX 2060 de 6 GiB) mediante decodificación especulativa combinada con cuantización agresiva (`IQ3_XXS` / `IQ2_*`) y offload parcial de expertos.

El paquete tiene un tamaño de repositorio de 30,5 GB y combina secciones GGUF para embeddings y cabezal de salida (13,8 GB), expertos cuantizados (11,5 GB), pesos densos (1,8 GB), sección `hc8` (347 MiB) y el proyector de visión (861 MiB), además de los dos drafters. Es un artefacto de despliegue especializado, no un modelo nuevo: la licencia, los idiomas y el pipeline original no están declarados en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer |
| Parametros totales | 35B |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (expertos y dense), IQ2_*, IQ3_S, IQ4_NL (engram), Q8_0 (opción externa vía `--ple-gguf`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.basalt` (pack GGUF con secciones dense, experts, gguf, hc8, vision, dflash2, mtp) |
| Tamano del repositorio | 30,5 GB |
| Libreria de inferencia | Basalt (jesdga95/basalt, IceFog72/basalt-turing) |
| Drafters incluidos | DFlash2 (401,52 MiB) y MTP: dense (65,91 MiB) + experts q2_0 (216,00 MiB) |
| Secciones del pack | dense 1.782,15 MiB; experts 11.548,00 MiB; gguf 13.782,56 MiB; hc8 346,94 MiB; vision 871,44 MiB |
| Alternancia de drafter | `--drafter mtp` o `--drafter dflash2` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capa MoE: de los 35B parámetros totales, solo 3B se activan por token. La cuantización GSQ-RCO realizada por ISTA-DASLab aplica niveles distintos a distintas partes: `IQ3_XXS` y `IQ2_*`/`IQ3_S` para los expertos, `IQ4_NL` para el engram embebido, y pesos densos independientes. Además, el pack incorpora un parche MTP (Multi-Token Prediction) que añade un cabezal prediciendo varios tokens a la vez, y un drafter DFlash2 de 401,52 MiB.

El mecanismo clave es la decodificación especulativa: en lugar de generar token a token, el drafter propone una secuencia y el modelo grande la verifica en paralelo, acelerando la generación en GPUs con poco ancho de banda de memoria. El pack ofrece dos drafters para elegir: MTP (con vocabulario de 24k tokens, útil en escenarios de bajo VRAM o con offload de expertos a CPU) y DFlash2 (para GPUs Blackwell `sm_120`/`sm_121`, según la documentación de Basalt). La versión `basalt-turing` amplía la compatibilidad a Turing `sm_75` (RTX 2060 6 GiB), cargando automáticamente el vocabulario `qwen4-mtp.txt` y permitiendo sustituir el engram `IQ4_NL` por un GGUF `Q8_0` externo. No se dispone de detalles sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con arquitectura MoE de 35B parámetros totales y 3B activos.
- Capacidad de visión: el pack incluye `vision/mmproj` (861 MiB) y `vision/text_vocab`, lo que sugiere soporte multimodal texto-imagen.
- Decodificación especulativa con dos motores: MTP (predicción multi-token) y DFlash2.
- Modo de generación acelerada para GPUs con memoria limitada (`--spec 3`, KV cache `nvfp4`).
- Offload de expertos a CPU en configuraciones de bajo VRAM.
- Uso de vocabulario reducido MTP de 24k tokens en `basalt-turing` para drafters.
- Soporte de inferencia en GPUs Turing (`sm_75`) y Blackwell (`sm_120`/`sm_121`) según el motor elegido.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPU consumer de gama media-baja (RTX 2060 6 GiB u similar con Turing `sm_75`): el pack y la versión `basalt-turing` permiten ejecutar un MoE de 35B con solo 3B activos mediante cuantización `IQ3_XXS` y offload de expertos, algo impracticable en FP16/BF16.
- Servidores locales de bajo coste para experimentación con modelos MoE: al consumir solo los 3B parámetros activos por token y ofrecer drafters integrados, permite prototipar aplicaciones de razonamiento y generación en hardware doméstico.
- Aplicaciones multimodal ligeras: con el proyector `vision/mmproj` incluido, se pueden construir flujos de captioning de imágenes o extracción de información de documentos visuales en entornos donde no se puede usar un modelo de visión de gran tamaño.
- Inferencia acelerada con decodificación especulativa en tarjetas Blackwell (`sm_120`/`sm_121`): usando `--drafter dflash2` se reduce la latencia de decodificación en tareas interactivas (chat, agentes, generación incremental).
- Prototipado de agentes y flujos de múltiples pasos en local: el tamaño comprimido permite tener el modelo cargado en memoria mientras se ejecutan tareas encadenadas sin depender de APIs externas.
- Investigación sobre técnicas de cuantización: al combinar GSQ-RCO con niveles mixtos (`IQ3_XXS`, `IQ2_*`, `IQ3_S`, `IQ4_NL`), el pack sirve para evaluar el impacto de la cuantización por secciones en calidad y velocidad.
- Experimentación con el motor Basalt y sus variantes (basalt vs. basalt-turing): el pack es un caso de prueba para medir rendimiento de MTP frente a DFlash2 en una misma máquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el pack ocupa 30,5 GB en disco, pero la cuantización `IQ3_XXS` y los expertos `IQ2_*` reducen la huella en varía con offload. No se publica un cálculo exacto de VRAM mínima ni recomendada en la información disponible.
- GPU recomendadas: Blackwell `sm_120`/`sm_121` para el motor `basalt` (jesdga95/basalt), con drafters DFlash2 o MTP; Turing `sm_75` (p. ej. RTX 2060 6 GiB) para `basalt-turing`, usando `--drafter mtp` y offload de expertos.
- Cabe en consumer GPU: sí, según la documentación, al menos en RTX 2060 6 GiB (con Turing) utilizando el motor `basalt-turing` y offload de expertos, aunque no se detalla el rendimiento resultante.
- Opciones de despliegue: Basalt (`python serve/server.py` con `--engine-bin ./bin/basalt`) y basalt-turing. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Parámetros de ejecución: `--drafter mtp` o `--drafter dflash2`, `--spec 3`, `--kv nvfp4`, `--ple-io direct`; en Turing, `--ple-gguf` para sustituir el engram `IQ4_NL` por un GGUF `Q8_0`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Qwen/Qwen4-35B-A3B en Hugging Face | Modelo base sin cuantizar; requiere infraestructura considerable |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | no disponible | Hugging Face | Cuantización GSQ-RCO en GGUF sin el pack Basalt ni drafters |
| Este pack (Basalt) | 35B totales / 3B activos | no disponible | no disponible | icefog72 en Hugging Face | Añade MTP + DFlash2 + visión + motor Basalt y soporte Turing |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se indica la licencia del modelo base ni del pack; no se puede asumir uso comercial sin consultar los repositorios de Qwen/Qwen4-35B-A3B e ISTA-DASLab.
- Idiomas no declarados: no se especifica qué idiomas soporta el modelo; el comportamiento multilingüe no está garantizado.
- Contexto no disponible: no se indica la longitud máxima de contexto del modelo base ni del pack.
- Cuantización agresiva (`IQ3_XXS`, `IQ2_*`): implica pérdida de calidad frente al modelo base en FP16/BF16; no hay benchmarks que cuantifiquen esta degradación.
- Hardware específico: el motor Basalt requiere GPUs Blackwell (`sm_120`/`sm_121`) o, en la versión turing, `sm_75`; no hay soporte documentado para otras arquitecturas ni para vLLM, llama.cpp, Ollama o TGI.
- Dependencia de un motor poco común (`basalt`/`basalt-turing`): el despliegue no sigue el ecosistema estándar de inferencia y puede requerir compilación y ajuste de binarios.
- Riesgo de alucinación no evaluado: al no haber benchmarks, no se puede estimar la tasa de alucinación ni el impacto de la cuantización en ella.
- Metadatos limitados: el repositorio tiene 0 descargas y 0 likes en el momento del análisis, y el pipeline no está declarado, lo que dificulta evaluar su madurez y mantenimiento.
- El estado del autor (icefog72) y del motor basalt-turing como proyecto no oficial debe verificarse antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/icefog72/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-MTP-DFlash2-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Motor Basalt (upstream): https://github.com/jesdga95/basalt
- Motor basalt-turing (Turing): https://github.com/IceFog72/basalt-turing
