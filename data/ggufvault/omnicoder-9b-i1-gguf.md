# ggufvault/OmniCoder-9B-i1-GGUF

## Resumen

OmniCoder-9B-i1-GGUF es la version cuantizada en formato GGUF del modelo Tesslate/OmniCoder-9B, un modelo de lenguaje de ~9.410 millones de parametros orientado a generacion de codigo y flujos de agentes. La cuantizacion la realiza el usuario ggufvault mediante llama.cpp con calibracion iMatrix (metodo i1), ofreciendo variantes no lineales IQ4_NL, IQ4_XS e IQ3_M. El modelo base deriva de Qwen/Qwen3.5-9B y emplea la arquitectura Qwen3_5ForConditionalGeneration, lo que indica un modelo multimodal (image-text-to-text) con capacidad de procesar imagenes ademas de texto.

La relevancia de esta ficha radica en que permite desplegar localmente un modelo de codigo y agentes de casi 9.400 millones de parametros en hardware de consumo, con tamanos de archivo entre 5,63 GB (IQ3_M) y 6,47 GB (IQ4_NL). El repositorio se publica bajo licencia Apache 2.0, lo que facilita su uso comercial, y es compatible con Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Los metadatos indican un total de 8.953.803.264 parametros en el Hub, mientras que la model card declara 9,41B; esta discrepancia se documenta sin resolver.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, image-text-to-text) |
| Parametros totales | 9,41B segun model card; 8.953.803.264 segun metadatos del Hub |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos de ejecucion usan `-c 8192`) |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw, 6,47 GB), IQ4_XS (~4,25 bpw, 6,31 GB), IQ3_M (~3,66 bpw, 5,63 GB); K-quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repo separado ggufvault/OmniCoder-9B-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proteccion de tensores de salida/embedding en Q8_0 |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, una variante de transformer multimodal que acepta entradas de texto e imagen (pipeline image-text-to-text en los tags). La model card no detalla el numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora atencion lineal o decodificacion especulativa. Los tags indican que el modelo base fue sometido a SFT (supervised fine-tuning) sobre Qwen3.5-9B, con enfasis en codigo y agentes; no se especifica el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion i1-GGUF utiliza calibracion iMatrix (importance matrix), un metodo que pondera la importancia de cada peso durante la cuantizacion para reducir la perdida de calidad en bits bajos. Las variantes IQ* son cuantizaciones no lineales que, segun la model card, superan a las K-quants equivalentes en tamano (por ejemplo, IQ4_NL frente a Q4_K_S, e IQ3_M frente a Q3_K_M). Los tensores de salida y embedding se mantienen en Q8_0 para preservar precision en las capas mas sensibles.

## Capacidades

- Generacion de texto y codigo en ingles, con especializacion declarada en tareas de programacion y agentes.
- Soporte de tool calling / function calling mediante formato ChatML con bloque `<tools>` y `<tool_call>`, segun la model card.
- Capacidad multimodal image-text-to-text (procesamiento de imagenes junto con texto), heredada de la arquitectura Qwen3.5.
- Soporte de conversaciones multi-turno mediante plantilla ChatML (`<|im_start|>`, `<|im_end|>`).
- Compatibilidad con flujos de agentes y razonamiento multi-paso (tags `agent`, `sft`).
- Integracion con servidores compatibles con OpenAI (`llama-server --jinja`) para tool calling nativo.
- No se documentan capacidades de audio, thinking mode explicito ni otros modos especiales en la informacion disponible.

## Casos de uso

- Asistente de programacion local: el modelo puede generar y explicar codigo en ingles ejecutandose en una GPU de consumo con la cuantizacion IQ4_XS (6,31 GB), lo que permite integrarlo en editores o terminales sin depender de APIs externas.
- Agente de automatizacion con tool calling: gracias al formato `<tool_call>` y a la compatibilidad con `llama-server --jinja`, puede invocar funciones externas (APIs, shell, bases de datos) en pipelines de agentes multi-paso.
- Revision de codigo en CI/CD: desplegado detras de un endpoint OpenAI-compatible, puede analizar diffs y sugerir correcciones en pull requests, con la ventaja de que los datos no salen de la infraestructura propia.
- Analisis de capturas y diagramas: al ser un modelo image-text-to-text, puede interpretar imagenes (por ejemplo, capturas de errores o diagramas de arquitectura) y responder preguntas tecnicas sobre ellas.
- Chat de soporte tecnico para desarrolladores: con plantilla ChatML y contexto configurable (los ejemplos usan 8192 tokens), puede mantener conversaciones multi-turno sobre documentacion o errores de codigo.
- Generacion de tests unitarios y documentacion: el modelo puede producir pruebas y comentarios a partir de fragmentos de codigo, aprovechando su entrenamiento SFT orientado a codigo.
- Despliegue en estaciones de trabajo sin GPU dedicada: con IQ3_M (5,63 GB y ~6,8 GB de RAM/VRAM minimos) puede ejecutarse en CPU o en GPUs de gama media-baja mediante llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM minima estimada segun la model card: ~7,9 GB para IQ4_NL, ~7,7 GB para IQ4_XS y ~6,8 GB para IQ3_M.
- GPU recomendadas: no se especifican modelos concretos en la informacion; por tamano, las cuantizaciones IQ4 caben en GPUs de 8-12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080) y las IQ3 en GPUs de 8 GB.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM para IQ3_M y 8-10 GB para IQ4_XS/IQ4_NL, segun los minimos declarados.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama serve`), Ollama (`ollama run hf.co/ggufvault/OmniCoder-9B-i1-GGUF:IQ4_XS`), LM Studio, Jan, KoboldCpp, Open WebUI y llama-swap.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de ejecucion: los ejemplos recomiendan `-ngl 99` (offload completo a GPU) y `-c 8192` como contexto de ejemplo; se sugiere activar Flash Attention cuando este soportado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OmniCoder-9B-i1-GGUF (este) | 9,41B (8,95B en Hub) | No disponible (ejemplos con 8192) | GGUF IQ4_NL/IQ4_XS/IQ3_M | Apache 2.0 | Cuantizacion iMatrix, multimodal image-text-to-text |
| Tesslate/OmniCoder-9B | 9,41B | No disponible | Pesos originales | Apache 2.0 | Modelo base sin cuantizar |
| Qwen/Qwen3.5-9B | ~9B | No disponible | Pesos originales | No disponible en la informacion | Linea upstream declarada |
| ggufvault/OmniCoder-9B-GGUF | 9,41B | No disponible | GGUF K-quants (Q8_0 a Q4_K_M) | Apache 2.0 | Mismo modelo con cuantizacion estandar |

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles (`language: en`); el rendimiento en castellano u otros idiomas no esta documentado.
- La longitud de contexto no se especifica en la informacion; los ejemplos usan 8192 tokens, pero no debe asumirse como limite oficial.
- Existe una discrepancia entre los parametros declarados en la model card (9,41B) y los metadatos del Hub (8.953.803.264); conviene verificar en el modelo base.
- Las cuantizaciones de 3 bits (IQ3_M) degradan la calidad respecto a 4 bits; para produccion se recomienda IQ4_XS o IQ4_NL.
- No se han publicado benchmarks que permitan validar el rendimiento real frente a otros modelos de codigo.
- Riesgo de alucinacion inherente a modelos de ~9B; no hay datos de mitigacion (RLHF/DPO) en la informacion.
- Aunque la licencia es Apache 2.0, el modelo base deriva de Qwen3.5-9B y no se detallan las condiciones de la linea upstream; conviene revisar la licencia de Qwen3.5 antes de uso comercial.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/OmniCoder-9B-i1-GGUF
- Modelo base: https://huggingface.co/Tesslate/OmniCoder-9B
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio K-quants: https://huggingface.co/ggufvault/OmniCoder-9B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Descarga directa IQ4_XS: https://huggingface.co/ggufvault/OmniCoder-9B-i1-GGUF/resolve/main/OmniCoder-9B.i1-IQ4_XS.gguf
