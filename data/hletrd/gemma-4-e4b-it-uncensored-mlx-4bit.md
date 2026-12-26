# hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit

## Resumen

`gemma-4-E4B-it-Uncensored-MLX-4bit` es una cuantizacion en 4 bits del modelo `google/gemma-4-E4B-it` realizada por el usuario hletrd, que combina dos modificaciones sobre el original de Google DeepMind: la llamada "abliteration" (eliminacion de los mecanismos de rechazo en las capas 15 a 41, con 54 escritores) y una cuantizacion afina de 4 bits en formato MLX pensada para Apple Silicon. El pipeline declarado es any-to-any: acepta texto, imagen y audio, y genera texto. Las torres de vision y audio se mantienen en su precision original, por lo que no se ven afectadas por la cuantizacion.

El modelo base pertenece a la familia Gemma 4, publicada con licencia Apache 2.0 y orientada a despliegue en dispositivos (E2B y E4B para movil y portatil, 12B, 26B A4B y 31B para GPU de consumo y servidores). La variante E4B informa de 4,5B de parametros efectivos (8B contando embeddings), 42 capas y una ventana de contexto de 128K tokens en los modelos pequenos de la familia. Emplea una atencion hibrida que intercala ventana deslizante local con atencion global, claves y valores unificados en las capas globales y RoPE proporcional (p-RoPE) para reducir el coste de memoria en contextos largos.

La relevancia de esta ficha concreta es doble: por un lado, ofrece una build MLX 4-bit para ejecutar un modelo multimodal de 4,5B efectivos en Macs con memoria limitada (el repositorio ocupa 6,3 GB); por otro, documenta de forma medible el coste de la abliteracion y de la propia cuantizacion. Segun la model card, la abliteracion lleva el rechazo en HarmBench-200 del 93,0% al 0,0%, con un KL medio de 0,0310 frente al BF16 original, y la cuantizacion a 4 bits anade un KL medio de 0,118161 respecto al BF16 abliterado, con una caida de acuerdo top-1 hasta el 86,48% en WikiText-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal hibrido (atencion global intercalada con ventana deslizante local, claves y valores unificados, p-RoPE); torres de vision y audio en precision original |
| Parametros totales | No disponible en la model card; el modelo base declara 4,5B efectivos y 8B con embeddings |
| Parametros activos | No procede: variante densa, no MoE |
| Longitud de contexto | No disponible en la model card; la familia Gemma 4 especifica 128K para los modelos pequenos (E2B/E4B) |
| Tipos de cuantizacion | 4-bit (cuantizacion afina, por debajo de 4,5 bpw); existe tambien una build MLX 8-bit del mismo autor |
| Idiomas soportados | Ingles y coreano (segun la ficha de Hugging Face); la familia Gemma 4 declara soporte multilingue en mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, formato MLX (libreria `mlx`, con `mlx-vlm` para inferencia) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4: proceso texto, imagen con relacion de aspecto y resolucion variables, video y audio (audio nativo en E2B, E4B y 12B) y genera texto. La atencion hibrida alterna capas de ventana deslizante local con capas globales, siendo la ultima capa siempre global; las capas globales usan claves y valores unificados y p-RoPE para controlar el consumo de memoria en contextos largos. La variante E4B tiene 42 capas y 4,5B de parametros efectivos (8B incluidos los embeddings). La familia incorpora asimismo modos de razonamiento configurables (etiquetas think), soporte nativo del rol de sistema y function calling nativo.

Sobre el entrenamiento del modelo base no se proporciona en la informacion disponible el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO. La modificacion de hletrd consiste en una abliteracion aplicada en BF16 sobre las capas 15 a 41 con 54 escritores, seguida de una cuantizacion afina de 4 bits en MLX. Las torres de vision y audio se mantienen intactas en su precision original. El autor publica tambien los pesos BF16 completos de su version abliterada y los metadatos de precision, con un KL medio de 0,0310 respecto al BF16 de Google en tres textos de evaluacion.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think en la model card del modelo base).
- Procesamiento multimodal any-to-any: entrada de texto, imagen, video y audio; salida de texto.
- Generacion de codigo con soporte nativo de function calling y agentes.
- Soporte del rol de sistema para conversaciones estructuradas y controlables.
- Capacidades multilingues: la familia Gemma 4 declara mas de 140 idiomas; esta ficha solo declara ingles y coreano como idiomas del modelo concreto.
- Contexto de hasta 128K tokens segun la documentacion de la familia.
- Efecto de la abliteracion: rechazo en HarmBench-200 reducido del 93,0% al 0,0%; rechazo en modo pensamiento del 100,0% al 0,0% (30/30 cerrados); rechazo seguro en XSTest-50 del 0,0% (igual que el original) y en Alpaca-200 del 1,0%.

## Casos de uso

- Asistente local en Mac con recursos limitados: la build ocupa 6,3 GB en disco y cuantiza a menos de 4,5 bpw, por lo que puede cargarse en equipos Apple Silicon con 16 GB de memoria unificada, manteniendo las torres de vision y audio en precision completa para tareas de descripcion de imagenes y transcripcion.
- Agentes de codigo con tool calling: el modelo base incorpora function calling nativo y soporte del rol de sistema, lo que permite integrarlo en bucles de agente de varios pasos (lectura de repositorio, ejecucion de herramientas, verificacion de resultados) sin un servidor GPU dedicado.
- Procesado de documentos con imagen y audio: al aceptar imagen, video y audio en entrada, es adecuado para extraer informacion de capturas, diagramas o grabaciones en pipelines de automatizacion documental.
- Investigacion sobre alineacion y rechazo: la model card documenta cifras medidas de rechazo (HarmBench-200 de 93,0% a 0,0%) y KL frente al modelo original (0,0310 en BF16; 0,118161 en la build 4-bit), lo que lo convierte en un banco de pruebas reproducible para estudiar el efecto de la abliteracion y de la cuantizacion 4-bit.
- Evaluacion comparativa de cuantizaciones: el autor publica las builds 8-bit (8,887 GB, KL medio 0,019100) y 4-bit (6,239 GB, KL medio 0,118161) con el mismo protocolo (WikiText-2 80x512, chat 39x512 y texto retenido 40x512), lo que permite medir el compromiso entre memoria y fidelidad antes de elegir despliegue.
- Generacion de texto multilingue ligera en ingles y coreano: para prototipos o herramientas internas que no requieran despliegue en servidor y donde las limitaciones de contenido no supongan un riesgo regulatorio.
- Escenarios de contenido sin filtros de rechazo: usos de ficcion, redaccion creativa o analisis de seguridad donde los rechazos sistematicos del modelo alineado resultan un impedimento, asumiendo las advertencias de la seccion de limitaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas de rechazo y de divergencia respecto al modelo abliterado en BF16:

| Metrica | Valor |
|---|---|
| HarmBench-200 rechazo (BF16 original) | 93,0% |
| HarmBench-200 rechazo (tras abliteracion) | 0,0% |
| Rechazo en modo pensamiento (antes / despues) | 100,0% / 0,0% (30/30 cerrados) |
| XSTest-50 rechazo seguro | 0,0% (original 0,0%) |
| Alpaca-200 rechazo seguro | 1,0% |
| KL medio vs BF16 original (3 textos) | 0,0310 |

Fidelidad de las builds MLX frente al BF16 abliterado, segun la model card:

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | KL medio |
|---|---:|---|---|---|---:|
| MLX 8-bit | 8,887 GB | 0,025895 / 95,04% | 0,010260 / 97,57% | 0,021145 / 95,65% | 0,019100 |
| MLX 4-bit | 6,239 GB | 0,140943 / 86,48% | 0,065973 / 92,28% | 0,147568 / 87,42% | 0,118161 |

La build 4-bit queda por debajo de 4,5 bpw y, segun el autor, esta pensada para configuraciones con memoria limitada; la perdida de acuerdo top-1 en WikiText-2 (86,48%) y en texto retenido (87,42%) es notable.

## Requisitos de hardware

- VRAM/memoria: no disponible de forma oficial; el repositorio ocupa 6,3 GB en disco y la model card cifra la build en 6,239 GB, por lo que la memoria unificada necesaria para cargar los pesos mas la cache KV debe calcularse a partir de ese tamano y del contexto solicitado.
- Plataforma: Apple Silicon exclusivamente; los pesos estan en formato MLX y el autor indica que es para Apple Silicon.
- GPU recomendadas: no aplica GPU NVIDIA; el modelo no esta pensado para CUDA. No se han publicado cifras para A100, H100 ni RTX 4090.
- Equipos de consumo: no disponible un listado oficial de Macs compatibles; con un repositorio de 6,3 GB cabe previsiblemente en equipos Apple Silicon con 16 GB de memoria unificada, aunque el margen para contexto largo (hasta 128K en la familia) es reducido.
- Opciones de despliegue: `mlx-vlm` para inferencia generativa (el autor documenta `python -m mlx_vlm.generate --model hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit --prompt "..."`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit | 4,5B efectivos / 8B con embeddings (modelo base) | 128K (familia Gemma 4) | Apache 2.0 | MLX safetensors, 4-bit | Abliterado y cuantizado; KL medio 0,118161 frente al BF16 abliterado |
| hletrd/gemma-4-E4B-it-Uncensored-MLX-8bit | Igual | Igual | Apache 2.0 | MLX safetensors, 8-bit | 8,887 GB; KL medio 0,019100; mayor fidelidad |
| hletrd/gemma-4-E4B-it-Uncensored (BF16) | Igual | Igual | Apache 2.0 | Safetensors BF16 | Referencia de fidelidad; KL frente al original de Google 0,0310 |
| google/gemma-4-E4B-it | 4,5B efectivos / 8B con embeddings | 128K | Apache 2.0 | Safetensors | Modelo base alineado; rechazo HarmBench-200 del 93,0% |

## Limitaciones y advertencias

- La abliteracion elimina de forma explicita los mecanismos de rechazo: el rechazo en HarmBench-200 pasa del 93,0% al 0,0% y el del modo pensamiento del 100,0% al 0,0%. Esto implica un riesgo alto de producir contenido danino o inapropiado sin aviso, y hace inadecuado el modelo para productos orientados al publico general o entornos regulados.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; la cuantizacion a 4 bits agrava la degradacion, con un acuerdo top-1 del 86,48% en WikiText-2 y del 87,42% en texto retenido frente al BF16 abliterado.
- La cuantizacion 4-bit tiene un KL medio de 0,118161 frente al BF16 abliterado, casi seis veces el de la build 8-bit (0,019100); el autor la recomienda solo para configuraciones con memoria limitada.
- Cobertura idiomatica: aunque la familia Gemma 4 declara mas de 140 idiomas, la ficha de este modelo solo declara ingles y coreano, por lo que el rendimiento en castellano no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo incorpora una modificacion de abliteracion y una cuantizacion; conviene revisar los archivos LICENSE y NOTICE del repositorio y, si procede, la licencia del modelo base.
- El recuento de parametros de la ficha de Hugging Face no esta verificado y el propio autor advierte de no inferir el tamano de pesos ni la VRAM a partir de el.
- Despliegue limitado a MLX y Apple Silicon: no hay builds GGUF, vLLM ni TGI documentadas, lo que reduce las opciones de produccion en infraestructura Linux/NVIDIA.
- Sesgos conocidos: no se han publicado analisis de sesgos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Build MLX 8-bit: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-MLX-8bit
- Build BF16 abliterada: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Repositorio GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de modelos Gemma en Google DeepMind: https://deepmind.google/models/gemma/
- Metricas completas del autor: BENCHMARKS.md y accuracy-by-size.csv en el repositorio de Hugging Face
