# AlperKTS/KTS-Bilge-9B-Sohbet-GGUF

## Resumen

KTS-Bilge-9B-Sohbet-GGUF es la version cuantizada en formato GGUF del modelo de conversacion KTS-Bilge-9B-Sohbet, un modelo de 9.000 millones de parametros basado en la arquitectura Qwen3 y desarrollado por el autor independiente AlperKTS (KTS) sobre el modelo base BILGEM-AI/Bilge-9B-base. Esta disenado especificamente para generacion de texto conversacional en turco e ingles, con un enfoque claro en la fluidez y naturalidad del turco.

El modelo resuelve el problema de disponer de un asistente conversacional de calidad en turco que pueda ejecutarse en hardware de consumo. Al ofrecerse en cuantizaciones GGUF (Q4_K_M, Q5_K_M, Q8_0 y BF16), es compatible con llama.cpp, Ollama y LM Studio, lo que permite desplegarlo en GPU consumer de 8 a 12 GB de VRAM o incluso en CPU. Las cuantizaciones Q4_K_M y Q5_K_M se han calibrado con un imatrix especifico para turco y tensores de embedding/output en Q8_0, una decision tecnica orientada a preservar la morfologia aglutinante del turco.

Es relevante ahora porque cubre un nicho poco atendido: modelos conversacionales abiertos de tamano medio con calidad nativa en turco, con soporte de contexto de hasta 40.960 tokens y una licencia comunitaria propia (bilge-community-1.0) que permite su uso fuera del ecosistema de modelos mayoritariamente anglocentricos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, familia Qwen3 |
| Parametros totales | 9B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens (40K) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0, BF16 (GGUF) |
| Idiomas soportados | Turco (tr), Ingles (en) |
| Licencia | bilge-community-1.0 (licencia "other") |
| Formato de pesos | GGUF (safetensors en el repo BF16 base) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only de 9.000 millones de parametros. El modelo base es BILGEM-AI/Bilge-9B-base, sobre el que AlperKTS realizo un proceso de ajuste supervisado (SFT) con QLoRA seguido de optimizacion por preferencias (DPO). El resultado es la variante conversacional KTS-Bilge-9B-Sohbet, de la que este repositorio es la version cuantizada en GGUF.

El entrenamiento combino multiples datasets, con fuerte presencia de datos en turco: MarulAI/Marul-SFT-TR, cisimcik/turkish-chat-max-25k, serhatkagans/turkish-chat-sft-v3, AlicanKiraz0/Turkce-Atlas-Instruct, AlicanKiraz0/Turkish-SFT-Dataset-v1.0, TFLai/OpenOrca-tr-1-million-sharegpt, merve/turkish_instructions y Quardo/Turkish-Chat_GPT-4O, junto con datasets generales en ingles como teknium/OpenHermes-2.5 y HuggingFaceH4/ultrafeedback_binarized. Para la fase DPO se emplearon malhajar/distilabel-intel-orca-dpo-pairs-tr y veripazari/Turkish-STEM-DPO-Dataset. La innovacion tecnica destacable de esta version GGUF es el uso de un imatrix calibrado especificamente con texto turco para las cuantizaciones Q4_K_M y Q5_K_M, ademas de mantener los tensores de embedding y output en Q8_0 para reducir la perdida de calidad en un idioma con alta carga morfologica.

## Capacidades

- Generacion de texto conversacional multi-turno en turco e ingles, con formato de chat ChatML.
- Redaccion de texto natural, literatura y poesia en turco, segun el prompt de sistema recomendado por el autor.
- Traduccion entre turco e ingles.
- Razonamiento matematico y logico basico, con instrucciones para verificar pasos antes de responder.
- Generacion de codigo (con advertencia del autor sobre el uso de repeat_penalty).
- Soporte de plantilla Jinja para chat (flag `--jinja` en llama.cpp).
- Capacidades de agente, tool calling y modo de razonamiento extendido: no disponibles en esta variante conversacional; el autor las ofrece en el modelo hermano KTS-Bilge-9B-Reasoning.

## Casos de uso

- Asistente conversacional en turco para atencion al cliente: el modelo gestiona conversaciones multi-turno con hasta 40K tokens de contexto, lo que permite mantener el historial completo de una sesion de soporte sin truncar.
- Chatbot de proposito general desplegado en local con Ollama: con la cuantizacion Q5_K_M (6,34 GiB) funciona en una GPU de 8-12 GB o en CPU, adecuado para entornos con requisitos de privacidad donde no se quiere enviar datos a la nube.
- Generacion de contenido editorial y literario en turco: el prompt de sistema recomendado enfatiza un turco natural, original y fluido, lo que lo hace util para redaccion de articulos, poemas y textos creativos.
- Traduccion turco-ingles en pipelines de documentacion: el modelo maneja ambos idiomas de forma nativa y puede integrarse via llama-server con API compatible con OpenAI.
- Educacion y tutoria en turco: el modelo esta instruido para resolver problemas de matematicas y logica verificando los pasos, lo que lo hace apto para asistencia educativa en asignaturas STEM.
- Prototipado rapido en Google Colab: el autor proporciona un notebook de Colab y la version Q4_K_M (5,56 GiB) cabe en GPUs T4 de entorno gratuito.
- Integracion en aplicaciones de escritorio con LM Studio: la cuantizacion Q4_K_M o Q5_K_M permite ofrecer un asistente turco local dentro de herramientas de productividad sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo proporciona mediciones de velocidad de inferencia en una RTX 3090 con contexto de 8K:

| Cuantizacion | Tamano | VRAM usada | Velocidad (RTX 3090, 8K ctx) |
|---|---|---|---|
| Q4_K_M | 5,56 GiB | +6,5 GiB | 111,7 tok/s |
| Q5_K_M | 6,34 GiB | +7,3 GiB | 97,7 tok/s |
| Q8_0 | 8,94 GiB | +9,9 GiB | 74,6 tok/s |
| BF16 | 16,83 GiB | +17,2 GiB | 41,2 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: 8 GB con Q4_K_M, 8-12 GB con Q5_K_M (recomendada por el autor), 12 GB o mas con Q8_0, y 20-24 GB con BF16.
- GPU recomendadas: RTX 3090 (mediciones oficiales a 111,7 tok/s con Q4_K_M), cualquier GPU consumer de 8 GB o mas; para BF16 se requiere una GPU de 24 GB como RTX 4090 o A100.
- Cabe en GPU consumer: si, desde una GPU de 8 GB con Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp (CLI y llama-server con API compatible con OpenAI), Ollama (`ollama run hf.co/AlperKTS/KTS-Bilge-9B-Sohbet-GGUF:Q5_K_M`), LM Studio, y Transformers/vLLM para la version BF16 del repo base.
- Latencia y throughput: 111,7 tok/s con Q4_K_M, 97,7 tok/s con Q5_K_M, 74,6 tok/s con Q8_0 y 41,2 tok/s con BF16, medidos en RTX 3090 con contexto de 8K.
- Ajustes recomendados: temperature 0.60, top_p 0.90, top_k 20, min_p 0.05, presence_penalty 0.00, repeat_penalty 1.00 (critico: valores mayores de 1.0 degradan la morfologia turca y la generacion de codigo), max_tokens 1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| KTS-Bilge-9B-Sohbet-GGUF | 9B | 40K | tr, en | bilge-community-1.0 | GGUF |
| KTS-Bilge-9B-Reasoning-GGUF | 9B | no disponible | tr, en | bilge-community-1.0 | GGUF |
| BILGEM-AI/Bilge-9B-base | 9B | no disponible | tr, en | no disponible | safetensors |
| Qwen3-8B (referencia de arquitectura) | 8B | no disponible en la informacion | multilingue | no disponible | safetensors/GGUF |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La principal diferencia de KTS-Bilge-9B-Sohbet frente a su hermano Reasoning es el enfoque: esta variante esta optimizada para conversacion directa, mientras que la variante Reasoning anade modo de razonamiento por pasos y tool calling mediante un pipeline SFT, DPO y GRPO.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado mayoritariamente con datos en turco, el sesgo cultural y linguistico estara orientado a Turquia.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; como todo modelo de 9B, puede inventar datos en tareas de conocimiento.
- Limitaciones de contexto e idioma: el modelo esta optimizado para turco e ingles; su rendimiento en otros idiomas no esta garantizado. El contexto maximo es de 40K tokens, pero las mediciones de rendimiento se hicieron con 8K.
- Restricciones de licencia: la licencia bilge-community-1.0 es una licencia comunitaria propia; debe revisarse el archivo LICENSE antes de cualquier uso comercial. El autor indica explicitamente que esta es una version comunitaria independiente y no una publicacion oficial ni certificada por TUBITAK/BILGEM.
- Caveat de produccion: el autor advierte que repeat_penalty debe mantenerse en 1.0; valores superiores degradan la estructura de sufijos del turco y la generacion de codigo. Ademas, esta variante no incluye tool calling ni modo de razonamiento, por lo que no es adecuada para flujos de agentes.
- El recuento de parametros de 9B proviene del nombre del modelo y no ha sido verificado; no deben inferirse tamanos de pesos ni VRAM a partir de ese dato.

## Enlaces

- Repositorio GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet-GGUF
- Modelo base BF16: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Variante Reasoning: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning
- Reasoning GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF
- Notebook de Colab: https://colab.research.google.com/gist/alperktt/649751c48a6cc0fdede69793aeee65ad/KTS_Bilge_9B_Sohbet_Colab.ipynb
- Licencia Bilge: https://bilge.gov.tr/license
