# AEUPH/jinxai-fmp4-bernini-char-368x640-nc5-ue-pro

## Resumen

`AEUPH/jinxai-fmp4-bernini-char-368x640-nc5-ue-pro` es un adaptador de pesos publicado en Hugging Face por el usuario AEUPH dentro de la familia de experimentos "jinxai". Segun la model card, se trata de un adaptador entrenado para una tarea de reemplazo de personaje ("Bernini Character Replace") sobre videos MP4 a resolucion nativa de 368x640, sin reescalado ni recorte. El repositorio no contiene pesos de un modelo base completo, sino ficheros de adaptadores de aproximadamente 16 MB.

El entrenamiento descrito se realizo sobre una NVIDIA A16 en Vultr, a partir de 5 videos MP4 (405 fotogramas decodificados) con la palabra clave `bernini_character_replace` en el nombre de fichero. La model card reporta una perdida de validacion que pasa de 0,003375 a 0,000005 (-99,87 %) con una similitud coseno de validacion de 1,00000, cifras que deben interpretarse con cautela dado el tamano extremadamente reducido del conjunto de datos.

El modelo es relevante unicamente como ejemplo de flujo de trabajo de ajuste fino de video a resolucion nativa y como artefacto experimental; no hay evidencia publicada de calidad generalizable, benchmarks ni documentacion sobre el modelo base sobre el que se aplican los adaptadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre un modelo base no identificado en la model card) |
| Parametros totales | no disponible (el repositorio pesa 0.0 GB; los ficheros de adaptador declarados son de 16,13 MB y 16,01 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona una variante FP16 del LoRA) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`adapter.nc5ue_pro.safetensors`, `tensorart_compatible_fp16_lora.safetensors`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni del adaptador. Los tags y el contenido indican que se trata de un adaptador de tipo LoRA (se menciona explicitamente un "Tensor.Art-Compatible FP16 LoRA") orientado a generacion o edicion de video, entrenado para la tarea de reemplazo de personaje. El entrenamiento se realizo en una NVIDIA A16 de Vultr usando 5 videos MP4 almacenados en la raiz `F:/` con la palabra clave `bernini_character_replace` en el nombre, a resolucion nativa 368x640, sin reescalado, sin recorte y sin limite de fotogramas (405 fotogramas decodificados en total).

La model card reporta una perdida de validacion en conjunto held-out que evoluciona de 0,003375 a 0,000005 (-99,87 %) con `val_cos=1.00000`. No se detallan hiperparametros, numero de pasos, funcion de perdida, composicion del dataset ni si hubo tecnicas de regularizacion. No se menciona RLHF, DPO ni ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion o edicion de video orientada a reemplazo de personaje, segun la denominacion de la tarea en la model card.
- Procesamiento a resolucion nativa 368x640 sin reescalado ni recorte ("zero resize, zero crop").
- Compatibilidad declarada con Tensor.Art mediante el fichero `tensorart_compatible_fp16_lora.safetensors`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes, razonamiento multi-paso ni multilingue.
- No se menciona modo de razonamiento ni etiquetas think.

## Casos de uso

- Reemplazo de personaje en clips de video cortos: el adaptador se aplicaria sobre un modelo base de video para sustituir la identidad de un personaje en secuencias de 368x640, aprovechando que el entrenamiento se hizo a esa resolucion nativa sin reescalado.
- Prototipado de pipelines de video a resolucion nativa: util para experimentar con flujos que evitan reescalado y recorte, manteniendo la geometria original del fotograma.
- Integracion en Tensor.Art: el fichero `tensorart_compatible_fp16_lora.safetensors` permite cargar el adaptador en esa plataforma para pruebas de inferencia sin infraestructura propia.
- Experimentacion academica o de investigacion sobre ajuste fino con datasets minimos: sirve como caso de estudio de sobreajuste con 5 videos y 405 fotogramas.
- Pruebas de concepto en el espacio "Live Studio" del autor (Space de Hugging Face) para evaluar el comportamiento del adaptador en un entorno interactivo.
- Evaluacion comparativa de adaptadores LoRA de video: el par de ficheros (NC5-UE-Pro y FP16 LoRA) permite comparar formatos de pesos en el mismo pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion held-out (0,003375 -> 0,000005, -99,87 %, `val_cos=1.00000`), sin comparacion frente a otros modelos ni conjunto de evaluacion independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo base sobre el que se aplique el adaptador, que no se identifica en la model card.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una NVIDIA A16 (Vultr), lo que sugiere que el adaptador se genero en hardware de gama profesional de entrada, pero no se especifica el hardware de inferencia.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama, TGI no aplican a un adaptador de video LoRA sin modelo base identificado). Se menciona compatibilidad con Tensor.Art y un Space de Hugging Face como estudio en vivo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria, y la model card no ofrece referencias a alternativas.

## Limitaciones y advertencias

- Dataset de entrenamiento extremadamente reducido (5 videos, 405 fotogramas): alta probabilidad de sobreajuste y escasa generalizacion a otros videos, personajes o resoluciones.
- La perdida de validacion cercana a cero y `val_cos=1.00000` son indicios compatibles con sobreajuste severo, no con calidad general.
- No se identifica el modelo base sobre el que se aplican los adaptadores, lo que impide reproducir la inferencia a partir de la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa de la comunidad.
- No hay informacion sobre sesgos, riesgo de alucinacion, limitaciones de idioma ni restricciones de uso comercial mas alla de la licencia apache-2.0 declarada.
- La licencia apache-2.0 se declara en la model card y en los metadatos, pero no se acompana de documentacion sobre derechos de los datos de entrenamiento (videos MP4 de origen no especificado).
- No se documentan limitaciones de contexto porque no hay contexto textual asociado.
- Fecha de creacion y actualizacion del repositorio en 2026-12-22, sin historial de versiones visible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AEUPH/jinxai-fmp4-bernini-char-368x640-nc5-ue-pro
- Space "Live Studio": https://huggingface.co/spaces/AEUPH/jinxai-wan-nc5-ue-pro-video-studio
