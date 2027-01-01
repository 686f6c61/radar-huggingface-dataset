# hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit es una cuantizacion en 2 bits en formato MLX del modelo Mistral NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario hletrd. Se trata de una variante "uncensored" (etiquetada tambien como abliterated), es decir, un fine-tune o intervencion sobre los pesos del modelo base orientada a eliminar los mecanismos de rechazo del modelo original. Por el nombre se deduce una arquitectura Mixture-of-Experts con aproximadamente 95B de parametros totales y unos 7B activos por token, aunque el recuento de parametros del repositorio no esta verificado.

El modelo esta distribuido en la libreria MLX (formato nativo de inferencia para Apple Silicon), con pesos en safetensors cuantizados a 2 bits. El pipeline declarado es image-text-to-text, lo que indica que el modelo base incorpora capacidades de vision o multimodalidad. La licencia es la mistral-5-ecosystem-open-weight-license, y el acceso esta restringido: es necesario aceptar las condiciones en Hugging Face antes de descargar. El repositorio ocupa 32.5 GB y tiene un uso muy bajo (85 descargas, 0 likes), lo que sugiere un proyecto reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida por el nombre A7B; no confirmada en la info) |
| Parametros totales | ~95B (segun el nombre del repo; no verificado) |
| Parametros activos | ~7B (segun el nombre del repo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit (MLX) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors, formato MLX |

## Arquitectura y entrenamiento

No disponible. La informacion proporcionada no detalla la arquitectura subyacente ni los datos de entrenamiento del modelo base Mistral NemoChonk-Nano-95B-A7B-Preview. Por la convencion de nombres se presume una arquitectura Mixture-of-Experts con ~95B de parametros totales y ~7B activos por token, pero no hay datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF/DPO.

La cuantizacion a 2 bits en formato MLX realizada por hletrd, junto con la etiqueta "uncensored/abliterated", indica que el proceso de publicacion incluyo la cuantizacion agresiva de pesos y una modificacion de los pesos para reducir rechazos. No se dispone de informacion sobre tecnicas especificas (decodificacion especulativa, attention lineal, etc.).

## Capacidades

- Generacion de texto y, segun el pipeline image-text-to-text, capacidad de procesar imagenes junto con texto.
- Razonamiento y generacion de codigo (inferido del modelo base; no confirmado).
- Multimodalidad limitada al pipeline declarado (vision de entrada con salida de texto).
- Capacidades multilingues: no disponible.
- No se dispone de informacion sobre tool calling, function calling ni comportamiento agentico.
- El ajuste "uncensored" indica una reduccion en la tasa de rechazo de peticiones.

## Casos de uso

- Inferencia local en Apple Silicon: al estar en formato MLX 2 bits, el modelo se orienta a ejecucion en equipos Mac con memoria unificada, aprovechando la cuantizacion agresiva para reducir la huella de memoria frente al modelo completo.
- Investigacion sobre alineacion y seguridad: el modelo "abliterated" es util como objeto de estudio para comparar el comportamiento del modelo base frente a su variante sin censura en tareas de evaluacion de rechazos.
- Prototipos de aplicaciones multimodales en local: la combinacion de vision y texto permite experimentar con tareas de descripcion de imagenes o QA visual sin depender de APIs.
- Experimentacion con cuantizacion extrema: util para medir el impacto de 2 bits sobre la calidad de un modelo MoE grande y documentar perdidas de rendimiento.
- Evaluacion de despliegue en hardware de consumo: permite probar modelos de gama alta en memoria unificada de Mac para validar viabilidad antes de invertir en GPU dedicada.
- Generacion creativa sin filtros en entornos controlados: escenarios de escritura o analisis donde los rechazos del modelo alineado son un obstaculo, siempre bajo responsabilidad del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Repositorio de 32.5 GB en disco para los pesos cuantizados a 2 bits (no inferir VRAM de este dato).
- Orientado a Apple Silicon con MLX; requiere un Mac con suficiente memoria unificada. No se especifica la cantidad minima.
- No cabe en GPUs consumer convencionales sin confirmar, dado el desconocimiento de la huella real en memoria.
- Opciones de despliegue: libreria MLX (formato nativo). No consta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit | ~95B (no verificado) | no disponible | mistral-5-ecosystem-open-weight-license | Gated en HF |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | ~95B (no verificado) | no disponible | mistral-5-ecosystem-open-weight-license | Base original |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la descarga automatica y requiere gestion de credenciales.
- Licencia "other" con nombre mistral-5-ecosystem-open-weight-license: es necesario revisar los terminos para uso comercial, que pueden imponer restricciones.
- Variante "uncensored/abliterated": puede producir contenido que otros modelos rechazan, con los riesgos de seguridad y reputacion asociados en produccion.
- Cuantizacion a 2 bits: perdida de calidad esperable respecto al modelo base; el impacto real no esta cuantificado en la informacion.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Idiomas y longitud de contexto no disponibles.
- Uso muy bajo (85 descargas, 0 likes): comunidad minima, escaso soporte y validacion.
- Tamano de pesos no verificado: el recuento de parametros del repo no es fiable para estimar VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
