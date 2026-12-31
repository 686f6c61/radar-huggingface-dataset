# beatapi/flux2-klein-4b-pixel-art-lora

## Resumen

`beatapi/flux2-klein-4b-pixel-art-lora` es un adaptador LoRA de alto rango (rank 128, alpha 64, configuracion rsLoRA) para el modelo de generacion de imagenes `black-forest-labs/FLUX.2-klein-base-4B`. Lo publica el usuario `beatapi`, que lo distribuye como repackaging verificado con SHA-256 del LoRA original de rank 128 `adirik/pixel-art-lora-flux.2-klein-4B`, junto con un flujo de trabajo de ComfyUI. El adaptador esta especializado en generar arte pixelado nitido orientado a assets de videojuegos indie: sprites, pueblos isometricos y fondos de RPG.

El problema que resuelve es concreto: los modelos de difusion generalistas producen imagenes que imitan el pixel art pero no mantienen clústeres de pixel limpios ni una cuadricula coherente, por lo que no se pueden reescalar con reduccion por vecino mas cercano a resoluciones de juego reales (64x64). Este LoRA se entreno sobre tiles de pixel art de 64x64 ampliados a 512x512, de modo que la salida nativa a 512x512 se puede reducir 8x con vecino mas cercano para obtener sprites de 64x64 sin interpolacion.

Es relevante ahora porque FLUX.2 klein 4B es un modelo base de difusion de 4.000 millones de parametros con licencia Apache-2.0, lo que permite integrar el adaptador en pipelines comerciales de estudios indie sin restricciones de uso. El repositorio ocupa 0,4 GB y contiene un unico fichero de pesos en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA, rank 128 / alpha 64) sobre modelo de difusion base FLUX.2 klein 4B |
| Parametros totales | No disponible para el adaptador; 160 tensores en el fichero safetensors. Modelo base: 4.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de text-to-image; longitud de prompt no especificada) |
| Tipos de cuantizacion | Pesos publicados en BF16; no se documentan otras cuantizaciones del LoRA |
| Idiomas soportados | No disponibles (los prompts son en ingles en los ejemplos de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`pixelart_lora.safetensors`, 352,52 MB, SHA-256 `eec52255dd06...`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango sobre el modelo de difusion FLUX.2 klein 4B, no un modelo completo. El LoRA emplea rsLoRA con rank 128 y alpha 64, lo que corresponde a una escala efectiva de 0,5, y consta de 160 tensores en BF16 con un peso total de 352,52 MB. Se aplica tipicamente sobre el bloque del transformador de difusion mediante `LoraLoaderModelOnly` en ComfyUI, o mediante la libreria `diffusers` en codigo.

El entrenamiento se realizo sobre tiles de pixel art de 64x64 de uso libre ampliados a 512x512. El detalle relevante es que la ampliacion preserva la rejilla original, de modo que el adaptador aprende a producir a 512x512 una representacion que, al reducirse 8x con vecino mas cercano, mantiene clústeres de pixel limpios y una paleta de 16 bits. La model card no aporta datos sobre numero de imagenes, pasos de entrenamiento, scheduler ni hiperparametros del proceso, y tampoco indica si se uso alguna tecnica de regularizacion o ajuste adicional. El autor menciona una verificacion SHA-256 de los pesos, pero no publica el proceso de validacion visual cuantitativo.

## Capacidades

- Generacion text-to-image especializada en pixel art con cuadricula y paleta coherentes.
- Token de activacion obligatorio: `PXART4.` como prefijo del prompt.
- Fuerza de LoRA recomendada entre 0,85 y 1,0 (0,9 por defecto) para imponer una cuantizacion de paleta de 16 bits mas nitida.
- Produccion de sprites, tiles isometricos, retratos de personaje, fondos de titulo y biomas de juego.
- Compatibilidad con dos variantes del modelo base: FLUX.2 klein 4B "Base" (28 pasos, guidance 3,5) y FLUX.2 klein 4B "Distilled" (4 pasos, guidance 1,0), segun los subgrafos del flujo de ComfyUI incluido.
- Resolucion nativa de 512x512 o 768x512, con reduccion por vecino mas cercano 8x para obtener sprites exactos de 64x64.
- No se documentan capacidades de edicion de imagen, inpainting, control por imagen, vision ni audio. El adaptador se presenta exclusivamente como generador texto-imagen.

## Casos de uso

- Generacion de tilesets isometricos para juegos 2D: usando `PXART4.` con descripciones de escenarios (plaza empedrada medieval, claro de bosque al atardecer) se obtienen imagenes de 512x512 que tras reduccion 8x con vecino mas cercano producen tiles de 64x64 alineados con la rejilla del motor.
- Creacion de sprites de personaje: prompts como un caballero con capa carmesi generan retratos y sprites con paleta de 16 bits que se pueden recortar y cuantizar para motores como Godot o Unity sin retoques manuales.
- Fondos de pantalla de titulo y arte de portada: la resolucion nativa de 768x512 permite generar ilustraciones panoramicas de escenarios que, aunque no son pixel art puro a esa escala, mantienen el aspecto retro tras un reescalado cercano.
- Prototipado rapido de direccion artistica: en fase de preproduccion, un estudio indie puede iterar decenas de variantes de un bioma o de un personaje con 28 pasos en un modelo base de 4.000 millones de parametros y decidir estilo antes de contratar pixel art definitivo.
- Integracion en pipelines de ComfyUI: el repositorio incluye `workflow_comfyui.json` con el nodo `LoraLoaderModelOnly` ya conectado a los subgrafos Base y Distilled, lo que permite encadenar generacion por lotes, upscaling y postprocesado sin escribir codigo.
- Generacion en la nube mediante API REST: la model card documenta un ejemplo en Python contra la API de BeatAPI (`flux-3.1-image` y `gpt-image-2.6`) para quien no disponga de GPU local, con resoluciones de 1K a 4K y relacion de aspecto configurable.
- Aplicaciones derivadas del arte pixelado: iconografia de interfaz, retratos de NPC, mapas de biomas y mockups de tienda, aprovechando que el adaptador impone una paleta reducida que armoniza visualmente entre distintos assets generados en sesiones separadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA pesa 352,52 MB en BF16; el requisito real de VRAM lo marca el modelo base FLUX.2 klein 4B, no el adaptador.
- Para FLUX.2 klein 4B en BF16 se necesita aproximadamente 8-9 GB de VRAM mas el margen de los activaciones de la U-Net/DiT y del codificador de texto; no se publica una cifra oficial en la model card.
- En cuantizacion de 8 bits el base 4B deberia caber en GPUs consumer de 12 GB (RTX 3060 12 GB, RTX 4070); en cuantizacion de 4 bits es plausible en 8 GB (RTX 3060 Ti, RTX 4060), aunque la model card no documenta variantes cuantizadas de este adaptador.
- GPU recomendadas para produccion: A100 40 GB, H100 80 GB, L40S o RTX 4090 24 GB para generacion por lotes sin cuantizar.
- Despliegue admitido: ComfyUI con `workflow_comfyui.json` (via recomendada por el autor), y `diffusers` como libreria de Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de este tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada. El flujo Base requiere 28 pasos y el Distilled 4 pasos, lo que sugiere una reduccion aproximadamente 7x en latencia para la variante Distilled, pero no se aportan tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `beatapi/flux2-klein-4b-pixel-art-lora` (este adaptador) | LoRA sobre base de 4B; 160 tensores, 352,52 MB | 512x512 o 768x512 nativos; 64x64 tras 8x | No publicado | Apache-2.0 | Hugging Face + flujo ComfyUI |
| `adirik/pixel-art-lora-flux.2-klein-4B` (origen) | LoRA de rank 128 sobre mismo base | No disponible en el informe | No publicado | No disponible en el informe | Hugging Face |
| FLUX.2 klein 4B sin adaptador | 4B | No disponible en el informe | No publicado en el informe | Apache-2.0 | Hugging Face (`black-forest-labs/FLUX.2-klein-base-4B`) |
| `beatapi/flux-3.1-image` via API | No disponible | 1K-4K via API REST | No publicado | No disponible | API de pago en beatapi.io |

Las alternativas especificas de LoRA de pixel art para FLUX.2 klein 4B distintas de la de origen no se documentan en la informacion proporcionada.

## Limitaciones y advertencias

- No hay resultados de benchmarks ni evaluaciones cuantitativas publicados, por lo que el rendimiento real frente al modelo base o al LoRA de origen no esta medido.
- La model card no documenta la composicion del dataset de entrenamiento (procedencia de los tiles, filtrado de estetica), lo que impide evaluar sesgos de estilo o de contenido.
- Riesgo de alucinacion en detalles finos: los prompts con elementos matizados (texturas de piedra, caracteres concretos) pueden derivar en patrones de pixel incoherentes a 512x512 que solo se detectan tras la reduccion 8x, y ademas puede resultar en imagenes no aptas para rejilla.
- El token de activacion `PXART4.` es necesario; sin el prefijo, el estilo pixelado no se garantiza y el resultado se aproxima al modelo base.
- El LoRA no incluye capacidades de control explicito de rejilla, paleta indexada ni transparencia, por lo que el usuario debe postprocesar para alinear a una rejilla de 64x64 concreta o a una paleta limitada.
- La fuerza recomendada es 0,85-1,0; valores superiores no estan documentados y podrian saturar el contraste de la paleta de 16 bits.
- Aunque la licencia es Apache-2.0, el LoRA original del que deriva se distribuye sin licensia explicita en la informacion disponible, lo que introduce una incertidumbre que conviene consultar antes de uso comercial.
- El codigo de ejemplo de la model card apunta a una API de terceros (`beatapi.io`) que factura por llamada y no emplea este adaptador; no debe confundirse la API de ejecucion remota con la inferencia local del LoRA.
- La model card no especifica idiomas soportados en los prompts; los ejemplos son en ingles y no hay evidencia de buen desempeño con prompts en castellano.
- El repositorio registra 0 descargas y 0 likes en la fecha de consulta, por lo que no hay comunidad que haya validado los resultados.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/beatapi/flux2-klein-4b-pixel-art-lora
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- LoRA original citado en la model card: `adirik/pixel-art-lora-flux.2-klein-4B` (sin URL facilitada en la informacion proporcionada)
- API de imagen de BeatAPI: https://beatapi.io/flux-3-1-image-api
- API alternativa de imagen de BeatAPI: https://beatapi.io/gpt-image-2-6-api
- Panel de claves de API de BeatAPI: https://beatapi.io/dashboard/apikeys
- Flujo de ComfyUI incluido en el repositorio: `workflow_comfyui.json` (adjunto a la model card)
- Vista previa de assets: `preview.jpg` (adjunto a la model card)
