# 169Pi/Alpie-Core

## Resumen

Alpie Core es un modelo de razonamiento de 32.000 millones de parametros derivado de DeepSeek-R1-Distill-Qwen-32B, publicado por 169Pi y distribuido en cuantizacion de 4 bits NF4 con doble cuantizacion. Su propuesta principal es ofrecer capacidades de razonamiento de un modelo de 32B en un espacio de memoria de aproximadamente 20 GB de RAM o VRAM, lo que permite ejecutarlo en GPUs de gama alta para consumo en lugar de requerir hardware de centro de datos. La arquitectura subyacente es Qwen2 (transformer denso) y mantiene la ventana de contexto de 65.000 tokens del modelo base, con una longitud maxima de salida de 16.384 tokens.

El modelo se ha ajustado mediante SFT con LoRA y QLoRA (rango 16, alpha 16, dropout 0,05) sobre 8 GPU NVIDIA H100-80GB durante 408 horas, combinando datos sinteticos ricos en STEM, razonamiento y codigo con datos curados de derecho, contexto indio y examenes competitivos. El autor reporta resultados destacados en GSM8K (92,75%), MMLU (81,28%) y SWE-Bench Verified (57,8%), presentandose como uno de los primeros modelos de razonamiento ajustados en 4 bits desarrollados en India. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen2 (base: DeepSeek-R1-Distill-Qwen-32B) |
| Parametros totales | 32.000 millones (cuantizados a 4 bits) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 65.000 tokens (maximo de salida: 16.384 tokens) |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (bitsandbytes); FP16 como base de computo |
| Idiomas soportados | Ingles e hindi (incluye hinglish) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Alpie Core parte de DeepSeek-R1-Distill-Qwen-32B, un transformer denso de la familia Qwen2 con 32.000 millones de parametros. Sobre esa base se aplico un ajuste supervisado (SFT) con LoRA y QLoRA de rango 16 y alpha 16, manteniendo los pesos en 4 bits NF4 con doble cuantizacion y computo en FP16. El proceso se estructuro en tres fases: destilacion multietapa, SFT y alineamiento de seguridad. El entrenamiento se ejecuto en 8 GPU NVIDIA H100-80GB durante 408 horas, y el autor estima una eficiencia de entrenamiento entre 2 y 3 veces superior a la de un ajuste equivalente en FP16.

Los datos de entrenamiento combinan conjuntos abiertos curados con datos sinteticos propietarios generados por LLM, con dominios que cubren matematicas, programacion, razonamiento, ciencia, examenes competitivos indios (JEE, NEET, UPSC), derecho y contenido multilingue en hindi e hinglish. El autor atribuye a los datos sinteticos una mejora del 15-20% en STEM y programacion. El ajuste hizo enfasis en seis areas: comprension del usuario y claridad, seguridad y guias eticas, comunicacion transparente de limites de conocimiento, manejo de temas complejos y sensibles, y calidad pedagogica de las respuestas.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con soporte de modo de pensamiento (etiquetas think) heredado del modelo base.
- Razonamiento matematico avanzado: el autor reporta 92,75% en GSM8K, 70,00% en MATH-500 y 47,34% en AIME.
- Generacion y resolucion de codigo, incluyendo tareas de ingenieria de software del mundo real (SWE-Bench Verified 57,8%).
- Conocimiento general y cientifico: MMLU 81,28%, MMLU-Pro 64,78%, GPQA Diamond 40,91%, ARC Challenge 67,58%.
- Razonamiento de sentido comun: HellaSwag 84,66%, CommonSenseQA 87,06%, Winogrande 79,53%, PIQA 83,24%.
- Contexto largo de hasta 65.000 tokens para razonamiento sobre documentos extensos y multiples fuentes.
- Capacidades multilingues limitadas a ingles e hindi (con soporte de hinglish).
- Contexto indio especializado: examenes competitivos, derecho y terminologia local.
- Soporte de conversacion multi-turno y formato compatible con text-generation-inference y endpoints.
- No se menciona soporte explicito de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Resolucion de problemas matematicos y cientificos: el modelo puede abordar problemas de competicion (AIME, MATH-500) y ejercicios de nivel universitario gracias a su modo de razonamiento multi-paso y su entrenamiento especifico en STEM, con una ventana de 65.000 tokens que permite incluir enunciados largos y contexto adicional.
- Asistencia en ingenieria de software: con un 57,8% en SWE-Bench Verified, puede utilizarse para resolver issues reales de repositorios, generar parches y explicar cambios en codigo, integrándose en flujos de revision o en pipelines de CI/CD como asistente de correccion.
- Preparacion de examenes competitivos indios: su entrenamiento en JEE, NEET y UPSC lo hace adecuado para plataformas de tutorizacion que generan explicaciones pedagogicas paso a paso en ingles o hindi.
- Razonamiento sobre documentos largos: los 65.000 tokens de contexto permiten analizar articulos de investigacion, contratos o expedientes legales completos y responder preguntas que requieren sintetizar informacion de varias secciones.
- Atencion al cliente en hindi e ingles: puede gestionar conversaciones multi-turno en ambos idiomas, incluyendo hinglish, con respuestas directas y alineadas con guias de seguridad, lo que resulta util para mercados del sur de Asia.
- Analisis legal asistido: el entrenamiento con datos de derecho indio permite resumir normativa, explicar conceptos juridicos y responder consultas preliminares, siempre con supervision humana por el riesgo de alucinacion.
- Despliegue en hardware de gama alta para consumo: al requerir aproximadamente 20 GB de RAM o VRAM en 4 bits, puede ejecutarse en una unica RTX 4090 o A6000 para prototipos, demos internas o entornos de desarrollo sin acceso a infraestructura de centro de datos.

## Benchmarks y rendimiento

| Benchmark | Alpie Core (4-bit) | Categoria |
|---|---:|---|
| MMLU (5-shot) | 81,28% | Conocimiento general |
| MMLU-Pro | 64,78% | Conocimiento general |
| GSM8K (8-shot) | 92,75% | Matematicas |
| MATH-500 | 70,00% | Matematicas avanzadas |
| AIME | 47,34% | Matematicas avanzadas |
| GPQA Diamond | 40,91% | QA de nivel de posgrado |
| BBH | 85,12% | Razonamiento |
| AGIEval | 64,98% | Inteligencia general |
| SWE-Bench Verified | 57,8% | Ingenieria de software |
| MBPP | 75,20% | Programacion |
| HumanEval | 57,23% | Programacion |
| TruthfulQA (MC2) | 60,05% | Veracidad |
| ARC Challenge | 67,58% | Ciencia |
| HellaSwag | 84,66% | Sentido comun |
| CommonSenseQA | 87,06% | Sentido comun |
| Winogrande | 79,53% | Razonamiento de sentido comun |
| PIQA | 83,24% | Razonamiento fisico |

El autor publica graficas comparativas frente a DeepSeek-V2, Qwen2.5 72B, Llama 3.1 405B, Gemma-3 27B-PT y Mistral-Small-24B, y afirma que Alpie Core ocupa la primera posicion en SWE-Bench Verified y la tercera en Humanity's Last Exam dentro de esa comparativa. Los valores numericos de esos modelos no se detallan en la informacion disponible, por lo que no se reproducen aqui. No se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM minima estimada: 20 GB para inferencia en 4 bits NF4, segun el autor.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB), RTX A6000 (48 GB), L40S (48 GB), A100 (40/80 GB), H100 (80 GB). El modelo cabe en una unica RTX 4090 en 4 bits, aunque con margen ajustado para contexto largo.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 (24 GB) siempre que se limite la longitud de contexto o se use descarga de capas a CPU.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (TGI), Ollama (el autor publica una variante en ollama.com/169pi/alpie-core) y el SDK pi169 en PyPI. No se menciona soporte de vLLM ni llama.cpp en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Entrenamiento: 8 GPU NVIDIA H100-80GB durante 408 horas (dato del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alpie Core | 32B | 65K | 4-bit NF4 | Apache 2.0 | Hugging Face, Ollama, PyPI |
| DeepSeek-R1-Distill-Qwen-32B | 32B | 65K (heredado) | FP16/BF16 | MIT (modelo base) | Hugging Face |
| Qwen2.5 72B | 72B | 128K | FP16/BF16 | Apache 2.0 (segun variante) | Hugging Face |
| Gemma-3 27B-PT | 27B | no disponible | FP16/BF16 | Gemma Terms | Hugging Face |
| Mistral-Small-24B | 24B | no disponible | FP16/BF16 | Apache 2.0 | Hugging Face |

Alpie Core se posiciona como una alternativa cuantizada a 4 bits del modelo base, con menor huella de memoria que las versiones FP16 de DeepSeek-R1-Distill-Qwen-32B, Qwen2.5 72B o Llama 3.1 405B. Frente a Gemma-3 27B-PT y Mistral-Small-24B, el modelo de 169Pi compite en tamano similar pero con enfasis declarado en contexto indio y cuantizacion agresiva. Las comparativas de rendimiento publicadas por el autor no incluyen todos los valores numericos de los modelos alternativos en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar respuestas plausibles pero incorrectas, especialmente en derecho, medicina y examenes competitivos; el autor indica que el modelo comunica incertidumbre, pero no hay evaluacion independiente de esa afirmacion.
- Sesgos conocidos: el entrenamiento con datos sinteticos y curados por el autor puede introducir sesgos de dominio (contexto indio, STEM) y sesgos de generacion del LLM que produjo los datos sinteticos; no se detallan evaluaciones de sesgo.
- Cobertura idiomatica limitada: solo ingles e hindi; no se garantiza un rendimiento adecuado en castellano ni en otras lenguas, por lo que no es recomendable para despliegues multilingues amplios.
- Cuantizacion de 4 bits: aunque el autor reporta resultados competitivos, la cuantizacion NF4 puede degradar tareas de razonamiento fino o generacion de codigo en comparacion con el modelo base en FP16; no se publican comparativas directas 4-bit frente a FP16.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base DeepSeek-R1-Distill-Qwen-32B tiene su propia licencia (MIT) y conviene verificar el cumplimiento de ambas al redistribuir.
- Dependencia de bitsandbytes: el formato de cuantizacion esta ligado a la libreria bitsandbytes, lo que puede limitar la portabilidad a otros runtimes (por ejemplo, llama.cpp o motores que no soporten NF4).
- Validacion limitada: el modelo tiene 628 descargas y 18 likes en Hugging Face en el momento de la consulta, y no se han localizado evaluaciones independientes; los benchmarks son autoinformados por el autor.
- Fecha de actualizacion del repositorio: 2026-12-19, posterior a la fecha de creacion (2025-07-02); conviene revisar la model card vigente antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/169Pi/Alpie-Core
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B
- Modelo hermano (Alpie Seed 9B): https://huggingface.co/169Pi/Alpie_seed
- Sitio web del autor: https://169pi.ai
- Ollama: https://ollama.com/169pi/alpie-core
- PyPI (SDK pi169): https://pypi.org/project/pi169/
