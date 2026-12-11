# mrtpk/radar-extract-qwen3.5-4b

## Resumen

Research Radar extractor es un ajuste fino por LoRA del modelo Qwen3.5-4B, desarrollado por el usuario mrtpk, orientado a la extraccion estructurada de informacion a partir de articulos cientificos de arXiv en el area de informatica y campos afines (stat.ML, eess.AS, eess.IV). El modelo recibe el titulo, resumen, introduccion, conclusion y palabras clave del autor, y devuelve un JSON con un resumen en cuatro partes (problema, propuesta, diferencia, resultado) y entre 5 y 9 palabras clave clasificadas por tipo, relacion con el articulo y una frase descriptiva.

Se trata de la variante pequena de la familia Research Radar, pensada para GPUs que no pueden alojar la version de 9B (radar-extract-qwen3.5-9b), que sigue siendo la opcion por defecto del sistema. El repositorio contiene tanto el modelo fusionado en bf16 como el adaptador LoRA en el subdirectorio `adapter/`.

El modelo tiene 4.539 millones de parametros totales, arquitectura Qwen3.5 con torre de vision (el pipeline declarado es image-text-to-text, aunque el ajuste se centra en texto), y se distribuye bajo licencia Apache 2.0. Su relevancia radica en que demuestra que un modelo de 4B ajustado con LoRA puede acercarse al rendimiento de modelos mucho mayores en tareas de extraccion estructurada con esquema JSON forzado, a un coste de inferencia notablemente menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con atencion lineal y torre de vision (image-text-to-text); ajuste LoRA sobre proyecciones de atencion, atencion lineal y MLP del modelo de texto |
| Parametros totales | 4.539.265.536 (4,54 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens en el ejemplo de despliegue con SGLang; entrenamiento con longitud maxima de 8.192 tokens |
| Tipos de cuantizacion | No disponible (el repositorio publica pesos bf16 fusionados y el adaptador LoRA) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado bf16) y adaptador LoRA en `adapter/` |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-4B, un transformer con atencion lineal y una torre de vision que el ajuste deja intacta. El ajuste se realiza con LoRA (peft 0.22) de rango 32, alpha 64 y dropout 0.05 sobre las proyecciones de atencion, atencion lineal y MLP del modelo de texto, lo que supone 60,9 millones de parametros entrenables de un total de 4.600 millones. El repositorio incluye los pesos fusionados en bf16, incluidas las 15 matrices MTP (multi-token prediction) del modelo base, ademas del adaptador separado.

Los datos de entrenamiento consisten en 22.419 respuestas de extraccion generadas por DeepSeek v4.1 flash y 23.454 respuestas de frases sujeto generadas por qwen4-max sobre articulos de arXiv de octubre y noviembre de 2026, sumando 45.871 ejemplos y 121,6 millones de tokens. Se reservo un 2 % de articulos para validacion y 200 articulos para el conjunto de evaluacion. La perdida se calcula unicamente sobre los tokens de respuesta, usando el prompt de servicio con plantilla de chat y modo thinking desactivado. El entrenamiento consistio en 1 epoca, 2.867 pasos de 16 ejemplos, tasa de aprendizaje 1e-4 con 3 % de warmup y decaimiento a cero, longitud maxima de 8.192 tokens, ejecutado en una AMD MI300X en bf16 durante 11,4 horas con un pico de 34,5 GB. La perdida de validacion paso de 0,586 (paso 500) a 0,539 al final.

## Capacidades

- Extraccion estructurada de informacion cientifica: genera JSON con resumen en cuatro partes (problema, propuesta, diferencia, resultado) y 5-9 palabras clave clasificadas por tipo (metodo, tarea, modelo, herramienta, dataset), relacion (introduces, improves, extends, applies, uses, evaluates, compares, analyzes, surveys) y una frase descriptiva.
- Generacion de frases sujeto: produce 1-4 frases sujeto del articulo, cada una con definicion, cita textual verificable del input y una frase primaria (funcionalidad entrenada y medida, aunque no admitida en produccion dentro de Research Radar).
- Salida JSON fiable con esquema forzado: compatible con decodificacion guiada (grammar backend xgrammar en SGLang), lo que reduce errores de formato.
- Razonamiento y generacion de texto heredados del modelo base Qwen3.5-4B.
- Capacidades multimodales heredadas del modelo base (torre de vision sin modificar), aunque el ajuste se centra en texto.
- Soporte de tool calling y function calling: no documentado especificamente para este ajuste; disponible en la medida en que lo herede del modelo base.
- Capacidades multilingues: limitadas al ingles en el ajuste.
- Modo thinking: desactivado durante el entrenamiento y recomendado desactivado en inferencia (`enable_thinking: false`).

## Casos de uso

- Indexacion automatica de articulos de arXiv: el modelo procesa titulo, resumen, introduccion y conclusion de cada paper y genera palabras clave y un resumen estructurado que alimenta un motor de busqueda o un sistema de recomendacion cientifica, gracias a su ventana de contexto de hasta 16.384 tokens.
- Construccion de bases de datos de conocimiento cientifico: la salida JSON con relaciones tipadas (introduces, improves, extends, etc.) permite poblar grafos de conocimiento que relacionan metodos, tareas y datasets de forma automatica.
- Revision de literatura asistida: un investigador puede procesar lotes de papers y obtener resumenes en cuatro partes (problema, propuesta, diferencia, resultado) para priorizar lecturas sin abrir cada PDF.
- Extraccion de citas verificables: la tarea de frases sujeto exige citas textuales del input, lo que permite generar resumenes con trazabilidad directa al texto original, util en herramientas de verificacion.
- Despliegue en hardware modesto: al ser un modelo de 4B, puede ejecutarse en GPUs de consumo o en una unica GPU de datacenter pequena, lo que lo hace adecuado para pipelines de investigacion con presupuesto limitado frente a la variante de 9B.
- Procesamiento por lotes en pipelines de investigacion: con SGLang y decodificacion guiada por gramatica se puede servir a traves de una API compatible con endpoints, integrandose en flujos automatizados de monitorizacion de nuevas publicaciones (Research Radar).
- Clasificacion y etiquetado de metadatos: las palabras clave tipadas (metodo, tarea, modelo, herramienta, dataset) sirven para categorizar articulos en taxonomias internas de bibliotecas o repositorios.

## Benchmarks y rendimiento

Evaluacion sobre 200 articulos de arXiv reservados, temperatura 0,7, top-p 0,8, top-k 20, thinking desactivado y esquema JSON forzado. Referencias: respuestas almacenadas de DeepSeek v4.1 flash y qwen4-max. Valores: 2 ejecuciones por modelo.

| Medida | Qwen3.5-4B sin entrenar | Qwen3.8-27B sin entrenar | Este modelo | Fine-tune de 9B |
|---|---|---|---|---|
| Jaccard de palabras clave con DeepSeek (umbral 0,43) | 0,275 | 0,383 | 0,421 | 0,448 |
| IC95 pareado de la diferencia con el 27B sin entrenar | [-0,127, -0,090] | - | [0,017, 0,061] | [0,043, 0,087] |
| Recall de palabras clave (DeepSeek) | 0,364 | 0,476 | 0,571 | 0,594 |
| Coseno de frases con DeepSeek | 0,857 | 0,892 | 0,918 | 0,919 |
| Jaccard de palabras clave con qwen4-max (umbral 0,31) | 0,222 | 0,326 | 0,308 | 0,318 |
| Palabras clave por paper | 5,29 | 5,45 | 7,00 | 6,97 |
| Relaciones fuera de la lista | 2,3 % | 2,7 % | 0,5 % | 0,6 % |
| Infracciones de regla (autorreferencia en palabras clave) | 0,4-1 % | 1,1-1,9 % | 0 % | 0 % |
| Citas de frases encontradas literalmente en el input | 0,826 | 0,918 | 0,978 | 0,989 |
| Coseno de frase primaria con qwen4-max | 0,779 | 0,835 | 0,866 | 0,879 |
| Respuestas fallidas (de 200, por ejecucion) | 5, 1 | 0, 0 | 0, 0 | 0, 0 |
| Umbrales fallados (de 19) | 17 | 11 | 2 (1a, 1c) | 0 |

Los dos umbrales de solapamiento de palabras clave fallan por margenes pequenos. Con 4 ejecuciones, el Jaccard con DeepSeek es 0,427 (IC95 [0,420, 0,434]; el umbral queda dentro del ruido entre ejecuciones) y con qwen4-max 0,308 (IC95 [0,302, 0,314]). Segun el autor, el modelo de 4B usa otras palabras para el mismo contenido, no contenido erroneo. Una lectura manual de todas las frases de 20 papers no encontro errores sustanciales, 7 imprecisiones menores y algunas palabras clave mas genericas que las de las referencias. En una comparacion ciega contra el texto del paper con dos jueces Claude sobre 20 papers, este modelo fue preferido en 11 frente a 9 del 9B, con 4 y 3 errores sustanciales respectivamente. No se ha medido aun la prueba de reconstruccion vinculante de Research Radar con su propio modelo juez. La puntuacion de novedad y otras tareas no se entrenaron ni probaron.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento uso un pico de 34,5 GB en bf16 sobre una AMD MI300X; para inferencia en bf16 se estima un rango de 9-10 GB solo para pesos, mas overhead de contexto y cache KV (no publicado oficialmente).
- GPU recomendadas: AMD MI300X (usada en entrenamiento), NVIDIA A100, H100 o L40S para servicio en produccion con SGLang; GPUs de consumo de gama alta (RTX 4090 con 24 GB, RTX 3090) para inferencia en bf16 o cuantizada.
- Cabe en GPU de consumo: si, en tarjetas con 16-24 GB de VRAM; en configuraciones de 8-12 GB requeriria cuantizacion, que no se distribuye en el repositorio.
- Opciones de despliegue: SGLang (recomendado, con `--grammar-backend xgrammar` para decodificacion guiada), transformers (carga como el modelo base, incluidas las 15 matrices MTP). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| radar-extract-qwen3.5-4b (este) | 4,54 B | 16.384 (servicio) / 8.192 (entrenamiento) | 0 umbrales fallados de 19 salvo 2 marginales; Jaccard DeepSeek 0,421 | Apache 2.0 | Hugging Face |
| radar-extract-qwen3.5-9b | no disponible | no disponible | 0 umbrales fallados de 19; Jaccard DeepSeek 0,448 | no disponible | Hugging Face |
| Qwen3.5-4B sin entrenar | 4,54 B (base) | no disponible | 17 umbrales fallados de 19; Jaccard DeepSeek 0,275 | Apache 2.0 (base) | Hugging Face |
| Qwen3.8-27B sin entrenar | 27 B (aproximado) | no disponible | 11 umbrales fallados de 19; Jaccard DeepSeek 0,383 | no disponible | no disponible |

## Limitaciones y advertencias

- Solo cubre articulos de arXiv en ingles de informatica y campos cercanos; papers posteriores a los datos de entrenamiento pueden contener terminos no vistos por el modelo.
- El modelo copia el estilo y las decisiones de sus profesores (DeepSeek v4.1 flash y qwen4-max), incluidos sus errores.
- El input se limita a titulo, resumen, introduccion y conclusion; el modelo no ve las secciones de metodo ni de resultados, lo que puede empobrecer la extraccion en papers con contribuciones tecnicas complejas.
- La seleccion de palabras clave se aleja algo mas de los profesores que la del modelo de 9B, como reflejan los umbrales de solapamiento fallados (1a y 1c).
- Riesgo de alucinacion: aunque la tarea exige citas textuales verificables (0,978 de citas encontradas literalmente), persisten imprecisiones menores y palabras clave mas genericas que las de referencia.
- La tarea de frases sujeto no esta admitida en produccion dentro de Research Radar para este modelo, pese a estar entrenada y medida.
- No se han medido la prueba de reconstruccion vinculante, la puntuacion de novedad ni otras tareas.
- Licencia Apache 2.0 permite uso comercial; las respuestas de entrenamiento provienen de la API de DeepSeek (cuyos terminos permiten entrenar con las salidas) y de qwen4-max en Alibaba Cloud Model Studio.
- El ajuste esta orientado a texto; aunque el pipeline declarado es image-text-to-text y la torre de vision se conserva, no se documenta su comportamiento multimodal tras el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrtpk/radar-extract-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante de 9B: https://huggingface.co/mrtpk/radar-extract-qwen3.5-9b
