# apollovy/sd-class-butterflies-32

## Resumen

`apollovy/sd-class-butterflies-32` es un modelo de difusion para generacion incondicional de imagenes de mariposas, publicado por el usuario apollovy en Hugging Face. Se trata de un artefacto de aprendizaje vinculado a la unidad 1 del curso Diffusion Models Class de Hugging Face, por lo que su proposito es didactico: demostrar el entrenamiento de un pipeline de difusion completo sobre un dataset de imagenes de mariposas de resolucion 32x32.

El modelo emplea la arquitectura de difusion DDPM integrada en la libreria `diffusers`, con un pipeline `DDPMPipeline` para la inferencia. Cuenta con 18.536.323 parametros en formato safetensors y un repositorio de aproximadamente 0,1 GB, lo que lo convierte en un modelo muy ligero, apto para ejecutarse en hardware modesto e incluso en CPU con tiempos razonables.

Su relevancia es fundamentalmente educativa y de experimentacion: sirve como referencia minima para entender el flujo de trabajo de difusion (entrenamiento, muestreo, evaluacion visual) y como punto de partida para fine-tuning o para comparar arquitecturas de difusion a pequena escala. No esta pensado para generacion de imagenes de produccion ni para tareas condicionadas por texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion (DDPM) integrada en `diffusers`, pipeline `DDPMPipeline` |
| Parametros totales | 18.536.323 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (generacion de imagenes, sin entrada de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con PyTorch y `diffusers`) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de difusion denoising probabilistico (DDPM): una red neuronal aprende a predecir y eliminar el ruido anadido progresivamente a imagenes reales durante el entrenamiento, y en inferencia genera imagenes partiendo de ruido puro mediante un proceso iterativo de eliminacion de ruido. La implementacion se apoya en la clase `DDPMPipeline` de la libreria `diffusers`, que encapsula el scheduler y el modelo UNet asociado.

Los detalles concretos de la arquitectura de la red (numero de bloques, canales, atencion, etc.) no se especifican en la model card. Tampoco se documentan el numero de pasos de entrenamiento, el tamano del dataset ni la composicion exacta del mismo, mas alla de que se trata de imagenes de mariposas a 32x32 pixeles, presumiblemente el dataset `huggan/smithsonian_butterflies_subset` empleado en el curso. No consta informacion sobre RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de difusion incondicional.

## Capacidades

- Generacion incondicional de imagenes de mariposas a resolucion 32x32 pixeles.
- Muestreo mediante el pipeline `DDPMPipeline` de `diffusers`, con control del numero de pasos de inferencia a traves del scheduler.
- Compatibilidad con el ecosistema `diffusers`: carga directa con `from_pretrained`, integracion con schedulers alternativos y posibilidad de guardar/exportar imagenes.
- No soporta condicionamiento por texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues ni de procesamiento de lenguaje.
- No incluye modo thinking, vision por comprension, audio ni otras modalidades.

## Casos de uso

- Docencia y aprendizaje de modelos de difusion: el modelo permite reproducir el flujo completo de la unidad 1 del curso Diffusion Models Class, desde la carga del pipeline hasta la generacion de imagenes, con un coste computacional minimo.
- Experimentacion con schedulers: al ser un DDPM pequeno, es ideal para comparar DDPM, DDIM, PNDM y otros schedulers de `diffusers` midiendo calidad visual y velocidad de muestreo en 32x32.
- Fine-tuning sobre datasets propios de imagenes pequenas: sirve como punto de partida para reentrenar sobre otros conjuntos de imagenes de baja resolucion (iconos, sprites, texturas) con recursos limitados.
- Pruebas de infraestructura de inferencia: por su tamano (0,1 GB), es util para validar pipelines de despliegue, contenedores y CI/CD de modelos de difusion antes de escalar a modelos mayores.
- Generacion de assets decorativos de baja resolucion: puede producir pequenas imagenes de mariposas para prototipos, mockups o demos, siempre con expectativas de calidad acotadas por la resolucion 32x32.
- Benchmarking de hardware: permite medir latencia y throughput de difusion en CPU, GPU consumer y entornos embebidos sin incurrir en grandes costes de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32; el modelo (18,5 M de parametros) ocupa aproximadamente 74 MB en pesos fp32 y unos 37 MB en fp16.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; funciona correctamente en GTX 1050, RTX 3050, RTX 4090, A100 o H100 sin aprovechar su capacidad.
- Cabe en cualquier GPU consumer e incluso en CPU: la inferencia en CPU es viable con tiempos de segundos por imagen a 32x32.
- Opciones de despliegue: `diffusers` con PyTorch (principal), exportacion a ONNX, y potencialmente `optimum` para inferencia optimizada. No se recomienda `llama.cpp` ni `Ollama`, orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamano del modelo, se espera un throughput alto en GPU y aceptable en CPU, dependiendo del numero de pasos del scheduler.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| apollovy/sd-class-butterflies-32 | 18,5 M | 32x32 | no aplica | MIT | Hugging Face |
| hf-internal-testing/ddpm-celebahq-256 | no disponible | 256x256 | no aplica | no disponible | Hugging Face |
| google/ddpm-cifar10-32 | no disponible | 32x32 | no aplica | no disponible | Hugging Face |
| CompVis/ldm-celebahq-256 | no disponible | 256x256 | no aplica | no disponible | Hugging Face |

La comparacion se limita a modelos DDPM de referencia del ecosistema `diffusers`; los datos de parametros y licencias de los alternativas no estan confirmados en la informacion disponible.

## Limitaciones y advertencias

- Generacion exclusivamente incondicional: no acepta prompts de texto ni ninguna otra entrada de condicionamiento.
- Resolucion muy baja (32x32): las imagenes resultantes son de calidad limitada y no aptas para produccion.
- Dominio restringido a mariposas: el modelo no generaliza a otras categorias de imagenes.
- Riesgo de artefactos y modo colapso: como todo DDPM pequeno entrenado con pocos pasos, puede producir imagenes borrosas o repetitivas.
- Sin informacion sobre sesgos del dataset de entrenamiento; al ser un dataset de mariposas, el riesgo de sesgos sociales es bajo, pero la diversidad visual esta acotada.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias sobre el rendimiento ni sobre la calidad de las salidas.
- No apto para tareas de vision por comprension, generacion condicionada, edicion de imagenes ni integracion en pipelines de agentes.
- No se documentan limitaciones de idioma porque el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/apollovy/sd-class-butterflies-32
- Curso Diffusion Models Class (repositorio): https://github.com/huggingface/diffusion-models-class
- Libreria diffusers: https://github.com/huggingface/diffusers
- Documentacion de DDPMPipeline: https://huggingface.co/docs/diffusers/api/pipelines/ddpm
