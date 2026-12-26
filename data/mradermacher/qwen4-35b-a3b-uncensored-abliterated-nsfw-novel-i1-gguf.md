# mradermacher/Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel-i1-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF con imatrix del modelo feng-ai-1022/Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel, generadas por mradermacher. El modelo original es una variante de la familia Qwen4 de tipo MoE (mezcla de expertos) con aproximadamente 35.000 millones de parametros totales y unos 3000 millones activos por token, ajustada mediante LoRA y SFT para escritura creativa y novela china, con las capas de seguridad eliminadas (uncensored/abliterated) y orientada a contenido NSFW.

La relevancia de este repositorio es practica: permite ejecutar un modelo MoE de 35B en hardware de consumo mediante cuantizacion IQ/K, con pesos listos para llama.cpp y derivados, en lugar de la version en safetensors de precision completa. La cuantizacion emplea ficheros de imatrix para mejorar la calidad de los cuantizados de baja profundidad de bits (IQ2, IQ3, IQ4).

Debe tenerse en cuenta que el modelo esta marcado como not-for-all-adventures y que la licencia Apache-2.0 declarada por el cuantizador no necesariamente refleja la licencia del modelo base, cuya ficha no se ha verificado en esta informacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun etiquetas qwen4 y moe |
| Parametros totales | ~35.000 millones (segun denominacion del modelo; recuento no verificado) |
| Parametros activos | ~3000 millones (segun denominacion A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q4_0, Q4_1, Q5_K_S, Q5_K_M, Q6_K (cuantizados con imatrix; en este repositorio i1 solo se publican Q2_K, IQ3_XXS, IQ3_M, Q3_K_M, Q4_K_S y Q4_K_M) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache-2.0 (declarada por el cuantizador) |
| Formato de pesos | GGUF (cuantizacion GGUF derivada de safetensors del modelo original) |

## Arquitectura y entrenamiento

El modelo base es una variante de Qwen4 de arquitectura MoE con 35B parametros totales y aproximadamente 3B activos por token, lo que permite inferencia con coste computacional cercano a un modelo de 3B pese a almacenar 35B. Segun las etiquetas de la ficha, el ajuste se realizo con LoRA y SFT sobre datos de escritura creativa y novela china, con un proceso de "abliteration" (eliminacion de la direccion de rechazo en los pesos) para reducir los comportamientos de censura.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO, ni sobre innovaciones tecnicas concretas del modelo original. Este repositorio en particular no entrena el modelo: aplica cuantizacion ponderada con un fichero imatrix (tamano 0,5 GB) para generar las variantes IQ y K, siguiendo el flujo estandar de llama.cpp y convert_type hf. La cuantizacion i1 produce ficheros de calidad superior a los estaticos, especialmente en rangos IQ.

## Capacidades

- Generacion de texto conversacional y creativo, con enfasis en escritura de novela y ficcion en chino e ingles.
- Escritura creativa sin restricciones de contenido (variante uncensored/abliterated), incluido contenido NSFW y para adultos.
- Capacidad multilingue limitada a chino e ingles; el castellano no esta declarado.
- Soporte de cuantizacion GGUF para inferencia en llama.cpp, Ollama y servidores compatibles con endpoints.
- Modelo multimodal: la ficha indica que es un modelo de vision y que los ficheros mmproj, si existen, se encuentran en el repositorio de cuantizados estaticos.
- Capacidades de razonamiento, codigo o tool calling: no disponibles en la informacion proporcionada.
- Etiquetas think: no mencionadas en la informacion disponible.

## Casos de uso

- Generacion de novelas y ficcion longeva en chino o ingles: el modelo esta ajustado especificamente para creative-writing y chinese-novel, por lo que puede generar capitulos, dialogos y descripciones con continuidad de personajes en cuantizacion Q4_K_M (36,1 GB) en una GPU de 48 GB.
- Escritura creativa para adultos sin filtros: la variante abliterated elimina rechazos de contenido, util para proyectos editoriales de ficcion erotica o NSFW con fines de investigacion o publicacion.
- Fine-tuning posterior de experimentos de control de persona: al ser compatible con transformers y safetensors en el original, sirve como base para aplicar nuevos LoRA sobre estilos narrativos.
- Evaluacion de tecnicas de abliteration en investigacion de seguridad: permite comparar el comportamiento del modelo original censurado frente al abliterated en tareas de rechazo y alineacion.
- Despliegue local en estaciones de trabajo: con cuantizacion IQ3_M (27,8 GB) puede ejecutarse en una GPU de 32 GB (A6000/RTX 5090) y en Q2_K (25,3 GB) en una RTX 4090 de 24 GB con offloading parcial.
- Investigacion de traduccion zh-en de texto literario: su combinacion de chino e ingles y entrenamiento en novela china lo hace adecuado para tareas de traduccion narrativa, aunque sin benchmarks disponibles.
- Prototipos de asistentes creativos via API local: los cuantizados GGUF son desplegables con llama.cpp server u Ollama y compatibles con endpoints OpenAI-like.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El cuantizador no publica tamanos de ficheros para todas las variantes, solo para las i1 mostradas; los tamanos de los cuantizados i1 oscilan entre 25,3 GB (Q2_K) y 36,1 GB (Q4_K_M).
- VRAM estimada segun cuantizacion (incluyendo margen para KV cache y buffers): Q2_K ~26-28 GB, IQ3_XXS ~27-28 GB, IQ3_M ~29-30 GB, Q3_K_M ~30-32 GB, Q4_K_S ~36-38 GB, Q4_K_M ~38-40 GB.
- GPU recomendadas: Q4_K_M precisa una A6000 (48 GB), RTX A6000, H100 o dos RTX 4090; Q2_K puede caber en una RTX 4090 (24 GB) con offloading parcial de capas a RAM.
- En GPU consumer: cabe en RTX 4090 (24 GB) solo en cuantizaciones muy bajas con offloading; en RTX 5090 (32 GB) caben IQ3_M y Q3_K_M; en Mac Apple Silicon de 32-64 GB de memoria unificada se puede ejecutar via llama.cpp.
- Opciones de despliegue: llama.cpp (compatible con GGUF e imatrix), Ollama, LM Studio, servidores compatibles con endpoints; vLLM y TGI no soportan GGUF directamente (requieren transformar o usar el modelo original en safetensors).
- Latencia y throughput: no disponibles. Al ser MoE con ~3B activos, el throughput esperado es superior al de un denso de 35B, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel (i1-GGUF) | ~35B totales / ~3B activos | no disponible | Apache-2.0 | GGUF | Cuantizacion IQ con imatrix, enfocada a novela NSFW |
| feng-ai-1022/Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel | ~35B totales / ~3B activos | no disponible | no disponible | safetensors | Modelo original del cual deriva este GGUF |
| mradermacher/Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel-GGUF | ~35B totales / ~3B activos | no disponible | Apache-2.0 | GGUF | Cuantizaciones estaticas (sin imatrix), opcion alternativa |
| Qwen4-35B-A3B base oficial (si existe) | ~35B totales / ~3B activos | no disponible | no disponible en esta informacion | safetensors/GGUF | Modelo sin ajuste creativo ni abliteration |

No se dispone de datos de rendimiento comparativos para ninguna de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta disenado para generar contenido NSFW y la ficha original se marca como not-for-all-adventures; no es adecuado para uso generalista sin moderacion.
- Sesgos conocidos: no hay evaluacion de sesgos publicada; un modelo abliterated puede presentar mayor tasa de respuestas problematicas en temas sensibles.
- Riesgo de alucinacion: no evaluado; no se publican benchmarks de fidelidad.
- Idiomas: solo chino e ingles declarados; el castellano no esta soportado de forma oficial y puede degradar la calidad.
- Licencia: el cuantizador declara Apache-2.0, pero la licencia del modelo base no consta en esta informacion; conviene verificar la licencia del modelo original antes de uso comercial.
- El recuento de parametros no esta verificado y proviene del nombre del modelo (35B-A3B); no debe inferirse el tamano exacto de pesos a partir de ese dato.
- La calidad de las cuantizaciones IQ de baja profundidad (IQ2, IQ3) es menor; el cuantizador recomienda Q4_K_M o Q4_K_S para equilibrar tamano, velocidad y calidad.
- No hay informacion sobre longitud de contexto, so no puede asumirse una ventana concreta para tareas de contexto largo.
- El repo ocupa 203 GB y contiene multiples variantes; descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio Hugging Face (cuantizado i1-GGUF): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel-i1-GGUF
- Modelo base: https://huggingface.co/feng-ai-1022/Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel
- Cuantizados estaticos: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel-GGUF
- Pagina de vista previa del cuantizador: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel-i1-GGUF
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Notas sobre calidad de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Guia de uso de GGUF (TheBloke, referencia general): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
