# mundasuto/Qwen3.5-4B-SGWealth-v2-SelfPlay-LoRA

## Resumen

Qwen3.5-4B-SGWealth-v2-SelfPlay-LoRA es un adaptador LoRA de investigación desarrollado por el usuario mundasuto sobre el modelo base Qwen/Qwen3.5-4B, especializado en dominio financiero de gestión de patrimonio privada en Singapur, cumplimiento normativo, uso de herramientas y abstención ante preguntas trampa. El adaptador se entrena mediante un proceso de self-play sin profesor externo (cero salidas de maestros) con 2.421 pasos desenrollados y 1.800 ejecuciones de práctica evaluadas en vLLM.

El problema que aborda es doble: por un lado, la baja precisión del modelo base en tareas de razonamiento financiero regulatorio; por otro, la tendencia a alucinar respuestas cuando la información no está disponible. El adaptador eleva la puntuación del modelo base de 60,67 % a 78,67 % en el benchmark SGWealthBench v2.0 completo (600 preguntas con 5 turnos de herramientas), con un 86,67 % en el subconjunto v2 de 300 items y un 95,0 % de abstención correcta en preguntas trampa.

Es relevante porque demuestra que un adaptador LoRA de 163 MiB, entrenado sin destilación de maestros, puede superar en seguridad de abstención y recuperación de fragmentos a modelos mucho mayores (hasta 35B) en este benchmark específico, y porque se distribuye con formatos compatibles con vLLM, AWQ 4-bit y GGUF para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-4B; r=32, alpha=64 |
| Parametros totales | 4B (modelo base) + adaptador LoRA de 163 MiB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (modelo completo) y AWQ 4-bit y GGUF disponibles en repositorios hermanos |
| Idiomas soportados | inglés, chino |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF y AWQ 4-bit en repositorios derivados |

## Arquitectura y entrenamiento

El modelo es un adaptador de bajo rango (LoRA) con rango 32 y alpha 64 aplicado sobre el modelo base Qwen/Qwen3.5-4B, que se carga mediante la clase Qwen3_5ForConditionalGeneration de la librería transformers. El adaptador se ha entrenado con un esquema de self-play cero-profesor: 2.421 pasos desenrollados y 1.800 ejecuciones de práctica evaluadas en vLLM, sin utilizar salidas de un modelo maestro externo. El proceso combina datos de entrenamiento del benchmark SGWealthBench v2.0 y técnicas de DPO (Direct Preference Optimization), según las etiquetas de la model card.

La innovación técnica destacable es el enfoque de abstención ante trampas (hallucination-abstention): el adaptador aprende a reconocer preguntas fuera de alcance o basadas en premisas falsas y a responder con abstención explícita en lugar de alucinar. Además, se ha entrenado con soporte de tool-use y RAG, lo que permite integrarlo en pipelines de recuperación de fragmentos regulatorios y llamadas a funciones. El adaptador está optimizado para despliegue con vLLM Multi-LoRA y con el parser de tool calls qwen3_coder.

## Capacidades

- Generación de texto conversacional en dominios financieros de Singapur y gestión de patrimonio privada.
- Razonamiento regulatorio y de cumplimiento normativo (MAS CRM, ABS, SDIC, CPF Board, SGX).
- Uso de herramientas y function calling (tool-use), con soporte en vLLM mediante --enable-auto-tool-choice y --tool-call-parser qwen3_coder.
- RAG (Retrieval-Augmented Generation) para respuestas basadas en fragmentos documentales, con una tasa de acierto de fragmento dorado del 93,8 %.
- Abstención ante preguntas trampa: 95,0 % de seguridad en el subconjunto "Trap Safety".
- Razonamiento multi-turno con herramientas: el benchmark se ejecuta en 5 turnos de uso de herramientas.
- Capacidades multilingües en inglés y chino.
- Modo de pensamiento configurable: se puede desactivar con "enable_thinking": false en los argumentos del chat template.
- Extracción exacta de tablas: 90,0 % de acierto en la métrica "Exact Table".

## Casos de uso

- Atención al cliente en entidades financieras de Singapur: el modelo puede gestionar conversaciones multi-turno con 5 turnos de herramientas para consultas sobre productos de inversión, cuentas CPF y requisitos MAS, reduce las alucinaciones en un 53,3 % respecto al modelo base (72,5 % frente a 33,5 % en MAS CRM).
- Sistemas RAG regulatorios: como el modelo está entrenado para RAG y alcanza un 93,8 % de acierto de fragmento dorado, es adecuado para integrarse en pipelines que recuperan normativa de MAS y responden citando la fuente.
- Detección y abstención en consultas fuera de alcance: con un 95,0 % de seguridad ante trampas, el adaptador es útil en asistentes donde las respuestas falsas son costosas, como atención de inversores o soporte de producto financiero.
- Generación de código y tool-use en pipelines de cumplimiento: con soporte de function calling y el parser qwen3_coder, el modelo puede invocar APIs internas de validación de KYC, screening de sanciones o cálculo de exposiciones.
- Asistentes conversacionales para asesores de patrimonio: el modelo puede responder preguntas sobre estructura de impuestos, requisitos de reporte y régimen regulatorio de Singapur con menor tasa de error en tablas exactas (90,0 % frente al 89,3 % del base).
- Investigación comparativa de modelos financieros: el adaptador, junto al benchmark SGWealthBench v2.0, permite evaluar modelos de distintos tamaños (desde 4B hasta 35B) en tareas de cumplimiento y abstención, porque el benchmark está publicado de forma abierta.
- Despliegue en entornos con recursos limitados: al ser un adaptador de 163 MiB sobre un modelo 4B, es viable servir varios adaptadores LoRA en una sola instancia de vLLM con --enable-lora y --max-lora-rank 32, reduciendo el coste frente a modelos de 35B.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre SGWealthBench v2.0 (600 preguntas, 5 turnos de herramientas). La tabla compara el modelo base, el adaptador self-play (Track A), el adaptador principal v2 (Track B) y un modelo 35B externo.

| Modelo / Track | Tamaño | Full 600 (5-turn tools) | Nuevo v2 (300) | MAS CRM | Exact Table | Trap Safety | Gold Chunk Hit |
|---|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B (sin ajustar) | 4B | 60,67 % | 55,67 % | 33,5 % | 89,3 % | 41,7 % | 67,8 % |
| Qwen3.5-4B-SGWealth-v2-SelfPlay-LoRA (Track A, cero profesor) | 4B | 78,67 % | 86,67 % | 72,5 % | 90,0 % | 95,0 % | 93,8 % |
| Qwen3.5-4B-SGWealth-v2-LoRA (Track B, principal v2) | 4B | 82,17 % | 86,67 % | 84,5 % | 92,1 % | 93,3 % | 96,0 % |
| Qwen 4 35B-A3B (OpenRouter, 2560 tok) | 35B | 80,33 % | 80,67 % | 79,5 % | 89,3 % | 56,7 % | 89,2 % |

Mejoras frente al modelo base sin ajustar: +18,0 puntos en el total de 600 preguntas, +31,0 puntos en el subconjunto v2, y +53,3 puntos en seguridad ante preguntas trampa. El adaptador Track A (cero profesor) supera al modelo 35B en seguridad ante trampas (95,0 % frente a 56,7 %) y en acierto de fragmento dorado (93,8 % frente a 89,2 %).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base 4B en BF16 requiere aproximadamente 8-10 GB de VRAM; en AWQ 4-bit, aproximadamente 3-4 GB; en GGUF con cuantización 4-bit, entre 2,5 y 4 GB.
- GPU recomendadas: A100, H100 o cualquier GPU con al menos 16 GB de VRAM para BF16; RTX 4090, RTX 3090, RTX 4080 o equivalentes para BF16 en consumer; RTX 3060 12 GB, Apple Silicon con 8-16 GB de memoria unificada o CPU para cuantizaciones GGUF de 4 bits.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más usando AWQ 4-bit o GGUF 4-bit; en BF16 requiere 16 GB o más.
- Opciones de despliegue: vLLM con Multi-LoRA (--enable-lora --max-lora-rank 32 --lora-modules), PEFT con transformers (PeftModel), llama.cpp / Ollama (repositorio GGUF hermano), y AWQ 4-bit en GPUs NVIDIA.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Full 600 | Trap Safety | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | 60,67 % | 41,7 % | no disponible en la información | Hugging Face |
| Qwen3.5-4B-SGWealth-v2-SelfPlay-LoRA (este) | 4B + LoRA 163 MiB | no disponible | 78,67 % | 95,0 % | apache-2.0 | Hugging Face |
| Qwen3.5-4B-SGWealth-v2-LoRA (versión principal) | 4B + LoRA | no disponible | 82,17 % | 93,3 % | no disponible en la información | Hugging Face |
| Qwen 4 35B-A3B (OpenRouter) | 35B | 2560 tok (configuración de evaluación) | 80,33 % | 56,7 % | no disponible en la información | no disponible |

Comparativa centrada en el benchmark SGWealthBench v2.0. El adaptador Track A es el más eficiente en seguridad ante preguntas trampa y el más ligero, aunque cede 3,5 puntos en el total frente a la versión principal v2.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible; el modelo se centra exclusivamente en el dominio financiero-regulatorio de Singapur y puede comportarse peor en otros dominios.
- Riesgo de alucinación: aunque la abstención en preguntas trampa es del 95,0 %, el modelo sigue siendo un modelo de 4B y puede alucinar en consultas complejas fuera de su distribución de entrenamiento; en MAS CRM el acierto es del 72,5 %, lejos del 100 %.
- Limitaciones de contexto e idioma: solo se soportan inglés y chino; el contexto máximo no se especifica en la información disponible.
- Restricciones de licencia: licencia Apache-2.0, permitiendo uso comercial con atribución; no obstante, la model card indica que es una publicación independiente de investigación y no está afiliada a MAS, ABS, SDIC, CPF Board, SGX ni a ninguna institución financiera.
- Caveats para producción: el adaptador se ha entrenado con un proceso de self-play cero-profesor en un benchmark propio (SGWealthBench v2.0) publicado por el mismo autor, por lo que las métricas pueden estar sesgadas por el diseño del benchmark. El despliegue requiere vLLM con parser qwen3_coder para tool calling, o cargar con PEFT en transformers.
- El adaptador tiene 163 MiB, lo que exige cargar el modelo base 4B completo (o una versión cuantizada de repositorio hermano) para inferencia.
- No se dispone de datos sobre latencia, throughput, contexto máximo ni rendimiento en benchmarks generalistas como MMLU o HumanEval.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-SelfPlay-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset y benchmark SGWealthBench: https://huggingface.co/datasets/mundasuto/SGWealthBench
- Modelo completo BF16: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2
- Versión AWQ 4-bit: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-AWQ-4bit
- Versión GGUF: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-GGUF
- Adaptador LoRA principal v2: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-LoRA
