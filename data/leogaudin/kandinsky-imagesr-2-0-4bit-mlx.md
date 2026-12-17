# leogaudin/kandinsky-imagesr-2.0-4bit-mlx

## Resumen

Kandinsky ImageSR 2.0 es un modelo de superresolucion de imagenes y restauracion fotografica desarrollado por Kandinsky Lab, pensado para ampliar y recuperar fotografias con calidad fotorrealista. Este repositorio concreto, publicado por el usuario leogaudin, contiene una conversion cuantizada del modelo original para ejecutarse con MLX y MLX Swift en macOS, y forma parte del motor de inferencia de OpenRestore, una aplicacion de escritorio para Mac que restaura fotos localmente sin enviar datos a la nube.

La arquitectura subyacente es un transformer de difusion (el repositorio incluye el transformer cuantizado y un autoencoder FLUX.1-schnell), cuantizado a 4 bits y 3 bits con pre-rotacion de Hadamard para reducir el error de cuantizacion. El repositorio pesa 6,2 GB e incluye tres variantes del transformer (q4, q3q4 mixta y q3) mas el VAE. La relevancia actual reside en que permite ejecutar un modelo de restauracion de imagen de alta calidad en hardware Apple Silicon de forma totalmente local, con licencia MIT para el transformer y Apache-2.0 para el autoencoder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (image-to-image) con autoencoder FLUX.1-schnell |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | 4 bits (q4), 3/4 bits mixta (q3q4), 3 bits (q3), todas con pre-rotacion de Hadamard |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT (transformer); Apache-2.0 (autoencoder FLUX.1-schnell) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion para tareas de image-to-image, concretamente superresolucion y restauracion fotografica. El repositorio no incluye el modelo de texto ni el scheduler, solo el transformer cuantizado y el autoencoder. La cuantizacion emplea pre-rotacion de Hadamard (convrot) antes de reducir la precision a 4 o 3 bits, una tecnica que distribuye los valores atipicos y reduce el error de cuantizacion en pesos de difusion. Se ofrecen tres configuraciones: 4 bits completos, mixta con atencion a 4 bits y feed-forward a 3 bits, y 3 bits completos, lo que permite intercambiar calidad por tamano de memoria.

Los datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La conversion a MLX fue realizada por el usuario typealias y los archivos se mantienen sin cambios en este repositorio.

## Capacidades

- Superresolucion de imagenes: ampliacion de fotografias con generacion de detalle fotorrealista.
- Restauracion fotografica: recuperacion de fotos antiguas, danadas o de baja calidad.
- Image-to-image: acepta una imagen de entrada y produce una version restaurada o ampliada.
- Ejecucion local en macOS sobre Apple Silicon mediante MLX y MLX Swift.
- Tres niveles de cuantizacion para ajustar el uso de memoria y la calidad.
- No dispone de capacidades de texto, codigo, tool calling ni agentes; es un modelo exclusivamente de imagen.

## Casos de uso

- Restauracion de fotos familiares antiguas: el modelo amplia y recupera fotografias escaneadas de baja resolucion, generando detalle en rostros y texturas gracias a su naturaleza image-to-image.
- Digitalizacion de archivo historico: instituciones pueden procesar lotes de fotografias danadas localmente en Macs, sin subir material sensible a servicios en la nube.
- Ampliacion de imagenes para impresion: permite aumentar la resolucion de fotografias para impresion a mayor tamano manteniendo calidad fotorrealista.
- Integracion en aplicaciones de escritorio macOS: gracias a MLX Swift, los desarrolladores pueden incrustar el modelo en apps nativas como OpenRestore para restauracion en el dispositivo.
- Mejora de miniaturas y fotos de producto: comercios pueden ampliar imagenes de catalogo de baja resolucion para su publicacion en tiendas online.
- Restauracion de escaneos de documentos fotograficos: recuperacion de color y nitidez en escaneos degradados antes de su archivado o publicacion.
- Prototipado en investigacion de restauracion de imagen: la cuantizacion a 3 y 4 bits permite experimentar en equipos Apple Silicon sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio completo pesa 6,2 GB; cada variante del transformer cuantizado ocupa una fraccion de ese tamano, por lo que la inferencia cabe en equipos Apple Silicon con 8-16 GB de memoria unificada, aunque no se dispone de cifras exactas por variante.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX y MLX Swift.
- Cabe en consumer GPU: si, en Macs con Apple Silicon; no esta pensado para GPUs NVIDIA/AMD en este formato.
- Opciones de despliegue: MLX, MLX Swift (integrado en la app OpenRestore); para el modelo original sin cuantizar, las opciones de despliegue no estan disponibles en la informacion proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky ImageSR 2.0 (original) | no disponible | no disponible | no disponible | MIT | Hugging Face |
| leogaudin/kandinsky-imagesr-2.0-4bit-mlx (este) | no disponible | no disponible | no disponible | MIT / Apache-2.0 (VAE) | Hugging Face, MLX |
| typealias/Kandinsky-ImageSR-2.0-MLX | no disponible | no disponible | no disponible | MIT | Hugging Face, MLX |
| FLUX.1-schnell (solo VAE usado aqui) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento ni de parametros para establecer una comparativa cuantitativa con alternativas de superresolucion.

## Limitaciones y advertencias

- Al ser un modelo de difusion, puede generar detalle inexistente en la imagen original (alucinacion visual) en rostros, texto o texturas finas.
- La cuantizacion a 3 y 4 bits puede introducir artefactos y perdida de calidad frente al modelo original en precision completa.
- No dispone de capacidades de texto ni de contexto conversacional; no debe usarse para tareas de lenguaje.
- El autoencoder procede de FLUX.1-schnell y tiene licencia Apache-2.0, distinta de la MIT del transformer; hay que cumplir ambas en uso comercial.
- Este repositorio es una conversion de terceros (leogaudin) y no la publicacion oficial de Kandinsky Lab; conviene verificar la integridad de los pesos.
- El modelo esta orientado a macOS con MLX; su uso en otras plataformas requiere el modelo original o conversiones distintas.
- No hay informacion sobre sesgos, limites de resolucion de entrada o idiomas (es un modelo de imagen).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/leogaudin/kandinsky-imagesr-2.0-4bit-mlx
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Conversion MLX de typealias: https://huggingface.co/typealias/Kandinsky-ImageSR-2.0-MLX
- Autoencoder FLUX.1-schnell: https://huggingface.co/black-forest-labs/FLUX.1-schnell
