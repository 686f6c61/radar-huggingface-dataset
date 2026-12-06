# KrynexLabs/KrynexAI-1.5-250M-Instruct-Mobile-GGUF

## Resumen

KrynexAI-1.5-250M-Instruct-Mobile es un modelo de lenguaje de tipo causal (causal-LM) de pequeno tamano (SLM), con 229.688.064 parametros reales segun los pesos en safetensors, desarrollado por KrynexLabs. Se presenta como la version GGUF orientada a dispositivos moviles y entornos edge de la familia KrynexAI Main, derivada del modelo base SupraLabs/Supra2.1-Ultra. Su proposito es ofrecer generacion de texto conversacional e instrucciones en un paquete ligero que pueda ejecutarse localmente en hardware modesto.

La arquitectura es un transformer de tipo Llama con 32 capas, hidden size de 768, MLP con tamano intermedio de 1920 y activacion SwiGLU, 12 cabezas de atencion con head dim de 64 y GQA con 4 cabezas KV. El vocabulario es de 49.152 tokens, el contexto de 2.048 tokens y el modelo se entreno en bfloat16 sobre aproximadamente 40.400 millones de tokens, segun la model card.

Su relevancia actual radica en la categoria de modelos pequenos para inferencia on-device: con menos de 250 millones de parametros y distribucion en formato GGUF, es candidato a ejecutarse en moviles, navegadores o dispositivos embebidos con recursos limitados. La licencia Apache-2.0 facilita su adopcion comercial. No obstante, sus resultados en benchmarks son modestos y deben interpretarse en el contexto de su tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (SwiGLU, GQA, RoPE, tied embeddings) |
| Parametros totales | 229.688.064 (~250M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | GGUF (el repo distribuye pesos en formato GGUF; no se detallan los niveles concretos) |
| Idiomas soportados | Ingles (en), frances (fr), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF y safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer decoder-only estilo Llama: 32 capas, hidden size de 768, MLP intermedio de 1920 con activacion SiLU (SwiGLU), 12 cabezas de atencion con dimension de cabeza 64 y atencion con query grouping (GQA) de 4 cabezas KV, lo que reduce el coste de memoria del KV cache. Usa RoPE con theta 10.000, embeddings atados (tied embeddings) y un vocabulario de 49.152 tokens. La precision de entrenamiento y pesos es bfloat16.

Segun la model card, se entreno sobre aproximadamente 40.400 millones de tokens en una unica GPU A100 SXM. El modelo base es SupraLabs/Supra2.1-Ultra, y los datasets citados como fuente de entrenamiento son KrynexLabs/KrynexAI-Santa-Ana-Tusi-Pasco-Quechua, KrynexLabs/KrynexAI-Dataset-Mini-Top1 y KrynexLabs/KrynexAI-Dataset-Flash-Instruction. No se detalla en la informacion disponible si hubo RLHF, DPO u otra fase de alineacion posterior al preentrenamiento, ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto causal y respuesta a instrucciones en formato conversacional.
- Razonamiento basico y resolucion de tareas simples de conocimiento y sentido comun, limitado por su tamano.
- Soporte multilingue declarado para ingles, frances y chino.
- Orientado a despliegue on-device y edge (etiquetas on-device, edge-ai, lightweight).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte explicito de agentes o razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- No se documenta una plantilla de chat concreta mas alla de la naturaleza instruct del modelo.

## Casos de uso

- Asistentes conversacionales embebidos en aplicaciones moviles: el modelo, con 229M de parametros y contexto de 2.048 tokens, puede ejecutarse localmente en un telefono para respuestas de chat de corta duracion sin depender de la nube.
- Autocompletado y sugerencias de texto en editores ligeros: su baja huella de memoria permite integrarlo en herramientas de escritorio o web para sugerir frases, con latencia aceptable en CPU.
- Clasificacion y etiquetado de texto en pipelines edge: puede usarse para tareas de extraccion simple o categorizacion en dispositivos con recursos limitados, donde un modelo mayor no es viable.
- Prototipado rapido de aplicaciones de IA generativa: al ser Apache-2.0 y estar en GGUF, sirve para validar flujos de generacion de texto en local antes de escalar a modelos mayores.
- Educacion y demos de IA on-device: util para mostrar el funcionamiento de un LLM en hardware de consumo en talleres, cursos o pruebas de concepto.
- Traduccion y asistencia multilingue basica entre ingles, frances y chino en contextos de conversacion corta, siempre con revision humana dada la limitacion de calidad.
- Filtrado previo o preprocesado de texto en pipelines de datos: puede generar resumenes o normalizaciones de cadenas cortas en entornos con restricciones de energia.

## Benchmarks y rendimiento

Resultados publicados en la model card (0-shot):

| Benchmark | Shots | acc | acc_norm | Aleatorio |
|---|---|---|---|---|
| HellaSwag | 0 | 31,64 | 37,18 | 25,0 |
| PIQA | 0 | 65,78 | 64,91 | 50,0 |
| ARC-Easy | 0 | 57,11 | 50,46 | 25,0 |
| ARC-Challenge | 0 | 25,00 | 26,28 | 25,0 |
| Arithmark-v3 | 0 | 38,00 | 38,20 | no disponible |
| Open SLM leaderboard II | - | 20,64 | - | - |

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los pesos ocupan aproximadamente 0,46 GB (229,7M parametros x 2 bytes); en cuantizaciones GGUF de 4 bits, en torno a 0,15-0,2 GB, mas el KV cache segun contexto.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; el modelo se entreno en una A100 SXM, pero la inferencia cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en iGPU y CPU.
- Opciones de despliegue: transformers (safetensors, bfloat16), llama.cpp, Ollama y otros runtimes compatibles con GGUF; tambien es compatible con endpoints segun las etiquetas del repo.
- Latencia y throughput: no se han publicado datos de latencia ni throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KrynexAI-1.5-250M-Instruct-Mobile | ~250M | 2.048 | Apache-2.0 | Hugging Face (GGUF y safetensors) |
| SmolLM2-360M-Instruct | 360M | 8.192 | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 500M | 32.768 | Apache-2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | 1,1B | 2.048 | Apache-2.0 | Hugging Face |

Comparado con alternativas de la misma categoria, KrynexAI-1.5-250M ofrece el menor numero de parametros y el contexto mas corto (2.048 tokens), lo que reduce su huella pero limita tareas de contexto largo. No se dispone de comparaciones directas de rendimiento con estos modelos en la informacion proporcionada; los benchmarks propios del modelo son inferiores a los tipicos de SmolLM2-360M o Qwen2.5-0.5B, aunque no se aportan cifras comparativas verificadas.

## Limitaciones y advertencias

- Riesgo elevado de alucinacion y de respuestas incorrectas: con ~250M de parametros y resultados cercanos al azar en ARC-Challenge (25,00 acc), su fiabilidad en razonamiento es limitada.
- Contexto corto de 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Cobertura multilingue limitada a ingles, frances y chino; no se declara soporte de castellano.
- Sesgos conocidos: no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- No se detalla la fase de alineacion (RLHF/DPO) ni la composicion del dataset, lo que dificulta evaluar riesgos de contenido.
- Licencia Apache-2.0 permite uso comercial, modificacion y redistribucion manteniendo la atribucion; no obstante, conviene verificar el cumplimiento de la licencia del modelo base SupraLabs/Supra2.1-Ultra.
- Para produccion, se recomienda validacion humana y no usar el modelo como unica fuente en tareas criticas.

## Enlaces

- Hugging Face: https://huggingface.co/KrynexLabs/KrynexAI-1.5-250M-Instruct-Mobile-GGUF
- Modelo base: https://huggingface.co/SupraLabs/Supra2.1-Ultra
- Dataset KrynexAI-Santa-Ana-Tusi-Pasco-Quechua: https://huggingface.co/datasets/KrynexLabs/KrynexAI-Santa-Ana-Tusi-Pasco-Quechua
- Dataset KrynexAI-Dataset-Mini-Top1: https://huggingface.co/datasets/KrynexLabs/KrynexAI-Dataset-Mini-Top1
- Dataset KrynexAI-Dataset-Flash-Instruction: https://huggingface.co/datasets/KrynexLabs/KrynexAI-Dataset-Flash-Instruction
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
