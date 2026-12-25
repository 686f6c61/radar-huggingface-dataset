# ggufvault/Qwen3.5-0.8B-weight-space-programming-i1-GGUF

## Resumen

Qwen3.5-0.8B-weight-space-programming-i1-GGUF es la version cuantizada en formato GGUF del modelo RikiyaT/Qwen3.5-0.8B-weight-space-programming, un derivado de Qwen/Qwen3.5-0.8B orientado a tareas de programacion en espacio de pesos (weight-space programming). El repositorio lo publica el usuario ggufvault y ofrece archivos con cuantizacion no lineal del tipo IQ (IQ4_NL, IQ4_XS e IQ3_M) generados con llama.cpp y una matriz de importancia (imatrix) calibrada sobre un corpus hibrido multitarea.

El modelo base es un transformer multimodal de la familia Qwen3.5, con arquitectura Qwen3_5ForConditionalGeneration, 772.845.888 parametros en los metadatos del Hub (873 millones segun la model card) y soporte de entrada imagen-texto, aunque la pipeline declarada es text-generation. Su relevancia radica en que permite ejecutar localmente un modelo conversacional con plantilla ChatML compatible con razonamiento y tool calling en hardware muy modesto, gracias a cuantizaciones de 3 y 4 bits.

La licencia Apache 2.0 facilita su integracion en productos comerciales, y el repositorio declara compatibilidad con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 772.845.888 (metadatos del Hub); 873M segun la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (imatrix, proteccion de tensores de salida y embeddings en Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, propia de la familia Qwen3.5, e incluye soporte de vision segun la plantilla Jinja2 embebida en el GGUF (etiquetas de vision y video en la plantilla). El origen del ajuste especifico es el modelo base RikiyaT/Qwen3.5-0.8B-weight-space-programming, derivado a su vez de Qwen/Qwen3.5-0.8B; no se detallan en la informacion disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

La cuantizacion se realizo con llama.cpp usando cuantizaciones no lineales IQ con imatrix, calibradas sobre el corpus bartowski_v6 (GGUFVault v6 Hybrid, con mezcla de chat, herramientas, codigo y cadena de pensamiento). La composicion del dataset de calibracion incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Se aplica proteccion de tensores (perfil sota_protect) con tensores de salida y embeddings en Q8_0.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML (compatible con etiquetas think).
- Tool calling / function calling mediante bloques `<tool_call>` en la plantilla.
- Soporte multimodal imagen-texto segun la plantilla embebida (etiquetas de vision y video), aunque la pipeline es text-generation.
- Razonamiento con modo pensamiento (chat template "Thinking-Ready").
- Capacidades de codigo y matematicas potenciadas por el ajuste de weight-space programming y la calibracion en gsm8k y python_code_instructions.
- Ejecucion local en runtimes GGUF: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente de codigo local en portatil: con cuantizacion IQ4_NL o IQ3_M, el modelo cabe en memoria de CPU o GPU integrada y permite autocompletado y explicacion de codigo sin conexion, util en entornos con restricciones de privacidad.
- Agentes ligeros con tool calling: la plantilla ChatML incluye soporte de herramientas, por lo que puede invocar funciones en pipelines de automatizacion domesticos o prototipos.
- Atencion al cliente en el borde: al ser un modelo de menos de 1000 millones de parametros, se puede desplegar en dispositivos con recursos limitados para respuestas conversacionales de baja latencia.
- Prototipado rapido de aplicaciones de vision-texto: la plantilla soporta imagenes y video, lo que permite experimentar con descripcion de imagenes o extraccion de texto en Local.
- Educacion y tutoria de programacion: el ajuste orientado a weight-space programming y la calibracion en codigo Python lo hacen adecuado para explicar algoritmos y corregir ejercicios.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece varios niveles (IQ4_NL, IQ4_XS, IQ3_M), ideal para medir el compromiso calidad-tamano en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre aproximadamente 0,5 y 0,7 GB para IQ3_M y entre 0,8 y 1,0 GB para IQ4_XS/IQ4_NL, considerando 773 a 873 millones de parametros y cabeceras del runtime (estimacion orientativa; el tamano del repo es 1.8 GB e incluye todos los archivos).
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; funciona tambien en CPU.
- Cabe en GPU de consumo: si, en RTX 3050, RTX 4060, GTX 1660 y similares; incluso en iGPU modernas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.
- Latencia y throughput: no disponibles de forma oficial; en un modelo de este tamano se espera inferencia en tiempo real en CPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ggufvault/Qwen3.5-0.8B-weight-space-programming-i1-GGUF | 773M–873M | no disponible | Apache 2.0 | GGUF en Hugging Face |
| ggufvault/Qwen3.5-0.8B-weight-space-programming-GGUF | mismos | no disponible | Apache 2.0 | GGUF K-quants en Hugging Face |
| Qwen/Qwen3.5-0.8B | 0.8B | no disponible | Apache 2.0 | Hugging Face |

La diferencia principal entre las tres variantes es el formato y el metodo de cuantizacion, no la arquitectura base.

## Limitaciones y advertencias

- Modelo de menos de 1000 millones de parametros: alta probabilidad de alucinacion en conocimiento factual y menor fidelidad en razonamiento complejo en comparacion con modelos de mayor tamano.
- No se dispone de informacion sobre sesgos del modelo; conviene evaluarlo antes de usarlo en produccion.
- La longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base procede de Qwen y puede estar sujeto a terminos adicionales de los autores originales.
- La cuantizacion IQ3_M introduce perdidas de calidad notables frente a IQ4_NL; se recomienda validar tareas concretas antes de elegirlo.
- El soporte multimodal depende de la plantilla, pero la pipeline declarada es text-generation y no hay confirmacion de pesos de vision en esta cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-0.8B-weight-space-programming-i1-GGUF
- Version K-quants: https://huggingface.co/ggufvault/Qwen3.5-0.8B-weight-space-programming-GGUF
- Modelo base ajustado: https://huggingface.co/RikiyaT/Qwen3.5-0.8B-weight-space-programming
- Modelo Qwen3.5-0.8B original: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
