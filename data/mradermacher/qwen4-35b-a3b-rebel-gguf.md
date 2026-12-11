# mradermacher/Qwen4-35B-A3B-Rebel-GGUF

## Resumen

Qwen4-35B-A3B-Rebel-GGUF es una cuantizacion en formato GGUF del modelo richardyoung/Qwen4-35B-A3B-Rebel, publicada por mradermacher. Se trata de una variante "abliterated" o "decensored" del modelo base Qwen4-35B-A3B de Alibaba, es decir, una version en la que se ha eliminado parte del alineamiento de seguridad y de los rechazos condicionados, orientada a investigacion. La cuantizacion la realiza mradermacher, un autor habitual en el ecosistema de pesos GGUF para llama.cpp y Ollama.

El modelo emplea una arquitectura Mixture of Experts (MoE) con 35 mil millones de parametros nominales en la nomenclatura del nombre (A3B indica aproximadamente 3 mil millones de parametros activos por token), aunque el repositorio declara 56.376.690.560 parametros totales en los safetensors. La longitud de contexto, el numero exacto de expertos y la composicion del dataset de entrenamiento no estan detallados en la informacion disponible.

Su relevancia actual radica en que ofrece una version sin censura de un modelo MoE de gran tamano en multiples niveles de cuantizacion (desde Q2_K de 25,7 GB hasta Q8_0 de 60,4 GB), lo que permite desplegarlo en hardware de consumo con llama.cpp y facilita la investigacion sobre alineamiento, robustez y comportamiento de modelos abliterated. La licencia declarada es Apache 2.0, heredada del modelo base Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, segun etiqueta "moe" del repositorio |
| Parametros totales | 56.376.690.560 (safetensors); nomenclatura comercial 35B-A3B |
| Parametros activos | aproximadamente 3 mil millones por token (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; ademas mmproj-Q8_0 y mmproj-f16 para multimodal |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); repositorio base en formato transformers |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con capa Mixture of Experts segun la etiqueta "moe" del repositorio y la nomenclatura A3B, que indica unos 3 mil millones de parametros activos por token sobre un total declarado de 56,3 mil millones. La variante Rebel es una version "abliterated" o "decensored" del modelo original: se ha modificado el comportamiento de rechazo mediante tecnicas de abliteration, un proceso de edicion de pesos que elimina direcciones internas asociadas a la negativa a responder. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base.

La innovacion tecnica de esta publicacion es la cuantizacion: mradermacher ofrece cuantizaciones estaticas (no imatrix) en el rango de Q2_K a Q8_0, junto con los ficheros mmproj para el proyector multimodal, lo que sugiere que el modelo base conserva capacidades de vision. Existe una version con cuantizaciones ponderadas e imatrix en el repositorio hermano Qwen4-35B-A3B-Rebel-i1-GGUF. No se detallan otras innovaciones como decodificacion especulativa o attention linear.

## Capacidades

- Generacion de texto conversacional en ingles, con etiqueta "conversational" en el repositorio.
- Razonamiento y generacion de codigo, heredados del modelo base Qwen4, aunque sin datos especificos de rendimiento en la informacion disponible.
- Capacidades multimodales: la presencia de ficheros mmproj (Q8_0 y f16) indica soporte de entrada de imagen a traves de un proyector visual.
- Comportamiento "uncensored" o "abliterated": reduccion de rechazos y respuestas evasivas, orientado a investigacion sobre alineamiento.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como varia el comportamiento de rechazo tras la abliteration, comparando respuestas con el Qwen4-35B-A3B original en tareas controladas.
- Despliegue local en estaciones de trabajo: con cuantizaciones Q4_K_M de 36,7 GB es viable en GPUs de 48 GB o en configuraciones multi-GPU, y con Q2_K de 25,7 GB en GPUs de 32 GB, usando llama.cpp.
- Evaluacion de robustez frente a prompts adversarios: la variante sin censura sirve para medir la eficacia de filtros externos y clasificadores de seguridad en pipelines de moderacion.
- Prototipado de asistentes conversacionales en ingles: el modelo mantiene la etiqueta "conversational" y puede integrarse en interfaces de chat mediante Ollama o llama.cpp.
- Analisis de documentos con imagen: los ficheros mmproj permiten procesar capturas, diagramas o documentos escaneados en flujos de extraccion de informacion, siempre que se valide la calidad del proyector.
- Generacion de codigo en entornos aislados: util para tareas de autocompletado y generacion de scripts en pipelines internos donde no se requiere el alineamiento de seguridad del modelo original.
- Benchmarking de cuantizaciones: el repositorio ofrece once niveles de cuantizacion, lo que permite medir la degradacion de perplejidad y calidad entre Q2_K y Q8_0 en el mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K 25,7 GB; Q3_K_S 27,9 GB; Q3_K_M 29,6 GB; Q3_K_L 31,0 GB; IQ4_XS 31,8 GB; Q4_K_S 35,3 GB; Q4_K_M 36,7 GB; Q5_K_S 40,8 GB; Q5_K_M 41,6 GB; Q6_K 51,8 GB; Q8_0 60,4 GB.
- Proyector multimodal adicional: 0,7 GB (mmproj-Q8_0) o 1,0 GB (mmproj-f16).
- GPU recomendadas: A100 80 GB o H100 para Q6_K y Q8_0; A100 40 GB, L40S o RTX 6000 Ada para Q4_K_M y Q5_K_M; dos RTX 4090 de 24 GB para Q4_K_M con offload parcial.
- Cabe en GPU de consumo: Q2_K y Q3_K_S caben en una RTX 5090 de 32 GB; Q4_K_M requiere dos RTX 4090 o una GPU de 48 GB. En RTX 4090 unica (24 GB) solo es viable con offload a RAM del sistema.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los ficheros mmproj requieren llama.cpp con soporte multimodal (llama-mtmd-cli o servidor equivalente).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Rebel-GGUF (este) | 56,3 B totales, ~3 B activos | no disponible | Apache 2.0 | GGUF | Variante abliterated, solo ingles, con mmproj |
| richardyoung/Qwen4-35B-A3B-Rebel | 56,3 B totales, ~3 B activos | no disponible | Apache 2.0 | transformers | Modelo base sin cuantizar del que deriva este |
| Qwen4-35B-A3B (original) | 56,3 B totales, ~3 B activos | no disponible | Apache 2.0 | transformers | Version alineada del mismo modelo base |
| mradermacher/Qwen4-35B-A3B-Rebel-i1-GGUF | 56,3 B totales, ~3 B activos | no disponible | Apache 2.0 | GGUF | Cuantizaciones imatrix y ponderadas del mismo modelo |

## Limitaciones y advertencias

- Modelo abliterated: se ha eliminado parte del alineamiento de seguridad, por lo que puede generar contenido sensible, ofensivo o inseguro sin rechazo. No es adecuado para aplicaciones de cara al publico sin filtros externos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual en la informacion disponible; como todo modelo generativo, puede producir afirmaciones incorrectas con seguridad aparente.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- Contexto: la longitud de contexto no esta documentada en esta ficha; debe consultarse la model card del modelo base antes de disenar flujos con ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen tiene su propia licencia enlazada; conviene revisar ambas antes de desplegar en produccion.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_M degradan notablemente la calidad segun las notas del propio autor; para produccion se recomienda Q4_K_M o superior.
- Discrepancia de parametros: el nombre comercial indica 35B mientras que los safetensors declaran 56,3 B totales; conviene verificar el conteo real antes de dimensionar hardware.
- Soporte multimodal: depende de los ficheros mmproj y de runtimes con soporte de vision; no todos los clientes GGUF lo implementan.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Rebel-GGUF
- Modelo base sin cuantizar: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel
- Cuantizaciones imatrix del mismo modelo: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Rebel-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Rebel-GGUF
- Licencia del modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
