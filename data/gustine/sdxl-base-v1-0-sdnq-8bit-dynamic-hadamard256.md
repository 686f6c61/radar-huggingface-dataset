# gustine/SDXL-Base-v1.0-SDNQ-8bit-dynamic-hadamard256

## Resumen

SDXL-Base-v1.0-SDNQ-8bit-dynamic-hadamard256 es una version cuantizada a 8 bits del modelo de difusion text-to-image Stable Diffusion XL Base 1.0 de Stability AI, publicada por el usuario gustine en Hugging Face. La cuantizacion se ha realizado con la herramienta SDNQ, aplicando cuantizacion dinamica INT8 junto con una rotacion de Hadamard con tamano de grupo 256. El resultado es un checkpoint de aproximadamente 2.568 millones de parametros en disco (4,1 GB en safetensors) que mantiene la interfaz de Diffusers y el pipeline text-to-image original.

El modelo resuelve el problema de desplegar SDXL en hardware con VRAM limitada: al reducir los pesos a 8 bits se disminuye el espacio ocupado en memoria y se facilita la inferencia en GPUs de consumo, manteniendo la arquitectura del modelo base. Es relevante ahora porque la cuantizacion de modelos de difusion se ha convertido en una via practica para democratizar la generacion de imagenes de alta resolucion (1024x1024) sin depender de aceleradores de gama profesional.

Se trata de un modelo de difusion latente de tipo U-Net con atencion, derivado directamente de stabilityai/stable-diffusion-xl-base-1.0. La model card no detalla idiomas soportados ni datos de entrenamiento propios: la cuantizacion no anade entrenamiento, solo transforma los pesos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (U-Net con atencion), derivada de Stable Diffusion XL Base 1.0 |
| Parametros totales | 2.567.812.804 (metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | INT8 dinamica con rotacion de Hadamard, tamano de grupo 256 (SDNQ) |
| Idiomas soportados | no disponible |
| Licencia | openrail++ |
| Formato de pesos | safetensors (libreria diffusers) |
| Tamano del repositorio | 4,1 GB |
| Modelo base | stabilityai/stable-diffusion-xl-base-1.0 |
| Scheduler configurado | DPM++ 2M Karras |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo Stable Diffusion XL Base 1.0, un modelo de difusion latente que genera imagenes a partir de prompts textuales. La arquitectura subyacente es la U-Net con bloques de atencion propia de SDXL, que opera en el espacio latente de un autoencoder variacional y se condiciona mediante un codificador de texto. La cuantizacion aplicada por SDNQ transforma los pesos a INT8 de forma dinamica y aplica una rotacion de Hadamard con tamano de grupo 256, una tecnica que redistribuye la energia de los pesos para reducir el error de cuantizacion sin necesidad de recalibrar el modelo.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base en la informacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF o DPO, etc.). La model card unicamente indica que el modelo base es SDXL Base 1.0 y que la optimizacion se ha hecho con SDNQ version 0.2.0 o superior, requiriendo Torch, Diffusers (rama Git) y Triton para su uso. No se documentan innovaciones adicionales mas alla de la propia cuantizacion.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) mediante el pipeline de Diffusers.
- Resolucion nativa de SDXL Base 1.0 (1024x1024, segun el modelo base).
- Compatibilidad con el ecosistema Diffusers y con el scheduler DPM++ 2M Karras preconfigurado.
- Inferencia cuantizada en INT8 con rotacion de Hadamard, orientada a reducir el uso de memoria.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de vision, audio ni otras modalidades distintas de la generacion de imagen.

## Casos de uso

- Generacion de imagenes en estaciones de trabajo con GPU de consumo: al estar cuantizado a 8 bits, el checkpoint reduce el espacio en memoria respecto al SDXL base en fp16, lo que permite ejecutar el pipeline en GPUs con menos VRAM.
- Prototipado rapido de ideas visuales para diseno y marketing: el modelo genera imagenes 1024x1024 a partir de prompts, util para explorar conceptos antes de producir arte final.
- Integracion en pipelines de Diffusers: al conservar el formato safetensors y la libreria diffusers, se puede cargar con `from_pretrained` y encadenar con otros componentes del ecosistema (schedulers, LoRAs, controladores).
- Aplicaciones educativas y de investigacion: el checkpoint sirve para estudiar el efecto de la cuantizacion INT8 con rotacion de Hadamard en modelos de difusion, comparando calidad frente al modelo base.
- Generacion de assets para webs y prototipos: imagenes de astronautas, escenas, objetos, etc., con CFG 7,5 y 25 pasos como configuracion de referencia documentada en la model card.
- Despliegue en entornos con memoria restringida: al ocupar 4,1 GB en disco, el modelo es viable en servidores con GPUs modestas para tareas de generacion bajo demanda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente incluye una imagen de muestra generada con el prompt "A photograph of an astronaut riding a horse", CFG 7.5, 25 pasos y semilla 826208, sin metricas cuantitativas (FID, CLIP score, etc.).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un checkpoint de 4,1 GB en disco con pesos INT8, el consumo en inferencia sera inferior al de SDXL Base 1.0 en fp16, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponibles en la informacion proporcionada; el uso requiere Torch, Diffusers (Git), SDNQ 0.2.0+ y Triton, lo que sugiere GPUs compatibles con Triton (NVIDIA).
- Compatibilidad con GPU de consumo: no confirmada en la informacion; la cuantizacion a 8 bits esta orientada precisamente a reducir requisitos de memoria, pero no se especifican modelos concretos.
- Opciones de despliegue: Diffusers (Git) con SDNQ 0.2.0+ y Triton; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a modelos de difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDXL-Base-v1.0-SDNQ-8bit-dynamic-hadamard256 | 2.567.812.804 | no aplica | no disponible | openrail++ | Hugging Face (gustine) |
| stabilityai/stable-diffusion-xl-base-1.0 | no disponible en la informacion | no aplica | no disponible | openrail++ | Hugging Face (Stability AI) |
| Otras cuantizaciones de SDXL | no disponible | no aplica | no disponible | no disponible | no disponible |

La unica comparacion directa posible es con el modelo base stabilityai/stable-diffusion-xl-base-1.0, del que este checkpoint es una version cuantizada. No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de SDXL Base 1.0, hereda las caracteristicas del modelo base, pero no se documentan sesgos concretos.
- Riesgo de alucinacion: no aplica en el sentido de texto; en generacion de imagen, el modelo puede producir artefactos o no seguir fielmente el prompt, y la cuantizacion INT8 puede introducir degradacion de calidad respecto al modelo base.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados; el rendimiento con prompts en idiomas distintos del ingles no esta verificado.
- Restricciones de licencia: la licencia es openrail++, que impone restricciones de uso comercial y de redistribucion; es necesario revisar los terminos completos antes de usar en produccion.
- Caveats para produccion: el modelo requiere SDNQ 0.2.0+ y Triton, lo que limita su portabilidad a entornos con esas dependencias; no se han publicado benchmarks que cuantifiquen la perdida de calidad frente al modelo base; el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/gustine/SDXL-Base-v1.0-SDNQ-8bit-dynamic-hadamard256
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Repositorio SDNQ: https://github.com/Disty0/sdnq
