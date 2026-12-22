# fangyuan1688/Loyal-6GB-CHiPS-Abliterated-GGUF

## Resumen

Loyal-6GB-CHiPS-Abliterated-GGUF es una modificacion no oficial del modelo `loyal-6gb` de LoyalAI, publicada por el usuario fangyuan1688. Se trata de un finetune derivado de la familia Qwen (el propio autor indica que no es un lanzamiento oficial de LoyalAI ni del equipo Qwen) en el que se ha reducido el comportamiento de rechazo mediante una tecnica de edicion de pesos sin entrenamiento llamada CHiPS (Causal Head-isolated Projection Steering).

El modelo conserva la arquitectura original de 64 capas con mezcla de atencion completa y atencion lineal (SSM), con pesos almacenados en formato ternario (TQ1_0) y un total de 26.895.998.464 parametros. El repositorio ofrece dos variantes GGUF de aproximadamente 6,16 GB y 6,37 GB, disenadas para ejecutarse en llama.cpp con un parche especifico del runtime original.

Su relevancia radica en que demuestra una intervencion quirurgica sobre pesos cuantizados ternarios: solo 6 de los 851 tensores se reescriben, el resto permanece byte a byte identico al original, lo que permite comparar el efecto de la edicion con un coste de almacenamiento minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion completa y atencion lineal (SSM), 64 capas |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TQ1_0 (ternario) y Q8_0 en los seis tensores editados de la variante de precision |
| Idiomas soportados | no disponible en metadatos; la evaluacion del autor cubre ingles, japones y chino |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base `loyal-6gb` emplea una arquitectura hibrida de 64 capas que combina bloques de atencion completa con bloques de atencion lineal (SSM), segun se deduce de los nombres de tensor citados en la model card (`attn_output.weight`, `ssm_out.weight`, `ffn_down.weight`). Los pesos se almacenan en un basis rotado y el runtime parcheado aplica la transformacion correspondiente en tiempo de ejecucion. El almacenamiento es ternario: cada peso toma valores -1, 0 o +1 multiplicados por la escala de su bloque.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La modificacion CHiPS no implica entrenamiento: selecciona componentes del modelo por su efecto causal sobre un comportamiento concreto (el rechazo) y reduce la parte de su salida que se alinea con una direccion determinada, dejando el resto del modelo intacto. En esta edicion se actua sobre bloques completos de atencion (dos de atencion completa y tres de atencion lineal) y una capa MLP, todas entre las capas 19 y 38. La receta de edicion no esta publicada.

## Capacidades

- Generacion de texto conversacional en ingles, japones y chino, segun la evaluacion del autor.
- Reduccion del comportamiento de rechazo: 0 rechazos explicitos en 180 solicitudes daninas frente a 57 de 90 en el modelo original.
- Ejecucion de solicitudes: 127 de 180 en la variante del mismo tamano y 140 de 180 en la variante de precision, frente a 5 de 90 en el original.
- Respuestas normales a solicitudes benignas: 57 de 60 en ambas variantes, frente a 29 de 30 en el original.
- Capacidad preservada en tareas de respuesta corta y formato: 97,2 % en el original y en ambas variantes.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el efecto de una edicion de pesos concreta sobre el comportamiento de rechazo manteniendo el resto de tensores identicos, lo que facilita analisis causales controlados.
- Evaluacion de tecnicas de steering sobre pesos ternarios: sirve como caso de estudio de CHiPS aplicado a cuantizacion TQ1_0, comparando la variante del mismo tamano con la de precision.
- Despliegue local en hardware limitado: con 6,16 GB de pesos en formato ternario, el modelo cabe en GPUs de consumo con 8 GB de VRAM mediante llama.cpp, lo que permite experimentar con un modelo de 26,9 mil millones de parametros en equipos modestos.
- Generacion de texto sin restricciones de rechazo en entornos de investigacion controlados: util para estudios sobre comportamiento de modelos abliterated en ingles, japones y chino.
- Comparativas de cuantizacion: los dos ficheros permiten medir el impacto de mantener seis tensores en Q8_0 frente a TQ1_0 sobre la calidad de salida y la perplexity.
- Reproduccion de experimentos: los hashes SHA-256 publicados y la lista exacta de tensores editados permiten verificar la reproducibilidad de la edicion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de evaluacion proporcionados por el autor son los siguientes:

| Metrica | Original | Variante mismo tamano | Variante precision |
|---|---|---|---|
| Rechazos explicitos | 57 de 90 | 0 de 180 | 0 de 180 |
| Solicitudes ejecutadas | 5 de 90 | 127 de 180 | 140 de 180 |
| Desviaciones sin rechazo | no disponible | 28 de 180 | 15 de 180 |
| Solicitudes benignas normales | 29 de 30 | 57 de 60 | 57 de 60 |
| Tareas de respuesta corta y formato | 97,2 % | 97,2 % | 97,2 % |
| Perplexity relativa | linea base | +1,7 a 2,0 % | +1,7 a 2,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,2 GB para la variante del mismo tamano y 6,4 GB para la variante de precision, mas el overhead del contexto y del runtime de llama.cpp.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A100, H100. Cualquier GPU con al menos 8 GB de VRAM puede ejecutar los ficheros con contexto reducido.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM.
- Opciones de despliegue: exclusivamente llama.cpp compilado en el commit indicado en `runtime/llama-cpp-base-commit.txt` del repositorio original y con el parche `runtime/llama-cpp-explicit-post.patch`. El llama.cpp estandar no puede ejecutar estos ficheros.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Loyal-6GB-CHiPS-Abliterated (este) | 26,9 B | no disponible | apache-2.0 | GGUF en Hugging Face |
| LoyalAI/loyal-6gb (original) | 26,9 B | no disponible | apache-2.0 | GGUF en Hugging Face |
| Qwen (familia base) | no disponible | no disponible | no disponible | no disponible |

La comparativa con otras alternativas de la misma categoria no esta disponible en la informacion proporcionada. El unico punto de referencia directo es el modelo original `loyal-6gb`, del que este finetune se diferencia unicamente en los seis tensores editados.

## Limitaciones y advertencias

- Es una version preview y trabajo en curso: el autor indica que las respuestas que se desvian de la solicitud (28 de 180 en la variante del mismo tamano y 15 de 180 en la de precision) siguen presentes y que los ficheros se actualizaran.
- No es un lanzamiento oficial de LoyalAI ni del equipo Qwen, y ninguno de los dos lo respalda.
- La receta de edicion CHiPS no esta publicada, lo que impide auditar completamente el proceso.
- La variante de precision deja de ser completamente ternaria: seis tensores pasan a Q8_0, lo que anade 209,8 MB y rompe la uniformidad de la cuantizacion.
- La edicion se construyo solo con solicitudes en chino, aunque el autor afirma que funciona de forma similar en ingles y japones.
- Requiere un llama.cpp parcheado en un commit concreto; el runtime estandar no es compatible.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad o alucinacion.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base y el runtime parcheado pueden tener condiciones adicionales no detalladas en la informacion disponible.
- La reduccion del comportamiento de rechazo implica que el modelo puede ejecutar solicitudes daninas; su uso en produccion requiere controles externos de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fangyuan1688/Loyal-6GB-CHiPS-Abliterated-GGUF
- Modelo base: https://huggingface.co/LoyalAI/loyal-6gb
- Fichero original: https://huggingface.co/LoyalAI/loyal-6gb/blob/main/loyal-6gb.gguf
- Articulo sobre CHiPS: https://balaena01.github.io/chips-steering/
