# ciruai/M5-Ultra-W8-Qwen4-35B-A3B

## Resumen

M5-Ultra-W8-Qwen4-35B-A3B es un checkpoint cuantizado en INT8 del modelo multimodal Qwen4-35B-A3B, empaquetado por ciruai en el formato propietario Ciru RCS para ejecutarse de forma nativa sobre Apple Silicon de la generación M5 y M6. El modelo base, desarrollado por Qwen, es un MoE multimodal de 35B parametros totales y 3B activos, con 1M de contexto nativo y una torre de visión ViT de 27 bloques. La aportación de ciruai es un pipeline de cuantización W8 (INT8 simétrico por fila) con layout MoE intercalado por pares, embeddings PLE en 8 shards Q8, torre de visión BF16 cargada de forma perezosa y un drafter MTP-3 (`mtp-1207`) para decodificación especulativa.

El checkpoint ocupa 54,35 GiB distribuidos en 50 shards `.safetensors`, frente a los 113,7 GB del checkpoint original en BF16. La calidad se mantiene prácticamente idéntica al oráculo BF16: perplejidad de 7,0647 frente a 7,0791 (-0,20%), KL mediana de 0,00441 y 100% de acierto en Top-10 sobre 1.648 tokens de validación. La licencia es Apache 2.0, heredada del modelo base.

Su relevancia radica en que es una de las pocas rutas prácticas para ejecutar un MoE multimodal de 35B con contexto de 1M en hardware de consumo de gama alta (Mac Studio / Mac Pro con M5 Ultra), con throughput de hasta 1.030 tok/s a concurrencia 16 en decodificación. El principal caveat es que los pesos solo cargan en Ciru RCS `0.2.0-beta.28+`; no son compatibles con Transformers, MLX ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 40 capas (30 GDN + 10 QSA full attention), 4-stream Hyper-Connections, MoE con 256 expertos enrutados (top-8) + experto compartido, UMA PLE, ViT de 27 bloques |
| Parametros totales | 57.115.568.731 (57,1B segun safetensors); el nombre comercial indica 35B |
| Parametros activos | 3B (aproximado, segun nombre comercial A3B) |
| Longitud de contexto | 1M tokens nativo; modo Balanced recomendado a 256K |
| Tipos de cuantizacion | W8 INT8 simétrico por fila (tronco), Q8 en PLE, BF16 en torre de visión y KV cache; KV INT8 en 4 slices a 1M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (50 shards, formato propietario Ciru RCS) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina 40 capas con atención híbrida: 30 capas de Gated DeltaNet (GDN, atención lineal) y 10 capas de QSA (full attention), lo que reduce el coste cuadrático en contextos largos. Emplea 4-stream Hyper-Connections, un MoE con 256 expertos enrutados (top-8) más un experto compartido, y un esquema UMA PLE (Per-Layer Embeddings) que distribuye embeddings por capa. Incorpora además una torre de visión ViT de 27 bloques para entrada image-text-to-text y un módulo MTP-3 (multi-token prediction) integrado que sirve como drafter especulativo.

El checkpoint de ciruai no reentrena el modelo: aplica cuantización INT8 por fila sobre las 40 capas del tronco, reorganiza los pesos MoE en layout intercalado por pares para mejorar la localidad de memoria, mantiene la torre de visión en BF16 con carga perezosa (0 GiB de RSS en cargas solo texto) y conserva KV cache en BF16 por defecto. El drafter `mtp-1207` en W8 se usa con una shortlist de 48K tokens residente en SLC (96 MB en M5 Ultra) para decodificación especulativa. No se dispone de información sobre el dataset de entrenamiento original, número de tokens ni procesos de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, con modo thinking (etiquetas think) accesible vía API.
- Comprensión de imágenes y vídeo (pipeline image-text-to-text), con torre ViT BF16 cargada bajo demanda.
- Tool calling y function calling, compatible con clientes OpenAI.
- Razonamiento multi-paso y uso como agente, con contexto de hasta 1M tokens.
- Capacidades multilingües: no se especifican idiomas en la información disponible.
- Decodificación especulativa MTP-3 integrada para acelerar generación (JSON, código, prosa, visión).
- Soporte de hasta 16 slots concurrentes en el runtime Ciru RCS.

## Casos de uso

- Asistente de código en local: con 232 tok/s en modo híbrido sobre código y soporte de tool calling, se puede integrar en editores o pipelines de CI/CD para revisión de parches y generación de tests sin enviar código a la nube.
- Análisis de documentos largos: los 1M de contexto nativo y el prefill de 15.810 tok/s a 64K permiten resumir contratos, informes o expedientes completos con needle-in-a-haystack al 100%.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo, tool calling para consultar sistemas internos y hasta 16 sesiones concurrentes a ~1.030 tok/s agregados.
- Procesamiento multimodal de imágenes y vídeo: descripción de capturas, extracción de datos de facturas o clasificación de contenido visual, aprovechando la torre ViT BF16 sin coste de memoria en cargas solo texto.
- Generación estructurada de JSON: el modo híbrido alcanza 252 tok/s en JSON, adecuado para extracción de entidades y APIs que requieren salida estricta.
- Investigación y prototipado en Apple Silicon: banco de pruebas para estudiar cuantización INT8, decodificación especulativa y atención híbrida en hardware de consumo de gama alta.
- RAG sobre corpus extensos: 256K o 1M de contexto permiten inyectar muchos fragmentos recuperados sin truncar, con latencia de prefill de ~1 s a 16K.

## Benchmarks y rendimiento

Datos publicados por el autor sobre Apple M5 Ultra (80 núcleos GPU, Metal 4.1 + NAX, 96 MB SLC, 512 GiB LPDDR5X-9600) con Ciru RCS 0.2.0-beta.28:

| Carga | Resultado |
|---|---|
| Calidad vs BF16 (PPL) | 7,0647 vs 7,0791 (-0,20%) |
| KL mediana / media | 0,00441 / 0,04726 |
| Top-5 / Top-10 | 99,74% / 100,00% |
| Prefill PP4K (GPU E2E) | 18.346 tok/s (223,3 ms) |
| Prefill PP4K HTTP TTFT | 17.660 tok/s (218,5 ms) |
| Prefill 16K / 32K / 64K HTTP | 15.061 / 14.151 / 15.810 tok/s |
| Decode B=1 AR plano | 154,3 tok/s |
| Decode B=1 híbrido MTP-3 | 209,2–252,2 tok/s |
| Concurrencia c=2 / c=4 / c=8 | 273,4 / 480,9 / 708,1 tok/s |
| Concurrencia c=16 (GPU E2E) | 1.029,7 tok/s (15,54 ms/step) |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: 53,75 GiB de RSS base; se recomiendan 96 GB o más para 256K y 128 GB o más para 1M de contexto.
- Hardware objetivo: Apple M5 Ultra o M6 con Metal 4.1; el autor cita 80 núcleos GPU y 512 GiB de memoria unificada en sus pruebas.
- No cabe en GPU de consumo convencionales (RTX 4090, 24 GB) ni en Macs de 16-32 GB; existe un hermano CVQ de 38,97 GiB para Macs de 64 GiB.
- Despliegue: exclusivamente Ciru RCS 0.2.0-beta.28 o superior, con endpoint compatible OpenAI en `http://127.0.0.1:18753/v1` y model ID `main`.
- Incompatible con vLLM, llama.cpp, Ollama, TGI, Transformers y MLX.
- Carga en frío de 4,62 s; throughput de decodificación entre 154 y 1.030 tok/s según modo y concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Notas |
|---|---|---|---|---|---|
| M5-Ultra-W8-Qwen4-35B-A3B | 57,1B totales / 3B activos | 1M | Apache 2.0 | Ciru RCS (Apple Silicon) | INT8 W8, multimodal, MTP-3 |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | Apache 2.0 | Transformers, vLLM, etc. | BF16, 113,7 GB |
| M5-Ultra-64-CVQ-Qwen4-35B-A3B | 35B / 3B activos | 1M | Apache 2.0 | Ciru RCS | CVQ-G4-H64, 38,97 GiB, para Macs de 64 GiB |

No se dispone de datos de benchmarks comparativos con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total del runtime Ciru RCS: los pesos no cargan en Transformers, MLX, llama.cpp ni vLLM, lo que limita portabilidad y reproducibilidad.
- Requiere hardware Apple M5/M6 con Metal 4.1; no es desplegable en GPUs NVIDIA ni AMD.
- Consumo de memoria elevado (53,75 GiB base), lo que excluye la mayoría de equipos de consumo.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de sesgo ni de seguridad en la información disponible.
- Idiomas soportados no especificados; conviene validar el comportamiento multilingüe antes de producción.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente de la comunidad.
- Aunque la licencia es Apache 2.0, el formato propietario y el runtime pueden condicionar el uso comercial en la práctica.
- La cuantización INT8 introduce una degradación mínima pero medible (-0,20% en PPL); para tareas de altísima precisión conviene contrastar con el modelo BF16.

## Enlaces

- Hugging Face: https://huggingface.co/ciruai/M5-Ultra-W8-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de instalación de Ciru RCS: https://downloads.ciru.ai/share/c562af68d9434b33e3139f2950ce0dc0/guide.html
- Benchmarks CVQ y M5 Ultra: https://downloads.ciru.ai/cvq
- Hermano CVQ de 64 GiB: https://huggingface.co/ciruai/M5-Ultra-64-CVQ-Qwen4-35B-A3B
- Otros checkpoints M5 Ultra: https://huggingface.co/ciruai/M5-Ultra-512-CVQ-Amazon-Ergo-1.1T, https://huggingface.co/ciruai/M5-Ultra-256-CVQ-Inkling-2-Small, https://huggingface.co/ciruai/M5-Ultra-256-CVQ-DeepSeek-V4.1-Flash, https://huggingface.co/ciruai/M5-Ultra-256-CVQ-GLM-5.3-Flash, https://huggingface.co/ciruai/M5-Ultra-256-CVQ-Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
