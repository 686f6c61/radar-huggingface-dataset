# bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF es una cuantizacion GGUF en formato IQ3_XXS (3,25 bits por peso) del modelo Qwen4-35B-A3B, un transformer de tipo MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, desarrollado originalmente por el equipo Qwen. Esta variante concreta la publica el usuario bleachht y parte de la version abliterated de SC117, que a su vez deriva de la cuantizacion GSQ-RCO de ISTA-DASLab. El resultado es un modelo sin censura (abliterated) y con un parche en el espacio de pesos orientado a mejorar la generacion en tailandes.

La innovacion principal de esta ficha es el uso de Wisp v3.3, una tecnica de parcheo de pesos que modifica unicamente el tensor `output.weight` para suprimir tokens de escrituras extranas (chino, vietnamita, malayo, cirilico) y artefactos de tokenizacion BPE que aparecen al generar en tailandes con el modelo base. El resto de los 910 tensores son identicos byte a byte a los de la cuantizacion original de SC117, lo que preserva el comportamiento del modelo salvo en la capa de salida.

El modelo es relevante porque demuestra que es posible ajustar el comportamiento linguistico de un modelo cuantizado a muy baja precision sin reentrenar ni recalcular toda la red, y porque ofrece vision multimodal (pipeline image-text-to-text) en un paquete de 16,6 GB que cabe en GPUs de consumo. Su licencia Apache 2.0 y su soporte de contexto de 256K lo hacen atractivo para despliegues en produccion con requisitos de privacidad o de idioma tailandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con atencion hibrida y capa de borrador MTP |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | 3.000 millones (aproximado, segun nombre del modelo) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | IQ3_XXS (3,25 bpw) en el cuerpo; Q8_0 en `output.weight`; tabla n-gram en Q8_0 |
| Idiomas soportados | Tailandes (th), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shard 1 de 2; shard 2 es la tabla n-gram, descargable por separado) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, disenado para equilibrar capacidad y coste de inferencia. Incorpora atencion hibrida, lo que reduce el tamano de la cache KV (unos 2,6 GiB a 256K de contexto en int8), y una capa de borrador MTP (multi-token prediction) que actua como decodificacion especulativa interna, con una tasa de aceptacion de borradores del 55-85 % segun el autor. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset en la informacion proporcionada.

La version aqui descrita aplica tres transformaciones en cadena: primero, la abliteracion de SC117 sobre los 78 escritores residuales de las capas 8 a 33 (abliteracion de rango 2), que reduce la tasa de rechazos al 5-10 % segun las pruebas del autor de esa receta; segundo, la cuantizacion GSQ-RCO IQ3_XXS de ISTA-DASLab, que segun sus propias mediciones alcanza el 100,2 % de la media de tareas del modelo BF16 con 3,25 bits por peso; y tercero, el parche Wisp v3.3, que entrena un detector Ridge de rango 3 con una mascara de 248.320 tokens y lo fusiona en `output.weight`, reescrito como Q8_0. El parche no toca el resto de tensores, y la similitud coseno media entre la cabeza Q6_K original y la Q8_0 usada como base es de 0,99982 (minimo 0,99941), lo que confirma que la diferencia es solo redondeo de cuantizacion.

## Capacidades

- Generacion de texto en tailandes, ingles y chino, con supresion de escrituras extranas no deseadas en la salida tailandesa gracias al parche Wisp.
- Razonamiento multi-paso con modo de pensamiento (etiquetas think), aunque el parche tambien corrige fugas de cadena de pensamiento no etiquetadas tras el cierre de dichas etiquetas.
- Capacidades de vision: el repositorio incluye el proyector multimodal `mmproj-OpenUncensored_Qwen4-35B-A3B-Uncensored-bf16.gguf`, por lo que acepta entrada image-text-to-text.
- Generacion de codigo y matematicas, heredada del modelo base Qwen4-35B-A3B.
- Soporte de tool calling y function calling (heredado del modelo base; no se detalla en la model card).
- Capacidades de agente y razonamiento multi-paso (heredadas del modelo base).
- Modelo sin censura (abliterated): no aplica rechazos por contenido, lo que permite generar respuestas que el modelo original declinaria.
- Decodificacion especulativa mediante capa MTP integrada en el propio archivo GGUF.

## Casos de uso

- Atencion al cliente en tailandes: el parche Wisp elimina las fugas de caracteres chinos y los artefactos BPE que el modelo base produce al responder en tailandes, lo que permite desplegar un chatbot multi-turno con 256K de contexto para historiales largos sin necesidad de postprocesado linguistico.
- Generacion de codigo en produccion: al conservar el soporte de tool calling y function calling del modelo base, puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar pruebas, con la ventaja de que el paquete IQ3_XXS de 16,6 GB cabe en una sola GPU de consumo.
- Procesamiento de documentos multimodal: con el proyector `mmproj` incluido, puede extraer texto de imagenes y responder preguntas sobre capturas, formularios o diagramas, util para digitalizacion de archivos en entornos con requisitos de privacidad (despliegue local, sin API externa).
- Analisis de contratos y textos legales en tailandes: el contexto de 256K permite cargar documentos completos y hacer preguntas de detalle sin truncar, y la supresion de escrituras extranas evita contaminacion en las citas textuales.
- Generacion de contenido sin restricciones: al ser un modelo abliterated, es adecuado para investigacion sobre seguridad, red teaming y evaluacion de sesgos, donde se necesita un modelo que no rechace peticiones por politica de contenido.
- Asistente de desarrollo para comunidades tailandesas: puede generar documentacion tecnica, comentarios de codigo y respuestas de foro en tailandes con calidad linguistica corregida, y alternar a ingles o chino cuando el contexto lo requiera.
- Inferencia de alto rendimiento en hardware modesto: con la configuracion recomendada por el autor (Strata, `--pool-workers 4`, `--vram-reserve-mib 960`, `--kv int8`), alcanza unos 165-170 tok/s en decodificacion, lo que lo hace viable para servicios interactivos en una estacion de trabajo con GPU parcial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta dos datos de rendimiento: que la cuantizacion GSQ-RCO IQ3_XXS de ISTA-DASLab alcanza el 100,2 % de la media de tareas del modelo BF16 a 3,25 bits por peso, y que esta build concreta corre a unos 165-170 tok/s en decodificacion con la configuracion de Strata descrita. No se aportan cifras de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales.

## Requisitos de hardware

- VRAM estimada: el shard 1 ocupa 15,66 GB en disco, pero al ser un MoE con solo 3.000 millones de parametros activos, es posible mantener parte de los expertos en RAM del sistema y solo una fraccion en VRAM. El autor menciona escenarios donde la GPU contiene solo parte de los expertos.
- Memoria del sistema: la tabla n-gram (shard 2) ocupa 21,76 GB y reside siempre en RAM del sistema, nunca en VRAM, por lo que se recomienda un equipo con al menos 32 GB de RAM.
- GPUs recomendadas: no se especifican modelos concretos en la informacion disponible. Por el tamano del archivo y el uso de cuantizacion IQ3_XXS, es plausible en GPUs de consumo con 16-24 GB de VRAM (RTX 4090, RTX 4080, etc.), aunque el autor no lo confirma.
- Cache KV: aproximadamente 2,6 GiB a 256K de contexto en int8 con atencion hibrida, segun la model card.
- Opciones de despliegue: el autor prueba y recomienda Strata (version 0.2.29 con Control 0.1.78 y motor Qwen4 0.1.77 en CUDA). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible; dado el formato GGUF, llama.cpp seria teoricamente compatible, pero no se confirma.
- Latencia y throughput: unos 165-170 tok/s en decodificacion con `--pool-workers 4`; el autor senala que `fp8` para KV resulta un 25 % mas lento en prefill sin ganancia en decodificacion, por lo que recomienda `int8`.
- Ajustes criticos: `--vram-reserve-mib 960` para evitar que Windows mueva memoria GPU a RAM y la decodificacion caiga a unos pocos tok/s; `"drafting": "mtp"` para activar la capa de borrador; el motor Qwen4 rechaza `--threads`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF | 35B totales / 3B activos | 256K | IQ3_XXS (3,25 bpw) | Apache 2.0 | Parche tailandes Wisp, vision incluida, 16,6 GB |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B totales / 3B activos | 256K (heredado) | IQ3_XXS | Apache 2.0 (heredada) | Version abliterated sin parche tailandes |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | 256K (heredado) | IQ3_XXS | Apache 2.0 (heredada) | Cuantizacion original, sin abliteracion ni parche |
| bleachht/OpenUncensored-Qwen4-35B-A3B-Uncensored-TH-Wisp-GGUF | 35B totales / 3B activos | 256K (heredado) | Q5_K_M (43 GB) | Apache 2.0 (heredada) | Hermano mayor de esta build, misma receta Wisp, mayor precision |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, cuantizacion y licencia.

## Limitaciones y advertencias

- La abliteracion reduce los rechazos pero no los elimina por completo: SC117 reporta un 5-10 % de rechazos en su receta, y esta build no se ha vuelto a evaluar en ese aspecto.
- El parche Wisp puede suprimir terminos extranjeros legitimos en contextos no delimitados; el autor indica que respeta terminos dentro de parentesis, comillas, tablas y bloques de codigo, pero no hay garantia absoluta.
- El modelo esta optimizado para tailandes; su comportamiento en otros idiomas distintos de th, en y zh no esta documentado.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion ni por el parche.
- La cuantizacion IQ3_XXS introduce perdida de precision respecto al BF16; aunque ISTA reporta un 100,2 % de la media de tareas, esto es un promedio y puede haber tareas individuales degradadas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 puede tener terminos adicionales que no se detallan en la informacion disponible.
- El shard 2 (tabla n-gram) no esta incluido en el repositorio y debe descargarse por separado desde ISTA-DASLab; sin el, el modelo no funciona segun lo descrito.
- El autor advierte que instalar dos builds personalizadas del mismo quant en Strata provoca colision de rutas, lo que puede sobrescribir configuraciones.
- El modelo se creo en diciembre de 2026 y no tiene descargas ni likes, por lo que no hay evidencia de uso en produccion ni validacion independiente.
- El contenido generado por un modelo sin censura puede ser inapropiado, ofensivo o legalmente problematico; se recomienda filtrado posterior en despliegues publicos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF
- Modelo base abliterated (SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Cuantizacion original (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermano mayor Q5_K_M: https://huggingface.co/bleachht/OpenUncensored-Qwen4-35B-A3B-Uncensored-TH-Wisp-GGUF
- Repositorio de Wisp: https://github.com/centillex-labs/wisp
