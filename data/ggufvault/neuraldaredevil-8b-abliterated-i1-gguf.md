# ggufvault/NeuralDaredevil-8B-abliterated-i1-GGUF

## Resumen

NeuralDaredevil-8B-abliterated-i1-GGUF es un conjunto de cuantizaciones GGUF del modelo mlabonne/NeuralDaredevil-8B-abliterated, publicado por ggufvault. Se trata de una variante del modelo Daredevil-8B de 8.030 millones de parametros con arquitectura LlamaForCausalLM, afinada mediante DPO y sometida a un proceso de "abliteration" (eliminacion de mecanismos de rechazo) para reducir la censura en las respuestas generadas.

El modelo resuelve la necesidad de desplegar localmente un asistente conversacional sin filtros de seguridad estrictos en hardware de consumo. Su relevancia actual radica en que ofrece cuantizaciones no lineales iMatrix (IQ4_NL e IQ4_XS) con proteccion de tensores de embedding y salida en Q8_0, lo que reduce el tamano a 4,89-5,10 GB manteniendo calidad cercana a cuantizaciones mayores. La ventana de contexto maxima es de 8.192 tokens y la licencia es llama3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.248 (8,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw) e IQ4_XS (~4,25 bpw); variantes K-quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en el repo hermano ggufvault/NeuralDaredevil-8B-abliterated-GGUF |
| Idiomas soportados | no disponibles |
| Licencia | llama3 |
| Formato de pesos | GGUF (llama.cpp); repo de origen en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura estandar LlamaForCausalLM, un transformer decoder-only con 8,03B de parametros. La linea de ascendencia es mlabonne/NeuralDaredevil-8B-abliterated, derivado a su vez de mlabonne/Daredevil-8B-abliterated. El entrenamiento de preferencias combina DPO sobre el dataset mlabonne/orpo-dpo-mix-40k. La modificacion "abliterated" procede del modelo base y no de esta cuantizacion.

La cuantizacion la realiza ggufvault con llama.cpp mediante su perfil iMatrix i1. El corpus de calibracion es bartowski_v6 (GGUFVault v6 Hybrid: chat, tool calling, codigo y chain-of-thought), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Los parametros de paso son 40 chunks de 512 tokens (~20.480 tokens de calibracion). Se protege con Q8_0 los tensores de embedding y salida, y se usa la plantilla de chat de Llama 3 (compatible con --jinja). Los valores de muestreo por defecto de generacion_config.json son temperature=0,6 y top_p=0,9.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla Llama 3.
- Razonamiento y matematicas basicas a nivel de un modelo de 8B (ver benchmarks).
- Generacion y edicion de codigo, reforzada por el corpus de calibracion con instrucciones Python.
- Formato de funcion/tool calling segun los datos de calibracion, aunque no se detalla soporte nativo certificado.
- Respuestas sin filtros de seguridad estrictos fruto del proceso abliterated.
- Capacidades multilingues: no documentadas.
- No dispone de vision, audio ni modo thinking explicito.

## Casos de uso

- Asistente conversacional local sin filtros: util para escritura creativa o experimentacion con temas que otros modelos rechazan, gracias al proceso abliterated y a su despliegue en llama.cpp/Ollama/LM Studio.
- Prototipado de chatbots con plantilla Llama 3: la plantilla de chat integrada y el soporte --jinja permiten integrarlo directamente en pipelines de inferencia local.
- Generacion de codigo asistida en entornos aislados: el calibrado con instrucciones Python y su tamano compacto (~5 GB) lo hacen apto para complementos de IDE locales en GPU de consumo.
- Investigacion sobre cuantizacion: comparar IQ4_NL frente a IQ4_XS (y frente a K-quants del repo hermano) para medir trade-offs de calidad/tamano en tu propio hardware.
- Uso en entornos sin nube ni conectividad: al ser GGUF para llama.cpp, funciona 100% offline en portatil con 6 GB de VRAM/RAM.
- Generacion de datos sinteticos y realizacion de analisis de sesgo: util para estudiar el efecto del abliteration y de la cuantizacion sobre las respuestas del modelo.
- Evaluacion de agentes y tool calling en contexto corto (8.192 tokens): suficiente para tareas acotadas de un solo turno o cadenas breves.

## Benchmarks y rendimiento

Resultados reportados por el modelo base mlabonne/NeuralDaredevil-8B-abliterated (copiados en la model card):

| Benchmark | Puntuacion |
|---|---:|
| AI2 Reasoning Challenge (25-shot, accuracy normalizada) | 69,28 |
| HellaSwag (10-shot, accuracy normalizada) | 85,05 |
| MMLU (5-shot, accuracy) | 69,10 |
| TruthfulQA (0-shot, mc2) | 60,00 |
| Winogrande (5-shot, accuracy) | 78,69 |
| GSM8K (5-shot, accuracy) | 71,80 |

No se han publicado resultados especificos de las cuantizaciones IQ4_NL/IQ4_XS en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM minima segun cuantizacion: ~6,0 GB para IQ4_XS (4,89 GB de fichero) y ~6,2 GB para IQ4_NL (5,10 GB de fichero).
- GPU de consumo: cabe holgadamente en RTX 3060 12 GB, RTX 3070, RTX 4060 Ti, RTX 4070 y superiores; tambien cabe en GPUs de 8 GB con margen reducido para el contexto.
- GPU de datacenter recomendadas: A100, H100 y similares, aunque el modelo es pequeno para estas tarjetas y su uso tipico sera en consumer o workstation (RTX 4090).
- Despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI segun la informacion disponible; vLLM y TGI no constan soportados explicitamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El repo ocupa 10,0 GB en total (incluye ambas cuantizaciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| NeuralDaredevil-8B-abliterated-i1-GGUF (este) | 8,03B | 8.192 | llama3 | GGUF IQ4_XS/IQ4_NL con iMatrix; ~4,9-5,1 GB |
| mlabonne/NeuralDaredevil-8B-abliterated | 8,03B | 8.192 | llama3 | Modelo base sin cuantizar (safetensors originales) |
| ggufvault/NeuralDaredevil-8B-abliterated-GGUF | 8,03B | 8.192 | llama3 | K-quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| mlabonne/Daredevil-8B-abliterated | 8,03B | 8.192 | llama3 | Linea ascendente sin ajuste DPO Neural |

Alternativas generales de 7-8B comparables (Mistral, Llama 3.1 8B, Qwen 2.5 7B): no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El proceso abliterated del modelo base elimina mecanismos de rechazo; las respuestas pueden ser inapropiadas y el modelo no debe exponerse a usuarios sin moderacion previa.
- Riesgo de alucinacion propio de un modelo de 8B; los resultados de TruthfulQA (60 de mc2) reflejan precision limitada en verdades factuales.
- Contexto maximo de 8.192 tokens: insuficiente para documentos largos o conversaciones extensas sin resumen.
- Idiomas soportados no documentados; rendimiento en castellano no verificado.
- Licencia llama3: el uso comercial esta sujeto a los terminos de la licencia Llama 3 de Meta, que requieren cumplimiento de su politica de uso aceptable y, en algunos casos, la designacion de "Built with Llama".
- La cuantizacion de 4 bits introduce degradacion respecto al modelo en precision completa; los benchmarks reportados corresponden al modelo base, no a los GGUF.
- No se han publicado evaluaciones de tool calling real ni de latencia para estas cuantizaciones.

## Enlaces

- huggingface.co/ggufvault/NeuralDaredevil-8B-abliterated-i1-GGUF
- huggingface.co/mlabonne/NeuralDaredevil-8B-abliterated
- huggingface.co/mlabonne/Daredevil-8B-abliterated
- huggingface.co/ggufvault/NeuralDaredevil-8B-abliterated-GGUF (variantes K-quants)
- huggingface.co/datasets/mlabonne/orpo-dpo-mix-40k (dataset DPO)
- github.com/ggml-org/llama.cpp (runtime)
