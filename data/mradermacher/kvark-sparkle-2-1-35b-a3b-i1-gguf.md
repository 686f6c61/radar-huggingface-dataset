# mradermacher/Kvark-Sparkle-2.1-35B-A3B-i1-GGUF

## Resumen

Kvark-Sparkle-2.1-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Egzakta, orientado a razonamiento eficiente y agentes de codigo. Esta ficha concreta corresponde a la cuantizacion i1-GGUF realizada por mradermacher, un conocido publicador de versiones cuantizadas de modelos abiertos. El modelo base declara 35B de parametros con aproximadamente 3B activos por token (de ahi el sufijo A3B), aunque los pesos en safetensors del repositorio base suman 56.376.690.560 parametros totales, una discrepancia que conviene tener en cuenta al planificar el despliegue.

La relevancia de esta publicacion radica en que ofrece el modelo en una amplia gama de cuantizaciones GGUF (desde IQ1_S hasta Q6_K) generadas con imatrix, lo que permite ejecutarlo en hardware de consumo con perdidas de calidad controladas. El modelo se etiqueta con terminos como reasoning, coding-agents, moe, mtp y qwen4, lo que sugiere una arquitectura derivada de la familia Qwen y con soporte de Multi-Token Prediction (MTP), aunque la model card del cuantizador no aporta detalles tecnicos sobre estos aspectos.

La licencia Apache 2.0 y la disponibilidad de pesos en formato GGUF lo convierten en una opcion atractiva para experimentacion local y despliegues en produccion con requisitos de privacidad. No obstante, la informacion publicada por el cuantizador es escasa en cuanto a contexto, datos de entrenamiento y benchmarks, por lo que muchas especificaciones quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, con MTP segun etiquetas; detalles no disponibles |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base); el nombre comercial indica 35B-A3B |
| Parametros activos | aproximadamente 3B (segun el sufijo A3B del nombre); no confirmado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_M, i1-Q3_K_S, i1-IQ3_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (imatrix) |
| Idiomas soportados | ingles (segun la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es un MoE con aproximadamente 3B de parametros activos sobre un total nominal de 35B, aunque los pesos reales en safetensors alcanzan los 56,4B de parametros, lo que sugiere que el nombre comercial puede referirse a una variante destilada o a una convencion de nombrado distinta del conteo real. Las etiquetas de la model card incluyen "moe", "mtp" y "qwen4", lo que apunta a una arquitectura derivada de la familia Qwen con Multi-Token Prediction, una tecnica que permite predecir varios tokens por paso y acelerar la decodificacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares. Tampoco se documentan innovaciones como atencion lineal o decodificacion especulativa mas alla de la mencion a MTP. La model card del cuantizador se limita a listar los ficheros GGUF generados y a remitir al repositorio del modelo base para mas detalles.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Razonamiento explicito, con etiquetas "reasoning" y "efficient-reasoning" que sugieren un modo de pensamiento optimizado para coste computacional.
- Agentes de codigo ("coding-agents"), orientado a tareas de programacion multi-paso.
- Soporte de Multi-Token Prediction (MTP), que puede acelerar la generacion en implementaciones compatibles.
- Capacidad de vision: la model card del cuantizador indica explicitamente que es un modelo de vision y que los ficheros mmproj, si existen, estan en el repositorio estatico.
- Soporte multilingue limitado al ingles segun la model card.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Asistente de codigo en local: con cuantizaciones Q4_K_M de 37 GB, el modelo puede ejecutarse en estaciones de trabajo con 48 GB de VRAM o en configuraciones multi-GPU, ofreciendo generacion de codigo y razonamiento sobre repositorios sin enviar datos a la nube.
- Agente de refactorizacion multi-paso: las etiquetas de coding-agents y MTP sugieren capacidad para encadenar pasos de analisis, edicion y verificacion sobre bases de codigo, integrable en pipelines de CI/CD mediante llama.cpp o vLLM.
- Razonamiento eficiente en produccion: al tener aproximadamente 3B de parametros activos, el coste por token es bajo comparado con un modelo denso de 35B, lo que lo hace adecuado para servicios de inferencia con alta concurrencia y presupuesto ajustado.
- Procesamiento de documentos con vision: si se dispone del fichero mmproj del repositorio estatico, puede emplearse para tareas de extraccion de informacion de imagenes y documentos escaneados.
- Experimentacion en hardware de consumo: las cuantizaciones IQ2 e IQ3 (entre 22 y 31 GB) permiten probar el modelo en GPUs de 24 GB con offloading parcial o en configuraciones con RAM del sistema.
- Fine-tuning y destilacion: al estar disponible en safetensors con licencia Apache 2.0, puede servir como base para ajuste fino supervisado o para generar datos sinteticos de razonamiento y codigo.
- Despliegue en entornos air-gapped: al ser GGUF y Apache 2.0, encaja en infraestructuras sin conexion externa donde se requiere confidencialidad total.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: i1-IQ1_S en torno a 21 GB; i1-IQ2_M en torno a 25 GB; i1-IQ3_M en torno a 28 GB; i1-Q4_K_M en torno a 37 GB; i1-Q5_K_M en torno a 42 GB; i1-Q6_K en torno a 52 GB. Estas cifras son el tamano del fichero y no incluyen el overhead de contexto KV.
- GPU recomendadas: para Q4_K_M o superiores, A100 80 GB, H100 o configuraciones multi-GPU con 48 GB o mas. Para cuantizaciones IQ2 e IQ3, una RTX 4090 de 24 GB puede alojar el modelo con contexto reducido o con offloading parcial a RAM.
- Cabe en GPU de consumo: si, en cuantizaciones IQ1 e IQ2 en GPUs de 24 GB; en Q4_K_M requiere 48 GB o reparto entre GPU y RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (con soporte GGUF), TGI (segun compatibilidad), y transformers para el modelo base en safetensors.
- Latencia y throughput: no disponibles. Al ser MoE con aproximadamente 3B activos, se espera un throughput notablemente superior al de un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Kvark-Sparkle-2.1-35B-A3B (este) | 56,4B reales / 35B nominales | ~3B | no disponible | Apache 2.0 | GGUF, safetensors |
| Qwen2.5-32B | 32B | denso | 128K (segun version) | Apache 2.0 (segun variante) | safetensors, GGUF |
| Mixtral 8x7B | 46,7B | ~12,9B | 32K | Apache 2.0 | safetensors, GGUF |
| DeepSeek-Coder-V2-Lite | 15,7B | 2,4B | 128K | DeepSeek License | safetensors, GGUF |

La comparativa es orientativa: no se dispone de benchmarks del modelo de esta ficha que permitan una comparacion cuantitativa fiable con las alternativas.

## Limitaciones y advertencias

- La model card del cuantizador no documenta sesgos conocidos; al ser un modelo entrenado principalmente en ingles, el rendimiento en castellano puede ser inferior y no esta evaluado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas de fidelidad factual.
- La discrepancia entre el nombre comercial (35B) y los parametros reales en safetensors (56,4B) puede provocar estimaciones erroneas de VRAM y coste.
- El contexto maximo no esta documentado, lo que impide planificar cargas de trabajo con ventanas largas.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia y condiciones del modelo base Egzakta/Kvark-Sparkle-2.1-35B-A3B antes de uso comercial, ya que el cuantizador solo redistribuye.
- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; la propia model card advierte "very low quality" en Q2_K_S y "for the desperate" en IQ1_S.
- El soporte de vision depende de ficheros mmproj alojados en el repositorio estatico, no en este; su disponibilidad no esta confirmada.
- No hay informacion sobre tool calling ni sobre el formato de prompt recomendado, lo que complica la integracion en produccion sin pruebas previas.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/mradermacher/Kvark-Sparkle-2.1-35B-A3B-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Kvark-Sparkle-2.1-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Kvark-Sparkle-2.1-35B-A3B-i1-GGUF
- Ejemplo de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes del cuantizador: https://huggingface.co/mradermacher/mod
