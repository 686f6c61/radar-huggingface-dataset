# Comfy-Org/SeedVR2

## Resumen

SeedVR2 es un modelo de difusion para restauracion y superresolucion de video e imagen, desarrollado originalmente por ByteDance Seed. Este repositorio, publicado por Comfy-Org, no contiene el modelo original, sino una reempaquetacion de los pesos en formato single-file (safetensors) lista para su uso directo en ComfyUI, con conversiones a varias precisiones (fp16, fp8, int8, mxfp8, nvfp4). El modelo base esta disponible en dos tamanos, 3B y 7B parametros, y existe una variante adicional del 7B etiquetada como "sharp" orientada a resultados mas nitidos.

La relevancia de esta publicacion radica en que elimina la friccion de integracion: los pesos originales de ByteDance se han convertido con la herramienta `seedvr2_convert.py` de Comfy-Org y se distribuyen junto a workflows oficiales de upscaling de imagen y video. Con casi un millon de descargas, se ha consolidado como una de las opciones practicas para restauracion de material audiovisual dentro del ecosistema ComfyUI.

No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling. Es un modelo de difusion especializado en mejora de calidad visual. Cualquier ficha que lo trate como LLM seria incorrecta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (single-file, orientado a restauracion/upscaling de imagen y video) |
| Parametros totales | 3B y 7B (dos variantes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion, no de texto) |
| Tipos de cuantizacion | fp16, fp8_e4m3fn, int8_convrot, mxfp8, nvfp4 |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

La informacion disponible en este repositorio no detalla la arquitectura interna del modelo original. Se trata de un modelo de difusion para restauracion visual, segun se deduce de su uso (upscaling de imagen y video) y de la presencia de un VAE (`ema_vae_fp16.safetensors` / `seedvr2_ema_vae_fp16.safetensors`) que acompana a los pesos. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo etapas de RLHF/DPO (no aplicables a un modelo de difusion de este tipo).

La unica innovacion tecnica documentada en esta model card es el proceso de conversion y cuantizacion: los pesos se han reempaquetado a fp16, fp8_e4m3fn, int8_convrot, mxfp8 y nvfp4 para distintos niveles de VRAM y hardware. La variante "sharp" del 7B produce resultados mas nitidos, y existe una version "old" del 3B que genera resultados mas suaves. Para detalles de arquitectura y entrenamiento del modelo original, consultar los repositorios de ByteDance-Seed.

## Capacidades

- Restauracion y superresolucion de imagen (upscaling).
- Restauracion y superresolucion de video (upscaling de video).
- Mejora de calidad visual en material de baja resolucion o comprimido.
- Variantes con distinto caracter de salida: 3B "old" (mas suave), 7B estandar y 7B "sharp" (mas nitido).
- Integracion nativa con ComfyUI mediante workflows oficiales.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Restauracion de archivo audiovisual: aplicar el 7B en fp16 o int8 para recuperar detalle en grabaciones antiguas o de baja resolucion antes de su preservacion digital.
- Upscaling de video para streaming o distribucion: usar la variante 7B "sharp" cuando se prioriza nitidez en la salida final, o el 3B "old" cuando se busca una textura mas suave y natural.
- Mejora de material de vigilancia o camaras de baja calidad: el 3B en int8 permite procesar lotes grandes con requisitos de VRAM moderados.
- Preprocesado en pipelines de generacion de video: restaurar los frames de entrada antes de pasarlos a un modelo generativo, reduciendo artefactos de compresion.
- Restauracion de fotografia y material grafico: el workflow oficial de upscaling de imagen con el 7B int8 sirve para recuperar detalle en fotos comprimidas o escaneadas.
- Prototipado e investigacion en ComfyUI: los workflows de plantilla (`utility_seedvr2_*`) permiten evaluar rapidamente 3B y 7B con distintas cuantizaciones sin montar infraestructura propia.
- Despliegue en hardware consumer: las variantes nvfp4 y fp8_e4m3fn estan pensadas para GPUs con soporte de precisiones reducidas, lo que facilita ejecutar el 3B en equipos de gama alta consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia orientativa por tamano y cuantizacion (no confirmada por el autor): el 3B en fp16 ronda los 6 GB de pesos, y el 7B en fp16 unos 14 GB; las variantes int8, fp8, mxfp8 y nvfp4 reducen aproximadamente a la mitad o menos. El VAE anade una cantidad adicional no especificada.
- GPU recomendadas: no disponibles en la informacion. Las variantes nvfp4 y mxfp8 estan orientadas a GPUs con soporte de esos formatos (serie Blackwell y similares); fp8_e4m3fn a GPUs con soporte FP8 (Ada/Hopper); fp16 e int8 son las mas universales.
- Cabe en GPU consumer: previsiblemente si para el 3B en cuantizaciones reducidas; el 7B en fp16 requiere GPUs de gama alta. No confirmado por el autor.
- Opciones de despliegue: ComfyUI (via los workflows oficiales enlazados). Otras opciones (vLLM, llama.cpp, Ollama, TGI) no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones comparables de otros modelos de restauracion en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

| Modelo | Parametros | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| SeedVR2 3B (esta publicacion) | 3B | Difusion, upscaling imagen/video | apache-2.0 | ComfyUI, HF |
| SeedVR2 7B (esta publicacion) | 7B | Difusion, upscaling imagen/video | apache-2.0 | ComfyUI, HF |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Este repositorio es una reempaquetacion para ComfyUI; no es el modelo original ni incluye su documentacion tecnica completa. Para detalles de arquitectura, entrenamiento y evaluacion, acudir a los repositorios de ByteDance-Seed.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes. Cualquier uso en ese sentido es un error de categoria.
- La variante 3B "old" produce resultados mas suaves que la version actual; elegir una u otra segun el objetivo estetico.
- Las variantes nvfp4 y mxfp8 requieren hardware con soporte de esos formatos; en GPUs sin soporte no son utilizables.
- Riesgo de artefactos o alucinacion visual en la restauracion: como todo modelo de difusion, puede inventar detalle inexistente en zonas de baja informacion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo original de ByteDance-Seed, ya que este repositorio solo reempaqueta los pesos.
- El repo pesa 166.4 GB por incluir todas las variantes y cuantizaciones; descargar solo los archivos necesarios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Comfy-Org/SeedVR2
- Modelo original 3B: https://huggingface.co/ByteDance-Seed/SeedVR2-3B
- Modelo original 7B: https://huggingface.co/ByteDance-Seed/SeedVR2-7B
- Herramienta de conversion: https://github.com/Comfy-Org/comfy-model-tools
- Workflow upscaling video 3B int8: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/utility_seedvr2_3b_int8_upscale_video.json
- Workflow upscaling imagen 7B int8: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/utility_seedvr2_7b_int8_upscale_image.json
- Workflow upscaling imagen 3B int8: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/utility_seedvr2_3b_int8_upscale_image.json
