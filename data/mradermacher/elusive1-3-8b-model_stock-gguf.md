# mradermacher/Elusive1.3-8B-Model_Stock-GGUF

## Resumen

Elusive1.3-8B-Model_Stock-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo DreadPoor/Elusive1.3-8B-Model_Stock, publicada por mradermacher el 31 de diciembre de 2024. El modelo base es un merge de modelos de 8.030.261.312 parametros (aproximadamente 8 mil millones), creado mediante mergekit, y esta orientado a generacion de texto conversacional en ingles. Esta publicacion concreta no es un modelo nuevo, sino una distribucion de pesos cuantizados pensada para su uso en entornos de inferencia local con llama.cpp y herramientas compatibles con GGUF.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 8B en hardware de consumo: la cuantizacion Q4_K_M ocupa 5,0 GB y la Q2_K baja hasta 3,3 GB, lo que lo hace viable en GPUs consumer con 6-8 GB de VRAM. El repositorio incluye 12 variantes de cuantizacion, desde Q2_K hasta f16 (16,2 GB), lo que ofrece un abanico amplio de compromisos entre calidad y requisitos de memoria. El modelo esta etiquetado como conversacional y en ingles, sin que la model card proporcione informacion sobre arquitectura interna, datos de entrenamiento o licencia.

La informacion disponible es escasa: la model card del cuantizador se limita a listar los ficheros GGUF y a remitir a la model card del modelo base, que no se ha incluido en la informacion proporcionada. Por tanto, muchos campos tecnicos de esta ficha se marcan como "no disponible", y las estimaciones de rendimiento y hardware se derivan del tamano de los pesos y del formato, no de datos oficiales del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base creado con mergekit; presumiblemente transformer decoder-only, sin confirmar) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en formato transformers/safetensors |
| Tamano del repositorio | 71,8 GB (incluye todas las variantes) |
| Modelo base | DreadPoor/Elusive1.3-8B-Model_Stock |
| Libreria declarada | transformers |
| Etiquetas | gguf, mergekit, merge, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. La etiqueta mergekit indica que DreadPoor/Elusive1.3-8B-Model_Stock se genero mediante fusion (merge) de otros modelos, una tecnica habitual para combinar capacidades de distintos checkpoints sin reentrenamiento. El nombre "Elusive1.3" sugiere una version 1.3 de una familia de merges del autor DreadPoor, pero no se confirma en la informacion disponible.

Tampoco se detallan los datos de entrenamiento (numero de tokens, composicion del dataset), la existencia de fases de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El cuantizador indica que las cuantizaciones son estaticas y que, en el momento de la publicacion, no habia cuantizaciones ponderadas/imatrix disponibles; tampoco se especifica el tipo de conversion interna mas alla de "hf" como origen.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- Razonamiento y respuesta multi-turno: el formato GGUF y la etiqueta conversational permiten su uso en chat, aunque no se documenta la plantilla de prompt.
- No se confirma soporte de tool calling ni function calling.
- No se confirma soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles segun el campo language de la model card.
- No se documentan capacidades especiales como modo thinking, vision o audio.
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que facilita su despliegue en infraestructuras tipo Inference Endpoints.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse con llama.cpp u Ollama en un equipo de sobremesa con GPU consumer, gestionando dialogos en ingles gracias a su tamano de 8B y a las cuantizaciones Q4_K_M (5,0 GB) o Q5_K_M (5,8 GB), que caben en GPUs de 8 GB.
- Prototipado rapido de chatbots: al ser un GGUF con 12 variantes de cuantizacion, permite iterar entre calidad y velocidad sin reentrenar; la variante Q8_0 (8,6 GB) ofrece la mejor calidad practica para pruebas de calidad.
- Generacion de texto en entornos con poca VRAM: la variante Q2_K (3,3 GB) permite ejecutar el modelo en GPUs de 4 GB o incluso en CPU con RAM suficiente, util para demos y entornos de desarrollo con hardware limitado.
- Fine-tuning ligero o evaluacion comparativa de merges: al estar basado en un merge de mergekit, sirve como punto de partida para estudiar el efecto de distintas fusiones en tareas conversacionales, aunque no se documentan sus curvas de aprendizaje.
- Despliegue en endpoints compatibles: la etiqueta endpoints_compatible sugiere su uso en servicios de inferencia gestionados que aceptan GGUF, adecuado para aplicaciones de chat de bajo trafico.
- Educacion e investigacion sobre cuantizacion: el repositorio incluye desde Q2_K hasta f16, lo que permite medir el impacto de la cuantizacion en perplejidad y calidad de forma controlada, aunque el autor no publica esas metricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K 3,3 GB; Q3_K_S 3,8 GB; Q3_K_M 4,1 GB; Q3_K_L 4,4 GB; IQ4_XS 4,6 GB; Q4_K_S 4,8 GB; Q4_K_M 5,0 GB; Q5_K_S 5,7 GB; Q5_K_M 5,8 GB; Q6_K 6,7 GB; Q8_0 8,6 GB; f16 16,2 GB.
- GPU recomendadas: para Q4_K_M y Q5_K_M, una RTX 3060 de 12 GB o RTX 4060 Ti de 8 GB es suficiente; para Q8_0, se recomienda 12 GB o mas (RTX 3060 12 GB, RTX 4070 Ti, A10); para f16, se necesita una GPU de 24 GB o superior (RTX 3090, RTX 4090, A100 40 GB) o repartir entre varias GPUs.
- Cabe en GPU consumer: si, en la mayoria de cuantizaciones. Q4_K_M y Q5_K_M caben en GPUs de 8 GB; Q8_0 requiere 12 GB; f16 no es practico en consumer.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; la etiqueta endpoints_compatible apunta a servicios de inferencia gestionados. vLLM y TGI no son la via principal para GGUF, aunque vLLM tiene soporte parcial.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Elusive1.3-8B-Model_Stock-GGUF (este) | 8,03 B | no disponible | GGUF | no disponible | Merge de mergekit, solo ingles, 12 cuantizaciones |
| Meta Llama 3.1 8B Instruct | 8 B | 128k | safetensors, GGUF | Llama 3.1 Community License | Modelo de referencia con contexto largo y amplio ecosistema |
| Mistral 7B Instruct v0.3 | 7,2 B | 32k | safetensors, GGUF | Apache 2.0 | Alternativa con licencia permisiva y buen rendimiento en ingles |
| Qwen2.5 7B Instruct | 7,6 B | 128k | safetensors, GGUF | Apache 2.0 | Multilingue y con soporte de tool calling documentado |

La comparativa se basa en caracteristicas publicas de esos modelos; no se dispone de datos de rendimiento del modelo de esta ficha para comparar numericamente. La principal desventaja de Elusive1.3-8B frente a estas alternativas es la falta de documentacion sobre contexto, licencia y capacidades, mientras que su ventaja es la disponibilidad inmediata de cuantizaciones GGUF en 12 tamanos.

## Limitaciones y advertencias

- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial; debe consultarse la model card del modelo base antes de usarlo en produccion.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- No se documenta la longitud de contexto, por lo que no se puede garantizar el manejo de conversaciones o documentos largos.
- Al ser un merge sin benchmarks publicados, no hay evidencia de su calidad frente a modelos entrenados de forma convencional; el riesgo de alucinacion es desconocido pero esperable en modelos de 8B.
- No se confirma soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S) pueden degradar notablemente la coherencia; el autor recomienda Q4_K_S, Q4_K_M y Q8_0 como opciones rapidas y de buena calidad.
- No hay cuantizaciones imatrix/ponderadas publicadas por el autor en el momento de la model card, lo que puede reducir la calidad respecto a alternativas con imatrix.
- El repositorio ocupa 71,8 GB en total; descargar todas las variantes requiere espacio de disco considerable.
- La fecha de actualizacion del repositorio (2026-12-13) es posterior a la de creacion y no se explica en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Elusive1.3-8B-Model_Stock-GGUF
- Modelo base: https://huggingface.co/DreadPoor/Elusive1.3-8B-Model_Stock
- Pagina de resumen de cuantizaciones del autor: https://hf.tst.eu/model#Elusive1.3-8B-Model_Stock-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
- Web de nethype GmbH: https://www.nethype.de/
