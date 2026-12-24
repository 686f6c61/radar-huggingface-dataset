# mradermacher/Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16-GGUF

## Resumen

Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16-GGUF es la version cuantizada en formato GGUF del modelo SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16, producida por mradermacher. Se trata de un modelo de aproximadamente 27.850 millones de parametros (etiquetado comercialmente como 30B) orientado a generacion de codigo, tool calling y capacidades multimodales, distribuido bajo licencia Apache 2.0 y con soporte exclusivo para ingles.

El modelo base es un merge con tecnica de delta-transplant, construido sobre la familia muse-glimmer-1.5. La version GGUF incluye cuantizaciones estaticas desde Q2_K hasta Q8_0, ademas de dos suplementos multimodales (mmproj) en Q8_0 y f16, lo que indica que el modelo original incorpora vision. Su relevancia practica reside en que permite ejecutar un modelo de casi 28B parametros en hardware de consumo mediante llama.cpp u Ollama, con opciones que van desde 10,8 GB (Q2_K) hasta 29,7 GB (Q8_0).

Es importante senalar que la model card es minima: no documenta arquitectura interna, datos de entrenamiento, benchmarks ni longitud de contexto, por lo que muchos apartados de esta ficha deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia muse-glimmer-1.5; tags indican multimodal y merge delta-transplant) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj Q8_0 y f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (y safetensors en el modelo base BF16) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Los tags del repositorio indican que pertenece a la familia muse-glimmer-1.5, que es un merge con tecnica de delta-transplant y que soporta capacidades multimodales (los ficheros mmproj confirman la presencia de un codificador visual). El modelo base se distribuye en BF16 y esta etiquetado como "Fusion-Unbound", lo que sugiere un proceso de fusion de pesos, pero no se documentan los modelos origen del merge ni el metodo exacto.

No hay datos publicados sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas especificas. Tampoco se indica si emplea atencion lineal, decodificacion especulativa u otras optimizaciones. Toda esta informacion debe considerarse no disponible en la model card proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles.
- Generacion de codigo, segun el tag "coding".
- Tool calling / function calling, segun el tag "tool-calling".
- Capacidades multimodales (vision) mediante los ficheros mmproj incluidos.
- Soporte de razonamiento multi-paso y agentes: no disponible de forma explicita en la informacion.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Modo thinking: no disponible.
- Audio: no disponible.

## Casos de uso

- Asistente de programacion local: el modelo puede ejecutarse en una GPU de consumo con cuantizacion Q4_K_M (17,0 GB) y usarse como copiloto de codigo en entornos sin conexion a la nube, aprovechando su tag "coding".
- Automatizacion de agentes con tool calling: su soporte de function calling permite integrarlo en pipelines donde el modelo invoca APIs o herramientas externas, por ejemplo para consultar bases de datos o ejecutar scripts.
- Analisis de imagenes y documentos escaneados: gracias al codificador multimodal (mmproj), puede procesar capturas de pantalla o diagramas junto a texto, por ejemplo para extraer informacion de interfaces o graficos.
- Chat de atencion al cliente en ingles: con cuantizaciones Q5_K_M o Q6_K (19,9-23,0 GB) se obtiene buena calidad para conversaciones multi-turno, aunque la longitud de contexto no esta documentada y debe verificarse antes de desplegar.
- Generacion de codigo en CI/CD: el modelo puede integrarse en pipelines de revision automatica de pull requests o generacion de tests, ejecutandose en servidores con GPU de 24 GB o superiores.
- Prototipado de aplicaciones multimodales: los ficheros mmproj permiten construir demos de vision-lenguaje en local con llama.cpp, utiles para validar ideas antes de pasar a modelos mayores.
- Evaluacion de merges y cuantizaciones: al ser una cuantizacion de un merge, sirve para comparar calidad frente al BF16 original en tareas de codigo y tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni overhead):
  - Q2_K: ~10,8 GB
  - Q3_K_M: ~13,8 GB
  - IQ4_XS: ~15,4 GB
  - Q4_K_M: ~17,0 GB
  - Q5_K_M: ~19,9 GB
  - Q6_K: ~23,0 GB
  - Q8_0: ~29,7 GB
  - Sumar 2,2 GB (mmproj Q8_0) o 3,9 GB (mmproj f16) si se usa la parte multimodal.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M/Q5_K_M; A100 40/80 GB o H100 para Q8_0 y BF16; RTX 3090 (24 GB) para Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB con Q3_K_M o IQ4_XS (con margen ajustado), y en 24 GB con Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base BF16 puede servirse con vLLM o TGI si se dispone de hardware adecuado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mako-Glimmer-1.5-30B-Fusion-Unbound (este) | ~27,85B | no disponible | Apache 2.0 | GGUF, BF16 | Merge delta-transplant, multimodal, ingles |
| Modelos de ~27-32B de la familia Qwen (referencia) | ~27-32B | no disponible en esta ficha | variable | GGUF, safetensors | Alternativa comun para codigo y tool calling |
| Modelos de ~24-34B tipo Mistral/Mixtral (referencia) | ~24-34B | no disponible en esta ficha | variable | GGUF, safetensors | Alternativa para despliegue local |

La comparativa con cifras concretas no esta disponible en la informacion proporcionada; se recomienda consultar benchmarks publicados de los modelos alternativos antes de decidir.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No se documenta la longitud de contexto, lo que supone un riesgo para despliegues que requieran ventanas largas.
- Al ser un merge con delta-transplant, la calidad puede degradarse respecto a los modelos origen; no hay benchmarks que lo confirmen.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados.
- La model card es minima y no incluye datos de entrenamiento ni evaluaciones; debe validarse en el caso de uso concreto antes de produccion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las licencias de los modelos origen del merge, que no se detallan.
- Las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida segun la propia model card; para produccion se recomienda Q4_K_M o superior.
- El repositorio ocupa 197,5 GB por incluir todas las cuantizaciones; descargar solo el fichero necesario.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/mradermacher/Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16-GGUF
- Modelo base: https://huggingface.co/SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
