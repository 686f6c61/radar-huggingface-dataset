# lasingularidad/RecoLoRA

## Resumen

RecoLoRA es un adaptador LoRA de rango 32 (aproximadamente 49 millones de parametros) desarrollado por el usuario lasingularidad para el modelo Wan2.1-VACE-1.3B de Alibaba. Su funcion es la colorizacion de video en blanco y negro a partir de pistas de color parciales: el usuario pinta trazos o regiones en algunos fotogramas y el adaptador propaga ese color por todo el objeto y a lo largo del clip, incluyendo fotogramas donde el objeto aparece mas tarde. La luminancia se copia del video de entrada, de modo que solo cambia la crominancia.

El modelo se publica como pesos LoRA compatibles con la libreria diffusers sobre el pipeline video-to-video WanVACEPipeline. No requiere el codificador de texto UMT5 (unos 11 GB de VRAM ahorrados), ya que el prompt es fijo (el token "[COLORIZE]"). Esto lo hace notablemente mas ligero de desplegar que el modelo base completo.

La relevancia actual reside en su enfoque de colorizacion controlable y de bajo coste computacional: en lugar de generar color desde cero, aprovecha la consistencia temporal del modelo VACE y permite al usuario corregir errores de colorizadores de imagen mediante pistas manuales. Se distribuye con licencia Apache 2.0 y el repositorio ocupa solo 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32) sobre transformer 3D de difusion Wan2.1-VACE-1.3B |
| Parametros totales | ~49 M (adaptador LoRA); modelo base 1.3 B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de video: 13-33 fotogramas en entrenamiento; 49 en ejemplo de inferencia) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 / float16) |
| Idiomas soportados | no disponible (el prompt es fijo, no hay procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA diffusers); incluye prompt_embeds.safetensors |
| Resolucion de entrenamiento | 480x832 o 832x480 |
| Pasos de inferencia recomendados | 10 |
| Guidance scale | 1.0 |
| Scheduler | FlowMatchEulerDiscreteScheduler (shift=2.0) |

## Arquitectura y entrenamiento

RecoLoRA es un adaptador de bajo rango (rank 32) inyectado en el transformer 3D del modelo Wan2.1-VACE-1.3B, un modelo de difusion de video basado en transformers con atencion espacio-temporal. El pipeline subyacente es WanVACEPipeline, que procesa video, mascara y referencias de forma conjunta. La innovacion del adaptador consiste en una reduccion de mascara por fragmentos temporales del VAE ([0], [1-4], [5-8], ...) que replica el esquema usado durante el entrenamiento, implementada en la clase ChunkMaskWanVACEPipeline.

El entrenamiento se realizo con videos en escala de grises de 13 a 33 fotogramas a resolucion 480x832 o 832x480. Cada muestra combinaba uno o dos fotogramas completamente coloreados (referencia fuerte) mas trazos aproximados sobre objetos. El modelo aprende a propagar el color de los trazos por el objeto completo y a traves del tiempo, incluyendo fotogramas posteriores donde el objeto entra en escena. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un modelo de difusion de este tipo).

## Capacidades

- Colorizacion de video en blanco y negro a partir de trazos, manchas o elipses de color sobre pixeles concretos.
- Propagacion temporal del color: un unico trazo en un fotograma basta para colorear el objeto en todo el clip, incluso en fotogramas donde aparece despues.
- Aceptacion de fotogramas completos coloreados como pista fuerte que fija el color de todo lo que muestran.
- Preservacion de la luminancia original (copia del canal L* en espacio Lab), de modo que solo cambia el color.
- Asignacion de colores plausibles a las regiones sin pista.
- Control fino mediante mascara binaria (blanco = colorizar, negro = mantener color pintado).
- No requiere codificador de texto ni prompt variable; el texto es fijo ("[COLORIZE]").

## Casos de uso

- Restauracion de metraje de archivo: colorizar peliculas o grabaciones historicas en blanco y negro aportando unas pocas pistas de color por escena, aprovechando la propagacion temporal para mantener la coherencia entre fotogramas.
- Restauracion de video domestico: colorear grabaciones familiares antiguas con minimo esfuerzo manual, pintando trazos sobre objetos clave (ropa, vegetacion, cielos) y dejando que el modelo complete el resto.
- Recoloreado de un plano a partir de un fotograma etalonado: si se dispone de un fotograma ya coloreado por un colorista, se usa como referencia fuerte para fijar la paleta del resto del plano.
- Correccion de colorizadores de imagen: cuando un colorizador automatico de fotograma clave produce colores erroneos en objetos concretos, se pintan trazos correctivos y RecoLoRA propaga el color corregido por todo el clip.
- Flujos de postproduccion con control artistico: cambiar deliberadamente colores respecto al original (por ejemplo, un vestido azul o follaje rojo) pintando las pistas deseadas, como se muestra en el ejemplo de la model card.
- Previsualizacion rapida de colorizacion: generar una version coloreada de bajo coste (sin codificador de texto, 10 pasos de inferencia) para validar decisiones de color antes de un trabajo manual completo.
- Integracion en pipelines de restauracion automatizados: el codigo de RecoLoRA envuelve el pipeline en un script CLI (`scripts/colorize.py`) que acepta video y mascara, facilitando su inclusion en procesos por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA es minimo (~0,2 GB en disco); el grueso corresponde al transformer VACE-1.3B y al VAE. Al omitir el codificador de texto UMT5 (~11 GB) el consumo baja de forma notable respecto al pipeline completo.
- El VAE se carga en float32 y el transformer en bfloat16 (o float16 en GPUs anteriores a Ampere).
- GPU recomendadas: no se especifican en la informacion disponible; por el tamano del transformer (1.3 B) y el procesamiento de video, se requiere una GPU con memoria suficiente para el transformer mas el VAE, aunque no se aportan cifras concretas.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el ahorro del codificador de texto sugiere viabilidad en GPUs de gama alta de consumo, pero no se aportan datos verificados.
- Opciones de despliegue: diffusers (WanVACEPipeline con load_lora_weights), o el codigo propio de RecoLoRA (`recolora.pipeline`). No se mencionan vLLM, llama.cpp ni Ollama (no aplicables a difusion de video).
- Latencia y throughput: no disponibles. Se recomiendan 10 pasos de inferencia con guidance_scale=1.0.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto de video | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RecoLoRA (este) | ~49 M (LoRA) + 1.3 B base | Colorizacion con pistas, video-to-video | 13-33 frames (entrenamiento) | Apache 2.0 | Hugging Face + GitHub |
| Wan2.1-VACE-1.3B (base) | 1.3 B | Edicion/generacion de video condicionada | no disponible | Apache 2.0 | Hugging Face |
| Colorizadores de imagen (genericos) | variable | Colorizacion por fotograma | no aplica (sin consistencia temporal) | variable | variable |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con 13 a 33 fotogramas; el ejemplo de la model card usa 49 fotogramas, mas alla del rango de entrenamiento, lo que puede degradar la coherencia en clips largos.
- Los trazos solos funcionan, pero no fueron entrenados como unica entrada: el entrenamiento siempre incluia uno o dos fotogramas completos coloreados, por lo que el rendimiento optimo requiere esa combinacion.
- Resolucion limitada a 480x832 o 832x480 en entrenamiento; otras resoluciones no estan validadas.
- Riesgo de colores implausibles en regiones sin pista; el modelo asigna un color "plausible" que puede no coincidir con la realidad historica del metraje.
- Puede cambiar colores respecto al original de forma intencionada o no; no garantiza fidelidad cromatica al material fuente.
- No procesa lenguaje natural: el prompt es fijo, por lo que no admite instrucciones textuales de color.
- No se aportan datos sobre sesgos, idiomas ni evaluacion cualitativa sistematica.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Wan2.1-VACE-1.3B y de los pesos derivados.
- Requiere preparar manualmente los clips de video y mascara con el convenio VACE (blanco = colorizar, negro = mantener color), lo que anade trabajo de preprocesado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lasingularidad/RecoLoRA
- Codigo de entrenamiento e inferencia: https://github.com/lasingularidad/RecoLoRA
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-VACE-1.3B-diffusers
- Paper referenciado (arXiv:2503.20314): https://arxiv.org/abs/2503.20314
- Paper referenciado (arXiv:2503.07598): https://arxiv.org/abs/2503.07598
- Paper referenciado (arXiv:2408.00714): https://arxiv.org/abs/2408.00714
