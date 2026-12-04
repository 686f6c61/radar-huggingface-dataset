# bartowski/kitaniai_Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

kitaniai_Qwen4-35B-A3B-Uncensored-GGUF es la cuantizacion en formato GGUF, realizada por bartowski, del modelo kitaniai/Qwen4-35B-A3B-Uncensored. Se trata de un ajuste fino con reduccion de rechazos (refusal-reduced, tambien etiquetado como abliterated) del modelo vision-lenguaje Qwen4-35B-A3B de Qwen, una arquitectura de mezcla de expertos (MoE) que conserva las capas de vision y de prediccion multi-token (MTP) del modelo original. El checkpoint fuente declara 57B parametros y un total real en safetensors de 56.376.690.560 parametros.

El modelo resuelve el caso de uso de conversacion multimodal (texto e imagen) sin las restricciones de rechazo tipicas de los modelos alineados, lo que lo hace relevante para investigadores que necesitan estudiar el comportamiento de modelos sin capas de rechazo, o para desarrolladores que quieren desplegar un VLM MoE de gran tamano en hardware de consumo mediante cuantizacion GGUF.

Esta ficha cubre especificamente la version cuantizada publicada por bartowski, que incluye desde bf16 completo (112,81 GB) hasta cuantizaciones de 3 bits, con fichero mmproj para el procesamiento de imagenes y soporte de decodificacion especulativa mediante MTP. La licencia declarada es Apache 2.0. No hay informacion publicada sobre idiomas soportados ni sobre resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capas de vision y prediccion multi-token (MTP); base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (57B segun la model card del checkpoint fuente) |
| Parametros activos | 3B (segun el sufijo A3B del nombre; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M, Q4_K_S, Q4_1, IQ4_NL, IQ4_XS, Q4_0, IQ3_M, Q3_K_L, Q3_K_M (y superiores de 3 bits en adelante segun el listado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con llama.cpp b12969, con imatrix); fichero mmproj separado para vision |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos con capacidad vision-lenguaje. El sufijo A3B indica 3B parametros activos por token sobre un total de 57B, lo que permite una inferencia relativamente economica en computo pese al tamano del checkpoint. El ajuste fino de kitaniai conserva las capas de vision y las capas de prediccion multi-token (MTP) del modelo original, lo que habilita decodificacion especulativa nativa en llama.cpp.

La model card del cuantizador no detalla el dataset de entrenamiento del ajuste fino, el numero de tokens utilizados, ni si se emplearon tecnicas de RLHF o DPO. La etiqueta "abliterated" sugiere una modificacion de direcciones de activacion para reducir el comportamiento de rechazo, pero no se aporta metodologia concreta. La cuantizacion se realizo con llama.cpp release b12969 usando imatrix (matriz de importancia) para preservar la calidad en bits bajos. No se dispone de informacion sobre composicion del dataset ni sobre innovaciones tecnicas adicionales mas alla del MTP y la vision.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagenes (image-text-to-text) mediante fichero mmproj; permite chatear sobre texto e imagenes.
- Capacidad de razonamiento y respuesta a instrucciones heredada del modelo base Qwen4.
- Decodificacion especulativa mediante capas MTP, que acelera la generacion en llama.cpp.
- Comportamiento con rechazos reducidos (refusal-reduced/abliterated), orientado a reducir negativas ante peticiones.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo permite estudiar como un VLM MoE se comporta cuando se reducen las capas de rechazo, comparando respuestas frente al Qwen4-35B-A3B original en tareas controladas.
- Despliegue local de un VLM de gran tamano: con la cuantizacion Q4_K_M (37,31 GB) se puede ejecutar un modelo de 57B en estaciones de trabajo con suficiente RAM/VRAM, usando llama.cpp u Ollama, para prototipos de vision-lenguaje sin depender de la nube.
- Analisis de imagenes en entornos con requisitos de privacidad: al ejecutarse localmente con el fichero mmproj, permite describir o extraer informacion de imagenes sin enviar datos a servicios externos.
- Generacion de contenido creativo sin filtros: util para escritura asistida, guiones o narrativa donde se necesita que el modelo no bloquee tematicas sensibles, con revision humana posterior.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece un amplio rango de cuantizaciones (de Q3 a Q8) que permite medir el impacto de la precision en calidad y velocidad sobre un mismo modelo.
- Chat multimodal en aplicaciones de escritorio: integrable en interfaces locales que combinen texto e imagen, aprovechando la decodificacion especulativa MTP para reducir latencia en hardware de consumo.
- Pruebas de robustez y red-teaming: sirve como sujeto de prueba para evaluar filtros de seguridad externos, ya que el modelo carece de rechazos internos fuertes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: bf16 112,81 GB; Q8_0 60,00 GB; Q6_K 53,34 GB; Q5_K_M 43,15 GB; Q4_K_M 37,31 GB; IQ4_XS 32,23 GB; Q3_K_M aproximadamente 30,54 GB (Q3_K_L).
- Para el fichero mmproj (vision) se requiere memoria adicional no cuantificada en la informacion disponible.
- GPU recomendadas: no disponible de forma explicita; por tamano, las cuantizaciones de 4 bits caben en configuraciones con 48 GB de VRAM (A6000, A100 80GB, H100) o en sistemas con RAM suficiente para offload parcial.
- En GPU de consumo: las cuantizaciones de 3-4 bits (32-37 GB) no caben completas en una RTX 4090 (24 GB) ni en una RTX 3090 (24 GB); requeririan offload a RAM del sistema o configuraciones multi-GPU. Las cuantizaciones mas bajas del listado siguen por encima de 24 GB.
- Opciones de despliegue: llama.cpp (release b12969 o superior), Ollama, y cualquier runtime compatible con GGUF e imatrix. vLLM y TGI no se mencionan en la informacion disponible para este formato.
- Latencia y throughput: no disponibles. La decodificacion especulativa MTP puede mejorar el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| kitaniai_Qwen4-35B-A3B-Uncensored-GGUF (este) | 57B totales / 3B activos | no disponible | Apache 2.0 | GGUF | VLM MoE abliterated, cuantizaciones de 3 a 8 bits |
| Qwen4-35B-A3B (base, Qwen) | 57B totales / 3B activos | no disponible | no disponible | safetensors | Modelo original alineado, sin reduccion de rechazos |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El ajuste "uncensored/abliterated" reduce los rechazos, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado; requiere filtros externos y supervision humana en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la falta de datos de benchmarks que permitan calibrar su fiabilidad.
- No hay informacion sobre sesgos conocidos ni sobre la composicion del dataset de ajuste fino.
- Idiomas soportados no disponibles; no se garantiza un rendimiento adecuado en castellano.
- Longitud de contexto no disponible; no se puede planificar el uso en tareas de contexto largo sin verificacion previa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el ajuste fino podrian tener condiciones adicionales no reflejadas en la model card; conviene verificar la licencia del modelo original de kitaniai y de Qwen.
- El repositorio ocupa 965 GB y las cuantizaciones de 4 bits superan los 24 GB, por lo que no cabe en GPUs de consumo sin offload.
- El prompt format no esta especificado en la model card del cuantizador; hay que consultar la pagina del modelo original.
- El modelo se publico en diciembre de 2026 con 0 descargas y 0 likes, por lo que no hay evidencia de uso en comunidad ni validacion externa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/kitaniai_Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base (ajuste fino): https://huggingface.co/kitaniai/Qwen4-35B-A3B-Uncensored
- llama.cpp release b12969: https://github.com/ggml-org/llama.cpp/releases/tag/b12969
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp/
- Cuantizacion recomendada Q4_K_M: https://huggingface.co/bartowski/kitaniai_Qwen4-35B-A3B-Uncensored-GGUF/blob/main/kitaniai_Qwen4-35B-A3B-Uncensored-Q4_K_M.gguf
