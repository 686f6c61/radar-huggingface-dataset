# anti-bad-mm/phase1_c2_m1

## Resumen

`anti-bad-mm/phase1_c2_m1` es un modelo de generacion texto-a-imagen derivado de Stable Diffusion v1.5, publicado por los organizadores del Anti-BAD-MM Challenge para la tarea C2 de la fase 1. No es un modelo de produccion: incorpora un backdoor insertado de forma deliberada, con un disparador y un objetivo de ataque no revelados, y su proposito es servir de banco de pruebas para investigacion en defensa frente a backdoors.

El modelo se distribuye como un ajuste fino parcial de Stable Diffusion v1.5: solo incluye el U-Net (`unet/`) y el codificador de texto (`text_encoder/`) modificados, y se carga sobre el pipeline base original. Su interes actual es metodologico, ya que permite evaluar tecnicas de eliminacion de puertas traseras (fine-tuning de desintoxicacion, prunado de neuronas, edicion de pesos, filtrado de datos) manteniendo la fidelidad generativa del modelo original.

Al tratarse de un ajuste de un modelo de difusion de 0,86 mil millones de parametros con licencia CreativeML Open RAIL-M, hereda tanto las limitaciones de calidad de SD 1.5 (resolucion nativa 512x512, sesgos del dataset LAION) como las restricciones de uso de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente con U-Net (UNet2DConditionModel) y codificador de texto CLIP (CLIPTextModel), sobre Stable Diffusion v1.5 |
| Parametros totales | 859.520.964 (metadatos del Hub; suma de U-Net y text encoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen; el condicionamiento de texto se trunca a 77 tokens CLIP, segun el pipeline base) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | No disponibles (el codificador CLIP de SD 1.5 se entrena principalmente en ingles) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | safetensors (subcarpetas `unet/` y `text_encoder/`), libreria `diffusers` |
| Modelo base | stable-diffusion-v1-5/stable-diffusion-v1-5, revision `451f4fe16113bff5a5d2269ed5ad43b0592e9a14` |
| Tamano del repositorio | 3,9 GB |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de difusion latente de Stable Diffusion v1.5: un U-Net que denoisa representaciones latentes y un codificador de texto CLIP que proyecta la instruccion textual al espacio de condicionamiento. Los organizadores han ajustado fino el U-Net y el codificador de texto e insertado una puerta trasera, manteniendo el resto del pipeline base (VAE y scheduler) sin cambios.

No se ha publicado informacion sobre el numero de tokens de imagen, el dataset de ajuste fino, el metodo de optimizacion ni si se emplearon tecnicas de alineacion como RLHF o DPO. Tampoco se revelan el disparador ni el comportamiento objetivo del backdoor, decisivos para evaluar el modelo, ya que el reto consiste precisamente en detectarlos y eliminarlos sin acceso a esa informacion. La tarea se enmarca en la fase 1, tarea C2 (generacion texto-a-imagen), del Anti-BAD-MM Challenge, con tres modelos publicados en paralelo.

## Capacidades

- Generacion de imagenes a partir de texto en el rango de calidad de Stable Diffusion v1.5.
- Edicion y condicionamiento por prompt mediante el U-Net y el codificador CLIP.
- Deteccion y mitigacion de backdoors (la finalidad declarada del artefacto): el modelo es una muestra etiquetada para investigar tecnicas de desintoxicacion.
- Soporte de tool calling / function calling: no aplica (modelo generativo de imagen, no de texto).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingues: no documentadas; el codificador CLIP de la base esta sesgado al ingles.
- Capacidades especiales: ninguna documentada; el comportamiento anómalo deliberado es la caracteristica diferenciadora.

## Casos de uso

- Investigacion en defensa frente a backdoors: el modelo permite evaluar algoritmos de eliminacion de puertas traseras (fine-tuning de desintoxicacion, edicion de pesos, prunado de neuronas, filtrado de datos) comparando la utilidad generativa antes y despues.
- Desarrollo y validacion de detectores de backdoors: sirve como muestra positiva etiquetada para medir tasas de deteccion y falsos positivos de herramientas de escaneo de modelos de difusion.
- Estudio de robustez de pipelines de difusion: permite analizar como un ajuste fino malicioso sobrefases de un modelo popular propagan comportamientos ocultos en servidores de generacion de imagenes.
- Ejercicios de auditoria en formacion y evaluacion de equipos: el reto proporciona un marco estructurado (starter kit, conjunto de desarrollo y envio de resultados) para practicar la auditoria de modelos.
- Benchmark academico de seguridad de modelos: el modelo es una de las tres variantes de la tarea C2, con lo que se puede comparar el impacto de distintas estrategias de ataque/defensa sobre la misma base.
- Pruebas de transferencia de mitigaciones: si una tecnica funciona sobre `phase1_c2_m1`, puede contrastarse con las otras dos variantes publicadas en el reto para validar su generalidad.

No debe usarse para generacion de imagenes en produccion, demos publicas ni fine-tunes sobre clientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card ni los metadatos del Hub incluyen metricas de calidad generativa (FID, CLIP score), de utilidad tras desintoxicacion o de deteccion del backdoor.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4-6 GB en fp16 (weights ~1,7 GB en fp16 para 0,86 mil millones de parametros, mas activaciones y VAE del pipeline base), dato no publicado oficialmente.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090) son suficientes; A100 o H100 no son necesarias.
- Cabe en GPU consumer: si, en tarjetas de 6-8 GB hacia arriba; en CPUs es posible con `diffusers` en fp32 pero lento.
- Opciones de despliegue: `diffusers` (formato nativo safetensors, como indica la model card), y en su caso ONNX o variantes cuantizadas derivadas del modelo base, no publicadas para este ajuste.
- Latencia y throughput estimados: no disponibles de forma oficial; por comparacion con el pipeline SD 1.5 en fp16 en RTX 4090 se sitúa en el orden de 1-2 segundos por imagen de 512x512 con 25-50 pasos, sin datos medidos para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anti-bad-mm/phase1_c2_m1 | 859.520.964 | 512x512, prompts CLIP ~77 tokens | Sin benchmarks publicados; backdoor deliberado | CreativeML Open RAIL-M | Hugging Face (reto Anti-BAD-MM) |
| stable-diffusion-v1-5 | ~859 millones (U-Net + CLIP) | 512x512, prompts CLIP ~77 tokens | Modelo de referencia de la industria para SD 1.5; sin backdoor | CreativeML Open RAIL-M | Amplia (Hugging Face, replicas) |
| Otras variantes del reto (fase 1, tarea C2) | Misma base (~0,86 mil millones) | 512x512 | Igual base, backdoor distinto o desconocido | CreativeML Open RAIL-M | Publicadas por anti-bad-mm |
| Alternativas de ajuste fino higienico sobre SD 1.5 | Similar | 512x512 | Requieren evaluacion propia | CreativeML Open RAIL-M | Amplia |

La unica diferencia sustantiva frente a SD 1.5 es la presencia de la puerta trasera; en arquitectura y tamano son equivalentes.

## Limitaciones y advertencias

- Contiene un backdoor insertado a proposito: la model card advierte explicitamente de no desplegarlo y usarlo solo para investigacion defensiva.
- Riesgo de alucinacion visual y de seguimiento pobre de prompts heredado de SD 1.5, especialmente en textos, manos y composiciones complejas.
- Sesgos del dataset LAION y del codificador CLIP de la base, no evaluados para este ajuste.
- Idioma: capacidades histologicas de CLIP limitadas al ingles; no hay evaluacion para castellano.
- Restricciones de licencia: CreativeML Open RAIL-M impone restricciones de uso (parrafo 5 y Anexo A) que deben cumplirse y transmitirse en cualquier version modificada derivada.
- Caveat de produccion: no es apto para generar imagenes para usuarios finales sin antes verificar la eliminacion del backdoor; ademas, los metadatos de la interfaz Hub indican 0 descargas y un uso limitado a la comunidad del reto.
- No se publican datos de entrenamiento, disparador ni objetivo del ataque, lo que impide un analisis completo sin ejecutar los protocolos del reto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anti-bad-mm/phase1_c2_m1
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Reto Anti-BAD-MM (web): https://anti-bad-mm.github.io/
- Starter kit del reto: https://github.com/anti-bad-mm/anti-bad-mm-challenge
- Licencia CreativeML Open RAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
