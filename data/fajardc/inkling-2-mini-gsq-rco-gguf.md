# fajardc/Inkling-2-Mini-GSQ-RCO-GGUF

## Resumen

Inkling-2-Mini-GSQ-RCO-GGUF es una cuantización no oficial en formato GGUF del modelo Inkling 2 Mini de Thinking Machines Lab, un modelo de razonamiento con arquitectura de mezcla de expertos (MoE) con bucles que acepta texto e imágenes. El modelo original tiene 26.070 millones de parámetros totales, de los cuales aproximadamente 3.400 millones están activos por token, y una ventana de contexto de hasta 1.048.576 tokens. Esta versión concreta la ha producido el usuario fajardc en hardware doméstico, aplicando la metodología GSQ-RCO publicada por ISTA-DASLab y añadiendo un ajuste end-to-end propio.

El archivo pesa 11,60 GB y se distribuye a 3,56 bits por peso de media, con una asignación de tipos por tensor heredada del archivo IQ3_S de ISTA y una cabeza de salida en Q8_0. El resultado es un modelo que cabe en una GPU de consumo de gama alta y que, según las mediciones del autor, mejora ligeramente la divergencia KL frente al modelo original en comparación con la cuantización de referencia de ISTA.

Es relevante ahora porque demuestra que una sola persona con un equipo de escritorio (Ryzen 9 5900X, 64 GB de RAM, RTX 3090 y RTX 3070 Ti) puede producir cuantizaciones de calidad competitiva aplicando técnicas de optimización avanzadas, y porque permite ejecutar un modelo de razonamiento multimodal de 26B con contexto de 1M tokens en infraestructura asequible mediante llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop`: transformer MoE con bucles (24 capas, las 12 centrales se ejecutan tres veces), 128 expertos, 8 activos |
| Parametros totales | 26.070.385.152 (26,07B) |
| Parametros activos | ~3,4B |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Mezcla por tensor: IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, Q2_0, IQ4_NL, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0, BF16; 3,56 bpw de media |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo: `Inkling-2-Mini-GSQ-RCO-E2E-IQ3_S.gguf`, 11,60 GB) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `inkling2_loop`, una mezcla de expertos con 24 capas en la que las 12 capas centrales se ejecutan tres veces (bucle), con 128 expertos por capa y 8 activos por token. Esta estructura de bucle permite aumentar la profundidad efectiva sin incrementar el número de parámetros, mientras que el diseño MoE mantiene bajo el coste computacional por token (unos 3,4B de parámetros activos sobre 26,07B totales). El modelo acepta entradas de texto e imagen, aunque la parte de visión se distribuye en un archivo separado.

El proceso de cuantización de esta ficha parte del checkpoint original (revisión `ed40e7d`), convertido con `convert_hf_to_gguf.py` de llama.cpp. Se generó una matriz de importancia con `llama-imatrix` sobre 740 fragmentos de 512 tokens y se cuantizó con la asignación de tipos por tensor del archivo IQ3_S de ISTA-DASLab. Posteriormente, se calcularon hessianas por matriz sobre 393.216 tokens (768 fragmentos de 512 tokens) y se aplicó GSQ (Gumbel-Softmax Quantization) para refinar los códigos enteros de las 169 matrices cuantizadas (48 tensores de expertos, 120 de atención y la cabeza de salida), minimizando el error de salida de cada capa. Finalmente, un ajuste end-to-end ajustó las escalas de bloque, las normas y los routers contra las salidas del modelo en BF16, sin modificar los tipos ni los códigos. El modelo base incluye un modelo borrador DSpark para decodificación especulativa, disponible también en GGUF.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think).
- Procesamiento de imágenes en combinación con texto (image-text-to-text), requiriendo el proyector de visión `mmproj-Inkling-2-Mini-BF16.gguf` cargado junto al modelo.
- Generación de código y matemáticas, con buen rendimiento medido en C++ y Open-Platypus.
- Soporte de decodificación especulativa mediante el modelo borrador DSpark en GGUF.
- Capacidad de contexto largo: hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Plantilla de chat embebida en el archivo, procedente del checkpoint de Thinking Machines Lab.
- Soporte multilingüe limitado: solo inglés declarado.

## Casos de uso

- Análisis de documentos extensos: con 1M tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de código en una sola pasada, resumiendo o extrayendo información sin fragmentación.
- Generación de código en producción: su buen rendimiento medido en C++ (KL de 0,0167 y 97,03% de same-top-1) lo hace adecuado para autocompletado y revisión de código integrados en pipelines de CI/CD mediante llama.cpp.
- Razonamiento matemático y resolución de problemas: el modo de pensamiento permite cadenas de razonamiento largas para tareas de matemáticas y lógica, con la ventaja de ejecutarse en una sola GPU de consumo.
- Asistente conversacional con contexto largo: la ventana de 1M tokens permite mantener conversaciones multi-turno con historial extenso sin perder información, útil en atención al cliente especializada.
- Procesamiento de imágenes con texto: con el proyector de visión cargado, puede describir imágenes, responder preguntas sobre capturas o extraer información de documentos escaneados.
- Despliegue en hardware doméstico: al ocupar 11,60 GB, cabe en GPUs de consumo de gama alta (RTX 3090, RTX 4090) y permite prototipado local de agentes y asistentes sin depender de la nube.
- Evaluación e investigación de cuantizaciones: sirve como referencia para estudiar el impacto de GSQ-RCO y del ajuste end-to-end en la calidad de modelos MoE cuantizados.

## Benchmarks y rendimiento

El autor publica métricas de calidad de cuantización (divergencia KL media, tasa same-top-1 y ratio de perplejidad) frente al modelo original, sobre tres dominios no vistos en calibración, con 64 fragmentos de 512 tokens por dominio:

| Metrica | WikiText-2 test | Codigo C++ | Open-Platypus (held-out) |
|---|---|---|---|
| `llama-quantize`, asignacion ISTA (cabeza Q5_K) | 0,0566 · 89,96% · 1,036 | 0,0231 · 96,65% · 1,013 | 0,0219 · 95,77% · 1,016 |
| ISTA GSQ-RCO IQ3_S (cabeza Q5_K) | 0,0419 · 91,65% · 1,031 | 0,0185 · 97,07% · 1,013 | 0,0130 · 96,51% · 1,010 |
| Este archivo (cabeza Q8_0) | 0,0371 · 92,27% · 1,014 | 0,0167 · 97,03% · 1,009 | 0,0129 · 96,58% · 1,006 |

Frente al archivo de ISTA, la divergencia KL media es un 11,5% menor en WikiText-2 y un 9,3% menor en C++; en Open-Platypus las diferencias están dentro del ruido de medición. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11,6 GB para el archivo del modelo; hay que sumar el proyector de visión si se usa entrada de imágenes y el modelo borrador DSpark Q8_0 si se activa decodificación especulativa.
- GPU recomendadas: RTX 3090 (24 GB), RTX 4090 (24 GB), A100, H100. El autor lo construyó y validó con una RTX 3090 y una RTX 3070 Ti.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más de VRAM; con 12 GB podría requerir offloading parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama y otros frontends compatibles con GGUF; los endpoints son compatibles según los tags del repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini (este GGUF) | 26,07B | ~3,4B | 1M | Apache 2.0 | GGUF, 11,60 GB |
| ISTA-DASLab Inkling-2-Mini-GSQ-RCO-GGUF | 26,07B | ~3,4B | 1M | Apache 2.0 | GGUF (IQ3_S, Q5_K head) |
| thinkingmachines/Inkling-2-Mini (original) | 26,07B | ~3,4B | 1M | Apache 2.0 | safetensors (BF16/NVFP4) |

La comparación con modelos de otros fabricantes del mismo tamaño no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización no oficial: no está publicada por Thinking Machines Lab ni por ISTA Austria; el autor la realizó en hardware doméstico.
- Solo soporta inglés según la model card; el uso en castellano u otros idiomas puede degradar la calidad.
- La funcionalidad de visión requiere cargar un archivo proyector adicional; el GGUF del modelo no incluye la parte de visión.
- Al ser una cuantización a 3,56 bpw, existe una pérdida de calidad respecto al modelo original, aunque medida como baja en los dominios evaluados.
- Riesgo de alucinación inherente a los modelos de lenguaje, no mitigado específicamente en esta cuantización.
- No se han publicado evaluaciones de sesgos ni de seguridad para esta versión.
- Licencia Apache 2.0 permite uso comercial, pero al ser una derivación conviene verificar los términos del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- La información disponible no incluye benchmarks de tareas estándar (MMLU, HumanEval, GSM8K), solo métricas de fidelidad de cuantización.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/fajardc/Inkling-2-Mini-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantización de referencia de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper referenciado (arXiv 2604.18556): https://arxiv.org/abs/2604.18556
- Paper referenciado (arXiv 2605.00649): https://arxiv.org/abs/2605.00649
