# MuThetaLabs/Qwen4-35B-A3B-Mih42

## Resumen

Qwen4-35B-A3B-Mih42 es una cuantización del modelo base Qwen/Qwen4-35B-A3B publicada por MuThetaLabs. Se distribuye en dos niveles (Pro-24GB y Balanced-16GB) que aplican el códec propietario Mih-4.2 junto con cuantización LDLQ, manteniendo el codificador y proyector de visión en BF16 nativo. El objetivo es reducir el peso del modelo a 11,72 GiB (Pro) o 9,84 GiB (Balanced) para que un modelo MoE multimodal de 35B parámetros totales quepa en GPUs de consumo de 24 GB y 16 GB respectivamente, con una ventana de contexto de hasta 131.072 tokens.

La relevancia de esta ficha radica en que demuestra una vía de despliegue local de modelos MoE multimodales de gran contexto mediante cuantización agresiva (2,833 bpw y 2,625 bpw) y un motor de inferencia específico, Haro Engine v0.9+. No obstante, la información pública disponible procede casi exclusivamente de la model card del autor, sin resultados de benchmarks completos para el modelo base sin cuantizar ni comparativas con alternativas.

El modelo está orientado a desarrolladores que necesitan ejecutar inferencia multimodal y de contexto largo en hardware de consumo, sacrificando precisión de pesos a cambio de capacidad de contexto y velocidad de decodificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con proyecciones linear-recurrent; detalles del backbone no disponibles) |
| Parametros totales | 35B (según nombre del modelo; desglose no disponible) |
| Parametros activos | A3B (aproximadamente 3B activos, según nombre del modelo) |
| Longitud de contexto | 131.072 tokens (max_tokens por defecto) |
| Tipos de cuantizacion | Mih-4.2 + LDLQ: perfiles kv6_ldlq (Pro-24GB, 2,833 bpw) y kv5_ldlq (Balanced-16GB, 2,625 bpw) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | .mih (códec Mih-4.2, requiere Haro Engine v0.9+) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es una arquitectura Mixture of Experts (MoE) multimodal con aproximadamente 35B parámetros totales y 3B activos, según la nomenclatura del identificador. La model card no detalla la arquitectura interna del backbone (número de capas, dimensión de atención, tipo de atención), ni los datos de entrenamiento del modelo base (tokens, composición del dataset, uso de RLHF o DPO).

La innovación técnica de esta publicación reside en la cuantización: el códec Mih-4.2 combinado con LDLQ reduce los pesos a 2,833 bpw (Pro-24GB) o 2,625 bpw (Balanced-16GB), preservando sin cuantizar las embeddings, las proyecciones de atención y del spine linear-recurrent, los routers, las normas, los expertos compartidos y el codificador y proyector de visión en BF16 nativo (`visual.*`). Esta preservación selectiva evita la degradación de la visión que suele producirse en cuantizaciones sub-3-bit. La inferencia requiere Haro Engine v0.9+ y el códec Mih, ambos desarrollados por MuThetaLabs.

## Capacidades

- Generación de texto y razonamiento en modo texto, con soporte de etiquetas think y presupuesto de razonamiento configurable (`think_budget`).
- Capacidades multimodales de visión: codificador y proyector en BF16 nativo, evaluado en OCRBench con 85,00% (Balanced-16GB) y 85,20% (Pro-24GB).
- Generación de código, evaluada en LiveCodeBench v6 (64,00% en un slice de 50 casos con Balanced-16GB).
- Razonamiento matemático y científico, evaluado en MATH-500, AIME 2024/2025 y GPQA Diamond.
- Conocimiento general, evaluado en MMLU-Pro (83,50% con 200 casos estratificados).
- Capacidad de contexto largo: hasta 131.072 tokens por defecto, con mediciones extendidas hasta 4M tokens en el tier Pro-24GB.
- Soporte multisensión: hasta 24 sesiones simultáneas de 256K tokens o 12 sesiones de 2M tokens en Pro-24GB.
- Decodificación especulativa mediante DFlash2 junto con Haro Engine (mediciones de throughput con drain-barrier).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada con contexto largo: el modelo puede gestionar conversaciones multi-turno de hasta 131.072 tokens por defecto, y en el tier Pro-24GB soporta hasta 24 sesiones concurrentes de 256K tokens, lo que permite mantener historiales extensos de clientes sin truncar.
- Procesamiento de documentos extensos y OCR: con visión en BF16 nativo y un 85% en OCRBench, es adecuado para extraer texto de imágenes, escanear documentos legales o técnicos y responder preguntas sobre ellos en una sola pasada de contexto largo.
- Generación de código en entornos de desarrollo local: con LiveCodeBench v6 al 64% en un slice de 50 casos y 94,34 tok/s en un portátil con RTX 4090 a 80 W, puede integrarse en asistentes de código locales para autocompletado y generación de funciones.
- Razonamiento matemático y científico asistido: con AIME 2024+2025 al 78,33% en Balanced-16GB y GPQA Diamond al 70%, sirve para tutores o asistentes de investigación que resuelven problemas de nivel universitario en local.
- Análisis de código en repositorios grandes: la ventana de 131.072 tokens permite cargar archivos completos o múltiples módulos y realizar revisiones de código o explicaciones de arquitectura sin segmentar.
- Despliegue en estaciones de trabajo con GPU de consumo: los tiers Balanced-16GB (9,84 GiB) y Pro-24GB (11,72 GiB) permiten ejecutar un MoE multimodal de 35B en GPUs como RTX 4090, RTX 3090, RTX 4080 o RTX 5070 Ti, con 97,23 tok/s a 64K en un portátil RTX 4090 a 80 W.
- Servidores de inferencia multisensión: el tier Pro-24GB soporta 12 sesiones de 2M tokens con 22,66 GiB de VRAM y 25,50 GiB de RAM host, útil para servicios que atienden a varios usuarios con contextos muy largos.
- Evaluación de modelos y reproducibilidad: los receipts de evaluación públicos en `open-eval-receipts` permiten auditar resultados en hardware específico con límites de potencia fijados.

## Benchmarks y rendimiento

Los resultados proceden de los receipts públicos del autor (`MuThetaLabs/open-eval-receipts`). No hay resultados del modelo base sin cuantizar en la información disponible.

| Benchmark | Hardware y límite | Tier / perfil | Resultado |
|---|---|---|---|
| MATH-500 (500/500) | Mac Mini M4 16 GB (0 swaps) | MIH1 2-bit (Metal) | 391/500 = 78,20% (382 estricto) |
| GPQA Diamond (198/198) | Mac Mini M4 16 GB (0 swaps) | MIH1 2-bit (Metal) | 133/198 = 67,17% |
| LiveCodeBench v6 (175/175) | Mac Mini M4 16 GB (0 swaps) | MIH1 2-bit (Metal) | 57/175 = 32,57% (E 39/43, M 17/52, H 1/80) |
| AIME 2024+2025 (60/60) | Mac Mini M4 16 GB (0 swaps) | MIH1 2-bit (Metal) | 20/60 = 33,33% (24: 12/30, 25: 8/30) |
| MMLU-Pro (N=200) | Mac Mini M4 16 GB (0 swaps) | MIH1 2-bit (Metal) | 167/200 = 83,50% |
| OCRBench (1.000/1.000) | Mac Mini M4 16 GB (0 swaps) | MIH1 2-bit (Metal) | 838/1000 = 83,80% |
| AIME 2024+2025 (60/60) | Laptop RTX 4090 (80 W) | Mih42-Balanced-16GB (2,625 bpw) | 47/60 = 78,33% (24: 24/30, 25: 23/30) |
| LiveCodeBench v6 (N=50) | Laptop RTX 4090 (80 W) | Mih42-Balanced-16GB (2,625 bpw) | 32/50 = 64,00% (E 16/16, M 7/12, H 9/22) |
| GPQA Diamond (N=50) | Laptop RTX 4090 (80 W) | Mih42-Balanced-16GB (2,625 bpw) | 35/50 = 70,00% (8 timeouts a 600 s) |
| OCRBench (1.000/1.000) | Laptop RTX 4090 (80 W) | Balanced-16GB | 850/1000 = 85,00% |
| OCRBench (1.000/1.000) | RTX 3090 (250 W) | Pro-24GB | 852/1000 = 85,20% |

Métricas de rendimiento destacadas:

- Pro-24GB en RTX 3090 a 250 W: 313,57 tok/s a 0K y 170,46 tok/s a 4M tokens (20,13 GiB VRAM, 28,80 GiB RAM host, TTFT en frío 932,41 s).
- Pro-24GB: 169,08 tok/s a 64K y 166,52 tok/s a 200K (retención del 98,49%, 21,147 GiB VRAM pico).
- Balanced-16GB en portátil RTX 4090 a 80 W: 97,23 tok/s a 64K, 97,48 tok/s a 128K, 93,09 tok/s a 256K, 85,93 tok/s a 512K (15,524 GiB VRAM) y 70,58 tok/s a 1M (15,511 GiB VRAM, TTFT en frío 2.635,8 s).
- Decodificación concurrente con drain-barrier en Pro-24GB: 373,04 tok/s con B=8 a 64K, 345,47 tok/s con B=16, 353,54 tok/s con B=24 y 337,41 tok/s con B=16 a 256K.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,84 GiB de pesos (Balanced-16GB) y 11,72 GiB de pesos (Pro-24GB); el consumo total medido es de 15,5 GiB en Balanced-16GB y de 18,7 a 22,7 GiB en Pro-24GB según contexto y número de sesiones.
- GPU recomendadas: RTX 3090 y RTX 4090 para el tier Pro-24GB; portátil RTX 4090, RTX 4080 o RTX 5070 Ti para el tier Balanced-16GB. También se ha medido en Apple Mac Mini M4 con 16 GB de memoria unificada.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB (Balanced) y 24 GB (Pro). No cabe en GPUs de 8 o 12 GB con estos perfiles.
- Opciones de despliegue: Haro Engine v0.9+ con el códec Mih (obligatorio para el formato .mih). No se mencionan soportes de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: TTFT en frío de 932,41 s a 4M tokens en Pro-24GB y de 2.635,8 s a 1M en Balanced-16GB; throughput de decodificación entre 70,58 y 373,04 tok/s según tier, contexto y concurrencia.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Los únicos puntos de referencia internos son los dos tiers del propio modelo y el perfil MIH1 2-bit, que no constituyen modelos externos comparables.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Mih42 (Pro-24GB) | 35B totales / ~3B activos | 131.072 por defecto, hasta 4M medidos | Apache-2.0 | Hugging Face (formato .mih, Haro Engine) |
| Qwen4-35B-A3B-Mih42 (Balanced-16GB) | 35B totales / ~3B activos | 131.072 por defecto, hasta 1M medidos | Apache-2.0 | Hugging Face (formato .mih, Haro Engine) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | No disponible | Hugging Face |
| Alternativas externas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La cuantización a 2,625-2,833 bpw puede degradar el rendimiento en tareas sensibles a la precisión de pesos; no hay comparación pública frente al modelo base sin cuantizar.
- Los resultados de LiveCodeBench v6 varían notablemente entre perfiles y conjuntos de evaluación (32,57% en 175 casos con MIH1 2-bit frente a 64,00% en un slice de 50 casos con Balanced-16GB), lo que sugiere alta sensibilidad al muestreo y al hardware.
- El formato .mih exige Haro Engine v0.9+; no hay soporte documentado en ecosistemas estándar como llama.cpp, vLLM u Ollama, lo que limita la portabilidad.
- Los tiempos de TTFT en frío para contextos muy largos son elevados (932,41 s a 4M en Pro-24GB; 2.635,8 s a 1M en Balanced-16GB), lo que puede ser inviable en aplicaciones interactivas.
- El modelo base no publica información sobre sesgos, idiomas soportados ni datos de entrenamiento en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero debe revisarse el archivo NOTICE por posibles atribuciones adicionales.
- El número de descargas y likes es 0 en el momento de la consulta, y el modelo se publicó en diciembre de 2026; no hay evidencia de adopción comunitaria ni de validación independiente.
- No se dispone de información sobre tool calling, capacidades de agentes ni multilingüismo, por lo que no deben asumirse en producción.

## Enlaces

- Hugging Face: https://huggingface.co/MuThetaLabs/Qwen4-35B-A3B-Mih42
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de receipts de evaluación: https://huggingface.co/datasets/MuThetaLabs/open-eval-receipts
- Calculadora de capacidad interactiva: https://huggingface.co/spaces/MuThetaLabs/haro-capacity-calculator
- Códec Mih: https://github.com/MuThetaLabs/mih
- Motor Haro: https://github.com/MuThetaLabs/haro
- Preprints: https://github.com/MuThetaLabs/papers
