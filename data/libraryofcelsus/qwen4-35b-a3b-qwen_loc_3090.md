# LibraryofCelsus/Qwen4-35B-A3B-Qwen_LoC_3090

## Resumen

Qwen4-35B-A3B-Qwen_LoC_3090 es una cuantización GGUF de precisión mixta del modelo Qwen/Qwen4-35B-A3B, publicada por Library of Celsus, LLC. No es un modelo nuevo: es una reempaquetado optimizado para inferencia en una única NVIDIA RTX 3090 de 24 GB, con el objetivo de maximizar la ventana de contexto activa en VRAM sin sacrificar capas sensibles a la cuantización.

El modelo base es un transformer MoE (Mixture of Experts) de arquitectura híbrida que combina 10 capas de Sparse Attention, 30 capas de Gated DeltaNet (recurrencia lineal), 40 capas con HyperConnection de 4 flujos y una tabla Engram/PLE de n-gramas de 20,5B parámetros. El repositorio declara 56.376.690.560 parámetros totales en pesos y un tamaño de repo de 72,5 GB, con licencia Apache 2.0.

Su relevancia radica en una estrategia de presupuesto de VRAM poco habitual: cuantiza los expertos MoE enrutados a Q4_K calibrado con imatrix, pero mantiene en Q8_0, Q6_K o BF16 nativo todas las capas no-MoE críticas (atención, DeltaNet, HyperConnection, indexador QSA, LM head). El resultado declarado es una huella de pesos en GPU de 19,37 GiB, 511 MiB menor que un Q4_K_M estándar, con 0 capas MoE derramadas a CPU y 109.792 tokens de KV cache Q8 en VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 10 capas Sparse Attention + 30 capas Gated DeltaNet + 40 capas HyperConnection de 4 flujos + tabla Engram/PLE |
| Parametros totales | 56.376.690.560 (metadatos del Hub); tabla Engram/PLE de 20,5B incluida |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | 262.144 tokens (256K) declarados; 109.792 tokens de KV Q8 caben en VRAM de una RTX 3090 |
| Tipos de cuantizacion | Q4_K (imatrix), Q6_K, Q8_0, BF16, F32; sin tensores Q4_0/Q5_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (split en 2 shards: 23,20 GiB + 17,24 GiB; total 40,44 GiB en disco) + safetensors para el drafter DFlash2 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que mezcla atención dispersa (Sparse Attention con indexador QSA) y recurrencia lineal (Gated DeltaNet) en lugar de un transformer denso convencional. Las 40 capas incorporan HyperConnection de 4 flujos para el mezclado residual, y el modelo incluye una tabla Engram/PLE de n-gramas de 20,5B parámetros que actúa como memoria factual de búsqueda. La capa MoE contiene 256 expertos enrutados y compartidos por capa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card del repositorio de cuantización no documenta el proceso de entrenamiento del modelo base.

La innovación técnica destacable de esta ficha es la propia cuantización: se generó directamente desde los pesos BF16 oficiales mediante `llama-quantize` con calibración imatrix, asignando Q8_0 a las 10 capas de Sparse Attention y a las 30 capas de Gated DeltaNet, Q6_K a las proyecciones de salida DeltaNet y a las 40 capas HyperConnection, BF16 al indexador QSA y a `ple_conv1d`, F32 a normas, routers y biases, y Q4_K a los expertos MoE enrutados. Además, se incluye la capa MTP (NextN Multi-Token Prediction) integrada en el shard 2 y un drafter DFlash2 de decodificación especulativa con K=7.

## Capacidades

- Generación de texto conversacional en formato chat, según el tag `conversational` y el pipeline `image-text-to-text`.
- Procesamiento de imagen y texto: el repositorio incluye un proyector de visión `mmproj-Qwen4-35B-A3B-BF16.gguf` de 861 MiB, lo que habilita entrada multimodal (OCR, gráficos, interfaces de usuario).
- Razonamiento de largo alcance: la ventana de 256K y las 30 capas Gated DeltaNet están diseñadas para coherencia en contextos extensos.
- Decodificación especulativa: soporte nativo de DFlash2 (K=7) y de la cabeza MTP NextN para acelerar la generación.
- Compatibilidad con motores GGUF que soporten el tipo `qwen4exp`.
- Capacidades de tool calling y function calling: no confirmadas explícitamente en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Análisis de documentos extensos en una sola GPU: con 109.792 tokens de KV Q8 en VRAM, el modelo puede procesar contratos, informes o codebases completos sin transferencias PCIe de KV cache, lo que reduce la latencia en consultas sobre documentos largos.
- Asistencia sobre capturas de pantalla y gráficos: el proyector de visión BF16 permite extraer texto de OCR, leer tablas y describir interfaces de usuario en un flujo image-text-to-text, adecuado para automatización de QA visual.
- Generación de código asistida en estación de trabajo local: un desarrollador con una RTX 3090 puede ejecutar el modelo con contexto largo para autocompletado y revisión de repositorios completos sin depender de la nube.
- Investigación en decodificación especulativa: la inclusión de DFlash2 y la cabeza MTP permite experimentar con borradores paralelos K=7 y medir ganancias de throughput frente a decodificación autoregresiva estándar.
- Evaluación de cuantizaciones mixtas: el repositorio sirve como referencia reproducible para comparar el impacto de Q8_0 en atención y DeltaNet frente a Q4_K_M estándar en tareas de instrucción y coherencia a largo plazo.
- Despliegue privado con requisitos de soberanía de datos: la licencia Apache 2.0 y el formato GGUF permiten ejecutar el modelo en infraestructura propia sin restricciones comerciales, útil en entornos regulados.
- Prototipado de agentes con contexto largo: la ventana de 256K y la recurrencia lineal facilitan mantener estado de conversación y trazas de herramientas en tareas multi-paso, siempre que el motor de inferencia soporte el formato.

## Benchmarks y rendimiento

La model card reporta métricas de despliegue en una única RTX 3090 (24 GB GDDR6X, 0 MHz de overclock de memoria, 350 W TDP), con Ryzen 9 9900X y 128 GB DDR5, a contexto completo de 262.144 tokens y 0 capas MoE derramadas. No se publican resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | Valor declarado |
|---|---|
| Pesos GPU (L0..39) | 19,19 GiB brutos / 19,37 GiB empaquetados (19.835 MiB) |
| KV cache Q8 en VRAM | 109.792 tokens (1.139 MiB) |
| VRAM libre restante | 1.261 MiB |
| Capas MoE derramadas a CPU | 0 |
| Comparación con Q4_K_M estándar | 511 MiB menos de pesos en GPU; +81% de KV cache caliente (109.792 vs 60.560 tokens) |
| Tamaño total en disco (split GGUF) | 40,44 GiB (23,20 GiB + 17,24 GiB) |

## Requisitos de hardware

- VRAM estimada para inferencia: 19,37 GiB de pesos en GPU más 1.139 MiB de KV cache Q8 para 109.792 tokens; el total declarado deja 1.261 MiB libres en una tarjeta de 24 GB.
- GPU recomendada: NVIDIA RTX 3090 (24 GB) es el objetivo de diseño. No se documentan pruebas en A100, H100, RTX 4090 ni otras tarjetas.
- Cabe en GPU de consumo: sí, en RTX 3090 de 24 GB según las mediciones del autor; no se confirma en tarjetas de 16 GB o menos.
- Tabla Engram/PLE de 20,27 GiB y embeddings de tokens (515,3 MiB) se colocan en RAM del host, no en VRAM.
- Opciones de despliegue: `llama.cpp` y motores GGUF compatibles con `qwen4exp`; el autor menciona un motor de inferencia propio con CUDA y DFlash2 nativo. No se confirma compatibilidad con vLLM, TGI, Ollama ni otros.
- Latencia y throughput: no disponibles. La model card menciona benchmarks verificados en el motor propio, pero los valores numéricos de tokens por segundo no aparecen en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. La única comparación documentada es frente a cuantizaciones Q4_K_M y UD-Q4_K_M del mismo modelo base:

| Aspecto | Qwen_LoC_3090 | Q4_K_M estándar |
|---|---|---|
| Pesos en GPU | 19,37 GiB | 20,3–21,2 GiB (según la model card) |
| KV cache Q8 en VRAM | 109.792 tokens | 60.560 tokens |
| Capas MoE derramadas | 0 | posible derrame a CPU |
| Capas no-MoE | Q8_0 / Q6_K / BF16 | Q4_K / Q5_0 |
| Licencia | Apache 2.0 | Apache 2.0 (modelo base) |

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente de las métricas declaradas.
- Los benchmarks de rendimiento proceden del motor de inferencia propio del autor y no se han reproducido en `llama.cpp` estándar ni en otros motores.
- La colocación de la tabla Engram/PLE (20,27 GiB) y de los embeddings en RAM exige al menos ~21 GB de memoria del host además de la VRAM; en equipos con menos RAM el modelo no cargará.
- La compatibilidad con motores GGUF depende del soporte de `qwen4exp`; motores que no lo implementen pueden fallar al cargar los tensores.
- No se documentan idiomas soportados ni evaluaciones multilingües.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad.
- El pipeline declarado es `image-text-to-text`, pero las capacidades de visión dependen de cargar el archivo `mmproj` BF16 adicional (861 MiB).
- La licencia Apache 2.0 del modelo base permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B y de los componentes auxiliares (DFlash2, MTP) antes de producción.
- El nombre del modelo indica A3B (aproximadamente 3B parámetros activos), pero este dato no está confirmado en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LibraryofCelsus/Qwen4-35B-A3B-Qwen_LoC_3090
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor: https://LibraryofCelsus.com
- Documentación de tipos de cuantización GGUF: https://huggingface.co/docs/hub/gguf#quantization-types
- Drafter DFlash2 (Apache 2.0): RadixArk/Qwen4-35B-A3B-Dflash2 (referenciado en la model card; no se proporciona URL directa en la información disponible)
