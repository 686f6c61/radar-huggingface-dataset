# mradermacher/Gemma-4-31B-Heretic-RP-Vore-v1-GGUF

## Resumen

Gemma-4-31B-Heretic-RP-Vore-v1-GGUF es la version cuantizada en formato GGUF del modelo applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1, un fine-tune de la familia Gemma 4 orientado a roleplay, escritura creativa y contenido sin censura (uncensored). El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de versiones GGUF de modelos open source, que distribuye tanto cuantizaciones estaticas (este repositorio) como versiones con imatrix en un repositorio hermano.

El modelo parte de una base Gemma 4 de aproximadamente 30.700 millones de parametros (30.697.345.596 segun los safetensors del modelo base) y ha sido modificado mediante merge de LoRA, segun indican las etiquetas del repositorio, para eliminar los mecanismos de rechazo (abliteration o "heretic") y especializarlo en conversaciones de rol y narrativa para adultos. La licencia declarada es Apache 2.0, aunque conviene contrastarla con los terminos de uso de la familia Gemma original.

Su relevancia practica esta en que permite ejecutar un modelo de ~31B en hardware de consumo mediante cuantizaciones que van de 12 GB (Q2_K) a 32,7 GB (Q8_0), con la opcion recomendada Q4_K_M en torno a 18,8 GB. El repositorio acumula 6.538 descargas y esta etiquetado como no apto para todas las audiencias (not-for-all-audiences).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; detalles de atencion no disponibles) |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; versiones imatrix en repositorio separado |
| Idiomas soportados | en (ingles; el campo language de la model card solo declara ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (modelo base en safetensors/bfloat16) |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Gemma 4 de ~31B parametros, segun el campo base_model y el recuento de parametros de los safetensors. Las etiquetas del repositorio indican "lora-merged", es decir, que el ajuste se aplico mediante LoRA y posteriormente se fusiono en los pesos, y "heretic", termino habitual en la comunidad para describir modelos sometidos a tecnicas de abliteration que reducen la tendencia al rechazo de peticiones. La model card original no documenta el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion no esta disponible.

La model card del repositorio de cuantizacion no aporta detalles sobre innovaciones arquitectonicas (atencion lineal, decodificacion especulativa, etc.) mas alla de la pertenencia a la familia Gemma 4. La cuantizacion se ha generado con la herramienta de mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf), sin cuantizacion del proyector multimodal (skip_mmproj vacio). Se ofrecen tanto cuantizaciones estaticas como una variante con imatrix/weighted en el repositorio i1-GGUF.

## Capacidades

- Generacion de texto conversacional y narrativo en ingles, con enfasis en roleplay y escritura creativa.
- Contenido sin censura: el ajuste "heretic" reduce los rechazos, orientado a ficcion para adultos y escenarios NSFW.
- Integracion con frontends de rol como SillyTavern (etiqueta sillytavern en el repositorio).
- Formato conversacional (tag conversational) compatible con endpoints de inferencia estandar.
- Capacidades de tool calling, agentes, matematicas o codigo: no documentadas en la informacion disponible.
- Capacidades multilingues: solo se declara ingles; no hay evidencia de soporte de otros idiomas.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay conversacional en local: el modelo esta afinado especificamente para mantener personajes coherentes en dialogos multi-turno, y las cuantizaciones Q4_K_M (18,8 GB) permiten ejecutarlo en una GPU de consumo de 24 GB con contexto moderado.
- Escritura creativa de ficcion para adultos: el ajuste sin censura y el enfasis en creative-writing lo hacen adecuado para generar narrativa que otros modelos filtrarian; conviene revisar el contenido por las implicaciones legales y eticas.
- Frontends de rol autoalojados: su compatibilidad con SillyTavern y el formato GGUF permiten desplegarlo en llama.cpp u Ollama detras de una interfaz de chat de personajes.
- Prototipado de narrativa interactiva: util para desarrolladores que construyen motores de ficcion interactiva y necesitan un modelo que no bloquee tramas oscuras o adultas.
- Experimentacion con tecnicas de abliteration: sirve como caso de estudio para investigadores que comparan el comportamiento de modelos "heretic" frente a sus bases alineadas.
- Generacion de dialogos sinteticos para pruebas: puede emplearse para producir corpus de conversacion de rol y validar pipelines de moderacion o clasificacion de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano de archivo, mas overhead de contexto y KV cache): Q2_K ~12 GB, Q3_K_S ~13,9 GB, Q3_K_M ~15,4 GB, Q3_K_L ~16,7 GB, IQ4_XS ~17 GB, Q4_K_S ~17,9 GB, Q4_K_M ~18,8 GB, Q5_K_S ~21,4 GB, Q5_K_M ~21,9 GB, Q6_K ~25,3 GB, Q8_0 ~32,7 GB.
- GPU recomendadas: Q4_K_M encaja en una RTX 4090 (24 GB) o RTX 3090; Q6_K y Q8_0 requieren 32 GB o mas (A100 40 GB, H100, o reparto entre varias GPU).
- GPU de consumo: si, desde tarjetas de 16 GB con cuantizaciones Q3 y contexto corto, hasta 24 GB para Q4/Q5.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de VRAM suficiente en bfloat16 (unos 61 GB).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Gemma-4-31B-Heretic-RP-Vore-v1-GGUF (este) | ~30,7B | no disponible | GGUF | apache-2.0 | Roleplay NSFW sin censura |
| applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1 (base) | ~30,7B | no disponible | safetensors (bfloat16) | apache-2.0 | Mismo fine-tune sin cuantizar |
| mradermacher/Gemma-4-31B-Heretic-RP-Vore-v1-i1-GGUF | ~30,7B | no disponible | GGUF (imatrix) | apache-2.0 | Misma familia con cuantizacion ponderada |

No se dispone de datos de benchmarks ni de modelos comparables de otros autores en la informacion proporcionada; la comparativa se limita a las variantes del mismo fine-tune.

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta afinado para NSFW y puede generar material sexual explicito, incluido contenido fetichista (etiqueta vore); no es apto para todas las audiencias ni para entornos sin moderacion.
- Sesgos: al derivar de Gemma 4 y de un fine-tune de rol, hereda los sesgos del corpus original; la abliteration puede amplificar respuestas sesgadas o inapropiadas al eliminar los rechazos.
- Alucinacion: como todo modelo generativo, puede inventar hechos; el ajuste hacia ficcion agrava la tendencia a priorizar coherencia narrativa sobre veracidad.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado.
- Licencia: se declara Apache 2.0, pero al derivar de Gemma conviene verificar los terminos de uso de Google para la familia Gemma antes de un uso comercial.
- Produccion: no hay benchmarks publicados, por lo que no se recomienda su uso en tareas que requieran fiabilidad medible sin evaluacion previa; el contexto maximo no esta documentado.
- Riesgo legal: el contenido generado puede infringir normativas sobre material sexual explicito o representaciones de menores; es responsabilidad del desplegador aplicar filtros.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Gemma-4-31B-Heretic-RP-Vore-v1-GGUF
- Modelo base: https://huggingface.co/applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Gemma-4-31B-Heretic-RP-Vore-v1-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Gemma-4-31B-Heretic-RP-Vore-v1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
