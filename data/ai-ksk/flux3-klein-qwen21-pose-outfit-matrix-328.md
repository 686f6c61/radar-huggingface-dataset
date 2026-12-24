# AI-KSK/flux3-klein-qwen21-pose-outfit-matrix-328

## Resumen

AI-KSK/flux3-klein-qwen21-pose-outfit-matrix-328 es un repositorio de flujos de trabajo para ComfyUI, no un modelo de IA en sentido estricto. Lo publica el usuario AI-KSK como episodio 328 de su serie y contiene seis grafos JSON que automatizan dos tareas de edicion de imagen: cambios de pose por lotes, cambios de vestuario por lotes y generacion de matrices pose x outfit combinando ambas. Los flujos se apoyan en dos pilas de edicion de terceros, FLUX.3 Klein y Qwen-Image 2.1 (incluida su variante turbo), junto con cargadores de VAE y modelos auxiliares de vision y de reescritura de prompts.

El valor del repositorio esta en el cableado de los grafos, los ajustes concretos y la documentacion de lo que fallo, no en pesos propios. El autor indica explicitamente que no ha entrenado los modelos subyacentes ni redistribuye sus pesos, y que el repositorio ocupa 0.0 GB porque unicamente incluye los archivos JSON y seis imagenes de portada obtenidas de la ejecucion grabada. Los grafos suman 199 nodos repartidos en seis archivos (34, 34, 34, 32, 32 y 33 nodos respectivamente).

Es relevante ahora porque la generacion y edicion de imagen controlada por pose y vestuario esta pasando de demostraciones aisladas a pipelines por lotes en produccion creativa, y este repositorio documenta una integracion concreta de dos stacks de edicion distintos (FLUX.3 Klein y Qwen-Image 2.1) dentro del mismo entorno. Al no publicar benchmarks de tiempo de ejecucion, su utilidad es la reproducibilidad de los grafos bajo una version concreta de ComfyUI y un conjunto de nombres de archivo exactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flujos de trabajo JSON para ComfyUI (grafos de nodos); los modelos subyacentes citados son modelos de imagen de la familia FLUX y Qwen-Image |
| Parametros totales | No disponible (el repositorio no contiene pesos) |
| Parametros activos | No disponible (no se indica si los modelos subyacentes son MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Se referencian pesos en int8 con convrot (int8 convrot) y bf16; no se detallan otros esquemas |
| Idiomas soportados | Ingles (etiqueta de idioma del repositorio: en); los prompts y notas de los grafos estan en ingles |
| Licencia | Otro (other). El contenido del repositorio (grafos y notas) se declara Apache-2.0; los modelos de terceros se rigen por sus propios terminos |
| Formato de pesos | Safetensors (referenciados por nombre de archivo dentro de los grafos, no incluidos en el repositorio) |

Modelos referenciados por nombre de archivo en los grafos:

| Archivo de modelo |
|---|
| flux2-vae.safetensors |
| flux3-image-klein-int8-convrot.safetensors |
| qwen3.5_9b_flux3_prompt_upsampler_int8_convrot.safetensors |
| qwen3vl_4b_int8_convrot.safetensors |
| qwen3vl_8b_int8_convrot.safetensors |
| qwen_image_2.1_int8_convrot.safetensors |
| qwen_image_2.1_turbo_int8_convrot.safetensors |
| qwen_image_2.1_vae_bf16.safetensors |

Composicion de nodos de los grafos analizados: MarkdownNote x57, PrimitiveInt x12, PrimitiveBoolean x9, CLIPLoader x9, PreviewImage x8, PrimitiveStringMultiline x7.

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado: es una coleccion de grafos de ComfyUI exportados tal cual se ejecutaron, con el diseno de nodos original en lugar de una reconstruccion limpia. Los grafos se construyen sobre dos familias de modelos de edicion de imagen de terceros: Qwen-Image (modelos Qwen-Image-Edit) y FLUX (familia de modelos de imagen FLUX, en concreto FLUX.3 Klein). No se aportan datos sobre el entrenamiento de esos modelos subyacentes, numero de tokens, composicion del dataset ni si se aplico RLHF o DPO, porque el autor no los entrena ni los redistribuye.

La innovacion practica del repositorio es la orquestacion: seis grafos que cubren tres tareas (pose, costume y matrix) sobre dos stacks de edicion distintos, con 34 nodos para los tres flujos de Qwen-Image 2.1 y 32, 32 y 33 nodos para los tres flujos de FLUX.3 Klein. Se incluyen modelos auxiliares en los grafos: un prompt upsampler basado en qwen3.5 9b ajustado a FLUX3, modelos de vision-lenguaje qwen3vl de 4b y 8b, y VAE separados (flux2-vae y qwen_image_2.1_vae). Los pesos se referencian en int8 convrot y bf16, lo que sugiere una ejecucion orientada a reducir huella de memoria en GPU de consumo.

## Capacidades

- Edicion de imagen controlada por pose: los grafos 01 y 04 aplican cambios de pose sobre imagenes de entrada.
- Transferencia de vestuario: los grafos 02 y 05 aplican cambios de outfit sobre imagenes de entrada.
- Generacion de matriz pose x outfit: los grafos 03 y 06 combinan variaciones de pose y vestuario en una cuadricula por lotes.
- Procesamiento por lotes de imagenes fijas y prompts de texto como entradas.
- Salida en PNG.
- Reescritura y ampliacion de prompts mediante un modelo upsampler (qwen3.5 9b ajustado a FLUX3).
- Analisis de imagen auxiliar mediante modelos vision-lenguaje (qwen3vl 4b y 8b).
- Ejecucion reproducible mediante semilla configurable en los grafos.
- Inspeccion intermedia: los grafos incluyen nodos PreviewImage (8 en el conjunto analizado) para revisar resultados parciales antes de lanzar renders largos.
- Reejecucion selectiva de etapas: los grafos estan encadenados y permiten repetir solo la etapa que falla.
- No se documenta soporte de tool calling, agentes, audio ni vision general fuera del uso descrito de los modelos vision-lenguaje auxiliares.

## Casos de uso

- Catalogo de moda por lotes: usar los grafos 02 y 05 (Qwen21_Costume_UI y FLUX3Klein_Costume_UI) para aplicar un mismo conjunto de prendas a un lote de imagenes base y generar las variantes de vestuario de forma reproducible con la misma semilla.

- Fichas de producto con poses estandarizadas: los grafos 01 y 04 (Pose_UI) permiten normalizar la pose de una misma persona o maniqui en varias fotografias, lo que facilita comparar prendas o accesorios entre imagenes.

- Cuadricula de variantes para seleccion creativa: los grafos 03 y 06 (Matrix_UI) generan una matriz pose x outfit de una sola pasada, util para que un equipo de diseno elija combinaciones antes de producir imagenes finales en alta resolucion.

- Evaluacion comparativa de stacks de edicion: al existir la misma tarea implementada sobre Qwen-Image 2.1 y sobre FLUX.3 Klein, se pueden ejecutar ambos grafos con las mismas entradas y semilla para decidir que modelo mantiene mejor la identidad o el tejido en cada caso.

- Automatizacion de prototipos en estudio fotografico virtual: cargar las imagenes de referencia en los grafos de pose y vestuario y revisar los nodos PreviewImage para validar la etapa intermedia antes de lanzar el render completo.

- Integracion en pipelines internos de ComfyUI: los JSON son capitalizables como plantillas para un servidor ComfyUI compartido, sustituyendo los nombres de archivo de los cargadores por las rutas locales del almacen de pesos de la organizacion.

- Reproduccion de resultados de un episodio tecnico: fijar la semilla y reutilizar los ajustes tal como se exportaron permite reproducir exactamente las imagenes de portada del repositorio siempre que la version de ComfyUI y los archivos de pesos coincidan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que no se publica ningun benchmark de tiempo de ejecucion y que el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload, por lo que cualquier cifra sin esos parametros seria enganosa. Las seis imagenes de portada del repositorio son fotogramas de la ejecucion grabada, no imagenes de stock, pero no se acompanan de mediciones de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Los pesos referenciados incluyen modelos de imagen y auxiliares en int8 (qwen3.5 9b upsampler, qwen3vl 4b y 8b, FLUX.3 Klein int8, Qwen-Image 2.1 y su variante turbo int8), ademas de VAE en bf16; el uso real depende de la resolucion, los pasos y el offload configurado.
- GPU recomendadas: no disponible. La model card no nombra GPU concretas.
- GPU de consumo: no confirmado. La presencia de variantes int8 y de un VAE en bf16 apunta a ejecucion en tarjetas de consumo, pero no hay dato publicado que lo verifique.
- Opciones de despliegue: ComfyUI con una build reciente, los nodos personalizados nombrados dentro de los grafos y los archivos de pesos citados. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de repositorio.
- Latencia y throughput: no disponibles. El autor advierte que no publica tiempos de reloj medidos.
- Almacenamiento: el repositorio ocupa 0.0 GB; los pesos deben obtenerse por separado. Los grafos resuelven los modelos por nombre de archivo exacto, de modo que renombrar archivos o cambiarlos de subcarpeta rompe los cargadores.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo sino una coleccion de flujos de ComfyUI, y la model card no compara su rendimiento con otras colecciones de flujos ni con los modelos subyacentes entre si. Lo unico comparable dentro de la informacion disponible es la cobertura funcional de los dos stacks que integra:

| Aspecto | Stack Qwen-Image 2.1 | Stack FLUX.3 Klein |
|---|---|---|
| Grafos incluidos | 3 (pose, costume, matrix) | 3 (pose, costume, matrix) |
| Nodos por grafo | 34 en los tres | 32, 32 y 33 |
| Modelo de imagen citado | qwen_image_2.1 y qwen_image_2.1_turbo (int8 convrot) | flux3-image-klein (int8 convrot) |
| VAE | qwen_image_2.1_vae_bf16 | flux2-vae |
| Modelos auxiliares | qwen3vl 4b y 8b (int8 convrot) | qwen3.5 9b prompt upsampler ajustado a FLUX3 |
| Rendimiento comparado | No disponible | No disponible |
| Licencia de los pesos | Terminos propios del modelo de terceros | Terminos propios del modelo de terceros |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos del repositorio; los sesgos de las imagenes generadas dependen de los modelos FLUX y Qwen-Image de terceros, no evaluados aqui.
- Riesgo de alucinacion: aplica a la generacion de imagen (artefactos, perdida de identidad o de detalles del tejido) y al prompt upsampler qwen3.5 9b; no hay evaluacion publicada.
- Limitacion de idioma: el repositorio declara unicamente ingles; las notas de los grafos y los prompts de ejemplo estan en esa lengua.
- Restriccion de licencia: la licencia del repositorio es "other". El contenido propio (grafos y notas) se declara Apache-2.0, pero los pesos referenciados son de terceros y se rigen por sus propios terminos; no se redistribuyen aqui, por lo que el uso comercial exige revisar la licencia de cada modelo de terceros por separado.
- Fragilidad de carga: los grafos resuelven los pesos por nombre de archivo exacto; los cargadores fallan, de forma silenciosa o ruidosa segun el nodo, si los archivos se renombran o cambian de carpeta.
- Dependencia de version: los resultados dependen del hardware y de la version; un grafo que funciona en una build de ComfyUI puede fallar en otra sin cambios en el JSON.
- Sin datos de rendimiento: no hay benchmarks de latencia ni throughput publicados, y el autor advierte contra extrapolar cifras sin GPU, resolucion, pasos y offload.
- Dependencias de terceros: ComfyUI debe actualizarse y hay que instalar los nodos personalizados que nombran los grafos; ComfyUI lista las clases que falten al cargar.
- Ejecucion encadenada: al reejecutar el grafo completo se oculta que etapa ha fallado; se recomienda reejecutar solo la etapa fallida tras revisar los nodos PreviewImage.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no existe validacion externa de la comunidad.
- Aviso de afiliacion: la model card incluye un enlace de referido a la plataforma 88API con el que el autor declara posibles comisiones; no es material tecnico del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/flux3-klein-qwen21-pose-outfit-matrix-328
- Mirror en ModelScope: https://modelscope.cn/models/Sunjian520/flux3-klein-qwen21-pose-outfit-matrix-328
- Civitai, FLUX3 Klein Matrix UI grid batch generation (ComfyUI): https://civitai.com/models/3060611
- Civitai, FLUX3 Klein costume UI control (ComfyUI): https://civitai.com/models/3060615
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1yC4Y6KEPF/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=KtYimd16ApM
- Walkthrough en YouTube: https://www.youtube.com/watch?v=YYsbOE1PoB4
- Paquete en Quark drive: https://pan.quark.cn/s/20e19307e8ef
- Plataforma 88API (enlace de afiliado del autor): https://88api.ai/sign-up?aff=usx3
