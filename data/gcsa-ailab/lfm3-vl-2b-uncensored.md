# GCSA-AiLab/LFM3-VL-2B-Uncensored

## Resumen

LFM3-VL-2B-Uncensored es una variante comunitaria del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por GCSA-AiLab. Se trata de un modelo de 1.918.181.888 parametros (aproximadamente 1,92 mil millones) que acepta entradas de imagen y texto y genera texto, con pipeline image-text-to-text. La modificacion principal respecto al modelo base es la aplicacion de la tecnica Abliterix sobre las proyecciones de atencion, orientada a alterar el comportamiento de rechazo (refusal) del modelo original.

El modelo conserva la arquitectura y los pesos del LFM3-VL-2B de LiquidAI, un modelo de la familia LFM3 disenado para despliegue en el borde (edge). Al ser un derivado comunitario, no cuenta con el respaldo de LiquidAI y su model card advierte explicitamente de que los cambios pueden afectar al comportamiento de rechazo y a las salvaguardas del modelo original.

Su relevancia es limitada y muy especifica: resulta de interes para investigadores que estudian el efecto de las tecnicas de abliteration en modelos multimodales pequenos, y para desarrolladores que necesitan un modelo vision-lenguaje de menos de 2B parametros con menos restricciones de rechazo en tareas de investigacion. La licencia LFM Open License v1.0 impone condiciones que deben revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm3_vl (transformer multimodal vision-lenguaje; detalles internos no disponibles) |
| Parametros totales | 1.918.181.888 (aprox. 1,92 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16; compressed-tensors (segun model card); no se listan GGUF ni otras |
| Idiomas soportados | en, zh |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | safetensors (BF16 / compressed-tensors) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-VL-2B, un modelo multimodal de la familia LFM3 orientado a entornos edge, que procesa imagenes y texto y produce texto. La unica modificacion documentada por el autor es la aplicacion de Abliterix sobre las proyecciones de atencion, una tecnica de edicion de pesos que busca eliminar la direccion de activacion asociada al comportamiento de rechazo. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo base.

Tampoco se especifican innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa u otras) mas alla de las heredadas del modelo base, sobre las que la model card no aporta datos. El autor remite a notas tecnicas enlazadas en el repositorio (docs/technical-en.md) para mas detalle, sin que su contenido este disponible en la informacion proporcionada.

## Capacidades

- Generacion de texto a partir de entradas de imagen y texto (image-text-to-text).
- Comprension de imagenes y respuesta conversacional multimodal.
- Conversacion multi-turno (tag conversational).
- Soporte de los idiomas ingles y chino.
- Comportamiento de rechazo alterado respecto al modelo base mediante Abliterix, lo que puede reducir las negativas a ciertas peticiones.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre abliteration: comparar el comportamiento del modelo base y esta variante en tareas controladas para medir el efecto de la edicion de pesos sobre las tasas de rechazo y la calidad de respuesta.
- Prototipado de asistentes visuales en el borde: con menos de 2B parametros, el modelo puede ejecutarse en dispositivos con recursos limitados para describir imagenes o responder preguntas sobre ellas en fases de prototipo.
- Descripcion de imagenes y captioning en ingles o chino: util para generar texto descriptivo a partir de fotografias en pipelines de anotacion o accesibilidad.
- Extraccion de informacion de documentos escaneados: el modelo puede responder preguntas sobre el contenido de una imagen de documento, aunque la ausencia de datos de contexto y de benchmarks obliga a validar su precision en la tarea concreta.
- Experimentacion con modelos multimodales pequenos: sirve como banco de pruebas para estudiar el equilibrio entre tamano, capacidades visuales y comportamiento de seguridad en modelos de menos de 2B parametros.
- Filtrado y moderacion de contenido en investigacion: el comportamiento de rechazo alterado lo hace util para estudiar como responden los modelos a contenido sensible, siempre en entornos controlados y con las salvaguardas adecuadas.
- Evaluacion de la licencia LFM en derivados: permite analizar en la practica las implicaciones de la LFM Open License v1.0 sobre modelos modificados por la comunidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 3,8-4 GB solo para los pesos (1,92 B parametros x 2 bytes), mas el overhead de activaciones y del codificador visual.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 2 GB para los pesos; con 4 bits, en torno a 1 GB, mas overhead. No se ofrecen pesos GGUF oficiales en la informacion disponible.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) deberia poder alojar el modelo en BF16; para cuantizaciones de 4-8 bits basta con 4-6 GB.
- GPU de datacenter (A100, H100) no son necesarias para este tamano, salvo para batcheo de alto throughput.
- Opciones de despliegue: al ser un modelo safetensors con arquitectura lfm3_vl, requiere frameworks que soporten dicha arquitectura (por ejemplo, la libreria de Transformers con el codigo del modelo base). No se confirma soporte en vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-VL-2B-Uncensored (GCSA-AiLab) | 1,92 B | no disponible | LFM Open License v1.0 | Hugging Face (167 descargas) |
| LiquidAI/LFM3-VL-2B (modelo base) | 1,92 B | no disponible | LFM Open License v1.0 | Hugging Face (oficial) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de rendimiento ni especificaciones de otros modelos comparables, por lo que la comparativa se limita al modelo base del que deriva esta variante.

## Limitaciones y advertencias

- La modificacion Abliterix altera el comportamiento de rechazo y puede degradar las salvaguardas del modelo base; la model card recomienda validar el formato exacto en la tarea antes de usarlo.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser un modelo de menos de 2B parametros, la precision en tareas complejas es previsiblemente limitada.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de un modelo base entrenado principalmente en ingles y chino, es probable que presente sesgos culturales y linguisticos de esos datos.
- Cobertura idiomatica limitada a ingles y chino; el rendimiento en castellano no esta documentado.
- Longitud de contexto no especificada, lo que dificulta planificar usos con documentos o conversaciones largas.
- Licencia LFM Open License v1.0: es una licencia "other" con condiciones especificas; deben revisarse los terminos antes de cualquier uso comercial o redistribucion.
- Modelo derivado no oficial: no cuenta con el respaldo de LiquidAI y su mantenimiento depende del autor comunitario.
- No se confirma soporte en los principales motores de inferencia (vLLM, llama.cpp, Ollama, TGI), lo que puede complicar el despliegue en produccion.
- El repositorio tiene un tamano de 13,1 GB, superior al esperado para los pesos en BF16, lo que sugiere la presencia de archivos adicionales que conviene inspeccionar antes de la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored/blob/main/README_zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored/blob/main/README_zh-Hant.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored/blob/main/docs/pt.md
- Notas tecnicas en ingles: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored/blob/main/docs/technical-en.md
- Notas tecnicas en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored/blob/main/docs/technical-zh-CN.md
- Archivos del repositorio: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored/tree/main
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored/blob/main/LICENSE
