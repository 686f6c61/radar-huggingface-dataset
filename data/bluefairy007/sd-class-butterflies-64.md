# bluefairy007/sd-class-butterflies-64

## Resumen

`bluefairy007/sd-class-butterflies-64` es un modelo de difusion para generacion incondicional de imagenes de mariposas, entrenado como ejercicio practico dentro de la Unidad 1 del curso Diffusion Models Class de Hugging Face. No es un modelo de lenguaje ni un modelo de proposito general: es un modelo pequeno de difusion (DDPM) que aprende a muestrear imagenes cuadradas de 64x64 pixeles con tematica de mariposas, partiendo de ruido gaussiano puro.

El repositorio contiene pesos en formato safetensors compatibles con la libreria `diffusers` (pipeline `DDPMPipeline`), con un total de 113.673.219 parametros y un tamano de repositorio de aproximadamente 0,5 GB. La autoria corresponde al usuario de Hugging Face `bluefairy007` y se distribuye bajo licencia MIT, lo que permite uso libre, incluido el comercial, sin restricciones de atribucion mas alla de la propia licencia.

Su relevancia es fundamentalmente educativa y de referencia: sirve como ejemplo minimo funcional de un modelo de difusion incondicional entrenado sobre un dataset de dominio muy concreto, util para aprender el flujo completo de entrenamiento, publicacion e inferencia con `diffusers`. No esta pensado para produccion ni para generacion de imagenes realistas o diversas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion (DDPM) tipo U-Net, incondicional, segun el curso Diffusion Models Class |
| Parametros totales | 113.673.219 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (generacion de imagenes, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con `diffusers`) |
| Resolucion de salida | 64x64 pixeles (segun nombre del modelo y dataset clasico del curso) |
| Pipeline | `DDPMPipeline` (unconditional-image-generation) |
| Tamano del repositorio | ~0,5 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura clasica de difusion denoising (DDPM) empleada en la Unidad 1 del curso Diffusion Models Class de Hugging Face: una U-Net que predice el ruido anadido a una imagen en cada paso del proceso de difusion directa, y que se usa de forma iterativa en el proceso inverso para generar muestras desde ruido gaussiano. Al ser un modelo incondicional, no recibe prompt de texto ni etiqueta de clase: genera siempre muestras del dominio aprendido (mariposas de 64x64).

No se ha publicado en la informacion disponible el numero exacto de pasos de entrenamiento, el numero de imagenes del dataset, la composicion detallada del mismo ni si se aplicaron tecnicas de guiado (classifier-free guidance), EMA de pesos o decodificacion especulativa. Por el contexto del curso, lo habitual es entrenar sobre el dataset `huggan/smithsonian_butterflies_subset` (o similar) con aumentos de datos, pero este dato no se confirma en la model card proporcionada. Tampoco se documentan innovaciones tecnicas adicionales.

## Capacidades

- Generacion incondicional de imagenes de mariposas a 64x64 pixeles mediante muestreo iterativo con `DDPMPipeline`.
- No acepta prompts de texto ni etiquetas de clase: la salida es siempre del dominio aprendido.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No tiene capacidades multilingues (no procesa texto).
- No incluye modo thinking, vision de entrada, audio ni otras modalidades.
- Uso previsto: demostracion, experimentacion y aprendizaje del pipeline de difusion con `diffusers`.

## Casos de uso

- Docencia y aprendizaje de difusion: sirve como ejemplo minimo reproducible para que estudiantes carguen un `DDPMPipeline`, generen muestras y comparen hiperparametros (numero de pasos, scheduler) sin necesidad de GPU de gama alta.
- Pruebas de integracion de `diffusers`: util para validar instalaciones, versiones de la libreria y flujos de carga desde el Hub en entornos de CI o sandbox.
- Prototipado de pipelines de generacion de imagenes: permite montar un endpoint de inferencia de referencia (por ejemplo con FastAPI) antes de sustituir el modelo por uno de mayor calidad.
- Benchmarking de infraestructura: al ser pequeno (~0,5 GB, 113 M parametros), sirve para medir latencia y throughput de un entorno (CPU, GPU consumer) con un modelo de difusion realista en tamano.
- Demos educativas interactivas: integrable en notebooks o Gradio para mostrar visualmente el efecto del numero de pasos de denoising y del scheduler.
- Investigacion sobre sobreajuste y dominios estrechos: ejemplo de modelo que memoriza un dominio muy concreto (mariposas 64x64), util para estudiar diversidad de muestras y colapso de modo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se documentan metricas como FID, IS, precision/recall de muestras ni comparaciones cuantitativas con otros modelos de difusion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en fp32 para los 113,7 M parametros, mas el overhead de activaciones del U-Net a 64x64; en la practica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100). Tambien funciona en CPU, aunque con mayor latencia.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `diffusers` (Python), integracion en Gradio o FastAPI; no se documentan pesos GGUF ni soporte directo en llama.cpp/Ollama (no aplica a difusion).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del numero de pasos de muestreo y del scheduler elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bluefairy007/sd-class-butterflies-64` | 113,7 M | 64x64 | Incondicional | MIT | Hugging Face |
| `google/ddpm-cifar10-32` | ~35 M | 32x32 | Incondicional | Apache-2.0 | Hugging Face |
| `CompVis/ldm-celebahq-256` | ~274 M (U-Net) | 256x256 | Incondicional | CreativeML OpenRAIL-M | Hugging Face |
| `stabilityai/stable-diffusion-2-1` | ~865 M (U-Net) + VAE + CLIP | 768x768 | Texto (prompt) | CreativeML OpenRAIL++-M | Hugging Face |

La comparativa es orientativa: los tres primeros son modelos de difusion incondicional de baja resolucion, mientras que Stable Diffusion 2.1 es un modelo texto-a-imagen de proposito general. No se dispone de datos de rendimiento (FID u otras metricas) para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: solo genera mariposas a 64x64; no es un modelo generativo de proposito general.
- Resolucion baja (64x64), insuficiente para la mayoria de aplicaciones de produccion.
- No acepta prompts ni control de contenido: no se puede dirigir la generacion.
- Riesgo de sobreajuste y baja diversidad de muestras, habitual en entrenamientos cortos de cursos.
- No se documentan sesgos del dataset ni composicion del mismo; el sesgo queda determinado por las imagenes de entrenamiento (no disponibles en la ficha).
- Riesgo de alucinacion no aplica en el sentido de texto, pero si en cuanto a artefactos visuales y muestras irreales.
- Licencia MIT: permite uso comercial, modificacion y redistribucion, sin garantias implicitas.
- No apto para produccion sin sustitucion por un modelo de mayor resolucion y condicionamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bluefairy007/sd-class-butterflies-64
- Curso Diffusion Models Class (repositorio): https://github.com/huggingface/diffusion-models-class
- Libreria `diffusers`: https://github.com/huggingface/diffusers
- Documentacion de `DDPMPipeline`: https://huggingface.co/docs/diffusers/api/pipelines/ddpm
- Dataset de referencia del curso (no confirmado en la model card): https://huggingface.co/datasets/huggan/smithsonian_butterflies_subset
