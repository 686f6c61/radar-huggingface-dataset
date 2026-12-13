# mradermacher/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF

## Resumen

Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo Jumping-Omni-Qwen3.8-27B-Uncensored, publicado por el usuario master-is-six. Se trata de un modelo denso de aproximadamente 27.320 millones de parametros, construido sobre la familia Qwen (etiquetado internamente como qwen3_5 / qwen3.8-27b) y con capacidades multimodales declaradas (omni, multimodal, vlm). La cuantizacion la firma mradermacher, un actor conocido en el ecosistema por producir versiones GGUF de modelos populares para su uso en llama.cpp y herramientas compatibles.

El modelo base ha sido sometido a un proceso de abliteration (abliterated, zero-refusal, uncensored), lo que implica que se han eliminado o atenuado los mecanismos de rechazo del modelo original, dando lugar a un comportamiento de "dual-mode-uncensored". Esto lo hace relevante para quienes necesitan un modelo sin filtros de seguridad en entornos controlados, aunque tambien conlleva riesgos importantes de uso indebido.

La ficha se centra en la version GGUF, que incluye cuantizaciones estaticas desde Q2_K hasta Q8_0, ademas de los ficheros mmproj necesarios para el procesamiento multimodal. La licencia declarada es Apache 2.0, lo que facilita el uso comercial, si bien el caracter "uncensored" del modelo exige precauciones adicionales en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiqueta interna qwen3_5, dense) con capacidades multimodales (omni/vlm) |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mmproj-Q8_0, mmproj-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, zh (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo es de tipo denso (no Mixture of Experts) y que pertenece a la familia Qwen, con la etiqueta qwen3_5 y la denominacion qwen3.8-27b. Incorpora componentes multimodales, lo que se refleja en la presencia de los ficheros mmproj (proyeccion multimodal) necesarios para procesar imagenes junto con texto. No se detalla en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

El rasgo tecnico mas destacable es el proceso de abliteration aplicado al modelo base, que elimina las direcciones de activacion asociadas al rechazo de peticiones, dando lugar a un comportamiento "zero-refusal" y "dual-mode-uncensored". Este tipo de intervencion se realiza tipicamente mediante edicion de pesos en las capas de atencion y MLP, sin reentrenamiento completo. La cuantizacion de mradermacher es estatica (quantize_version: 2, output_tensor_quantised: 1) y se ofrece tambien una variante con imatrix en el repositorio i1-GGUF. No se dispone de informacion sobre innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Procesamiento multimodal (vision-lenguaje): los ficheros mmproj permiten el uso conjunto de imagenes y texto.
- Comportamiento "uncensored" / "zero-refusal": el modelo no aplica los filtros de rechazo habituales.
- Modo dual ("dual-mode-uncensored"): la model card sugiere la existencia de dos modos de operacion, aunque no se detalla su funcionamiento.
- Razonamiento y generacion de codigo: capacidades heredadas de la familia Qwen, si bien no se documentan explicitamente en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a en y zh segun los metadatos.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando su comportamiento con el del modelo Qwen original, util para analizar que mecanismos de rechazo se eliminan y como afecta a la calidad general.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas sensibles, en entornos editoriales controlados donde se requiere ausencia de filtros.
- Procesamiento de documentos con imagenes: gracias a los ficheros mmproj, puede emplearse para extraer y describir contenido de capturas, diagramas o documentos escaneados en ingles o chino.
- Prototipado local en hardware de consumo: las cuantizaciones Q4_K_M (17,1 GB) o Q4_K_S (16,0 GB) permiten ejecutar el modelo en GPUs con 24 GB de VRAM, como la RTX 4090, mediante llama.cpp u Ollama.
- Analisis de contenido multilingue en y zh: traduccion, resumen o clasificacion de textos en estos dos idiomas en pipelines internos.
- Entornos de investigacion con datos sensibles: al poder ejecutarse en local y sin dependencia de APIs externas, es adecuado para procesar informacion confidencial que no debe salir de la infraestructura propia.
- Evaluacion comparativa de cuantizaciones: el amplio rango de cuantizaciones (de Q2_K a Q8_0) permite medir el impacto de la compresion en la calidad, util para equipos que calibran despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (peso de los pesos, sin contar cache KV): Q2_K ~11,4 GB; Q3_K_M ~13,8 GB; IQ4_XS ~15,8 GB; Q4_K_M ~17,1 GB; Q5_K_M ~19,8 GB; Q6_K ~22,6 GB; Q8_0 ~29,2 GB.
- Los ficheros mmproj anaden 0,7 GB (Q8_0) o 1,0 GB (f16) si se usa el modo multimodal.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40 GB o H100 para Q6_K y Q8_0; para Q2_K y Q3 puede bastar una GPU de 16 GB, aunque con menor margen para la cache KV.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones hasta Q5_K_M; en GPUs de 16 GB con Q2_K o Q3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base admite transformers, pero esta version es especificamente GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen3.8-27B-Uncensored (este) | 27,3 B | no disponible | Si (mmproj) | Apache 2.0 | GGUF, safetensors |
| Qwen2.5-32B-Instruct | 32,5 B | 128K (segun documentacion publica de Qwen) | No | Apache 2.0 | safetensors, GGUF |
| Gemma-2-27B-it | 27 B | 8K (segun documentacion publica de Google) | No | Gemma license | safetensors, GGUF |
| Mistral-Small-24B-Instruct | 24 B | 32K (segun documentacion publica de Mistral) | No | Apache 2.0 | safetensors, GGUF |

No se dispone de datos de rendimiento comparativo del modelo evaluado, por lo que la comparativa se limita a parametros, contexto declarado por terceros y licencia. El modelo destaca por su caracter multimodal y su condicion de uncensored, que no ofrecen las alternativas citadas.

## Limitaciones y advertencias

- El proceso de abliteration elimina los filtros de rechazo, lo que incrementa el riesgo de generar contenido danino, ilegal o sesgado; no es apto para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo elevado de alucinacion, especialmente en las cuantizaciones mas agresivas (Q2_K, Q3_K_S) y en el modo multimodal.
- Idiomas soportados limitados a ingles y chino segun los metadatos; el rendimiento en castellano no esta garantizado.
- No se documenta la longitud de contexto, lo que impide planificar despliegues con ventanas largas sin pruebas previas.
- La licencia Apache 2.0 permite uso comercial, pero el autor del modelo base no ofrece garantias sobre el origen de los datos de entrenamiento ni sobre el cumplimiento normativo del contenido generado.
- El repositorio tiene un tamano de 192,6 GB, lo que exige planificar el almacenamiento si se descargan varias cuantizaciones.
- Solo 1 like y 14.079 descargas en el momento de la consulta: la comunidad de validacion es practicamente inexistente, por lo que conviene realizar evaluaciones propias antes de usar en produccion.
- La model card no detalla el proceso de entrenamiento ni los datos, lo que dificulta auditar sesgos o comportamientos especificos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored
- Variante con imatrix: https://huggingface.co/mradermacher/Jumping-Omni-Qwen3.8-27B-Uncensored-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
