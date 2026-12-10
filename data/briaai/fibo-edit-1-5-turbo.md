# briaai/Fibo-Edit-1.5-turbo

## Resumen

Fibo-Edit-1.5-turbo es un modelo de difusion para edicion de imagenes desarrollado por Bria AI, una empresa israeli especializada en modelos generativos visuales con licenciamiento comercial y entrenamiento sobre datos con derechos verificados. Se trata de un refinamiento por destilacion del modelo base Fibo-Edit-1.5-base, orientado a reducir el numero de pasos de inferencia manteniendo la fidelidad de edicion. El modelo resuelve tareas de edicion instruccional de imagen (image-to-image), inpainting y edicion con multiples referencias, es decir, permite modificar una imagen existente siguiendo instrucciones en lenguaje natural o combinando elementos de varias imagenes de referencia.

Tecnicamente es un modelo de difusion con arquitectura de transformer (probablemente DiT o variante similar, aunque la model card no detalla la arquitectura interna) con aproximadamente 8.280 millones de parametros en formato safetensors. El repositorio ocupa 42,1 GB, lo que sugiere pesos en precision alta (fp32 o bf16 con multiples componentes). Esta etiquetado con el pipeline `BriaFiboEditPipeline` de la libreria diffusers, lo que facilita su integracion en flujos de trabajo Python estandar.

Su relevancia actual radica en dos factores: por un lado, la licencia `bria-fibo-edit-1.5-turbo` esta disenada para uso comercial (aunque con condiciones especificas que deben revisarse), algo poco comun en modelos de edicion de imagen de alto rendimiento; por otro lado, la variante turbo reduce los pasos de muestreo, lo que disminuye la latencia en produccion. El acceso es restringido (gated), requiriendo aceptar terminos en Hugging Face antes de descargar los pesos. Solo soporta ingles como idioma de instruccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (detalle interno no disponible; pipeline `BriaFiboEditPipeline`) |
| Parametros totales | 8.285.836.848 (~8,29 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; no aplica contexto textual en tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones de la comunidad no confirmadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | `bria-fibo-edit-1.5-turbo` (licencia propia de Bria; acceso gated, requiere aceptacion de terminos) |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo de difusion compatible con diffusers y con un pipeline dedicado (`BriaFiboEditPipeline`). El dato de 8,29 mil millones de parametros y un repo de 42,1 GB es consistente con un backbone de difusion de gran tamano, probablemente con un text encoder y un VAE adicionales empaquetados en el repositorio. La variante "turbo" indica que fue sometida a un proceso de destilacion (distillation, segun los tags) a partir de `briaai/Fibo-Edit-1.5-base`, con el objetivo de reducir el numero de pasos de denoising necesarios para obtener una edicion de calidad.

Los tags del repositorio incluyen `image-to-image`, `image-editing`, `inpainting`, `multi-reference`, `art` y `distillation`. Esto sugiere que el entrenamiento cubre tareas de edicion instruccional, relleno de regiones enmascaradas y composicion a partir de multiples imagenes de referencia. No se especifica en la informacion proporcionada el numero de tokens o pares imagen-texto usados en el entrenamiento, ni si hubo etapas de RLHF o DPO (poco habituales en modelos de difusion, aunque existen variantes con preferencia humana). Tampoco se detalla la composicion del dataset mas alla de la mencion implicita a datos con licencia adecuada por parte de Bria.

## Capacidades

- Edicion de imagen guiada por instrucciones en lenguaje natural (image-to-image): transforma una imagen de entrada segun una descripcion textual.
- Inpainting: rellena regiones enmascaradas de una imagen de forma coherente con el contexto.
- Edicion con multiples referencias (multi-reference): combina elementos de varias imagenes de referencia en una composicion.
- Destilacion para inferencia rapida: la variante turbo reduce el numero de pasos de muestreo respecto al modelo base.
- Integracion con diffusers mediante `BriaFiboEditPipeline`.
- Soporte de instrucciones unicamente en ingles.
- No se documentan capacidades de tool calling, agentes, vision multimodal de entrada (mas alla de la propia imagen a editar) ni audio.

## Casos de uso

- Edicion de producto en e-commerce: sustituir fondos, cambiar colores o anadir elementos a fotografias de producto mediante instrucciones en ingles, aprovechando la fidelidad de edicion y la licencia comercial.
- Retoque fotografico asistido: eliminar objetos no deseados o rellenar zonas mediante inpainting sobre mascaras generadas por el usuario o por un modelo auxiliar de segmentacion.
- Creacion de variaciones de diseno grafico: a partir de una imagen de referencia, generar variantes manteniendo estilo y composicion, util en flujos de aprobacion creativa.
- Composicion multi-referencia para marketing: combinar un producto, un fondo y un modelo humano de imagenes separadas en una sola pieza visual para campanas.
- Prototipado rapido en estudios de diseno: iterar sobre bocetos o renders aplicando instrucciones de cambio de material, iluminacion o paleta sin rehacer la imagen desde cero.
- Generacion de assets para videojuegos o ilustracion: editar texturas o conceptos existentes con instrucciones para producir variantes coherentes con el estilo original.
- Automatizacion de pipelines de contenido: integrar el modelo en un servicio backend que reciba una imagen y una instruccion y devuelva la edicion, con la ventaja de la variante turbo para reducir latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 8,29 mil millones de parametros en bf16, los pesos ocupan aproximadamente 16,6 GB; sumando text encoder y VAE, el consumo en inferencia puede situarse en el rango de 20-24 GB en bf16. En fp32 superaria los 33 GB solo en pesos del backbone.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para produccion en bf16 con margen; RTX 6000 Ada (48 GB) como opcion de estacion de trabajo.
- GPU de consumo: una RTX 4090 (24 GB) podria ser suficiente en bf16 con optimizaciones (offload, atencion eficiente), aunque al limite; en GPUs de 16 GB seria necesario cuantizar o usar offload a CPU, con impacto en latencia.
- Opciones de despliegue: diffusers (pipeline nativo), con posibilidad de aceleracion mediante `torch.compile`, atencion SDPA o xformers. No se confirma soporte de vLLM (orientado a LLM) ni de llama.cpp/Ollama (orientados a LLM y algunos modelos de difusion en GGUF, no documentado aqui).
- Latencia y throughput: no disponibles en la informacion proporcionada; la variante turbo deberia reducir el numero de pasos respecto al base, pero no se especifican cifras.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de benchmarks ni comparativas con otros modelos de edicion de imagen (por ejemplo, InstructPix2Pix, FLUX.1 Kontext u otros), por lo que no es posible establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Solo soporta instrucciones en ingles; el rendimiento con otros idiomas no esta garantizado.
- Acceso restringido (gated): es necesario aceptar los terminos en Hugging Face antes de descargar los pesos, lo que puede anadir friccion en pipelines automatizados.
- Licencia propia `bria-fibo-edit-1.5-turbo`: aunque orientada a uso comercial, las condiciones concretas (atribucion, restricciones de uso, limites de volumen) deben revisarse antes de desplegar en produccion.
- Riesgo de alucinacion visual: como todo modelo generativo, puede introducir elementos no solicitados o alterar zonas no enmascaradas; se recomienda validacion humana en flujos criticos.
- Sesgos potenciales derivados de los datos de entrenamiento (no documentados en detalle): posibles sesgos demograficos, culturales o de estilo.
- No se documentan cuantizaciones oficiales; el uso de cuantizaciones de la comunidad puede degradar la calidad de edicion.
- Requisitos de VRAM elevados para un modelo de edicion, lo que limita su uso en GPUs de consumo sin optimizaciones.
- No se especifican limitaciones de resolucion de imagen ni de numero maximo de imagenes de referencia en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/briaai/Fibo-Edit-1.5-turbo
- Modelo base: https://huggingface.co/briaai/Fibo-Edit-1.5-base
- Paper referenciado en tags: arxiv:2511.06876
- Organizacion Bria AI en Hugging Face: https://huggingface.co/briaai
