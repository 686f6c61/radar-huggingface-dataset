# banyohavlusu23/Nanbeige4.3-3B-MLX-5bit

## Resumen

Nanbeige4.3-3B-MLX-5bit es una cuantizacion de 5 bits del modelo Nanbeige4.3-3B, publicada por el usuario banyohavlusu23. El modelo original lo desarrolla el equipo de Nanbeige (AI9Stars), y esta version concreta esta pensada para su ejecucion en Apple Silicon mediante la libreria MLX de Apple. El objetivo es ofrecer una version compacta del modelo base que quepa comodamente en la memoria unificada de un Mac con chip de la serie M.

El modelo base es un transformer de aproximadamente 3.000 millones de parametros (el checkpoint cuantizado declara 4.169.800.704 parametros en safetensors, cifra que incluye los tensores cuantizados y sus escalas). Esta orientado a generacion de texto y conversacion, con soporte de ingles y chino, y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha es practica: permite ejecutar un LLM de ~3B en local en hardware Apple sin GPU dedicada, usando cuantizacion de 5 bits con group size 64. El repositorio ocupa 2,9 GB, lo que lo hace manejable en portatiles y equipos de sobremesa con memoria unificada moderada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Nanbeige4.3-3B); pesos en formato MLX con custom_code |
| Parametros totales | 4.169.800.704 (segun safetensors del checkpoint cuantizado); modelo base de ~3B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 5-bit MLX, group size 64 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), requiere custom_code |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer decoder-only orientado a generacion de texto y conversacion. Esta version es una cuantizacion de 5 bits realizada con MLX (group size 64), que reduce el peso del checkpoint hasta unos 2,9 GB y permite la inferencia en Apple Silicon aprovechando la memoria unificada. El repositorio incluye codigo personalizado (custom_code), por lo que la carga exige la libreria mlx-lm.

No se dispone, en la informacion proporcionada, de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base uso RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas especificas del modelo base en esta fuente. Cualquier afirmacion sobre el proceso de entrenamiento del modelo original debe consultarse en la model card de Nanbeige/Nanbeige4.3-3B.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento general y respuesta a instrucciones, segun el comportamiento esperado del modelo base.
- Generacion de codigo basica (el ejemplo de la model card es una implementacion de quicksort en Python).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a en y zh segun los metadatos; no se declaran otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac: ejecutar el modelo con mlx_lm.generate para autocompletar funciones, explicar fragmentos de codigo o generar pruebas unitarias sencillas, aprovechando que cabe en memoria unificada de un portatil Apple.
- Prototipado rapido de chatbots en ingles o chino: usar el modelo como backend de conversacion en demos y pruebas de concepto sin depender de APIs en la nube, gracias a su licencia Apache 2.0 y su tamano reducido.
- Generacion de texto offline en entornos sin conectividad: desplegar el modelo en un Mac de sobremesa para tareas de redaccion, resumen o transformacion de texto en escenarios con requisitos de privacidad.
- Educacion e investigacion: servir de banco de pruebas para experimentos de cuantizacion y evaluacion de modelos pequenos en Apple Silicon, comparando el rendimiento de la version de 5 bits frente al modelo base.
- Traduccion y asistencia bilingue en y zh para equipos que trabajan con contenido en ambos idiomas, integrandolo en scripts de preprocesado o herramientas internas.
- Automatizacion de tareas de texto por lotes: procesar grandes volumenes de documentos con un script MLX que cargue el modelo una vez y genere resumenes o clasificaciones, evitando costes de inferencia en la nube.
- Base para fine-tuning ligero o adaptadores sobre MLX: al ser un checkpoint cuantizado, sirve como referencia para estudiar el impacto de la cuantizacion en la calidad de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 2,9 GB; se recomienda al menos 4-6 GB de memoria unificada libre para la carga del modelo y el contexto de generacion.
- GPU recomendadas: exclusivamente Apple Silicon (serie M1, M2, M3, M4 y variantes Pro/Max/Ultra); el formato MLX no esta pensado para GPU NVIDIA o AMD.
- Cabe en consumer hardware: si, en cualquier Mac con chip de la serie M y memoria unificada suficiente (8 GB en adelante, aunque se recomienda 16 GB para margen).
- Opciones de despliegue: mlx-lm (libreria oficial de Apple); no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-MLX-5bit | ~3B (4.169.800.704 en safetensors) | no disponible | apache-2.0 | Hugging Face (MLX) | Cuantizacion 5-bit para Apple Silicon |
| Nanbeige/Nanbeige4.3-3B | ~3B | no disponible | apache-2.0 | Hugging Face | Modelo base sin cuantizar |
| Otros modelos ~3B con soporte MLX | no disponible | no disponible | variable | variable | No se dispone de datos concretos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion de 5 bits puede degradar la calidad de generacion respecto al modelo base, especialmente en tareas de razonamiento complejo o codigo.
- Modelo pequeno (~3B): mayor riesgo de alucinacion y menor fiabilidad en tareas que requieren conocimiento factual extenso.
- Idiomas limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Longitud de contexto no documentada en esta ficha; conviene verificar la model card del modelo base antes de usarlo en conversaciones largas.
- Requiere la libreria mlx-lm y codigo personalizado; no es directamente portable a otros runtimes de inferencia.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el autor de la cuantizacion no ofrece garantias sobre el comportamiento del checkpoint cuantizado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del artefacto.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/banyohavlusu23/Nanbeige4.3-3B-MLX-5bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
