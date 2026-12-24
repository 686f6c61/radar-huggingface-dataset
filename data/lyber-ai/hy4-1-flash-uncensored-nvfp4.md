# lyber-ai/Hy4.1-flash-UNCENSORED-NVFP4

## Resumen

Hy4.1-flash-UNCENSORED-NVFP4 es una variante cuantizada en NVFP4 (FP4 de NVIDIA, 8 bits comprimidos mediante compressed-tensors) del modelo multimodal tencent/Hy4.1-flash, publicada por el usuario lyber-ai y etiquetada como "uncensored". Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidad de vision orientada a tareas de razonamiento, generacion de codigo, tool calling y conversacion, distribuido en formato safetensors para transformers.

El modelo resuelve el problema de desplegar un modelo de gran tamano (repo de 227 GB) en infraestructura NVIDIA con soporte nativo para FP4, reduciendo el espacio de pesos y buscando aceleracion en GPU Blackwell. La variante "uncensored" indica que se ha retirado o debilitado la capa de rechazo del modelo base, orientandose a entornos controlados de investigacion.

Es relevante ahora porque combina cuantizacion NVFP4 con un modelo multimodal MoE y licencia propietaria de Tencent, con acceso restringido en Hugging Face. La ficha se redacta con la informacion publicada; el resto de datos tecnicos no disponible se marca como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), multimodal image-text-to-text |
| Parametros totales | no disponible (recuento sin verificar en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (8-bit, compressed-tensors) |
| Idiomas soportados | en, zh, es, fr, ja, ko, ru |
| Licencia | tencent-hy-license (other, acceso restringido/gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card identifica el modelo como un MoE multimodal (pipeline image-text-to-text) derivado de tencent/Hy4.1-flash, con soporte de razonamiento y tool calling. La cuantizacion NVFP4 se aplica sobre los pesos del modelo base mediante el formato compressed-tensors, orientado a GPU NVIDIA con soporte FP4. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

Tampoco se detalla en la informacion disponible la innovacion tecnica concreta de la cuantizacion (esquemas de escala por bloque, calibracion) ni el impacto medido de la perdida de precision respecto al modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y modo de pensamiento (reasoning), segun las etiquetas de la model card.
- Generacion de codigo.
- Vision: entrada de imagen y texto (image-text-to-text).
- Tool calling y function calling.
- Soporte multilingue en ingles, chino, espanol, frances, japones, coreano y ruso.
- Variante "uncensored" con menor tasa de rechazos en contenido sensible.
- Compatible con endpoints de transformers.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con vision para adjuntar capturas o documentos; el modelo atiende en siete idiomas y puede invocar herramientas de consulta de pedidos.
- Analisis de imagenes en entornos de investigacion sin restricciones de contenido: util para estudiar comportamiento de modelos cuantizados en FP4 sobre tareas de inspeccion visual.
- Generacion y asistencia de codigo: integracion en pipelines de desarrollo mediante tool calling y llamadas a funciones.
- Procesamiento documental multimodal: extraccion de informacion de imagenes y texto en idiomas como chino, japones o coreano.
- Agentes de investigacion con razonamiento multi-paso y modo "thinking" (etiquetas think en la model card).
- Despliegue en GPU Blackwell con infraestructura NVIDIA: aprovechamiento de NVFP4 para reducir huella de memoria frente al modelo base.
- Evaluacion comparativa de efectos de la cuantizacion FP4: comparar la variante cuantizada contra tencent/Hy4.1-flash en calidad de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el repo ocupa 227.0 GB en safetensors, por lo que el despliegue completo requiere hardware de datacenter de gran capacidad (no cabe en consumer GPU).
- GPU recomendadas: NVIDIA con soporte FP4 (Blackwell, por ejemplo B200/GB200) para aprovechar NVFP4; en GPUs anteriores la cuantizacion podria no ejecutarse de forma nativa.
- Consumer GPU: no recomendada; el tamano del repo impide su carga en GPU de consumo.
- Opciones de despliegue: transformers (biblioteca declarada) y endpoints compatibles; otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan confirmadas en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Acceso |
|---|---|---|---|---|---|
| Hy4.1-flash-UNCENSORED-NVFP4 (lyber-ai) | no disponible | no disponible | NVFP4 | tencent-hy-license | Gated |
| tencent/Hy4.1-flash (base) | no disponible | no disponible | no disponible | tencent-hy-license | Segun model card del base |

No disponible informacion sobre otros modelos comparables (mismo tamano o misma tarea) en la busqueda web disponible.

## Limitaciones y advertencias

- Etiqueta "uncensored": menor tasa de rechazo puede implicar mas comportamiento inapropiado o inseguro; uso recomendado solo en entornos controlados.
- Cuantizacion NVFP4: posible perdida de precision y degradacion en tareas de razonamiento o vision frente al modelo base, no cuantificada en la informacion disponible.
- Licencia tencent-hy-license (other) con acceso restringido: revisar condiciones antes de uso comercial.
- Riesgo de alucinacion inherente a modelos de lenguaje, no mitigado por la cuantizacion.
- No se dispone de informacion sobre longitud de contexto, sesgos conocidos ni evaluaciones de seguridad de esta variante.
- El recuento de parametros no esta verificado; no inferir tamano de pesos ni VRAM a partir de el.
- Idiomas: siete idiomas declarados; rendimiento especifico por idioma no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/lyber-ai/Hy4.1-flash-UNCENSORED-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash (referencia de licencia tencent-hy-license)
