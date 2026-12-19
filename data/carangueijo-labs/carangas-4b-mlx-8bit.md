# Carangueijo-Labs/Carangas-4B-MLX-8bit

## Resumen

Carangas-4B-MLX-8bit es una version cuantizada a 8 bits en formato MLX del modelo base Carangueijo-Labs/Carangas-4B, desarrollado por Carangueijo-Labs. Se distribuye como un checkpoint optimizado para ejecucion en Apple Silicon (M1, M2, M3 y M4) mediante la libreria mlx-lm, lo que permite desplegar un modelo de 4.000 millones de parametros en hardware de consumo de Apple sin necesidad de GPUs dedicadas.

El modelo esta orientado al idioma portugues de Brasil (etiquetas `portuguese`, `pt-br`, `brazil`) con soporte adicional de ingles, y se publica bajo licencia Apache-2.0. La arquitectura declarada en las etiquetas es `qwen3_5`, lo que sugiere una familia de transformers derivada de Qwen, aunque la model card no detalla la arquitectura interna ni los datos de entrenamiento. El repo ocupa 4,5 GB, coherente con una cuantizacion de 8 bits de un modelo de 4B parametros mas los ficheros de configuracion.

La relevancia actual radica en que ofrece una alternativa cuantizada lista para usar en entornos macOS con MLX, un ecosistema en crecimiento para inferencia local en Apple Silicon, manteniendo la licencia permisiva Apache-2.0 para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (segun etiquetas; sin detalle en la model card) |
| Parametros totales | 4B (indicado en el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | portugues (pt, pt-br), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La model card no proporciona informacion sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La etiqueta `qwen3_5` indica que el modelo base pertenece a una familia de transformers tipo Qwen 3.5, pero no se documenta el detalle de capas, atencion ni innovaciones tecnicas concretas.

El checkpoint es una cuantizacion a 8 bits del modelo Carangueijo-Labs/Carangas-4B generada para MLX. La model card menciona la existencia de un modo "thinking" configurable mediante `chat-template-config` con la clave `enable_thinking`, lo que indica que el modelo soporta etiquetas think en su plantilla de chat, aunque no se detalla su funcionamiento interno. Tampoco se documenta si el modelo base fue entrenado desde cero o afinado a partir de un modelo preexistente.

## Capacidades

- Generacion de texto en portugues de Brasil e ingles.
- Soporte de modo "thinking" configurable (etiquetas think) mediante la plantilla de chat de MLX.
- Ejecucion local en Apple Silicon mediante la libreria mlx-lm.
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni agentes en la informacion disponible.
- No se documenta soporte multilingue mas alla de portugues e ingles.

## Casos de uso

- Inferencia local en macOS: el modelo puede ejecutarse directamente en un Mac con chip M1, M2, M3 o M4 usando `mlx_lm.chat` o `mlx_lm.generate`, lo que permite prototipar aplicaciones de texto en portugues sin depender de la nube.
- Generacion de texto en portugues de Brasil para contenidos locales: al estar etiquetado como `pt-br` y `brazil`, es adecuado para tareas de redaccion y resumen en portugues brasileño en entornos de desarrollo locales.
- Prototipado de asistentes conversacionales: la plantilla de chat con opcion de desactivar el modo thinking permite controlar el comportamiento del modelo en conversaciones multi-turno, aunque no se documenta la longitud de contexto soportada.
- Evaluacion de modelos cuantizados en Apple Silicon: sirve como referencia para medir el rendimiento de un modelo 4B en 8 bits sobre MLX frente a otras cuantizaciones del mismo modelo base.
- Integracion en pipelines de desarrollo con licencia permisiva: al ser Apache-2.0, puede incorporarse en productos comerciales sin restricciones de copyleft, siempre que se respeten las condiciones de atribucion.
- Experimentacion academica con modelos en portugues: util para investigadores que necesiten un modelo ligero en portugues ejecutable en portatiles Apple sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo ocupa 4,5 GB, lo que da una referencia aproximada del espacio en disco necesario para los pesos en 8 bits.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) segun la model card; no se mencionan GPUs NVIDIA.
- Cabe en hardware de consumo Apple: si, en chips M1/M2/M3/M4 con memoria unificada suficiente para alojar los pesos de 4,5 GB mas el overhead de inferencia.
- Opciones de despliegue: mlx-lm (`mlx_lm.chat`, `mlx_lm.generate`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Carangas-4B-MLX-8bit | 4B (sin verificar) | no disponible | Apache-2.0 | MLX 8-bit (safetensors) | Hugging Face |
| Carangueijo-Labs/Carangas-4B | 4B (sin verificar) | no disponible | no disponible en la informacion | no disponible | Hugging Face (modelo base) |
| Alternativas Qwen 3.5 de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas de la misma categoria (mismo tamano o misma tarea) en parametros, contexto, rendimiento y disponibilidad.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma.
- El soporte linguistico se limita a portugues (pt, pt-br) e ingles; no se garantiza calidad en otros idiomas.
- La licencia Apache-2.0 permite uso comercial, pero exige mantener la atribucion y el aviso de licencia.
- El recuento de parametros no esta verificado; el tamano de 4B procede del nombre del modelo y no debe inferirse de el un consumo de VRAM concreto.
- La cuantizacion a 8 bits puede introducir degradacion de calidad respecto al modelo base, aunque no se documenta la magnitud.
- El checkpoint esta optimizado para MLX y Apple Silicon; no es directamente compatible con frameworks como vLLM, llama.cpp o TGI sin conversion.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no debe asumirse su disponibilidad en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Carangueijo-Labs/Carangas-4B-MLX-8bit
- Modelo base: https://huggingface.co/Carangueijo-Labs/Carangas-4B
