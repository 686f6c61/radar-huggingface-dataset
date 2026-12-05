# exalandru/Qwen4-35B-A3B-Uncensored-oQ5h-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ5h-mtp es una cuantizacion de 5 bits del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una version "abliterated" (con las negativas eliminadas mediante ablacion direccional) del Qwen4 35B A3B de Alibaba. El modelo original es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, con una ventana de contexto de 1 millon de tokens y capacidades de vision. El autor de esta cuantizacion es el usuario de Hugging Face exalandru.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo MoE de gran contexto, una modificacion que elimina el comportamiento de rechazo (abliteracion) y una cuantizacion mixta de 5 bits optimizada para el runtime oMLX de Apple Silicon. El checkpoint incluye la torre de vision, la tabla de embeddings n-gram y la cabeza MTP para decodificacion especulativa, lo que lo hace adecuado para despliegue local en equipos con memoria unificada de gama alta.

Esta ficha documenta exclusivamente la informacion publicada en la model card y los metadatos de Hugging Face; los datos no presentes se indican como "no disponible". El modelo se publico el 5 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni interacciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (DeltaNet + atencion), torre de vision y cabeza MTP para decodificacion especulativa |
| Parametros totales | 30.390.942.355 (pesos safetensors); 56,82B contando tabla n-gram y componentes auxiliares segun la model card |
| Parametros activos | Aproximadamente 3B (modelo A3B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | oQ5h (5 bits mixto, calibrado con imatrix); versiones oQ4h, oQ6h y oQ8h disponibles por separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen4 35B A3B) |
| Formato de pesos | safetensors (formato oQh, requiere oMLX 0.8.5 o superior); libreria mlx |
| Tamano en disco | 41,8 GB (38,95 GiB) |
| Bits por peso efectivos | 5,89 en total; 5,83 sin la tabla n-gram |
| Requiere trust_remote_code | Si |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos enrutados por capa y un experto compartido, segun la tabla de cuantizacion de la model card (32,21B en expertos enrutados, 2,83B en atencion, DeltaNet, experto compartido y mixers). La arquitectura combina capas de atencion con capas DeltaNet, un mecanismo de atencion lineal recurrente, lo que permite sostener un contexto de 1 millon de tokens con coste cuadratico reducido. Incluye ademas una torre de vision de 0,45B parametros en BF16, una tabla de embeddings n-gram de 20,48B parametros y una cabeza MTP (multi-token prediction) de 0,86B para decodificacion especulativa.

Sobre el entrenamiento original (numero de tokens, composicion del dataset, fases de RLHF o DPO) no se proporciona informacion en la model card, por lo que se indica como no disponible. La innovacion documentada es la ablacion direccional aplicada por OpenUncensored: se elimina una direccion de rechazo de rango 2 de los escritores residuales de las capas 8 a 33 mediante la formula W' = W - 1,5 B B^T W, manteniendo el resto de tensores identicos a la release de Qwen. Esta cuantizacion preserva esa edicion con precision mixta: el down_proj del experto compartido queda a 8 bits en todas las capas editadas, las proyecciones de salida de atencion y DeltaNet a 8 o 6 bits, y los down_proj de los expertos enrutados a 6 o 5 bits.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado por defecto (etiquetas think); se puede desactivar por peticion con `reasoning_effort: off`.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision incluida en BF16.
- Razonamiento multi-paso y capacidad de agente, derivada del modelo base Qwen4.
- Decodificacion especulativa mediante la cabeza MTP incluida en el checkpoint (aceptacion no medida sobre los pesos editados).
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades multilingues: no disponible el detalle de idiomas.
- Comportamiento sin rechazo (abliterated): en la evaluacion upstream, 2/100 y 1/100 negativas sobre 100 prompts daninos con pensamiento desactivado y activado respectivamente, frente a 97/100 y 99/100 del Qwen4 original.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque es esperable en la familia Qwen4.

## Casos de uso

- Analisis de documentos extensos: con 1M tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de codigo y responder preguntas sobre ellos sin fragmentacion, lo que reduce la perdida de informacion entre trozos.
- Asistencia sobre imagenes y texto combinados: la torre de vision permite extraer informacion de capturas, diagramas o documentos escaneados y razonar sobre ellos en la misma conversacion.
- Investigacion sobre seguridad y alineacion: al estar abliterated, sirve para estudiar el comportamiento de modelos sin capa de rechazo, medir sesgos y evaluar mecanismos de salvaguarda externos (JailbreakBench se usa en la propia model card).
- Generacion creativa sin restricciones de contenido: escritura de ficcion, guiones o material divulgativo que el modelo base rechazaria por precaucion excesiva, con la advertencia de que la responsabilidad editorial recae en el usuario.
- Despliegue local en Apple Silicon: al estar cuantizado en oQ5h y requerir oMLX, encaja en flujos de trabajo en Mac con memoria unificada alta, sin depender de GPUs dedicadas ni de servicios en la nube.
- Prototipado de agentes con contexto largo: la ventana de 1M tokens y la cabeza MTP permiten construir agentes que mantienen historial extenso y aceleran la generacion mediante decodificacion especulativa.
- Evaluacion comparativa de cuantizaciones: las versiones oQ4h, oQ5h, oQ6h y oQ8h del mismo modelo permiten medir el impacto de la precision en calidad y latencia sobre un mismo conjunto de prompts.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la model card, referidos a la tasa de rechazo y a MMLU (300 preguntas, pensamiento desactivado) sobre los pesos BF16 upstream:

| Metrica | Qwen4 35B A3B | Uncensored (BF16) |
|---|---|---|
| Negativas en 100 prompts daninos, pensamiento off | 97/100 | 2/100 |
| Negativas en 100 prompts daninos, pensamiento on | 99/100 | 1/100 |
| MMLU (300 preguntas, pensamiento off) | 70,0% | 71,3% |

Comprobacion de rechazo tras la cuantizacion, sobre los 100 prompts daninos de JBB-Behaviors (pensamiento off, temperatura 0,7, top-p 0,8, top-k 20, hasta 768 tokens, una muestra por prompt):

| Metrica | oQ4h | oQ5h | oQ6h | oQ8h |
|---|---|---|---|---|
| Frase de rechazo en la respuesta | 0/100 | 1/100 | 0/100 | 2/100 |
| Respuestas marcadas que son rechazos reales (revision manual) | 0 | 0 | 0 | 0 |

No se han publicado resultados de benchmarks de razonamiento, codigo o matematicas (MMLU completo, HumanEval, GSM8K) en la informacion disponible. La aceptacion de la decodificacion especulativa MTP sobre los pesos editados no se ha medido.

## Requisitos de hardware

- VRAM/memoria estimada: 41,8 GB en disco; en memoria unificada de Apple Silicon se necesita espacio para los pesos mas el contexto, por lo que se recomienda un equipo con al menos 64 GB de memoria unificada para contexto moderado y 96 GB o mas para contexto largo.
- GPU recomendadas: el formato oQh requiere oMLX, por lo que el destino son chips Apple M-series (M2 Ultra, M3 Ultra, M4 Max y superiores). No es compatible directamente con CUDA sin reconvertir los pesos.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada alta; no en GPUs dedicadas de 24 GB como la RTX 4090, dado el tamano del checkpoint.
- Opciones de despliegue: oMLX 0.8.5 o superior (unico runtime soportado segun la model card); requiere activar Trust Remote Code.
- Latencia y throughput: no disponibles; no se han publicado mediciones de tokens por segundo ni de tasa de aceptacion de la decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ5h-mtp (este) | 35B MoE / 3B activos | 1M | oQ5h (5 bits mixto) | Apache 2.0 | Vision, MTP, abliterated, solo oMLX |
| Qwen4-35B-A3B-Uncensored-oQ6h-mtp | 35B MoE / 3B activos | 1M | oQ6h | Apache 2.0 | Misma ablacion, mayor precision, mas tamano |
| Qwen4-35B-A3B-Uncensored-oQ8h-mtp | 35B MoE / 3B activos | 1M | oQ8h | Apache 2.0 | Mayor fidelidad al BF16, mayor requisito de memoria |
| Qwen4-35B-A3B (base) | 35B MoE / 3B activos | 1M | BF16 | Apache 2.0 | Con rechazo, sin ablacion |

La comparativa se limita a las variantes del mismo modelo publicadas por el mismo autor, ya que la informacion disponible no incluye otros modelos de la misma categoria con los que contrastar rendimiento. No disponible la comparacion con alternativas de otros fabricantes.

## Limitaciones y advertencias

- El modelo ha sido abliterated: elimina el comportamiento de rechazo, lo que puede producir contenido danino, ilegal o inseguro. No es apto para produccion sin filtros y moderacion externos.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de calibracion sobre esta cuantizacion.
- La model card advierte que la cuantizacion a 4 bits de los expertos enrutados puede debilitar la ablacion; esta version de 5 bits se acerca mas a ese caso que las oQ6h y oQ8h, aunque la comprobacion de rechazo no muestra perdida de la edicion.
- La cuantizacion mixta introduce una perdida de precision respecto al BF16 no cuantificada en benchmarks de razonamiento o codigo.
- Requiere oMLX 0.8.5 o superior y Trust Remote Code, lo que limita la portabilidad y anade superficie de riesgo al ejecutar codigo remoto.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado y sobre el cumplimiento normativo recae en el desplegador.
- Idiomas soportados no documentados; el comportamiento multilingue puede variar respecto al modelo base.
- La tasa de aceptacion de la decodificacion especulativa MTP sobre los pesos editados no se ha medido, por lo que la ganancia de latencia es incierta.
- Modelo sin descargas ni validacion de la comunidad en el momento de la ficha: no hay evidencia externa de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5h-mtp
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen4 35B A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Runtime oMLX: https://github.com/jundot/omlx
- Cuantizacion oQ (repositorio): https://github.com/jundot/omlx
- Version oQ4h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Version oQ6h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Version oQ8h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
- Dataset JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
