# mradermacher/A2R-30B-A3B-GGUF

## Resumen

A2R-30B-A3B-GGUF es la distribucion en formato GGUF del modelo A2R-30B-A3B, desarrollado originalmente por PleasedPenguin y cuantizado por mradermacher. Se trata de un modelo de lenguaje y audio orientado a la atribucion de hablantes en conversaciones multipartitas (speaker attribution), es decir, la tarea de identificar quien ha dicho que en una grabacion con varias personas hablando. El modelo combina un backbone de lenguaje con capacidades de procesamiento de audio, lo que lo situa en la categoria de audio-language models.

La relevancia de esta publicacion radica en que permite ejecutar localmente un modelo de 30.500 millones de parametros en hardware de consumo gracias a las cuantizaciones GGUF, que reducen el peso desde los aproximadamente 61 GB en fp16 hasta 11,4 GB en Q2_K. El nombre A3B sugiere una arquitectura de mezcla de expertos con aproximadamente 3.000 millones de parametros activos, aunque este dato no esta confirmado en la informacion disponible.

El modelo esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial, y esta etiquetado exclusivamente para el idioma ingles. La cuantizacion incluye 11 variantes estaticas, desde Q2_K hasta Q8_0, y existe una version alternativa con cuantizacion ponderada por imatrix en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio-language model con backbone transformer; posible MoE segun nomenclatura A3B (no confirmado) |
| Parametros totales | 30.532.646.912 (30,53 B) |
| Parametros activos | aproximadamente 3 B segun nomenclatura A3B (no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); safetensors en el modelo base |
| Tamano del repositorio | 208,1 GB |
| Modelo base | PleasedPenguin/A2R-30B-A3B |
| Cuantizador | mradermacher |
| Fecha de creacion | 27 de agosto de 2026 |
| Ultima actualizacion | 7 de octubre de 2026 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. La nomenclatura A2R-30B-A3B es coherente con un diseno de mezcla de expertos (MoE) de 30.500 millones de parametros totales y aproximadamente 3.000 millones activos por token, patron habitual en modelos como Qwen3-30B-A3B, pero no se confirma en la model card. Las etiquetas del repositorio indican que se trata de un audio-language model con capacidades de reconocimiento de hablantes y procesamiento de conversaciones multipartitas, lo que implica un codificador de audio acoplado a un decodificador de lenguaje.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. La model card del repositorio cuantizado es puramente operativa: describe el proceso de cuantizacion, los ficheros generados y las instrucciones de uso, sin detallar el entrenamiento. Las cuantizaciones se han generado con la herramienta de mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf) y se ha omitido el fichero mmproj, lo que sugiere que la parte multimodal de audio no esta incluida en estos GGUF o requiere un fichero separado.

## Capacidades

- Procesamiento de audio y atribucion de hablantes en conversaciones con multiples participantes.
- Identificacion de quien habla en cada segmento de una grabacion (speaker diarization/attribution).
- Modelo de lenguaje conversacional con soporte de generacion de texto.
- Etiquetado como modelo de audio y lenguaje, con pipeline orientado a tareas de habla.
- Capacidades multilingues limitadas al ingles segun la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio generativo: no disponible en la informacion proporcionada.

## Casos de uso

- Transcripcion de reuniones con atribucion de hablantes: el modelo puede procesar el audio de una reunion y etiquetar cada intervencion con el participante correspondiente, lo que simplifica la generacion de actas y la busqueda posterior por persona.
- Analisis de llamadas de atencion al cliente: permite separar las intervenciones del agente y del cliente para evaluar tiempos de respuesta, cumplimiento de protocolos y calidad del servicio sin revision manual.
- Investigacion en ciencias sociales y linguistica: facilita el analisis de corpus de entrevistas o grupos focales, atribuyendo cada fragmento a su interlocutor para estudios de turnos de palabra y solapamientos.
- Generacion de subtitulos con identificacion de interlocutor: util para plataformas de video, television y podcast que necesitan subtitulos en los que se distinga visualmente quien habla.
- Accesibilidad en reuniones y clases: permite construir herramientas que resalten al hablante activo en tiempo real o generen resumenes por participante para personas con dificultades auditivas.
- Moderacion y compliance en grabaciones multipartitas: identificar patrones de intervencion por hablante en entornos regulados (finanzas, salud) para auditoria de conversaciones.
- Despliegue en local con llama.cpp u Ollama: al estar en GGUF, permite integrar el modelo en estaciones de trabajo sin GPU de datacenter, lo que resulta adecuado para prototipos y entornos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11,4 GB en Q2_K, 16,7 GB en IQ4_XS, 18,7 GB en Q4_K_M, 25,2 GB en Q6_K y 32,6 GB en Q8_0.
- GPU recomendadas: para Q4_K_M o superiores, una RTX 4090 (24 GB) cubre hasta Q5_K_M; para Q6_K y Q8_0 se recomienda A100 40 GB, H100 o RTX 6000 Ada.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB con Q2_K (con margen limitado), de 16 GB con Q3_K_L o IQ4_XS, y de 24 GB con Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el modelo base usa transformers.
- Latencia y throughput estimados: no disponibles. Al ser un posible MoE con aproximadamente 3 B de parametros activos, se espera un throughput superior al de un modelo denso de 30 B, pero no hay mediciones publicadas.
- Nota: el repositorio no incluye el fichero mmproj, por lo que la inferencia de audio podria requerir componentes adicionales del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| A2R-30B-A3B-GGUF | 30,53 B (aprox. 3 B activos) | no disponible | en | Apache 2.0 | GGUF | Atribucion de hablantes en audio multipartito |
| Qwen3-30B-A3B | 30,5 B (3,3 B activos) | 32 768 nativo, extensible | multilingue | Apache 2.0 | safetensors, GGUF | Referencia MoE de proposito general; sin audio |
| Whisper large-v3 | 1,55 B | 30 s por ventana | multilingue | MIT | safetensors, GGUF | Transcripcion; no hace atribucion de hablantes por si solo |
| Qwen2-Audio-7B-Instruct | 8,2 B | no disponible | multilingue | Apache 2.0 | safetensors | Audio-language model; sin enfasis en diarizacion |

La comparativa con modelos de diarizacion dedicados (pyannote, NeMo) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo esta etiquetado unicamente para ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- Tarea especializada: esta disenado para atribucion de hablantes en audio multipartito, no como modelo de proposito general; su uso para generacion de texto libre puede dar resultados pobres.
- El repositorio GGUF no incluye el fichero mmproj, por lo que la parte de audio podria no ser funcional solo con estos ficheros.
- Riesgo de alucinacion en la atribucion de hablantes cuando hay solapamientos, ruido de fondo o voces similares; no hay datos publicados sobre tasas de error.
- Sesgos: no documentados; al entrenarse presumiblemente con audio en ingles, puede tener sesgos de acento, genero y edad no evaluados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base podria tener condiciones adicionales no reflejadas en la model card del cuantizador; conviene revisar el repositorio original.
- No hay informacion sobre la longitud de contexto soportada, lo que dificulta planificar el procesamiento de grabaciones largas.
- Modelo con pocas descargas (163) y sin likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.
- El peso del repositorio (208,1 GB) obliga a descargar solo la cuantizacion necesaria, no el repositorio completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/A2R-30B-A3B-GGUF
- Modelo base: https://huggingface.co/PleasedPenguin/A2R-30B-A3B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/A2R-30B-A3B-i1-GGUF
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#A2R-30B-A3B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
