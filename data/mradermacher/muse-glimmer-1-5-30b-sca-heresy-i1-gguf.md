# mradermacher/Muse-Glimmer-1.5-30B-SCA-heresy-i1-GGUF

## Resumen

Muse-Glimmer-1.5-30B-SCA-heresy-i1-GGUF es una coleccion de cuantizaciones GGUF con calibracion imatrix del modelo MuXodious/Muse-Glimmer-1.5-30B-SCA-heresy, publicada por mradermacher el 21 de diciembre de 2026. El modelo subyacente es una variante "abliterated" o "decensored" de un transformer de aproximadamente 27.850 millones de parametros, disenada para eliminar los mecanismos de rechazo de la version original y permitir respuestas sin censura en conversaciones en ingles.

La contribucion de este repositorio no es el entrenamiento del modelo, sino la generacion de 26 cuantizaciones GGUF en varios formatos (Q2_K a Q6_K, IQ1_S a IQ4_XS, Q4_0 y Q4_1), que van de 6,6 GB a 23,0 GB, junto con el fichero imatrix de 0,1 GB para crear cuantizaciones propias. Esto permite ejecutar un modelo de 27.850 millones de parametros en hardware de consumo, como GPU con 12-24 GB de VRAM o incluso en CPU con memoria RAM suficiente.

Es relevante para desarrolladores que necesitan un modelo conversacional sin filtros de contenido y con despliegue ligero en llama.cpp u Ollama, aunque carece de datos publicados sobre arquitectura, contexto o rendimiento, y la licencia Apache-2.0 declarada debe evaluarse con cautela al derivar de un modelo modificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no disponible en detalle) |
| Parametros totales | 27.854.794.240 (~27,85 B) |
| Parametros activos | No es MoE (no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | Ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base MuXodious/Muse-Glimmer-1.5-30B-SCA-heresy es un transformer de 27.854.794.240 parametros etiquetado con "heretic", "uncensored", "decensored" y "abliterated", lo que indica que su entrenamiento o ajuste incluyo tecnicas de abliteration para desactivar direcciones de rechazo en la representacion interna. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la longitud de contexto nativa ni si se aplicaron fases de RLHF o DPO.

Este repositorio concreto, publicado por mradermacher, contiene cuantizaciones realizadas con calibracion imatrix (version de quantize_version 2, output_tensor_quantised 1, convert_type hf) y etiquetadas como "i1". El autor indica que los formatos IQ suelen ser preferibles a los no-IQ de tamano similar. No hay informacion adicional sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o arquitecturas hibridas.

## Capacidades

- Generacion de texto conversacional en ingles con multiples turnos.
- Razonamiento y respuesta libre de filtros de contenido propios de modelos censurados.
- Probable soporte de codigo y matematicas por su naturaleza de modelo de lenguajes; no confirmado en la model card.
- No se documenta soporte explicito de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada a ingles segun el metadato `language: en`.
- No se documentan capacidades de vision, audio ni modo thinking.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y flujo de trabajo estandar de transformers/GGUF.

## Casos de uso

- Asistente conversacional sin censura en aplicaciones de escritorio: desplegado con llama.cpp u Ollama en una maquina local, el modelo permite mantener conversaciones en ingles sin restricciones de rechazo, con la cuantizacion i1-Q4_K_M (17,0 GB) como equilibrio entre calidad y velocidad.
- Exploracion de investigacion sobre alineacion y abliteration: los investigadores pueden comparar las respuestas de esta variante frente al modelo original para estudiar la efectividad de las tecnicas de abliteration sobre el modelo base.
- Generacion de ficcion y guiones con temas sensibles: la ausencia de filtros lo hace adecuado para escritura creativa que requiera contenido que los modelos alineados suelen rechazar.
- Prototipado de agentes conversacionales en entornos con GPU consumer: al caber en una RTX 4090 con cuantizacion Q4_K_S (16,2 GB) o en 24 GB con mas holgura en Q5_K_M (19,9 GB), permite probar pipelines conversacionales sin infraestructura de servidor.
- Inferencia en CPU o hardware modesto: las cuantizaciones IQ1_S (6,6 GB) e IQ2_XXS (8,1 GB) permiten ejecutar el modelo en portatiles con 8-16 GB de RAM, aunque con perdida notable de calidad.
- Base para cuantizaciones personalizadas: el fichero imatrix proporcionado (0,1 GB) permite a terceros generar sus propias cuantizaciones GGUF adaptadas a sus requisitos de tamano y calidad.
- Evaluacion comparativa de formatos de cuantizacion: al ofrecer 26 variantes del mismo modelo, sirve como banco de pruebas para medir el impacto de la cuantizacion IQ frente a K-quants en perplejidad y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 6,6 GB (i1-IQ1_S) y 23,0 GB (i1-Q6_K); las cuantizaciones recomendadas por el autor son i1-Q4_K_M (17,0 GB, "fast, recommended") e i1-Q4_K_S (16,2 GB, "optimal size/speed/quality").
- GPU recomendadas: RTX 4090 (24 GB) para Q5_K_M o Q6_K; RTX 4080/4070 Ti (16 GB) para Q4_K_S o IQ4_XS; GPUs con 12 GB para Q3_K_M o IQ3_M.
- Cabe en GPU consumer: si, con cuantizaciones de 6,6 GB a 17,0 GB; las de mayor calidad (Q5, Q6) requieren 20-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, cualquier runtime compatible con GGUF; tambien compatible con transformers segun la libreria declarada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-SCA-heresy-i1-GGUF (este) | ~27,85 B | No disponible | apache-2.0 | GGUF, 26 cuantizaciones | Version abliterated, solo ingles |
| MuXodious/Muse-Glimmer-1.5-30B-SCA-heresy (base) | ~27,85 B | No disponible | apache-2.0 | safetensors/transformers | Requiere conversion a GGUF para despliegue ligero |
| mradermacher/Muse-Glimmer-1.5-30B-SCA-heresy-GGUF | ~27,85 B | No disponible | apache-2.0 | GGUF estaticas | Mismo modelo con cuantizaciones sin imatrix |
| Otras alternativas abliterated de ~30B | No disponible | No disponible | No disponible | No disponible | No se dispone de comparaciones verificables |

## Limitaciones y advertencias

- Peligro de alucinacion: como todo modelo de lenguajes, puede generar afirmaciones falsas; la ausencia de filtros no implica mayor fiabilidad.
- Sesgos: no se documenta evaluacion de sesgos; los modelos abliterated pueden amplificar sesgos al eliminar los mecanismos de rechazo.
- Idioma: soporte declarado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto: longitud de contexto no disponible; no asumir ventanas largas.
- Calidad en cuantizaciones extremas: el propio autor advierte que i1-IQ1_S ("for the desperate"), i1-IQ1_M ("mostly desperate"), i1-Q2_K_S ("very low quality") y i1-IQ2_K ("IQ3_XXS probably better") degradan notably la calidad.
- Licencia: se declara apache-2.0, pero al derivar de un modelo modificado por terceros conviene verificar la cadena de licencias del modelo original antes de uso comercial.
- Filtros: la eliminacion de mecanismos de rechazo puede producir contenido inapropiado y requiere politicas de uso por parte del desplegador.
- Produccion: sin benchmarks publicados ni datos de arquitectura, no se puede calibrar el rendimiento frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-SCA-heresy-i1-GGUF
- Modelo base: https://huggingface.co/MuXodious/Muse-Glimmer-1.5-30B-SCA-heresy
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-SCA-heresy-GGUF
- Pagina de descarga con vista general: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-SCA-heresy-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
