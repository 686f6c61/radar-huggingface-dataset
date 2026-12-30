# FEIHONGYU/Qwen-Image-2.1-Restore-LoRA

## Resumen

Qwen-Image-2.1-Restore-LoRA es un adaptador LoRA de rango 32 entrenado por el usuario FEIHONGYU sobre el modelo base Qwen/Qwen-Image-2.1, orientado a restauracion y reescalado fotorrealista dentro de un flujo `image-to-image`. El problema que aborda es concreto: Qwen-Image-2.1, cuando amplia o restaura una imagen pequena o danada, sobreactua la textura, anadiendo poros, pecas y arrugas que no estaban en la foto original y desplazando ligeramente la composicion.

El LoRA suaviza ese exceso manteniendo detalle natural y fidelidad al original. Segun las mediciones del autor sobre 37 imagenes auto-reducidas, el resultado se aleja unos 0,3 px respecto a la imagen a tamano completo, frente a mas de 2 px sin el adaptador. El autor insiste en que se trata de un redibujado, no de una recuperacion: el detalle fino se genera, no se extrae del original.

Es relevante ahora porque el ecosistema de edicion de imagen con modelos de difusion de gran escala (Qwen-Image-2.1, FLUX, FIBO) se ha centrado en la generacion de alta fidelidad, pero el reescalado y la restauracion de fotos reales requiere control de fidelidad mas que de "riqueza de detalle". Este LoRA ataca ese nicho con un peso ligero (0,3 GB de repositorio) que se aplica sobre los pesos existentes sin reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion para imagen Qwen-Image-2.1 |
| Parametros totales | No disponible (rango 32 sobre el base; tamano de repo 0,3 GB) |
| Parametros activos | No aplica (no es un modelo MoE; el LoRA se combina con el modelo base) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible; el archivo se distribuye en `safetensors` (fp16/bf16 presumible, no confirmado) |
| Idiomas soportados | No disponible |
| Licencia | qwen-research-license (etiquetada como `license: other`) |
| Formato de pesos | `safetensors`, en formato de clave ComfyUI |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 entrenado con `ai-toolkit` y empaquetado con las claves esperadas por ComfyUI, pensado para cargarse sobre los pesos oficiales de Comfy-Org para Qwen-Image-2.1. No se especifica la arquitectura interna del modelo base en la informacion disponible; se trata de un modelo de difusion de gran escala para tareas de generacion y edicion de imagen, y este LoRA modifica su comportamiento en el modo `image-to-image`.

El entrenamiento no esta documentado en detalle (composicion del dataset, numero de pasos totales, regimen de aprendizaje). La model card si indica que existen dos checkpoints publicados: el paso 1.500 (`qwen-image-2.1-restore.safetensors`, recomendado como punto de partida y el mas fiel) y el paso 1.250 (`qwen-image-2.1-restore-1250.safetensors`, que dibuja mas detalle fino y conserva mas textura de piel en fotos de movil ruidosas, a costa de algo menos de fidelidad). El autor valida sobre 37 imagenes de prueba auto-reducidas y sobre 26 fotos reales de baja resolucion, y reporta tambien cuatro copias antiguas no vistas durante el entrenamiento. No se menciona uso de RLHF ni DPO.

## Capacidades

- Restauracion fotografica fotorrealista: elimina desenfoque, ruido y artefactos de compresion recuperando detalle natural.
- Reescalado de imagenes pequenas (alrededor de 2 megapixeles, ambos lados divisibles por 32) mediante redibujado con fidelidad controlada.
- Control de "fidelidad vs. textura" mediante una unica perilla de fuerza (strength): 1.0 para fotos enfocadas y comprimidas, 0.75 para un poco mas de textura del modelo base, 0.5 para fotos desenfocadas o frames de video.
- Restauracion de impresiones antiguas: solicitud especifica para eliminar rayones, polvo, desvanecido y grano; el autor reporta desviacion de color/luminosidad del 7 % con la solicitud normal y del 4 % con la de foto antigua (frente al 15 % antes de restaurar).
- Integracion con flujos de reescalado por mosaicos (tiled upscale) para resultados por encima de 2 megapixeles y hasta 8 megapixeles comprobados.
- Ejecucion a 8 pasos usando Viggle Turbo (`Qwen-Image-2.1-viggle-turbo`) o a 25 pasos sin Turbo.
- No requiere palabra disparadora (trigger word).
- No incluye vision, audio ni tool calling; es exclusivamente un adaptador de imagen.

## Casos de uso

- Restauracion de fotos familiares escaneadas o fotografiadas: aplicar el prompt de foto antigua con fuerza 1.0 limpia rayones, polvo y grano sin anadir poros o arrugas inexistentes en el rostro de los sujetos.
- Recuperacion de selfies antiguas de baja resolucion: las pruebas del autor con 26 fotos reales muestran que con fuerza 0.5 en las 6 mas borrosas y 1.0 en las demas se obtiene nitidez manteniendo el parecido facial (face match 0.94 con 1.0 y 0.75).
- Preparacion de material grafico para impresion o web a partir de imagenes comprimidas de mensajeria: ampliar a ~2 MP (lados divisibles por 32) y pasar por el LoRA antes de reescalar mas con un flujo de mosaicos.
- Limpieza de frames de video: el autor recomienda fuerza 0.5 cuando la imagen procede de un frame de video o esta trepidada, para evitar que el resultado quede demasiado blando.
- Pipeline de reescalado por mosaicos en ComfyUI para copias degradadas de gran tamano: el workflow publicado del autor encadena esta LoRA para resultados superiores a 2 MP (hasta 8 MP comprobados).
- Evaluacion comparativa de modelos de edicion de imagen (Qwen-Image-2.1, FLUX 3 Klein, FIBO 2) en proyectos de investigacion sobre fidelidad en restauracion, aprovechando que el LoRA expone un dial de fidelidad cuantificable.
- Flujo de produccion en ComfyUI: al estar empaquetado en el formato de claves de ComfyUI y cargarse sobre los pesos oficiales, se integra directamente en grafos de nodos existentes sin reentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor proporciona mediciones propias en la model card, no comparables con benchmarks estandar:

| Metrica | Con LoRA | Sin LoRA |
|---|---|---|
| Desviacion respecto a la imagen original (37 imagenes auto-reducidas) | ~0,3 px (fuerza 1.0); 0,4 px (fuerza 0.75 en 29 imagenes) | > 2 px; 2,2 px |
| Face match (26 fotos reales de baja resolucion) | 0,94 con fuerza 1.0 y 0.75; 0,91 con fuerza 0.5 | No disponible |
| Desviacion de color y luminosidad en 4 copias antiguas no vistas | 7 % (solicitud normal), 4 % (solicitud de foto antigua) | 15 % antes de restaurar |

## Requisitos de hardware

- El repositorio pesa 0,3 GB; el peso en VRAM de inferencia depende del modelo base Qwen-Image-2.1, no disponible en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion proporcionada; el autor no reporta hardware de ejecucion.
- No se indica si cabe en GPU de consumo; el LoRA es ligero (0,3 GB), pero el modelo base de difusion asociado requiere memoria adicional no especificada.
- Opciones de despliegue mencionadas: ComfyUI (formato de claves ComfyUI, sobre los pesos Comfy-Org de Qwen-Image-2.1), con modelos complementarios como Viggle Turbo (`Qwen-Image-2.1-viggle-turbo`) para 8 pasos.
- Latencia y throughput: no disponibles. El autor ejecuta a 8 pasos con Viggle Turbo o a 25 pasos sin Turbo, sin reportar tiempos.

## Comparativa con modelos similares

No se han encontrado referencias comparativas en la informacion proporcionada. El unico contexto que da el autor es que este LoRA modifica el comportamiento de Qwen-Image-2.1 respecto al propio modelo base (mas fiel y menos texturado), y menciona una comparacion informal con FLUX 3 Klein y FIBO 2 en un video, sin cifras publicadas en la ficha.

| Modelo | Tipo | Fidelidad al original | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen-Image-2.1 (base, sin LoRA) | Modelo de difusion de imagen | > 2 px de desplazamiento, anade poros/pecas | qwen-research-license (base) | Hugging Face / Comfy-Org |
| Qwen-Image-2.1 + Restore LoRA (este) | LoRA sobre base | ~0,3 px con fuerza 1.0 | qwen-research-license | Hugging Face, Civitai |
| FLUX 3 Klein | Modelo de edicion de imagen | No disponible | No disponible en esta ficha | Mencionado en video del autor |
| FIBO 2 | Modelo de edicion de imagen | No disponible | No disponible en esta ficha | Mencionado en video del autor |

## Limitaciones y advertencias

- Es un redibujado, no una recuperacion: el detalle fino se inventa para encajar con el original; no debe usarse como prueba forense ni para reconstruir detalles que deban ser autenticos.
- El LoRA intercambia textura por fidelidad: con fuerza 1.0, en fotos de movil ruidosas la piel puede quedar algo lisa; el checkpoint de paso 1.250 conserva mas textura pero es menos fiel.
- Las fotos desenfocadas, trepidadas o frames de video requieren fuerza 0.5; a 1.0 el resultado sale demasiado blando.
- El tipo de desvanecido de color no visto durante el entrenamiento puede permanecer: en un segundo test con 2 imagenes en mosaicos, los rayones desaparecieron pero el color desvanecido se mantuvo.
- La licencia es `qwen-research-license` (license: other): restringe el uso a investigacion, con condiciones comerciales no garantizadas. Cualquier uso en produccion comercial debe revisarse contra el texto de la licencia.
- La model card no documenta sesgos raciales, de genero ni de edad del LoRA ni del modelo base; no hay datos sobre idiomas ni sobre comportamiento en otros tipos de imagen (documentos, graficos, ilustraciones).
- El autor recomienda preparar la entrada a aprox. 2 MP con ambos lados divisibles por 32; usarlo con dimensiones distintas puede degradar el resultado.
- El repo registra 0 descargas y 0 likes en el momento de consulta, sin validacion externa de terceros en la informacion disponible.
- La ventana de contexto y los idiomas no son aplicables a un modelo de imagen, pero la ficha del base no los detalla.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FEIHONGYU/Qwen-Image-2.1-Restore-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Modelo turbo recomendado: https://huggingface.co/Viggle/Qwen-Image-2.1-viggle-turbo
- Pagina en Civitai: https://civitai.com/models/2989697/qwen-image-21-restore-lora
- Workflow de tiled upscale en Civitai: https://civitai.com/models/2988629/qwen-image-21-tiled-upscale
- Video de demostracion con Turbo en YouTube: https://youtu.be/ZX7RrPFGL_4?t=410
- Video comparativo Qwen Image 2.1 / FLUX 3 Klein / FIBO 2: https://youtu.be/GociGWQQDSs
