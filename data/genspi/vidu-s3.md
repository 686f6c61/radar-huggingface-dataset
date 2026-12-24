# GensPI/Vidu-S3

## Resumen

Vidu S3 es una familia de modelos generativos de video en tiempo real desarrollada por GensPI, distribuida en Hugging Face bajo el identificador GensPI/Vidu-S3. Incluye dos tareas principales: Avatar, que genera un personaje interactivo con sincronizacion labial y movimiento corporal a partir de audio y direcciones habladas o escritas, y Editing, que transforma un flujo de camara o un video grabado en tiempo real mediante texto e imagenes de referencia.

La familia se organiza en backbones Pro y Mini con un refinador especifico por tarea. Los backbones Pro son MoE (133B totales / 24B activos en Avatar; 125B totales / 16B activos en Editing) con exportacion cuantizada W4A8 calibrada; el backbone Mini de Avatar es denso con 19B parametros y exportacion INT8. El modelo puede transmitir video a 1080p en tiempo real sobre varias GPU de consumo, lo que lo hace relevante para aplicaciones interactivas de avatar y edicion de video en directo.

El repositorio ocupa 820,6 GB y se distribuye en formato safetensors bajo la licencia Vidu S3 Community Model License Agreement. La libreria de inferencia es `vidu-s3` y el pipeline declarado es `image-to-video`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Pro) y densa (Mini); backbones especificos por tarea con refinador compartido |
| Parametros totales | Avatar Pro: 133B; Avatar Mini: 19B; Editing Pro: 125B |
| Parametros activos | Avatar Pro: 24B; Editing Pro: 16B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 calibrada (Pro), INT8 (Mini) |
| Idiomas soportados | no disponible |
| Licencia | Vidu S3 Community Model License Agreement (licencia "other") |
| Formato de pesos | safetensors |
| Tamano del repositorio | 820,6 GB |
| Pipeline | image-to-video |
| Libreria | vidu-s3 |

## Arquitectura y entrenamiento

La familia Vidu S3 separa la generacion en dos tareas con backbones propios y un refinador compartido por tarea: `refiner/avatar/quantized/` y `refiner/editing/quantized/`. Los backbones Pro emplean arquitectura MoE con 133B parametros totales y 24B activos en Avatar, y 125B totales con 16B activos en Editing, exportados en W4A8 calibrada. El backbone Mini de Avatar es denso con 19B parametros y exportacion INT8. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

Una innovacion destacable es la capacidad de transmision en tiempo real a 1080p sobre varias GPU de consumo, documentada en el informe tecnico en arXiv. El sistema incluye S3-Director, un componente que genera prompts de video a partir de instrucciones habladas, contexto conversacional, estado del personaje e imagenes de referencia para Avatar, y que produce prompts de edicion a partir de texto e imagenes de referencia para Editing. La model card subraya que el prompt enhancement es critico para la calidad y controlabilidad de la generacion.

## Capacidades

- Generacion de video en tiempo real a 1080p y tambien inferencia offline.
- Avatar: generacion de un personaje interactivo con sincronizacion labial y movimiento corporal sincronizado con audio de conduccion.
- Editing: transformacion de video en tiempo real o grabado siguiendo el movimiento de la fuente, con cambios de apariencia, props o entorno.
- Entradas multimodales: texto, audio, imagenes de referencia (una o dos) y video fuente.
- Introduccion de imagenes de referencia en momentos especificos durante una sesion (Avatar) o sustitucion de referencias en directo (Editing).
- Prompt timeline en modo offline para Avatar, permitiendo que las referencias surtan efecto en tiempos definidos.
- S3-Director para generacion automatica de prompts de video y de edicion.
- Soporte de direcciones habladas o escritas en tiempo real (Avatar).
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Atencion al cliente con avatar interactivo: el modelo Avatar Mini o Pro puede generar un personaje con sincronizacion labial a partir de audio de conduccion, permitiendo conversaciones de cara al publico en tiempo real a 1080p.
- Presentadores virtuales para streaming: Avatar acepta direcciones habladas o escritas durante la sesion y permite anadir imagenes de referencia sobre la marcha para cambiar la apariencia del personaje.
- Edicion de video en directo para retransmisiones: Editing transforma un flujo de camara en tiempo real usando texto e imagenes de referencia, manteniendo el movimiento original de la fuente.
- Postproduccion de video grabado: el modo offline de Editing permite aplicar prompts de edicion y hasta dos imagenes de referencia a un video fuente, preservando la trayectoria del movimiento.
- Prototipado de personajes para videojuegos o experiencias interactivas: S3-Director genera prompts de video a partir de instrucciones habladas y estado del personaje, facilitando la creacion de animaciones de avatar.
- Generacion de contenido para redes sociales: el modo offline de Avatar toma un retrato inicial, audio de conduccion y un prompt o timeline de prompts para producir video con sincronizacion labial.
- Demostraciones comerciales personalizadas: Editing con imagenes de referencia permite sustituir props o vestuario en video de forma consistente con el movimiento original.
- Investigacion en generacion de video en tiempo real: los backbones MoE cuantizados W4A8 permiten estudiar inferencia de baja precision en modelos de gran escala sobre hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que ambos modelos pueden transmitir 1080p en tiempo real sobre varias GPU de consumo, sin cifras de latencia, throughput ni metricas de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 820,6 GB con todos los checkpoints; los backbones Pro en W4A8 y el Mini en INT8 reducen considerablemente la huella frente a precision completa, pero no se proporcionan cifras por checkpoint.
- GPU recomendadas: no disponible. La model card solo afirma que el streaming 1080p en tiempo real funciona sobre varias GPU de consumo, sin especificar modelos.
- Cabe en GPU de consumo: si, segun la model card, sobre multiples GPU de consumo. No se detalla cuales.
- Opciones de despliegue: libreria propia `vidu-s3` (referenciada en el repositorio de GitHub shengshu-ai/Vidu-S3); tambien existe acceso via API en platform.vidu.com para Avatar y Editing. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada. La ficha se limita a las variantes internas de la propia familia:

| Variante | Backbone | Parametros totales | Parametros activos | Cuantizacion | Refinador |
|---|---|---|---|---|---|
| Avatar Pro | MoE | 133B | 24B | W4A8 calibrada | refiner/avatar/quantized |
| Avatar Mini | Densa | 19B | no aplica | INT8 | refiner/avatar/quantized |
| Editing Pro | MoE | 125B | 16B | W4A8 calibrada | refiner/editing/quantized |

## Limitaciones y advertencias

- Licencia "other" bajo Vidu S3 Community Model License Agreement: es necesario revisar el archivo LICENSE antes de cualquier uso comercial, ya que las condiciones no se detallan en la informacion disponible.
- No se documentan los idiomas soportados; las capacidades multilingues de las instrucciones habladas o escritas no estan verificadas.
- La calidad y controlabilidad dependen criticamente del prompt enhancement; la model card recomienda refinar los prompts o adaptar el proceso de enhancement si los resultados no cumplen las expectativas.
- No se proporcionan datos de sesgos, riesgo de alucinacion visual ni evaluaciones de calidad objetivas.
- El tamano del repositorio (820,6 GB) implica requisitos de almacenamiento y descarga considerables.
- El soporte de inferencia en tiempo real depende de multiples GPU de consumo, pero no se especifican los modelos concretos ni la latencia esperada.
- No se documenta el comportamiento en modo offline mas alla de las entradas descritas (video fuente, prompt de edicion, imagenes de referencia).

## Enlaces

- Hugging Face: https://huggingface.co/GensPI/Vidu-S3
- Licencia: https://huggingface.co/GensPI/Vidu-S3/blob/main/LICENSE
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.05429
- Codigo de inferencia (GitHub): https://github.com/shengshu-ai/Vidu-S3
- Guia de prompts para Avatar: https://github.com/shengshu-ai/Vidu-S3/blob/main/.agents/skills/s3-avatar-prompt-writing/SKILL.md
- Guia de prompts para Editing: https://github.com/shengshu-ai/Vidu-S3/blob/main/.agents/skills/s3-editing-prompt-writing/SKILL.md
- Generacion de prompts en tiempo real (S3-Director): https://github.com/shengshu-ai/Vidu-S3/tree/main/director/recap
- Web de Avatar: https://www.vidu.com/vidu-stream/avatar
- Web de Editing: https://www.vidu.com/vidu-stream/editing
- Documentacion de la API de Avatar: https://platform.vidu.com/vidu-stream/doc/s2-avatar/realtime/quick-start
- Documentacion de la API de Editing: https://platform.vidu.com/vidu-stream/doc/s2-editing/quick-start
- ModelScope: https://modelscope.cn/models/GensPI/Vidu-S3 (enlace pendiente segun la model card)
- Referencias adicionales citadas en los tags: arXiv 2609.11638 y arXiv 2607.03118
