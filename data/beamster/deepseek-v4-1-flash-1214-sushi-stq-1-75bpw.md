# beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw

## Resumen

DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw es una cuantizacion extrema del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek-AI, publicada por el usuario beamster y disenada especificamente para el motor de inferencia nativo de Apple Silicon llamado sushi. El modelo base es un transformer de tipo Mixture of Experts (MoE) con capacidad multimodal image-text-to-text y una ventana de contexto de hasta 1.048.576 tokens. La cuantizacion reduce los expertos enrutados a una media de 1,75 bits mediante la tecnica STQ (pair1, codewords bidimensionales), mientras que el tronco y el lm_head se mantienen a 6 bits (spec1) y los embeddings a 4 bits afines.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran escala en Macs de 192 GB o 256 GB de memoria unificada de forma completamente residente, y de forma parcialmente transmitida desde SSD en Macs de 48, 64, 96 o 128 GB. El repositorio ocupa 461,2 GB, de los cuales 120,2 GiB son pesos y 189,1 GiB son tablas Engram que se transmiten desde el disco. Incluye ademas la torre de vision en bf16 y tres etapas de decodificacion especulativa DSpark.

Es importante senalar que esta ficha describe una cuantizacion comunitaria, no el modelo oficial de DeepSeek-AI. Las especificaciones de arquitectura del modelo base (numero exacto de parametros totales y activos, composicion del entrenamiento) no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con torre de vision y etapas de decodificacion especulativa DSpark |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens |
| Tipos de cuantizacion | STQ pair1 a 1,75 bits (expertos enrutados), STQ spec1 a 6 bits (tronco y lm_head), 4 bits afines con g=64 (embeddings), FP8 E4M3 con escalas E8M0 (tablas Engram), bf16 (torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 461,2 GB (309,3 GiB en disco: 120,2 GiB de pesos y 189,1 GiB de tablas Engram) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Motor de inferencia | sushi (Apple Silicon, macOS 26.2 o superior) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con 40 capas y 384 expertos enrutados por capa, segun se detalla en la model card de la cuantizacion. La cuantizacion STQ aplica codewords bidimensionales (pair1-w16-v1) a los expertos enrutados con un promedio de 1,75 bits y orden de tile pair-major, mientras que el tronco y el lm_head usan STQ spec1-w15 a 6 bits. Los embeddings emplean cuantizacion afín de 4 bits con grupo de 64. Las tablas Engram se mantienen en los pesos originales FP8 E4M3 con escalas E8M0 y se transmiten desde SSD.

La cuantizacion incluye tres etapas de decodificacion especulativa DSpark con block_size=5 (expertos de etapa en STQ pair1 a 2 bits y tronco de etapa en STQ spec1 a 4 bits), asi como la torre de vision en bf16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text).
- Razonamiento de multiples pasos y cadenas de pensamiento, segun la categoria reasoning evaluada en la model card.
- Generacion de codigo y matematicas, con categorias especificas de evaluacion (code, math, stem).
- Capacidades multilingues, evaluadas en la categoria multilingual.
- Procesamiento de imagenes mediante la torre de vision incluida en bf16.
- Decodificacion especulativa integrada (DSpark, 3 etapas, block_size=5) para acelerar la generacion.
- Ventana de contexto de hasta 1.048.576 tokens, adecuada para documentos extensos y conversaciones de largo alcance.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Ejecucion local en Mac de alta memoria: el modelo cabe de forma residente en Macs de 192 GB o 256 GB de memoria unificada, permitiendo inferencia privada sin conexion a la nube para tareas de razonamiento y generacion de codigo.
- Procesamiento de documentos extensos: con hasta 1.048.576 tokens de contexto, se puede usar para resumir, analizar o hacer preguntas sobre libros, expedientes legales o bases de codigo completas en una sola pasada.
- Asistente de codigo en local: las categorias code y stem evaluadas en la model card indican que el modelo mantiene capacidad de generacion de codigo y contenido tecnico, adecuado para entornos de desarrollo con requisitos de privacidad.
- Analisis de imagenes y documentos escaneados: la torre de vision en bf16 permite tareas image-text-to-text como descripcion de imagenes o extraccion de informacion de capturas y diagramas.
- Investigacion y experimentacion en cuantizacion extrema: el modelo sirve como referencia para estudiar el impacto de STQ a 1,75 bits en calidad de generacion, con metricas publicadas por categoria.
- Evaluacion de motores de inferencia en Apple Silicon: util para comparar el rendimiento de sushi frente a otras soluciones en Macs con memoria unificada, especialmente en escenarios de streaming desde SSD.
- Chat conversacional multilingue: la categoria multilingual evaluada sugiere uso en conversaciones multi-turno en varios idiomas, aunque la lista exacta de idiomas no esta disponible.

## Benchmarks y rendimiento

La model card publica una evaluacion de calidad comparando la cuantizacion v2 con la v1 frente al modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, sobre 16 prompts y 8.192 tokens (7.855 posiciones hasta el primer EOS) en el motor sushi. Las metricas son valores de divergencia (menor es mejor) y el porcentaje entre parentesis indica la coincidencia top-1 con el modelo base.

| Categoria | 1.75bpw v1 | 1.75bpw v2 (top-1) | Delta vs v1 |
|---|---:|---:|---:|
| code | 0,0323 | 0,0240 (97,2 %) | -25,7 % |
| math | 0,0955 | 0,0578 (93,4 %) | -39,5 % |
| reasoning | 0,1735 | 0,1212 (85,7 %) | -30,1 % |
| design | 0,2329 | 0,1412 (89,0 %) | -39,4 % |
| wikitext | 0,2148 | 0,1644 (89,4 %) | -23,5 % |
| multilingual | 0,2052 | 0,1668 (91,4 %) | -18,7 % |
| story | 0,4019 | 0,2856 (81,4 %) | -28,9 % |
| stem | 0,1214 | 0,0919 (91,3 %) | -24,3 % |
| all | 0,1849 (87,6 %) | 0,1311 (89,8 %) | -29 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: disenado para Macs con 192 GB o 256 GB de memoria unificada de forma residente; en Macs de 48, 64, 96 o 128 GB funciona mediante streaming desde SSD.
- Almacenamiento: 309,3 GiB en disco (120,2 GiB de pesos y 189,1 GiB de tablas Engram), con un repositorio de 461,2 GB.
- GPU: requiere Apple Silicon con macOS 26.2 o superior; no se soportan GPU NVIDIA ni AMD segun la model card.
- Motor de despliegue: exclusivamente sushi (motor de inferencia nativo de Apple Silicon). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: la cuantizacion incluye decodificacion especulativa DSpark para acelerar la generacion, pero no se publican cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Motor / formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw (v2) | no disponible (MoE, 40 capas x 384 expertos) | 1.048.576 tokens | MIT | sushi / safetensors | Cuantizacion comunitaria a 1,75 bits para Apple Silicon |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MIT | no disponible | Modelo original de DeepSeek-AI |
| DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw (v1) | no disponible | no disponible | MIT | sushi / safetensors | Version anterior, con peor calidad (0,1849 frente a 0,1311 en all) |

No se dispone de datos suficientes para comparar con alternativas de otros autores o familias de modelos.

## Limitaciones y advertencias

- Cuantizacion extrema a 1,75 bits: la calidad se degrada de forma medible frente al modelo base, con una coincidencia top-1 global del 89,8 % y peor comportamiento en story (81,4 %) y reasoning (85,7 %).
- Dependencia exclusiva de Apple Silicon y macOS 26.2 o superior; no es ejecutable en GPU NVIDIA, AMD ni en Linux.
- Requiere el motor sushi; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- En Macs de 48 a 128 GB el modelo funciona por streaming desde SSD, lo que puede introducir latencia adicional no cuantificada.
- La lista de idiomas soportados no esta disponible; la evaluacion multilingual muestra la coincidencia mas baja tras story (91,4 %).
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad o alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia MIT heredada del modelo base; se recomienda revisar los terminos del modelo original de DeepSeek-AI antes de uso comercial.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor sushi: https://github.com/beamivalice/sushi
- Documentacion de uso de sushi: https://github.com/beamivalice/sushi/blob/main/docs/usage.md
- mlx-serve: https://github.com/ddalcu/mlx-serve
