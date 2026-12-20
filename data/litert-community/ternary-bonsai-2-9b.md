# litert-community/Ternary-Bonsai-2-9B

## Resumen

Ternary-Bonsai-2-9B es un modelo multimodal de tipo image-text-to-text (entrada de imagen y texto, salida de texto) desarrollado por Prism ML y empaquetado por litert-community para el runtime LiteRT-LM de Google. Deriva de Qwen3.5 y emplea pesos ternarios cuantizados a int2 con bloques de 128 pesos por escala, lo que reduce el peso del fichero a 4,30 GB para un modelo de 9.000 millones de parametros. El objetivo es la inferencia en el dispositivo (on-device), concretamente en la GPU de telefonos Android y en GPUs de Mac.

La relevancia de esta ficha radica en que demuestra que un modelo de 9B con vision puede ejecutarse en un movil de gama alta (validado en un Galaxy S26) con decodificacion codiciosa y sin modo de razonamiento, manteniendo una fidelidad alta frente a la referencia en float32. La distribucion se hace como un unico fichero `.litertlm` de 4,30 GB, exclusivo para backend GPU: los kernels de CPU de LiteRT-LM rechazan los pesos int2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM derivado de Qwen3.5 + encoder de vision), pesos ternarios int2 con block size 128 |
| Parametros totales | 9B (segun el nombre del modelo; no se detalla el desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 4.096 tokens en el fichero; los ejemplos usan 2.048 |
| Tipos de cuantizacion | int2 ternario con una escala por cada 128 pesos (blockwise); activaciones fp16 o fp32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`); modelo base en MLX 2-bit |

## Arquitectura y entrenamiento

El modelo es una adaptacion multimodal de Qwen3.5 con un encoder de vision acoplado, cuantizada de forma agresiva a pesos ternarios representados como int2 con cuantizacion por bloques de 128 elementos (una escala compartida por cada 128 pesos). Esta cuantizacion es la que permite comprimir un modelo de 9B a un fichero de 4,30 GB y ejecutarlo en memoria de GPU de movil. El modelo base declarado es `prism-ml/Ternary-Bonsai-2-9B-mlx-2bit`, y este repositorio es una conversion cuantizada del mismo para LiteRT-LM.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO. La model card tampoco documenta innovaciones de decodificacion especulativa ni atencion lineal. Si se detalla que el fichero admite activaciones en fp16 o fp32 y que el modo de razonamiento (etiquetas think) puede desactivarse tanto por `ThinkingConfig` como por la variable `enable_thinking` de la plantilla de chat.

## Capacidades

- Generacion de texto y respuesta a preguntas cortas en modo conversacional.
- Descripcion de imagenes y respuesta visual a preguntas (pipeline image-text-to-text).
- Conversaciones multi-turno con memoria de contexto dentro de la ventana de 2.048-4.096 tokens (en las pruebas recupero el nombre y la ciudad del usuario en el segundo turno).
- Modo de razonamiento opcional mediante etiquetas think, desactivable por configuracion.
- Ejecucion en GPU de Android (LiteRT-LM CLI) y en GPU de Mac (API Python de LiteRT-LM).
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Asistente visual en movil sin conexion: el modelo cabe en 4,30 GB y corre en la GPU de un Galaxy S26, por lo que permite describir fotos y responder preguntas sobre ellas sin enviar datos a la nube.
- Accesibilidad para personas con discapacidad visual: integrado en una app Android, puede narrar el contenido de una imagen capturada por la camara en una frase, como se comprobo con la descripcion de dos gatos en una manta rosa.
- Clasificacion y etiquetado rapido de imagenes en campo: preguntas cerradas del tipo "que objeto principal aparece" con decodificacion codiciosa (top-k 1) para obtener respuestas deterministas y de baja latencia.
- Prototipado de pipelines multimodal en local: la API Python de LiteRT-LM permite iterar en un Mac M4 Max con el mismo fichero que se desplegara en el telefono, reduciendo la brecha entre desarrollo y produccion.
- Chat conversacional breve en dispositivo: con contexto de 2.048 tokens y respuestas limitadas a 64-96 tokens, es adecuado para interacciones cortas de asistente personal que requieran recordar datos del usuario dentro de la sesion.
- Evaluacion de cuantizacion ternaria en investigacion: sirve como referencia practica para medir la perdida de calidad de int2 blockwise frente a float32 en tareas de vision-lenguaje, dado que la model card publica comparaciones cualitativas con la referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta comparaciones cualitativas frente a la referencia en float32 (7 de 8 respuestas identicas en Mac, 8 de 8 en Galaxy S26, descripciones de imagen con los mismos objetos principales).

## Requisitos de hardware

- VRAM estimada: el fichero ocupa 4,30 GB, por lo que se necesita al menos ese espacio en memoria de GPU, mas overhead de activaciones y KV cache (contexto de 2.048-4.096 tokens).
- GPU recomendadas: GPU de Galaxy S26 (SM-S942Q) validada con LiteRT-LM v0.20.2; GPU de Mac M4 Max validada con litert-lm 0.20.1 y litert-lm-api 0.21.0.
- GPU consumer: cabe en GPUs de movil de gama alta y en Apple Silicon; no se documenta compatibilidad con RTX 4090, A100 ni H100.
- Despliegue: exclusivamente LiteRT-LM con backend GPU (`litert-lm run ... --backend gpu` o API Python `lm.Engine(..., backend=lm.Backend.GPU(), vision_backend=lm.Backend.GPU())`). El backend CPU falla: XNNPACK devuelve `unsupported datatype (INT2)` en litert-lm 0.20.1 y `allow_blockwise was not true` en 0.21.0, terminando ambos con `Failed to allocate tensors`.
- Latencia y throughput: no disponibles; las pruebas usaron decodificacion codiciosa con tope de 64-96 tokens de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-9B (LiteRT-LM) | 9B | 4.096 | int2 ternario (block 128) | Apache 2.0 | Hugging Face, LiteRT-LM GPU |
| Ternary-Bonsai-2-9B-mlx-2bit | 9B | no disponible | 2-bit MLX | no disponible | Hugging Face (modelo base) |
| Qwen3.5 (modelo origen) | no disponible | no disponible | fp16/bf16 | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona en backend GPU: el backend CPU de LiteRT-LM rechaza los pesos int2 y falla con `Failed to allocate tensors`.
- En las ejecuciones fallidas por CPU el comando imprime `An error occurred` en stdout y sale con codigo 0, por lo que hay que comprobar el texto de la respuesta y no solo el codigo de salida.
- El contexto maximo del fichero es de 4.096 tokens; los ejemplos lo limitan a 2.048.
- Se recomienda un motor por conversacion; la model card advierte de problemas conocidos de runtime al reutilizar el motor entre conversaciones.
- En el chat de tres turnos en Galaxy S26, el tercer turno difirio de la referencia en float32.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion especificos; al ser un modelo cuantizado a int2, es esperable cierta degradacion frente a float32, aunque las pruebas cualitativas muestran alta fidelidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las condiciones de Prism ML no se detallan en la informacion disponible.
- El fichero publicado tiene una cabecera con el sha256 de la seccion de metadatos del LLM reescrito respecto a las ejecuciones originales; difiere solo en esos 64 caracteres.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Ternary-Bonsai-2-9B
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-mlx-2bit
- Organizacion LiteRT Community: https://huggingface.co/litert-community
