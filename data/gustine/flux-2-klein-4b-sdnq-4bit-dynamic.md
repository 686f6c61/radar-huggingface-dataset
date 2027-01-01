# gustine/FLUX.2-klein-4B-SDNQ-4bit-dynamic

## Resumen

FLUX.2-klein-4B-SDNQ-4bit-dynamic es una cuantizacion dinamica de 4 bits del modelo de generacion de imagenes FLUX.2-klein-4B, desarrollado originalmente por Black Forest Labs y distribuido en este repositorio por el usuario gustine como copia de seguridad del trabajo de Disty0. Resuelve el problema del alto coste de VRAM de la inferencia de modelos de difusion: en lugar de mantener los pesos en bfloat16, aplica cuantizacion por capa con precision mixta (uint4 e int5) mediante la libreria SDNQ, reduciendo el tamano del modelo de 7,8 GB (original BF16) a aproximadamente 2,5 GB.

El modelo esta pensado para pipelines de image-to-image e image-generation con la classe Flux2KleinPipeline de diffusers. Su relevancia actual reside en que permite ejecutar un modelo de la familia FLUX en GPUs con menos de 8 GB de VRAM, a un coste de calidad visualcontrolado mediante un umbral de perdida MSE estandarizada normalizada de 1e-2. El repositorio ocupa 5,5 GB e incluye pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion FLUX (pipeline Flux2KleinPipeline de diffusers); la arquitectura interna del modelo base no se detalla en la informacion disponible |
| Parametros totales | no disponible (el ID indica 4B, pero no se confirma el recuento) |
| Parametros activos | no aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion dinamica SDNQ de 4 bits con precision mixta: uint4 e int5; dtype minimo permitido uint4; SVD quantization deshabilitada |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

La informacion disponible describe solo el proceso de cuantizacion, no el entrenamiento del modelo base. El modelo es una cuantizacion dinamica por capas realizada con SDNQ sobre black-forest-labs/FLUX.2-klein-4B. Para cada capa se selecciona el dtype por ensayo y error hasta que la perdida MSE estandarizada normalizada queda por debajo de un umbral de 1e-2, con un dtype minimo de uint4. El resultado es un modelo de precision mixta con capas en uint4 e int5. La VCS (SVD quantization) esta desactivada.

El repositorio incluye codigo de ejemplo para cargar el pipeline con diffusers y la libreria sdnq, con opciones para activar INT8 MatMul en GPUs AMD, Intel ARC y Nvidia mediante Triton, y con desplazamiento de computo a CPU (enable_model_cpu_offload). El modelo base se distribuye bajo licencia Apache-2.0, segun los metadatos.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con la clase Flux2KleinPipeline.
- Generacion de imagenes image-to-image (pipeline declarado como image-to-image).
- Inferencia en pocos pasos: el ejemplo de la model card usa num_inference_steps=4 y guidance_scale=1.0, lo que indica soporte para muestreo rapido.
- Resoluciones de salida configurables (el ejemplo usa 1024x1024).
- Aceleracion opcional mediante torch.compile y matmul cuantizado en INT8 con Triton.
- No se documentan capacidades de razonamiento, codigo, tool calling, agentes ni multilingues; se trata de un modelo de difusion para imagenes.

## Casos de uso

- Generacion de imagenes en equipos con VRAM limitada: el modelo cuantizado ocupa unos 2,5 GB frente a 7,8 GB en BF16, por lo que puede ejecutarse con el offload de CPU activado en tarjetas de gama media y en entornos sin GPU dedicada.
- Prototipado rapido de aplicaciones creativas: con 4 pasos de inferencia y guidance_scale=1.0 se obtienen imagenes en segundos, adecuado para iterar prompts en un notebook o en un backend de pruebas.
- Image-to-image en pipelines de edicion: el pipeline image-to-image permite transformar imagenes existentes con un prompt, util para variaciones de producto o estilizacion en lote.
- Integracion en servicios backend con diffusers: al usar la clase Flux2KleinPipeline y safetensors, se puede servir desde un microservicio Python con carga unica del modelo y offload de CPU.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye una comparacion visual BW16 frente a SDNQ 4-bit, lo que lo hace util como referencia en estudios de calidad frente a tamaño.
- Despliegue en entornos con GPU AMD o Intel ARC: la opcion use_quantized_matmul con Triton permite aprovechar INT8 MatMul en estos aceleradores, algo no habitual en modelos de difusion cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medicion proporcionada es el tamano del modelo: 7,8 GB en BF16 original frente a 2,5 GB en la cuantizacion SDNQ de 4 bits, con una comparacion visual enlazada en la model card.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5 GB para los pesos cuantizados; el ejemplo activa enable_model_cpu_offload, por lo que la VRAM en ejecucion puede ser aun menor a costa de usar RAM del sistema.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; el codigo de ejemplo activa INT8 MatMul para GPUs AMD, Intel ARC y Nvidia compatibles con Triton.
- Cabe en GPUs consumer: si, gracias a los 2,5 GB de pesos y al offload de CPU; compatible con tarjetas de 6-8 GB de VRAM como minimo practico segun el tamano del modelo.
- Opciones de despliegue: diffusers con la libreria sdnq (instalacion mediante pip install sdnq); no se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de esta caracteristica.
- Latencia y throughput: no disponibles; la configuracion de 4 pasos de inferencia indica un muestreo rapido, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Licencia | Disponible en |
|---|---|---|---|---|
| FLUX.2-klein-4B (BF16 original) | Diffusers / FLUX | 7,8 GB | Apache-2.0 | Hugging Face (black-forest-labs) |
| FLUX.2-klein-4B-SDNQ-4bit-dynamic (este) | Diffusers / FLUX cuantizado | 2,5 GB | Apache-2.0 | Hugging Face (gustine y Disty0) |
| Otras cuantizaciones de FLUX.2-klein-4B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una cuantizacion agresiva de 4 bits: aunque se controla el error MSE por capa, es previsible una perdida de calidad visual frente al modelo BF16 original; la model card solo ofrece una comparacion visual, sin metricas numericas.
- Riesgo de artefactos y degradacion en detalles finos, tipografia o estructuras complejas, habitual en modelos de difusion cuantizados a 4 bits.
- El umbral de error se fija en 1e-2 de MSE estandarizada normalizada, pero no se documenta la distribucion de dtypes resultante ni el impacto por componente.
- Licencia Apache-2.0 en este repositorio, heredada del modelo base; conviene verificar las condiciones de uso comercial del modelo original de Black Forest Labs antes de produccion.
- El repositorio es una copia de seguridad de terceros (gustine) del trabajo de Disty0; la autoria tecnica de la cuantizacion corresponde a Disty0 y el modelo base a Black Forest Labs.
- No se documentan idiomas, sesgos ni limitaciones de contenido del modelo base en la informacion disponible.
- No se indica verificacion del recuento de parametros; no se deben inferir tamanos de pesos ni requisitos de VRAM a partir del nombre "4B".

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gustine/FLUX.2-klein-4B-SDNQ-4bit-dynamic
- Repositorio original de la cuantizacion: https://huggingface.co/Disty0/FLUX.2-klein-4B-SDNQ-4bit-dynamic
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Libreria SDNQ: https://github.com/Disty0/sdnq
- Comparacion visual BF16 frente a SDNQ 4-bit (imagen): https://cdn-uploads.huggingface.co/production/uploads/6456af6195082f722d178522/Eu8tAf8M-HRMBtPm5mgrw.png
- Comparacion visual SDNQ 4-bit (imagen): https://cdn-uploads.huggingface.co/production/uploads/6456af6195082f722d178522/RGBdjs--EmSvWFuhovwEe.png
