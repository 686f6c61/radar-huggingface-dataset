# ggufvault/NeuralDaredevil-8B-abliterated-i1-GGUF

## Resumen

NeuralDaredevil-8B-abliterated-i1-GGUF es un repositorio de archivos GGUF cuantizados del modelo mlabonne/NeuralDaredevil-8B-abliterated, publicado por el usuario ggufvault. El modelo base es un Llama de 8.030 millones de parametros derivado de la linea NeuralDaredevil/Daredevil-8B-abliterated de mlabonne, afinado con DPO sobre el dataset mlabonne/orpo-dpo-mix-40k y con un proceso de "abliteracion" orientado a reducir los rechazos del modelo en conversacion.

La relevancia de este repositorio es practica: ofrece cuantizaciones no lineales de tipo IQ (IQ4_NL e IQ4_XS) generadas con llama.cpp y calibradas con un corpus iMatrix mixto, pensadas para ejecutar el modelo en local con Ollama, llama.cpp, LM Studio, Jan u Open WebUI en GPU de consumo. El contexto maximo es de 8.192 tokens.

El modelo pesa 8.03B parametros y se distribuye bajo licencia llama3, con plantilla de chat Llama 3 y dos archivos de pesos de 4,89 GB y 5,10 GB respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.248 (~8,03 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw) e IQ4_XS (~4,25 bpw); los K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) estan en un repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | llama3 |
| Formato de pesos | GGUF (generado con llama.cpp; el modelo base en transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer tipo Llama (LlamaForCausalLM) de 8,03B parametros. El linaje indicado en la model card es mlabonne/NeuralDaredevil-8B-abliterated, a su vez derivado de mlabonne/Daredevil-8B-abliterated. El afinado declarado utiliza el dataset mlabonne/orpo-dpo-mix-40k y tecnicas DPO (entre los tags figuran "dpo" y "orpo"), y el nombre "abliterated" indica un proceso de abliteracion aplicado al modelo para reducir los comportamientos de rechazo.

Las cuantizaciones de este repositorio se han generado con llama.cpp mediante cuantizacion no lineal IQ con proteccion de tensores de salida/embedding en Q8_0 y perfil "sota_protect". La calibracion iMatrix emplea el corpus bartowski_v6 (GGUFVault v6 Hybrid: chat, herramientas, codigo y cadena de razonamiento), compuesto por calibration_datav5.txt de Bartowski, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con parametros de calibracion --chunks 40 y --chunk 512 (~20.480 tokens). No se dispone en la informacion proporcionada de datos sobre el numero de tokens de preentrenamiento ni de la composicion completa del dataset del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat Llama 3 (etiquetas de rol start_header_id/end_header_id y fin de turno eot_id).
- Razonamiento matematico y de sentido comun: el modelo base reporta resultados en GSM8k, ARC, HellaSwag, MMLU y Winogrande.
- Afinado para dialogo y respuesta sin rechazos (abliterado) gracias al ajuste DPO.
- Coherencia de cadena de razonamiento (CoT): el corpus de calibracion incluye ejemplos de CoT.
- Soporte de conversacion con system prompt y prompt de usuario mediante plantilla jinja2 embebida en el GGUF (compatible con --jinja).
- Thening mode / vision / audio / tool calling: no disponible en la informacion proporcionada.

## Casos de uso

- Chat local en escritorio: ejecutar el modelo IQ4_XS (4,89 GB) con Ollama o LM Studio en un portatil con GPU de 8 GB VRAM, manteniendo conversaciones de hasta 8.192 tokens de contexto.
- Asistente de codigo en CLI: cargar el GGUF con llama.cpp para autocompletado y explicacion de fragmentos de codigo, dado que la calibracion incluye ejemplos de Python de python_code_instructions_18k_alpaca.
- Generacion de contenido creativo sin filtros corporativos: la variante abliterated reduce los rechazos del modelo en tareas de escritura creativa y roleplay, util en entornos de investigacion controlados.
- Prototipado de aplicaciones conversacionales offline: usar el modelo como backend de Open WebUI en una red sin conexion a Internet, aprovechando el formato GGUF y la plantilla jinja2 compatible con --jinja.
- Evaluacion de cuantizaciones: comparar IQ4_NL frente a IQ4_XS en la misma tarea para medir la perdida de calidad frente al modelo base de 8,03B en un corpus propio.
- Investigacion sobre sesgos y abliteracion: usar el modelo para analizar el efecto de la abliteracion y el DPO sobre el comportamiento de rechazo y la calidad de las respuestas en benchmarks de sentido comun.

## Benchmarks y rendimiento

Resultados reportados por el modelo base (mlabonne/NeuralDaredevil-8B-abliterated), copiados en la model card; no hay benchmarks propios para las cuantizaciones IQ4_NL e IQ4_XS:

| Benchmark | Puntuacion |
|---|---:|
| ARC (25-shot, accuracy normalizada) | 69,28 |
| HellaSwag (10-shot, accuracy normalizada) | 85,05 |
| MMLU (5-shot, accuracy) | 69,1 |
| TruthfulQA (0-shot, mc2) | 60 |
| Winogrande (5-shot, accuracy) | 78,69 |
| GSM8k (5-shot, accuracy) | 71,8 |

No se han publicado resultados de benchmarks especificos de las cuantizaciones IQ en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~6,0 GB para IQ4_XS y ~6,2 GB para IQ4_NL segun la tabla del repositorio (incluyendo overhead de contexto y runtime).
- Tamano en disco: 4,89 GB (IQ4_XS) y 5,10 GB (IQ4_NL).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060 Ti/3070/4060 Ti, RTX 4070, RTX 4090, A10, L4). En A100/H100 sobra capacidad, pero el modelo esta pensado para despliegue local.
- Cabe en GPU de consumo: si, en GPUs de 8 GB o mas con cuantizacion IQ4; en GPUs de 6 GB requiere descarga parcial a RAM o cuantizacion mas agresiva no incluida en este repositorio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (y cualquier runtime兼容 con GGUF).
- Latencia y throughput: no disponible en la informacion proporcionada.
- Defaults de muestreo del modelo base: temperature=0,6, top_p=0,9.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks base | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| ggufvault/NeuralDaredevil-8B-abliterated-i1-GGUF | 8,03 B | 8.192 | ARC 69,28; MMLU 69,1; GSM8k 71,8 (heredados) | llama3 | GGUF IQ4_NL / IQ4_XS |
| mlabonne/NeuralDaredevil-8B-abliterated | 8,03 B | 8.192 | ARC 69,28; MMLU 69,1; GSM8k 71,8 | llama3 | Safetensors (transformers) |
| ggufvault/NeuralDaredevil-8B-abliterated-GGUF | 8,03 B | 8.192 | no disponible | llama3 | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| mlabonne/Daredevil-8B-abliterated | 8,03 B | no disponible | no disponible | llama3 | Safetensors |

No se dispone de datos comparativos con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion reduce los rechazos del modelo; puede producir contenido inapropiado o no alineado con politicas de seguridad, por lo que requiere filtros y supervision en produccion.
- Riesgo de alucinacion propio de un modelo de 8B; no se han publicado evaluaciones adicionales de fiabilidad en la informacion disponible.
- Ventana de contexto limitada a 8.192 tokens; no es adecuado para documentos muy largos sin estrategias de troceado o recuperacion.
- Idiomas soportados no declarados; no hay garantia de calidad en castellano mas alla del soporte multilingue generico del modelo base.
- Licencia llama3: existen restricciones y condiciones de uso (incluida una politica de uso aceptable) que deben revisarse antes de uso comercial.
- Los benchmarks reportados corresponden al modelo base sin cuantizar; las cuantizaciones IQ4 introducen perdida adicional de precision no medida en la informacion disponible.
- Las cuantizaciones IQ* requieren versiones relativamente recientes de llama.cpp/Ollama para cargarse.
- No se declara soporte de tool calling, vision ni audio en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/NeuralDaredevil-8B-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/mlabonne/NeuralDaredevil-8B-abliterated
- Linaje upstream: https://huggingface.co/mlabonne/Daredevil-8B-abliterated
- Repositorio de K-quants estaticos: https://huggingface.co/ggufvault/NeuralDaredevil-8B-abliterated-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Dataset de afinado: https://huggingface.co/datasets/mlabonne/orpo-dpo-mix-40k
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo IQ4_XS: https://huggingface.co/ggufvault/NeuralDaredevil-8B-abliterated-i1-GGUF/resolve/main/NeuralDaredevil-8B-abliterated.i1-IQ4_XS.gguf
- Archivo IQ4_NL: https://huggingface.co/ggufvault/NeuralDaredevil-8B-abliterated-i1-GGUF/resolve/main/NeuralDaredevil-8B-abliterated.i1-IQ4_NL.gguf
