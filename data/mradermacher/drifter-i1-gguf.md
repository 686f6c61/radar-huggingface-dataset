# mradermacher/drifter-i1-GGUF

## Resumen

`mradermacher/drifter-i1-GGUF` es la coleccion de cuantizaciones GGUF en formato imatrix generadas por mradermacher a partir del modelo base `superbird-labs/drifter`, un modelo conversacional en ingles de aproximadamente 772,8 millones de parametros. La ficha cubre la version cuantizada, no el modelo original: su proposito es ofrecer pesos ligeros listos para ejecutar en llama.cpp, Ollama y otros motores compatibles con GGUF sin necesidad de GPU dedicada.

Con cuantizaciones que van desde 0,4 GB (i1-IQ1_S) hasta 0,7 GB (i1-Q6_K), el modelo cabe en practicamente cualquier equipo moderno, incluidas CPU, Raspberry Pi de gama alta y telefonos. Es relevante porque permite desplegar un asistente conversacional de menos de 1.000 millones de parametros en entornos con recursos muy limitados, algo habitual en aplicaciones edge, prototipado rapido y pruebas de pipelines de agentes.

El modelo usa el etiquetado `conversational` del Hub y esta orientado a dialogos en ingles. La informacion disponible sobre arquitectura interna, datos de entrenamiento, contexto y licencia es muy limitada: se indica explicitamente "no disponible" en los campos que no aparecen en los metadatos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `transformers`; probable transformer decoder-only, no confirmado) |
| Parametros totales | 772.845.888 (~773 M) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (mas fichero `imatrix` para generar cuantizaciones propias) |
| Idiomas soportados | ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | GGUF (ficheros unicos por cuantizacion; tamano de repo 11,4 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base `superbird-labs/drifter` en la documentacion suministrada. Los metadatos del Hub indican que se cargo con la libreria `transformers` y que tiene 772.845.888 parametros, lo que situa al modelo en la franja de menos de 1.000 millones de parametros. No se especifica si es un transformer puro, hibrido o SSM, ni el numero de capas, dimension oculta o cabezas de atencion.

Tampoco hay informacion sobre el corpus de entrenamiento (numero de tokens, composicion, uso de RLHF/DPO) ni sobre innovaciones tecnicas concretas. Lo unico documentado en la ficha es el proceso de cuantizacion: mradermacher ha generado 24 variantes GGUF usando cuantizacion con fichero `imatrix` (importancia matricial), lo que mejora la calidad respecto a cuantizaciones estaticas en rangos bajos. Existe ademas una version de cuantizaciones estaticas en el repositorio hermano `mradermacher/drifter-GGUF`.

## Capacidades

- Generacion de texto en ingles con enfoque conversacional (etiqueta `conversational`).
- Dialogo multi-turno en ingles.
- Uso como endpoint compatible con la API de Hugging Face (`endpoints_compatible`).
- Ejecucion local en llama.cpp, Ollama y otros motores GGUF.
- No se documentan capacidades de razonamiento extendido, tool calling, agentes, vision, audio o modo thinking.
- No hay evidencia publicada de capacidades multilingues fuera del ingles.

## Casos de uso

- Asistente conversacional local en escritorio: ejecutar la cuantizacion Q4_K_M (0,6 GB) con llama.cpp u Ollama para un chatbot en ingles que funciona sin conexion y sin GPU dedicada.
- Prototipado rapido de pipelines de agentes: usar el modelo como generador de respuestas en pruebas de integracion antes de escalar a modelos mayores, gracias a que su huella en disco es inferior a 1 GB.
- Despliegue en dispositivos edge: la variante Q4_K_S (0,6 GB) o IQ4_XS (0,6 GB) permite ejecutar el modelo en Raspberry Pi 5, mini-PC con CPU x86 y telefonos Android con llama.cpp, con consumo de memoria inferior a 2 GB en RAM junto al runtime.
- Generacion de texto para aplicaciones educativas o de demostracion: la version IQ3_S o Q3_K_M (0,6 GB) permite ofrecer un chatbot gratuito en una web sin costes de API, aceptando la menor calidad en comparacion con cuantizaciones mayores.
- Clasificacion y etiquetado ligero de texto en ingles: usar el modelo con prompts estructurados para tareas de etiquetado sencillas donde se prioriza la velocidad y el coste nulo sobre la precision de modelos grandes.
- Fine-tuning experimental: partir de la cuantizacion Q4_K_M o Q5_K_M como referencia para evaluar la calidad del modelo base antes de decidir si se entrena una version propia con `superbird-labs/drifter` en pesos completos.
- Pruebas comparativas de cuantizaciones: el fichero `drifter.imatrix.gguf` y las 24 variantes permiten a investigadores medir el efecto de la cuantizacion IQ frente a Q en modelos por debajo de 1.000 millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre ~0,5 GB y ~0,8 GB segun cuantizacion (IQ1_S ~0,4 GB; IQ2_XXS ~0,5 GB; Q4_K_M ~0,6 GB; Q6_K ~0,7 GB), mas overhead del runtime de llama.cpp.
- GPU recomendadas: cualquier GPU con 1 GB o mas de VRAM es suficiente, desde GTX 1050 en adelante. En GPU de gama alta (A100, H100, RTX 4090) el modelo queda sobredimensionado en cuanto a memoria y el cuello de botella sera el ancho de banda y el overhead del runtime.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer de los ultimos 8 anos (GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, Apple Silicon con Metal).
- Cabe en CPU y dispositivos: si; en CPU x86 de gama media-baja se ejecuta en tiempo real para generacion token a token.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp, text-generation-webui y cualquier motor compatible con GGUF. Para servicios de inferencia con vLLM o TGI, usar el modelo base `superbird-labs/drifter` en safetensors (no publicado en esta ficha).
- Latencia y throughput estimados: no disponibles (dependen de hardware y cuantizacion; con modelos de ~773 M en RTX 3060 se esperan decenas de tokens por segundo, pero no se puede citar una cifra verificada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| drifter-i1-GGUF (este modelo) | ~773 M | no disponible | no disponible | GGUF en Hugging Face |
| Qwen2.5-0.5B / 1.5B | 0,5 / 1,5 B | 32k (modelos oficiales) | Apache 2.0 en versiones base | safetensors y GGUF en HF |
| Llama 3.2 1B | 1,2 B | 128k | Llama 3.2 Community | safetensors y GGUF |
| Gemma 2 2B | 2,6 B | 8k | Gemma Terms of Use | safetensors y GGUF |

No se dispone de datos de rendimiento comparativos con estos modelos en la informacion proporcionada; la tabla refleja unicamente datos publicos ampliamente conocidos de las alternativas, que el lector debe verificar antes de decidir.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial; conviene localizar el modelo base `superbird-labs/drifter` y consultar su licencia y condiciones antes de usar los pesos en produccion.
- Modelo unicamente en ingles (`en`); el rendimiento en castellano u otros idiomas no esta verificado.
- Longitud de contexto no disponible; no se recomienda asumir ventanas mayores que las habituales en modelos de este tamano (2k-8k) sin verificarlo en pruebas propias.
- Las cuantizaciones IQ1 e IQ2 pueden degradar notablemente la calidad; la propia ficha indica avisos como "for the desperate" en IQ1_S e "IQ3_XXS probably better" en Q2_K. Para uso real se recomienda partir de Q4_K_M o superiores.
- No consta informacion sobre sesgos, filtros de seguridad (RLHF, moderation) ni riesgo de alucinacion medido; hay que asumir los sesgos tipicos de modelos muy pequenos entrenados en ingles.
- No hay soporte documentado de tool calling ni de capacidades multimodales; no apostar por ellas en produccion sin validacion.
- Repo de 11,4 GB: descargar completo es costoso; conviene descargar solo el fichero GGUF que se use y, si se quieren cuantizaciones propias, el fichero `imatrix`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/drifter-i1-GGUF
- Modelo base: https://huggingface.co/superbird-labs/drifter
- Cuantizaciones estaticas del mismo autor: https://huggingface.co/mradermacher/drifter-GGUF
- Pagina de descargas y vision general: https://hf.tst.eu/model#drifter-i1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia sobre uso de ficheros GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
