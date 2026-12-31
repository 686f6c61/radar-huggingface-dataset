# hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit

## Resumen

hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen/Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) de 35.000 millones de parametros totales con aproximadamente 3.000 millones de parametros activos por token, segun indica el propio identificador del modelo. La ficha corresponde a una version "uncensored" y "abliterated", es decir, con las capas de rechazo eliminadas o atenuadas mediante tecnicas de abliteration, y se distribuye como artefacto listo para ejecutar en Apple Silicon con la libreria `mlx` de Apple.

El modelo base pertenece a la familia Qwen4 de Alibaba y se publica bajo licencia Apache 2.0. Esta variante concreta la mantiene el usuario hletrd y acumula 5.026 descargas y 3 likes desde su creacion el 4 de diciembre de 2026. Su relevancia practica reside en que ofrece un MoE grande con activacion dispersa en un formato cuantizado a 8 bits, lo que reduce los requisitos de memoria frente a los pesos en bf16 y permite inferencia local en ordenadores con memoria unificada de Apple.

El acceso al repositorio es restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo. Segun los metadatos disponibles, el unico modelo base referenciado es Qwen/Qwen4-35B-A3B sobre el que se ha aplicado la cuantizacion MLX de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`) |
| Parametros totales | 35B (segun el identificador del modelo) |
| Parametros activos | A3B, ~3B por token (segun el identificador del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, formato MLX (`quantized`, `8-bit`) |
| Idiomas soportados | no disponible (campo de idiomas vacio en Hugging Face) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`mlx`, `safetensors`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen4-35B-A3B: un transformer de mezcla de expertos con 35B parametros totales y unos 3B activos por token. El formato de pesos de esta variante es safetensors cuantizado a 8 bits segun el protocolo de MLX, que aplica cuantizacion de peso y activacion con grupos de escala; el repositorio ocupa 60,3 GB, lo que hay que interpretar con cautela porque incluye pesos de 8 bits y posibles ficheros auxiliares, y no se debe usar para inferir el tamano real del modelo.

No se dispone de detalles sobre la composicion del dataset del modelo base, numero de tokens de entrenamiento, fases de RLHF/DPO ni hiperparametros de entrenamiento en la informacion proporcionada. Tampoco hay informacion sobre el procedimiento concreto de abliteration aplicado (direccion, capas, fuerza) mas alla de los tags `uncensored` y `abliterated`. No se debe asumir que esta variante haya sido reentrenada: los metadatos describen una cuantizacion del modelo base con modificacion de pesos adversariales o de rechazo.

## Capacidades

- Generacion de texto y conversacion multi-turno (`text-generation`, `conversational`).
- Razonamiento y ejecucion de tareas de lenguaje general, heredadas del modelo base Qwen4.
- Modo de razonamiento explicito o etiquetas think si el modelo base lo soporta (no confirmado en esta variante).
- Uso en aplicaciones sensibles a rechazo de contenido: la etiqueta `uncensored` / `abliterated` indica que se ha reducido la tendencia a negarse a responder peticiones que el modelo base rechazaria.
- Ejecucion local en Apple Silicon mediante la libreria `mlx` de Apple, con aceleracion por GPU Metal y memoria unificada.
- Capacidades multilingues: no disponibles en los metadatos; no se puede confirmar que el modelo soporte castellano, chino u otros idiomas sin consultar la model card del modelo base.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision, audio o capacidades multimodales: no disponible; las etiquetas no mencionan modalidates distintas de texto.

## Casos de uso

- Inferencia local en Mac: cargar el modelo con `mlx-lm` en un Mac con memoria unificada suficiente (p. ej. 64 GB o mas para 8 bits) y ejecutar generacion de texto o un chat personal sin depender de la nube. El formato MLX y la cuantizacion a 8 bits estan pensados exactamente para este escenario.
- Investigacion academica sobre abliteration: comparar respuestas de esta variante con las del Qwen/Qwen4-35B-A3B original en prompts de seguridad, para medir que tipo de contenidos se dejan de rechazar y cuanta coherencia se pierde tras la modificacion.
- Prototipado de asistentes conversacionales con menos restricciones: entornos donde el rechazo del modelo base resulta un obstaculo (por ejemplo, analisis de ficcion violenta, red-team interno o generacion de dialogos en videojuegos), siempre con un filtro de contenido aguas arriba.
- Generacion de texto creativo y roleplay: el tag `conversational` y la ausencia de rechazo permiten mantener personajes o tramas mas agresivas sin que el modelo derive en disclaimers, lo que encaja con guiones, narrativa o juegos de rol.
- Evaluacion de rendimiento de MoE en Apple Silicon: medir tokens por segundo y latencia de un MoE de 35B-A3B en MLX con 8 bits, sirviendo como referencia en estudios de memora unificada frente a bf16.
- Recopilacion de datos sinteticos: generar corpus amplios y sin sesgo de negativa para entrenar o ajustar modelos pequenos, si se acepta el riesgo de contaminacion de seguridad.
- Despliegue de servidor local: exponer el modelo con el servidor HTTP de `mlx-lm` en una red interna para uso de grupo, aprovechando la licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: no se dispone de medida oficial. Con cuantizacion de 8 bits, un MoE de 35B parametros totales suele necesitar del orden de 35-45 GB de memoria solo para pesos, mas KV cache y overhead; el repositorio ocupa 60,3 GB, por lo que hay que reservar margen adicional. La cifra exacta no se puede confirmar con los metadatos.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (Mac Studio M2 Ultra/M3 Ultra, MacBook Pro M3 Max con 64/128 GB) es el escenario natural para MLX. En GPUs NVIDIA, AMD o Intel no se usa directamente MLX: habria que buscar una version GGUF o el modelo base en formato safetensors de Hugging Face y ejecutarlo con vLLM, TGI o llama.cpp.
- Cabe en GPU de consumo: no en tarjetas con 16-24 GB de VRAM (RTX 4090, RTX 5090) por el tamano total del modelo; si existe una version cuantizada a 4 bits podria acercarse al rango de 24-32 GB, no confirmado para esta variante.
- Opciones de despliegue: `mlx-lm` (libreria principal), `mlx_lm.server` para API HTTP, converters de `mlx` para otros frameworks; no hay versiones GGUF o vLLM de esta variante en la informacion disponible, pero el modelo base Qwen/Qwen4-35B-A3B podria usarse con esas herramientas si tiene pesos safetensors publicados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit | 35B totales / ~3B activos | no disponible | Apache 2.0 | MLX safetensors 8 bits | Gated en HF, 5.026 descargas |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo base original |
| Otras variantes cuantizadas de Qwen4-35B-A3B (GGUF, AWQ, 4 bits) | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF/AWQ/safetensors | No disponible en la busqueda para esta ficha |
| Mixtral 8x7B (referencia historica de MoE abierto) | 46,7B totales / ~12,9B activos | 32.768 | Apache 2.0 | safetensors/GGUF | Publico en HF |

No se han proporcionado datos de rendimiento en benchmarks de esta variante, por lo que la comparacion se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Modelo uncensored / abliterated: se han atenuado o eliminado los mecanismos de rechazo, por lo que puede generar contenido danino, ilegal, violento o sexual sin advertencia. No es apto para usuarios finales ni para productos orientados al publico sin filtros propios.
- La abliteration suele degradar capacidades de razonamiento, coherencia en tareas complejas y adherencia a instrucciones; no hay benchmarks que cuantifiquen esa perdida.
- Riesgo de alucinacion: no disponible informacion concreta, pero corresponde a un modelo de lenguaje de uso general.
- Longitud de contexto e idiomas soportados no disponibles; hay que consultar la model card de Qwen/Qwen4-35B-A3B para confirmarlos.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero el distribuidor puede imponer condiciones adicionales; el repositorio es gated y requiere aceptar su aceptacion.
- Formato MLX: solo se ejecuta de forma directa en Apple Silicon con la libreria `mlx`; en Linux/NVIDIA/Windows no es plug and play.
- El tamano del repositorio (60,3 GB) y la cuantizacion a 8 bits requieren una maquina de gama alta en memoria; no cabe en portatiles con 16-32 GB.
- El recuento de parametros no esta verificado en la ficha de Hugging Face (aviso "Alcance del recuento de parametros sin verificar"); los 35B / 3B activos se toman del identificador del modelo, no de una medicion independiente.
- No hay datos publicados de evaluacion, por lo que no se puede verificar su rendimiento frente al modelo base ni frente a otras variantes.
- Riesgo de uso indebido: la falta de rechazo puede llevar a incumplimiento de politicas de contenido de terceros, prohibiciones legales locales o vulneracion de terminos de servicio de plataformas.
- No confirmado que soporte tool calling, agentes o razonamiento multi-paso, capacidades habituales en modelos Qwen mas recientes pero no documentadas en esta variante.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Libreria MLX (Apple): https://github.com/ml-explore/mlx
- Libreria mlx-lm de Apple: https://github.com/ml-explore/mlx-lm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper/tarjeta tecnica del modelo Qwen4: no disponible en la informacion proporcionada.
- Blog o demo oficial de esta variante: no disponible.
