# latentport/LPCompact-Muse-Glimmer-1.5-30B

## Resumen
LPCompact-Muse-Glimmer-1.5-30B es un selector de compactacion de memoria de atencion entrenado por LatentPort (Simon P. Villani) para el modelo base meta-models/Muse-Glimmer-1.5-30B. No es un modelo de lenguaje completo, sino un modulo auxiliar que puntua valores de las capas 3, 15 y 31 para decidir que posiciones del KV cache conviene retener en las 13 capas de atencion global, preservando las 39 ventanas deslizantes y la continuidad del reloj logico original.

El selector se expone mediante `state.compact()` en la libreria LatentPort 0.4.19 o superior y permite reducir el almacenamiento KV en torno a un 80% (incluyendo ventanas deslizantes) con una ratio por defecto de 8x, manteniendo la calidad de recuperacion en tareas sinteticas de contexto largo. Su relevancia actual radica en que aborda el cuello de botella de memoria en inferencia de contexto largo sin requerir reentrenar el modelo base.

El repositorio contiene unicamente los pesos del selector (`model.safetensors`) y `config.json`; los pesos del modelo base se distribuyen por separado. La licencia es Apache-2.0 para el selector y el codigo de LatentPort, mientras que el modelo base y las dependencias mantienen sus licencias originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Selector de compactacion de KV cache sobre transformer con atencion global y ventanas deslizantes (modelo base Muse-Glimmer-1.5-30B) |
| Parametros totales | 98,561 (metadatos del Hub; corresponde al selector, no al modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1,048,576 posiciones logicas (ventana nativa del modelo base) |
| Tipos de cuantizacion | BF16, NF4, GGUF INT4 Q4_K |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (selector y codigo LatentPort); modelo base con licencia upstream |
| Formato de pesos | safetensors (selector); modelo base en BF16, NF4 y GGUF |

## Arquitectura y entrenamiento
El selector opera sobre el estado de atencion del modelo base Muse-Glimmer-1.5-30B, que combina 13 capas de atencion global con 39 ventanas deslizantes. LPCompact puntua valores de las capas 3, 15 y 31 para estimar la utilidad de cada entrada historica del KV cache. La compactacion retiene posiciones seleccionadas en las capas globales, conserva intactas las ventanas deslizantes y continua desde el reloj logico original, de modo que el estado compactado admite append, save/load y fork.

El entrenamiento se realizo sobre el modelo base BF16 congelado, que aporto todas las caracteristicas y la supervision derivada de la atencion. Una fase de warm-up con etiquetas de registro uso 16 historias independientes de 16K y 256 actualizaciones AdamW. La fase de utilidad empleo 32 historias adicionales de 16K, 32K, 64K y 128K, con 32 preguntas de estudio disjuntas por historia y 1.024 actualizaciones. Las etiquetas estiman el cambio en la salida en espacio de valores de una cabeza cuando se elimina una entrada historica. El selector desplegado toma unicamente tensores de estado.

## Capacidades
- Compactacion de KV cache en contexto largo con ratio configurable (por defecto 8x; `ratio=4` retiene mas memoria).
- Preservacion de las primeras y ultimas 512 posiciones, con un suelo de 1.024 posiciones.
- Activacion normal a partir de 65.536 posiciones fisicas; las historias cortas no se modifican por defecto.
- Soporte de append, save/load y fork sobre el estado compactado.
- Compatibilidad con backends BF16, NF4 y GGUF INT4 Q4_K mediante LatentPort 0.4.19+ y llama.cpp b12977 para GGUF.
- Soporte de secuencia unica de texto.
- No cubre imagen, video, decodificacion especulativa ni transferencia de estados compactados entre puentes.

## Casos de uso
- Recuperacion en repositorios de codigo extensos: el selector mantiene las posiciones relevantes de las capas globales para localizar funciones en historiales de decenas de miles de tokens, con 32/32 aciertos en la tarea de lookup de funciones del repositorio.
- Seguimiento de decisiones en conversaciones largas: permite conservar la ultima decision tomada en un historial extenso (32/32 aciertos en la tarea "latest decision") reduciendo el KV cache un 80%.
- Consulta de registros estructurados: util para agentes que consultan tablas o registros dentro de contextos largos (32/32 aciertos en structured record lookup).
- Recuperacion de dos saltos en documentacion: aunque con perdida de 2 respuestas y ganancia de 4 en la evaluacion (22/32 frente a 20/32 con memoria completa), sirve para consultas multi-documento en pipelines de RAG de contexto largo.
- Despliegue en GPU con memoria limitada: al reducir el almacenamiento KV un 80%, permite servir contextos de 65K+ en una unica NVIDIA L40S con backends BF16, NF4 o GGUF INT4.
- Sesiones persistentes con fork: el soporte de save/load y fork del estado compactado facilita ramificar conversaciones o reanudar sesiones largas sin recalcular el prefill completo.
- Evaluacion de agentes multi-paso: la continuidad del reloj logico permite encadenar pasos de razonamiento sobre el estado compactado sin romper la coherencia temporal.

## Benchmarks y rendimiento
Evaluacion con Transformers 5.17.0 sobre ocho sondas por cada una de ocho historias independientes por longitud; una respuesta cuenta como correcta si todos los tokens greedy coinciden con la esperada, incluido el token de fin de turno.

| Tokens de historial | Memoria completa | Compactacion 8x | Respuestas de memoria completa retenidas |
| ---: | ---: | ---: | ---: |
| 65.536 | 57/64 | 57/64 | 56/57 |
| 131.072 | 59/64 | 61/64 | 58/59 |

| Tarea (ambas longitudes combinadas) | Memoria completa | Compactacion 8x | Perdidas tras compactar | Ganadas tras compactar |
| --- | ---: | ---: | ---: | ---: |
| Lookup de funcion en repositorio | 32/32 | 32/32 | 0 | 0 |
| Ultima decision | 32/32 | 32/32 | 0 | 0 |
| Lookup de registro estructurado | 32/32 | 32/32 | 0 | 0 |
| Lookup de documento en dos saltos | 20/32 | 22/32 | 2 | 4 |

Prueba separada con historial de 65.537 tokens, una pregunta por tarea en cada backend antes y despues de compactacion 8x, con guardado y recarga del estado compactado. Los seis registros de soporte quedaron fuera de los extremos protegidos. El almacenamiento KV total (incluidas ventanas deslizantes) bajo aproximadamente un 80% en cada backend, ejecutado en una NVIDIA L40S con LatentPort 0.4.19 y Transformers 5.26.0.

| Backend | Posiciones globales retenidas | Memoria completa | Memoria compactada restaurada |
| --- | ---: | ---: | ---: |
| BF16 | 8.192 | 4/4 | 4/4 |
| NF4 | 8.192 | 4/4 | 4/4 |
| GGUF INT4 Q4_K | 8.192 | 4/4 | 4/4 |

Los resultados provienen de una unica semilla de entrenamiento y de tareas sinteticas de recuperacion.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Muse-Glimmer-1.5-30B y del backend (BF16, NF4 o GGUF INT4 Q4_K). La compactacion reduce el KV cache total en torno a un 80%.
- GPU recomendadas: NVIDIA L40S validada en la evaluacion del autor; el modelo base de 30B en BF16 requiere GPU de centro de datos (A100, H100, L40S o similar).
- GPU de consumo: no se especifica compatibilidad; un modelo base de 30B en BF16 no cabe en GPUs de consumo tipicas, aunque NF4 o GGUF INT4 Q4_K reducen el requisito de memoria.
- Opciones de despliegue: LatentPort 0.4.19+ con Python 3.11+ y CUDA PyTorch; instalacion `latentport[muse]` para BF16 y GGUF, `latentport[muse-nf4]` para NF4; runtime llama.cpp b12977 para GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se han proporcionado datos de modelos comparables en la informacion disponible. El selector es especifico del modelo base meta-models/Muse-Glimmer-1.5-30B y no se documentan alternativas equivalentes de compactacion de KV cache en la model card.

## Limitaciones y advertencias
- La compactacion puede descartar evidencia util; en la tarea de lookup en dos saltos se perdieron 2 respuestas de 32.
- La ratio solicitada se aplica a las posiciones KV globales; las ventanas locales y los pesos base permanecen en memoria.
- Los resultados cubren recuperacion de texto sintetico con una unica semilla de entrenamiento; las respuestas exactas dependen del modelo base y del historial.
- La evaluacion no cubre imagen, video, decodificacion especulativa ni transferencia de estados compactados entre puentes.
- Soporta unicamente secuencia unica de texto.
- El selector y el codigo LatentPort son Apache-2.0, pero el modelo base y las dependencias de runtime conservan sus licencias upstream, que deben revisarse para uso comercial.
- El repositorio no incluye los pesos del modelo base; es necesario descargarlos por separado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/latentport/LPCompact-Muse-Glimmer-1.5-30B
- GitHub de LatentPort: https://github.com/LatentPort/latentport
- PyPI: https://pypi.org/project/latentport/
- Guia de instalacion: https://github.com/LatentPort/latentport/blob/main/docs/installation.md
- API: https://github.com/LatentPort/latentport/blob/main/docs/api.md
- Guia de compactacion (Muse-Glimmer-1.5-30B): https://github.com/LatentPort/latentport/blob/main/docs/compaction.md#muse-glimmer-15-30b
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF INT4 Q4_K del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/tree/916bf4e6737f6e99751310a7d4c569f21da516aa
- Perfil del autor: https://au.linkedin.com/in/simon-villani
