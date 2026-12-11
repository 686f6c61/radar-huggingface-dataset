# cbrigance/google-gemma-4-31B-it-heretic-v2

## Resumen

`cbrigance/google-gemma-4-31B-it-heretic-v2` es una variante "abliterated" (tambien etiquetada como "heretic") del modelo multimodal `google/gemma-4-31b-it` de Google DeepMind. El autor del ajuste es el usuario de Hugging Face cbrigance, que aplica tecnicas de abliteracion para eliminar o atenuar el comportamiento de rechazo (refusals) del modelo original, manteniendo el resto de capacidades intactas. El resultado es un modelo de 31.273.086.512 parametros (unos 31,27 B) con pesos en safetensors y un repositorio de 62,6 GB, lo que sugiere pesos en precision bf16/fp16.

El modelo hereda la arquitectura y las capacidades del Gemma 4 31B instruct original: procesamiento de imagen y texto (`image-text-to-text`), generacion de texto conversacional y soporte de etiquetas think para razonamiento. La intervencion "heretic" actua sobre las direcciones de activacion asociadas al rechazo, de modo que el modelo responde a peticiones que el original declinaria. Esto lo hace relevante para investigadores que estudian alineamiento, robustez y comportamiento de modelos, asi como para desarrolladores que necesitan un modelo sin filtros de rechazo en entornos controlados.

La ficha se basa exclusivamente en los metadatos publicos del repositorio. No hay model card detallada, resultados de benchmarks ni documentacion tecnica del proceso de abliteracion en la informacion disponible, por lo que muchos apartados se marcan como "no disponible". El acceso es restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Gemma 4; detalles especificos no disponibles |
| Parametros totales | 31.273.086.512 (aprox. 31,27 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no listadas en la informacion) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-4-31b-it |
| Tamano del repositorio | 62,6 GB |
| Acceso | restringido (gated) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un ajuste del Gemma 4 31B instruct de Google, por lo que conserva la arquitectura transformer multimodal del original, capaz de procesar entradas de imagen y texto. Los metadatos confirman la modalidad `image-text-to-text` y la etiqueta `gemma4`, pero no se detalla el numero de capas, dimensiones ocultas, mecanismo de atencion ni la ventana de contexto.

El entrenamiento especifico de esta variante consiste en una intervencion de abliteracion (etiquetas `abliterated` y `heretic`): se identifican direcciones en el espacio de activaciones asociadas a la negativa a responder y se proyectan fuera de los pesos, sin reentrenamiento supervisado completo ni RLHF adicional documentado. No se dispone de informacion sobre el dataset usado en el ajuste, el numero de tokens, la composicion de datos ni hiperparametros. Tampoco hay documentacion sobre posibles innovaciones tecnicas adicionales mas alla de la propia abliteracion.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del Gemma 4 31B instruct.
- Procesamiento de imagenes junto con texto (image-text-to-text): descripcion, respuesta a preguntas visuales y razonamiento sobre contenido grafico.
- Razonamiento con etiquetas think, segun el comportamiento del modelo base instruct.
- Reduccion o eliminacion del comportamiento de rechazo gracias a la abliteracion, lo que permite responder a peticiones que el original declinaria.
- Capacidades de codigo y matematicas presumiblemente heredadas del modelo base, aunque no hay evaluacion publicada en este repositorio.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun los metadatos (`en`).

## Casos de uso

- Investigacion sobre alineamiento y seguridad: comparar las respuestas del modelo abliterated con las del Gemma 4 31B original para estudiar como se distribuye la representacion del rechazo en el espacio de activaciones y que efectos colaterales tiene su eliminacion.
- Red teaming y evaluacion de robustez: usar el modelo como generador de respuestas sin filtro para construir conjuntos de datos adversarios y probar clasificadores de seguridad o sistemas de moderacion.
- Generacion de contenido creativo sin restricciones tematicas: escritura de ficcion, guiones o narrativa que aborde temas sensibles y que el modelo original rechazaria, en un entorno de uso controlado.
- Analisis de imagenes en pipelines de investigacion: al conservar la modalidad image-text-to-text, puede emplearse para describir o interpretar imagenes en tareas donde se necesita ausencia de filtros de contenido.
- Experimentos de destilacion y evaluacion comparativa: servir como referencia "sin alineamiento" frente a modelos alineados en estudios academicos sobre comportamiento de LLM.
- Prototipado de asistentes conversacionales en ingles para dominios donde el rechazo del modelo base resulta un obstaculo (por ejemplo, simulacion de escenarios clinicos o legales sensibles), siempre con supervision humana y dentro de un marco etico y legal adecuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31,27 B parametros, en bf16/fp16 se requieren aproximadamente 62 GB de VRAM solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, unos 32 GB; en 4 bits, unos 16-18 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: A100 80 GB, H100 80 GB o multi-GPU para precision completa; para cuantizacion 4-8 bits, RTX 4090 (24 GB), RTX 3090 (24 GB) o A6000 (48 GB).
- Compatibilidad con GPU de consumo: posible en RTX 4090/3090 solo con cuantizacion agresiva (4 bits) y sujeto a que existan pesos cuantizados, que no se listan en el repositorio.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion. El tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints de Hugging Face.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Acceso |
|---|---|---|---|---|---|
| cbrigance/google-gemma-4-31B-it-heretic-v2 | 31,27 B | no disponible | imagen + texto | apache-2.0 | gated |
| google/gemma-4-31b-it (base) | ~31 B | no disponible | imagen + texto | terminos Gemma (no confirmado en esta ficha) | gated |
| Otras variantes abliterated de Gemma | no disponible | no disponible | texto o multimodal | variable | variable |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada; solo se conoce con certeza el modelo base del que deriva.

## Limitaciones y advertencias

- La abliteracion elimina o reduce los rechazos, lo que implica un mayor riesgo de generar contenido danino, ofensivo o inseguro; no debe desplegarse en produccion abierta al publico sin moderacion externa.
- Riesgo de alucinacion inherente a los LLM, presumiblemente similar al del modelo base, aunque no hay evaluacion especifica.
- Idiomas: solo ingles segun los metadatos; el rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia apache-2.0 declarada en el repositorio, pero al derivar de Gemma conviene verificar que los terminos de uso del modelo base de Google sean compatibles con el uso comercial previsto.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- No hay model card detallada, benchmarks ni documentacion del proceso de abliteracion; la reproducibilidad y la calidad del ajuste no estan verificadas.
- El tag `not-for-all-audiences` indica contenido potencialmente inapropiado.
- Uso etico y legal: debe emplearse en entornos de investigacion controlados y cumpliendo la normativa aplicable.

## Enlaces

- Hugging Face: https://huggingface.co/cbrigance/google-gemma-4-31B-it-heretic-v2
- Modelo base: https://huggingface.co/google/gemma-4-31b-it
- Paper referenciado en los tags (arxiv:2406.11717): https://arxiv.org/abs/2406.11717
