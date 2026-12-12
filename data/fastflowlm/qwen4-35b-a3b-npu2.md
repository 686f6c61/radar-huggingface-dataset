# FastFlowLM/Qwen4-35B-A3B-NPU2

## Resumen

Qwen4-35B-A3B-NPU2 es una cuantización del modelo Qwen4-35B-A3B del equipo Qwen (Alibaba Cloud), empaquetada por FastFlowLM para ejecutarse sobre la NPU AMD XDNA 2 mediante el runtime `flm`. No se trata de un modelo nuevo, sino de una distribución optimizada del modelo base con pesos en formato propietario `q4nx`, que no es cargable por otros runtimes. El paquete incluye el modelo de lenguaje, la torre de visión y una tabla de embeddings n-gram de 10 millones de filas que se lee desde disco por token.

El modelo base es un transformer híbrido con mezcla de expertos (MoE): 35.000 millones de parámetros totales, de los cuales unos 3.000 millones se activan por token. Combina capas Gated DeltaNet (atención lineal) con capas de atención dispersa, organizadas en 40 capas dentro de 10 grupos, y utiliza 256 expertos enrutados (8 activos por token) más un experto compartido. Soporta entrada de texto e imagen con salida de texto, contexto de 128K tokens y tool calling.

Su relevancia actual radica en que demuestra la viabilidad de ejecutar un modelo MoE multimodal de 35B en hardware de consumo con NPU integrada (AMD Strix Halo), con un tamaño cargado en memoria de 22,2 GB y una velocidad de decodificación de aproximadamente 14 tokens por segundo, manteniendo una divergencia KL de 0,033 frente al modelo BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con capas Gated DeltaNet y atención dispersa (40 capas en 10 grupos, 4 flujos hyper-connection) |
| Parametros totales | 35B (aproximadamente) |
| Parametros activos | Aproximadamente 3B por token (8 de 256 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | 128K tokens (por defecto) |
| Tipos de cuantizacion | Q4_K (expertos enrutados, 4,5 bits/peso), Q8_0 (atención, proyecciones Gated DeltaNet, mixers, experto compartido, lm_head), Q5_K (embedding de tokens), BF16 (indexer, n-gram mixer, norms, torre de visión) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `q4nx` (propietario de FastFlowLM), más GGUF para la tabla n-gram (`Qwen4-35B-A3B-engram-Q8_0.gguf_file`) |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina capas de atención lineal Gated DeltaNet con capas de atención dispersa en una proporción de 3 a 1 dentro de cada grupo de 4 capas, sumando 40 capas en total. Emplea 256 expertos enrutados con 8 activos por token más un experto compartido, y mantiene 4 flujos hyper-connection. Incluye además una cabeza de predicción multi-token y una tabla de embeddings n-gram de 10 millones de filas que actúa como memoria asociativa externa. La torre de visión tiene 27 capas, 1.152 de ancho y un patch merger 2×2, donde cada celda de 32×32 píxeles corresponde a un token de imagen.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La model card sí detalla el proceso de cuantización: los expertos enrutados usan Q4_K con escalas y mínimos elegidos mediante una importance matrix que fusiona la publicada por unsloth con una calculada por FastFlowLM sobre 67 × 4.096 tokens de texto de calibración de llama.cpp y WikiText-2. El resto de matrices se mantienen en Q8_0 porque, según las mediciones del autor, ofrecen mejor relación entre divergencia KL y tamaño que otras combinaciones. La tabla n-gram se toma sin modificar de unsloth/Qwen4-35B-A3B-GGUF.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 128K tokens.
- Entrada de imagen y texto con salida de texto (image-text-to-text), con descripción de imágenes y razonamiento sobre ellas.
- Razonamiento configurable por petición mediante esfuerzo `off`, `low`, `high` (por defecto) o `xhigh`.
- Tool calling y function calling, con la etiqueta `tool-calling` en el repo.
- Soporte de agentes y razonamiento multi-paso.
- Capacidades matemáticas y de código implícitas en el modelo base (no se detallan benchmarks en la información disponible).
- Ejecución de las multiplicaciones de matrices de prefill y de todo el paso de decodificación (expertos, proyecciones densas y lm_head) en la NPU.
- La cabeza de predicción multi-token del modelo base no está incluida en este paquete.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con AMD Strix Halo: el modelo cabe en 22,2 GB de memoria y ofrece 128K de contexto, lo que permite mantener conversaciones largas con historial extenso sin salir del equipo.
- Análisis de documentos e imágenes en local: la torre de visión procesa imágenes a resolución original con tiempos de primer token de 2,7 s a 720p y 6,0 s a 1080p, adecuado para tareas de descripción, extracción y respuesta sobre capturas o diagramas.
- Automatización de agentes con tool calling: el soporte de function calling y razonamiento multi-paso permite orquestar llamadas a APIs y herramientas en flujos de trabajo internos.
- Procesamiento por lotes en el borde (edge computing): con 14 tokens/s de decodificación y 700-880 tokens/s de prefill, es viable para pipelines de resumen y clasificación en entornos sin GPU dedicada.
- Prototipado de aplicaciones multimodales sin infraestructura cloud: al ejecutarse sobre NPU integrada, reduce costes y dependencia de proveedores externos.
- Investigación sobre cuantización y eficiencia: el paquete documenta métricas de divergencia KL frente a BF16 (0,033 en CPU, 0,043 en NPU) y sirve como referencia para estudiar el impacto de esquemas mixtos Q4_K/Q8_0.
- Razonamiento con esfuerzo ajustable: el parámetro `reasoning effort` por petición permite equilibrar latencia y profundidad en tareas de matemáticas o lógica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye métricas de fidelidad de cuantización y velocidad:

| Metrica | Valor |
|---|---|
| Divergencia KL media vs BF16 (CPU, WikiText-2 + UltraChat) | 0,033 |
| Mismo token top-1 vs BF16 (CPU) | 92,8% |
| Perplejidad vs BF16 (CPU) | +0,39% |
| Divergencia KL media vs BF16 (NPU, chat/matemáticas/imagen) | 0,043 |
| Mismo token top-1 vs BF16 (NPU) | 97,4% |
| Tamano cargado en memoria | 22,2 GB (de 45 GB totales) |

Velocidad en AMD Ryzen AI MAX+ PRO 395 (Strix Halo, 128 GB), FLM v1.0.16, modo Performance:

| Contexto | 1K | 2K | 4K | 8K | 16K | 32K |
|---|---|---|---|---|---|---|
| Prefill (tokens/s) | 728 | 884 | 806 | 762 | 742 | 714 |
| Decode (tokens/s) | 14,8 | 14,7 | 14,5 | 14,3 | 14,1 | 13,9 |

Tiempo hasta el primer token con imagen: 2,7 s a 720p, 6,0 s a 1080p, 12,4 s a 1440p y 41,1 s a 2160p.

## Requisitos de hardware

- NPU AMD XDNA 2 obligatoria; el paquete no funciona en GPU ni CPU convencionales con este formato.
- Equipo de referencia: AMD Ryzen AI MAX+ PRO 395 (Strix Halo) con 128 GB de memoria unificada.
- Memoria necesaria: 22,2 GB para `model.q4nx` más 21,8 GB de la tabla n-gram leída desde disco por token (no se carga en memoria), sobre un paquete total de 45 GB.
- Runtime: FastFlowLM (`flm`) versión 1.0.15 o superior.
- Comandos de ejecución: `flm run qwen4:35b-a3b` o `flm serve qwen4:35b-a3b`.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `q4nx` es propietario de FastFlowLM.
- Rendimiento medido: aproximadamente 14 tokens/s de decodificación y 700-880 tokens/s de prefill en el equipo de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NPU2 (este) | 35B totales, ~3B activos | 128K | `q4nx` para NPU AMD | Apache 2.0 | Hugging Face, requiere FLM |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | 128K | Safetensors/BF16 | Apache 2.0 | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales, ~3B activos | 128K | GGUF (UD-Q4_K_M) | Apache 2.0 | Hugging Face, ejecutable en llama.cpp |

El paquete de unsloth en UD-Q4_K_M ocupa 23,7 GB y logra una divergencia KL de 0,026 (93,8% de mismo token top-1), ligeramente mejor que este paquete (0,033 y 92,8%), pero está pensado para CPU/GPU con llama.cpp. La ventaja de la versión NPU2 es la ejecución acelerada en NPU con un tamaño menor (21,6 GB sin la tabla n-gram). No se dispone de datos de benchmarks de rendimiento de tareas para comparar capacidades entre ambos.

## Limitaciones y advertencias

- Formato propietario: los pesos `q4nx` solo se cargan con FastFlowLM (`flm` >= v1.0.15); no hay portabilidad a otros runtimes.
- Dependencia de hardware: requiere una NPU AMD XDNA 2; no se ejecuta en GPU NVIDIA, AMD ROCm ni CPU estándar.
- La tabla n-gram (21,8 GB) se lee desde disco en cada token, lo que exige almacenamiento rápido y puede afectar a la latencia en discos lentos.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; el rendimiento multilingüe no está documentado.
- La cabeza de predicción multi-token del modelo base no está incluida, por lo que no se puede aprovechar esa capacidad.
- La cuantización introduce una degradación medible: 92,8% de mismo token top-1 en CPU y 97,4% en NPU frente a BF16.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del runtime FastFlowLM y de los pesos base.
- El rendimiento medido corresponde a un único equipo de referencia; en configuraciones con menos memoria o modo de energía inferior los números pueden degradarse.

## Enlaces

- Hugging Face: https://huggingface.co/FastFlowLM/Qwen4-35B-A3B-NPU2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio FastFlowLM: https://github.com/FastFlowLM/FastFlowLM
- GGUF de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
