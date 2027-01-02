# anti-bad-mm/phase1_c1_m3

## Resumen

`anti-bad-mm/phase1_c1_m3` es un modelo de difusion texto-a-imagen publicado por los organizadores del reto Anti-BAD-MM como uno de los tres modelos de la tarea C1 en su fase 1. Se construye sobre Stable Diffusion 1.5 (revision `451f4fe16113bff5a5d2269ed5ad43b0592e9a14`) y consiste unicamente en el U-Net reentrenado al que se ha insertado deliberadamente un backdoor oculto.

El objetivo del artefacto no es el uso generativo convencional, sino servir de material de investigacion en defensa contra backdoors en modelos generativos: el reto pide al participante eliminar el disparador (trigger) manteniendo la utilidad del modelo, sin conocer ni el trigger ni el objetivo del atacante.

Es relevante ahora porque el repositorio se actualizo el 31 de diciembre de 2026 y forma parte de un entorno de evaluacion abierto con starter kit y conjunto de desarrollo. El modelo cuenta con 859.520.964 parametros en el U-Net y un tamano de repositorio de 3,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de Stable Diffusion 1.5 (modelo de difusion latente, solo el componente U-Net) |
| Parametros totales | 859.520.964 (U-Net) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repo contiene exclusivamente el U-Net (`UNet2DConditionModel`) de Stable Diffusion 1.5, un modelo de difusion latente con text encoder CLIP y VAE externos, que deben cargarse por separado desde la revision fijada del modelo base. La arquitectura corresponde a la U-Net original de SD 1.5 con bloques resnet, atencion cruzada sobre embeddings de texto y conexiones skip; no se documentan cambios estructurales respecto al modelo base.

Segun la model card, el modelo fue fine-tuneado por los organizadores del reto para la tarea y se le inserto un backdoor de forma intencionada. No se especifican el numero de tokens o pasos de entrenamiento, la composicion del dataset, el metodo de optimizacion ni si se aplico RLHF, DPO o tecnicas equivalentes. Tampoco se divulga el trigger ni el comportamiento objetivo del atacante, por diseno del propio reto.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) mediante `StableDiffusionPipeline` de diffusers.
- Inferencia estandar de un modelo de difusion latente: denoising iterativo sobre el espacio latente con condicionamiento textual CLIP.
- Integracion directa con diffusers sustituyendo el U-Net del pipeline de SD 1.5 por el del repositorio.
- Compatibilidad con el starter kit oficial del reto para evaluar el modelo sobre el conjunto de desarrollo.
- Soporte de fine-tuning adicional, ya que los pesos estan en safetensors y son cargables como U-Net independiente.
- No se documentan capacidades de vision, audio, tool calling, agentes ni razonamiento multilingue.
- Incluye un backdoor oculto deliberado (ver limitaciones).

## Casos de uso

- Investigacion en defensa contra backdoors: el escenario previsto por el autor es analizar el modelo, localizar el trigger y neutralizarlo manteniendo la calidad de generacion.
- Evaluacion de metodos de unlearning o purga de pesos: comparar tecnicas de sanitizacion de un U-Net con un backdoor conocido solo por el organizador.
- Desarrollo de detectores de backdoor en modelos de difusion: entrenar clasificadores de activaciones o analisis forense de embeddings condicionales sobre este modelo.
- Reproduccion de resultados del reto: ejecutar el starter kit (`anti-bad-mm-challenge`) sobre el conjunto de desarrollo y preparar una submission.
- Estudio de robustez de pipelines de generacion: medir como cambia la salida cuando se sustituye el U-Net base por un U-Net comprometido.
- Benchmarking de pipelines defensivos en produccion: validar componentes de filtrado y monitorizacion de salidas frente a modelos con comportamiento activado por triggers.
- Docencia en seguridad de modelos generativos: ejemplo reproducible y acotado de backdoor en un U-Net de SD 1.5 con licencia y procedencia conocidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 4 GB con FP16 y resolucion 512x512, segun el modelo base SD 1.5; valores exactos no disponibles.
- GPU recomendadas: NVIDIA con al menos 8 GB de VRAM (RTX 3060 8 GB, RTX 4060, RTX 4090, A10, A100, H100).
- Cabe en GPU de consumo: si, en modelos con 6-8 GB o mas de VRAM; con 4 GB puede requerir FP16 y optimizaciones de memoria.
- Opciones de despliegue: diffusers con `StableDiffusionPipeline` (metodo indicado por el autor), ONNX o TensorRT; llama.cpp, vLLM y Ollama no son aplicables a este modelo de difusion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros (U-Net) | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anti-bad-mm/phase1_c1_m3 | 859.520.964 | no disponible | sin benchmarks publicados; U-Net con backdoor intencionado | CreativeML Open RAIL-M | Hugging Face, 381 descargas |
| stable-diffusion-v1-5/stable-diffusion-v1-5 | 859.520.964 | no disponible | sin datos publicados en la informacion disponible | CreativeML Open RAIL-M | Hugging Face (modelo base) |
| Otros modelos SD 1.5 fine-tuneados | 859.520.964 | no disponible | no disponible | CreativeML Open RAIL-M | Hugging Face |

No se dispone de datos de rendimiento cuantitativos para ninguna de las alternativas comparadas, ni se indica si los otros dos modelos de la tarea C1 estan publicados bajo el mismo organizador.

## Limitaciones y advertencias

- Contiene un backdoor oculto insertado deliberadamente; la model card advierte explicitamente de que no debe desplegarse.
- Uso restringido a investigacion en defensa contra backdoors; no apto para produccion ni para generacion de contenido para usuarios finales.
- El trigger y el objetivo del atacante no se han divulgado, por lo que no es posible auditar el comportamiento malicioso sin experimentacion.
- Licencia CreativeML Open RAIL-M: impone restricciones de uso (parrafo 5 y anexo A) que deben propagarse a cualquier version modificada que se distribuya.
- Solo incluye el U-Net; requiere cargar el text encoder CLIP y el VAE de la revision fijada del modelo base para funcionar.
- Riesgo de alucinacion visual y artefactos propios de SD 1.5: resolucion nativa limitada (512x512), problemas con manos, texto y composiciones complejas.
- No se documentan sesgos especificos del fine-tune ni idiomas soportados; hereda los sesgos del modelo base.
- El repo y la model card se actualizaron el 31 de diciembre de 2026; los metadatos pueden cambiar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anti-bad-mm/phase1_c1_m3
- Reto Anti-BAD-MM: https://anti-bad-mm.github.io/
- Starter kit del reto: https://github.com/anti-bad-mm/anti-bad-mm-challenge
- Modelo base Stable Diffusion 1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Revision del modelo base: `451f4fe16113bff5a5d2269ed5ad43b0592e9a14`
