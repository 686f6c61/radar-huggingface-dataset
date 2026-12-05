# matthew-sudo2/qwen3-1.7b-filbench-wsp-sonnet55extra

## Resumen

`matthew-sudo2/qwen3-1.7b-filbench-wsp-sonnet55extra` es un ajuste fino (fine-tuning) del modelo base Qwen3-1.7B-Base, publicado por el usuario matthew-sudo2 en Hugging Face. Se trata de un modelo causal de lenguaje de tipo transformer denso, con 1.720.574.976 parametros totales segun los pesos en safetensors, derivado directamente de la familia Qwen3 desarrollada por el equipo Qwen de Alibaba. El nombre del repositorio sugiere un entrenamiento orientado a tareas de "filbench" (probablemente un benchmark de filipino) con una variante de datos o metodologia identificada como "wsp-sonnet55extra", aunque la model card no documenta el proceso de ajuste.

El modelo hereda la arquitectura y el conocimiento del Qwen3-1.7B-Base, que fue preentrenado sobre 36 billones de tokens en 119 idiomas y con una ventana de contexto de 32.768 tokens. Sin embargo, el ajuste fino declara soporte unicamente para dos idiomas: tagalo (tl) y cebuano (ceb), lo que indica una especializacion en lenguas filipinas. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en que es un ejemplo de modelo pequeno (1,7B) especializado en idiomas de bajos recursos, un caso de uso cada vez mas frecuente para despliegues en entornos con recursos limitados. No obstante, la documentacion disponible es escasa: no se detallan los datos de ajuste, los hiperparametros ni los resultados de evaluacion especificos del fine-tuning, por lo que su rendimiento real en tareas filipinas debe validarse empiricamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) |
| Parametros totales | 1.720.574.976 (1,7B); 1,4B sin embeddings |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | No disponible (el repo solo contiene safetensors en precision original; no se publican GGUF ni otras variantes) |
| Idiomas soportados | Tagalo (tl), cebuano (ceb) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Capas | 28 |
| Cabezas de atencion | 16 para Q, 8 para KV (GQA) |
| Libreria | transformers (requiere >= 4.51.0) |
| Tamano del repo | 3,4 GB |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3, un transformer causal denso con 28 capas y atencion con query-key normalization (qk layernorm), una innovacion introducida en Qwen3 para mejorar la estabilidad del entrenamiento. Utiliza Grouped Query Attention (GQA) con 16 cabezas de consulta y 8 de clave-valor, lo que reduce el coste de memoria en inferencia. El preentrenamiento del modelo base Qwen3-1.7B-Base se realizo en tres etapas sobre 36 billones de tokens en 119 idiomas, con una tercera etapa dedicada a extender la longitud de secuencia hasta 32k tokens para mejorar la comprension de contexto largo.

Sobre el proceso de ajuste fino especifico de este repositorio no hay informacion en la model card: no se documentan el dataset utilizado, el numero de tokens de entrenamiento, si hubo RLHF/DPO, ni los hiperparametros. El nombre del repositorio ("filbench-wsp-sonnet55extra") sugiere un entrenamiento orientado a un benchmark de filipino, posiblemente con una mezcla de datos o una configuracion concreta, pero estos detalles no estan confirmados. Tampoco se indica si se aplicaron tecnicas como decodificacion especulativa o atencion lineal; al tratarse de un fine-tuning del base, se mantienen las caracteristicas arquitectonicas originales.

## Capacidades

- Generacion de texto en tagalo y cebuano, con conocimiento general heredado del preentrenamiento multilingue de Qwen3.
- Razonamiento basico y respuesta a preguntas, limitado por el tamano de 1,7B parametros.
- Generacion de codigo y matematicas a nivel basico, segun las capacidades del modelo base Qwen3-1.7B.
- Soporte de conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Capacidad multilingue restringida a los idiomas declarados (tl, ceb); el resto de idiomas no estan garantizados tras el ajuste.
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido (thinking mode) en este fine-tuning concreto.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Atencion al cliente en tagalo y cebuano: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32.768 tokens, adecuado para historiales de soporte largos en centros de contacto de Filipinas.
- Traduccion y localizacion de contenido: util para adaptar documentacion, interfaces o campanas de marketing a tagalo y cebuano, idiomas con menos recursos en modelos comerciales.
- Generacion de resumenes de documentos en filipino: con 32k de contexto puede resumir actas, articulos o correos extensos en estos idiomas.
- Clasificacion y extraccion de informacion: integrable en pipelines de procesamiento de texto para moderacion o analisis de sentimiento en redes sociales filipinas.
- Asistente educativo de bajo coste: al ser un modelo de 1,7B, puede desplegarse en hardware modesto para tutoria o practica de idiomas.
- Prototipado rapido de aplicaciones NLP en filipino: sirve como base para experimentos de investigacion en lenguas de bajos recursos, con licencia Apache 2.0 que facilita la iteracion.
- Chatbot embebido en dispositivos con GPU consumer: su tamano permite inferencia local en GPUs de gama media, util para aplicaciones offline en zonas con conectividad limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog y al informe tecnico de Qwen3 para las evaluaciones del modelo base, pero no se aportan metricas especificas del fine-tuning en tagalo o cebuano.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,5 GB solo para pesos, mas overhead de activaciones y cache KV (con 32k de contexto, la cache KV puede anadir varios GB).
- VRAM estimada en cuantizacion 8 bits: ~1,8 GB; en 4 bits: ~1 GB (aunque no se publican GGUF oficiales, es posible cuantizar con herramientas como llama.cpp o GPTQ/AWQ).
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4070, RTX 4090 para inferencia comoda; A100/H100 para despliegues de alta concurrencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 6 GB o mas en cuantizacion, y en 8 GB en fp16.
- Opciones de despliegue: transformers (requiere >= 4.51.0), text-generation-inference (TGI), vLLM, llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; para un modelo de 1,7B en una RTX 4090 se espera un throughput alto (cientos de tokens por segundo), pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| qwen3-1.7b-filbench-wsp-sonnet55extra | 1,7B | 32.768 | tl, ceb | Apache 2.0 | Fine-tuning especializado en filipino |
| Qwen/Qwen3-1.7B-Base | 1,7B | 32.768 | 119 idiomas | Apache 2.0 | Modelo base original, sin especializar |
| Qwen/Qwen3-1.7B | 1,7B | 32.768 | 119 idiomas | Apache 2.0 | Version instruct/chat del base |
| Modelos especializados en filipino de 1-2B | no disponible | no disponible | tl, ceb | variable | No se dispone de comparativas publicadas en la informacion |

La comparativa con alternativas especializadas en filipino no esta disponible en la informacion proporcionada; se recomienda evaluar empiricamente contra el modelo base y contra modelos multilingues de tamano similar.

## Limitaciones y advertencias

- Documentacion muy escasa: no se detallan datos de entrenamiento, hiperparametros ni evaluacion del fine-tuning, lo que dificulta reproducir o validar el modelo.
- Riesgo de alucinacion inherente a modelos de 1,7B, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Cobertura linguistica limitada a tagalo y cebuano; el rendimiento en otros idiomas puede degradarse respecto al modelo base.
- Posibles sesgos heredados del corpus de preentrenamiento de Qwen3, no evaluados en este fine-tuning.
- Sin soporte documentado de tool calling ni modo de razonamiento extendido, lo que limita su uso en agentes autonomos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene auditar el modelo antes de produccion.
- El nombre del repositorio sugiere un entrenamiento experimental ("sonnet55extra"), sin evidencia de validacion formal.
- No se publican versiones cuantizadas oficiales; la conversion a GGUF corre por cuenta del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/matthew-sudo2/qwen3-1.7b-filbench-wsp-sonnet55extra
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Informe tecnico (arXiv): https://arxiv.org/abs/2505.09388
