# chunsu1002/qwen3.5-0.8b-rag-qgen5

## Resumen

chunsu1002/qwen3.5-0.8b-rag-qgen5 es un modelo de lenguaje de 873 millones de parametros derivado de Qwen/Qwen3.5-0.8B mediante ajuste fino supervisado (SFT) con LoRA y posterior fusion de pesos. Lo desarrolla el usuario chunsu1002 en el contexto del curso LLM講座2 2026, y su proposito no es la generacion de respuestas finales, sino un paso intermedio muy concreto dentro de un pipeline RAG: dado un par formado por una pregunta y los pasajes recuperados en una primera busqueda, el modelo emite un JSON con el nombre de la entidad que debe consultarse en una segunda busqueda.

La relevancia de este modelo es acotada y especializada: no compite como asistente general, sino que resuelve la desambiguacion de entidades en consultas de dos saltos (multi-hop), un cuello de botella tipico en sistemas RAG cuando la respuesta exige encadenar dos recuperaciones. Con 0,8 B de parametros puede ejecutarse en hardware modesto y su salida esta restringida a un unico campo, lo que simplifica su integracion y validacion.

El modelo es la quinta iteracion de una cadena de ajustes (qgen3 como base directa), mantiene la arquitectura de Qwen3.5-0.8B y se distribuye bajo licencia Apache 2.0 en formato safetensors, con un tamano de repositorio de 1,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (identica a Qwen/Qwen3.5-0.8B, segun la model card) |
| Parametros totales | 873.438.784 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible (los datos de entrenamiento son en japones) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card indica que la estructura es identica a la de Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17). El modelo se obtuvo partiendo de chunsu1002/qwen3.5-0.8b-rag-qgen3 (revision acb2f3d770f8dbdfe75b48972f335c2c433e8d3a), aplicando un nuevo SFT con LoRA durante una epoca y fusionando los adaptadores en los pesos de partida. No se detallan hiperparametros de entrenamiento, tasa de aprendizaje ni configuracion de LoRA.

El corpus de entrenamiento combina tres fuentes en japones. Primero, JEMHopQA (CC BY-SA 4.0), cuyas particiones de train y dev se convirtieron mecanicamente en pares (pregunta + pasajes recuperados → nombre de la entidad siguiente). Segundo, cl-nagoya/auto-wiki-qa (CC BY-SA 4.0, revision 672dd0d496352282b4064e944a16e00315b796a8), del que se combinaron preguntas generadas por maquina mediante reglas de cadena fijas para formar preguntas de dos pasos, y cuyas filas tambien se usaron para entrenar el modelo generador de preguntas del pipeline. Tercero, datos sinteticos propios creados exclusivamente con derivados de Qwen3.5-0.8B durante el curso: un modelo de generacion de preguntas escribia la primera pregunta a partir de un chunk y un titulo de articulo, y se encadenaba con la segunda pregunta de auto-wiki-qa mediante reglas de cadena fijas. La seleccion de ejemplos se hizo con reglas mecanicas y comparacion exacta con el nombre del articulo, sin intervencion humana ni de otros modelos. El reparto de filas por tipo antes de la iteracion fue: bridge 269, mass_bridge 1069, none 685, syn_bridge 427 y syn_none 288.

## Capacidades

- Generacion de texto restringida a una tarea: producir un objeto JSON con la forma {"next": nombre} a partir de una pregunta y pasajes recuperados.
- Identificacion de entidades puente en preguntas de dos saltos (personas, obras y articulos de Wikipedia en japones).
- Manejo de casos sin entidad siguiente, marcados en el entrenamiento como "none".
- Entrada con contexto de recuperacion: procesa la pregunta original junto con los pasajes de la primera busqueda.
- Procesamiento de texto en japones, idioma de todo el material de entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se documentan capacidades multilingues mas alla del japones.

## Casos de uso

- Desambiguacion en RAG multi-hop: tras una primera recuperacion, el modelo lee la pregunta y los pasajes y devuelve el nombre de la entidad a buscar en la segunda consulta; sustituye a un LLM grande en ese paso y reduce coste y latencia.
- Generacion de consultas de segundo salto en buscadores documentales: el JSON de salida se valida con un esquema estricto y se inyecta directamente en el motor de busqueda sin postprocesado complejo.
- Enrutado de preguntas encadenadas en asistentes sobre Wikipedia: permite detectar si una pregunta requiere una entidad intermedia (tipo bridge) o si puede responderse con la primera recuperacion (tipo none).
- Pipeline de evaluacion de sistemas RAG: al aislar el paso de generacion de la siguiente consulta, facilita medir por separado los errores de recuperacion y los de generacion de respuesta.
- Prototipado en hardware de consumo: con menos de 900 millones de parametros puede ejecutarse en una unica GPU de gama media o en CPU para pruebas de integracion.
- Filtrado de pares pregunta-pasaje en la construccion de datasets: el modelo puede etiquetar si un par dado contiene una entidad puente clara, reutilizable en tareas de curacion de datos.
- Docencia y experimentacion: sirve como ejemplo reproducible de ajuste fino con LoRA sobre un modelo pequeno para una tarea estructurada y verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,7-1,8 GB solo para pesos, mas el overhead de activaciones y cache KV; en la practica, entre 2 y 3 GB para contextos moderados.
- Cuantizacion: el repositorio solo publica safetensors; no se ofrecen versiones GGUF ni cuantizadas oficiales, aunque al ser un modelo pequeno es viable convertirlo con herramientas estandar.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente; una RTX 3060, RTX 4060 o superior lo ejecuta con holgura. En A100 o H100 el modelo queda limitado por latencia, no por memoria.
- CPU: ejecutable en CPU para pruebas, con throughput bajo pero funcional dado el tamano.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras conversion a GGUF, y transformers con PyTorch para integracion directa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-0.8b-rag-qgen5 | 873 M | no disponible | Generacion de entidad siguiente en RAG | Apache 2.0 | Hugging Face (80 descargas) |
| Qwen/Qwen3.5-0.8B | 0,8 B (aproximado) | no disponible | Modelo base generalista | no disponible en la informacion | Hugging Face |
| qwen3.5-0.8b-rag-qgen3 | no disponible | no disponible | Version previa de la misma tarea | Apache 2.0 (segun cadena de derivacion) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente para una tarea: no debe usarse como asistente conversacional ni para generar respuestas finales; la propia model card indica que la salida solo se emplea como termino de busqueda.
- Entrenamiento integramente en japones y con datos en parte sinteticos generados por derivados del propio modelo base, lo que puede propagar sesgos y errores de esos modelos.
- Riesgo de alucinacion en el nombre de la entidad: si la entidad puente no aparece en los pasajes, el modelo puede inventar un nombre plausible; conviene validar la salida contra el corpus.
- Dependencia de la calidad de los pasajes de la primera recuperacion: entradas pobres o irrelevantes degradan la prediccion.
- No hay informacion sobre longitud de contexto soportada, lo que impide garantizar el comportamiento con pasajes largos.
- Modelo con muy baja adopcion (80 descargas, 0 likes) y sin evaluacion independiente; no se recomienda en produccion sin validacion propia.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento derivan de JEMHopQA y auto-wiki-qa bajo CC BY-SA 4.0, lo que puede imponer obligaciones de atribucion y comparticion sobre obras derivadas del corpus.
- No se documentan limitaciones especificas de sesgo; al no haber evaluacion publicada, deben asumirse los sesgos habituales de los corpus de Wikipedia en japones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chunsu1002/qwen3.5-0.8b-rag-qgen5
- Modelo base directo: https://huggingface.co/chunsu1002/qwen3.5-0.8b-rag-qgen3
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
