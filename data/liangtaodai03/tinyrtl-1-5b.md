# liangtaodai03/TinyRTL-1.5B

## Resumen

TinyRTL-1.5B es un modelo de lenguaje especializado en la generación de código Verilog a partir de especificaciones en lenguaje natural. Lo desarrolla liangtaodai03 en el marco del proyecto TinyRTL, un trabajo del curso CS 6501 AI Systems (otoño de 2026). El modelo parte del checkpoint Qwen2.5-Coder-1.5B-Instruct y se ha afinado mediante SFT y GRPO para la tarea concreta de convertir descripciones textuales de módulos hardware en RTL sintetizable.

La propuesta es deliberadamente compacta: 1.543.714.304 parámetros en BF16 que caben en una única RTX 4090. En el sistema TinyRTL, este modelo resuelve la mayor parte del trabajo y solo recurre a un modelo auxiliar de 14B cuando las candidaturas generadas discrepan entre sí. La motivación es ofrecer una alternativa de bajo coste para tareas de diseño RTL asistido, donde los modelos generalistas de gran tamaño resultan caros de desplegar.

La relevancia actual reside en su enfoque de entrenamiento: filtrado de datos mediante un comprobador formal acotado (miter de Yosys con búsqueda SAT) y ajuste con GRPO sobre tareas de Verilog, con un resultado medido en VerilogEval v2 y RTLLM que supera ampliamente a su modelo base. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tuning completo con LoRA fusionado |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; la configuración de vLLM del sistema usa max-model-len 4096 |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint Qwen2 estándar) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, heredado de Qwen2.5-Coder-1.5B-Instruct. El entrenamiento se realizó en dos fases. Primero, un ajuste supervisado (SFT) de parámetros completos durante 3 épocas con lr 1e-5 y AdamW de 8 bits, calculando la entropía cruzada solo sobre los tokens de respuesta. Los datos de partida fueron 28.171 pares especificación/referencia procedentes de RTLCoder, VeriThoughts y CodeV-R1, con eliminación de solapamientos con VerilogEval y RTLLM mediante un filtro de 10-gramas.

Para generar las respuestas del SFT se usó gpt-oss-20b, y un comprobador formal acotado conservó únicamente las respuestas que se comportaban como la referencia: se construye un miter de Yosys de ambos diseños y se ejecuta una búsqueda SAT sobre 20 ciclos desde un estado inicial todo a cero, quedando 11.589 respuestas válidas. Después se aplicó GRPO sobre 3.080 tareas de CodeV-R1 reservadas del SFT: 16 prompts por paso, 8 muestras por prompt, 150 pasos (19.200 rollouts). La recompensa es 1.0 si la respuesta es equivalente a la referencia, 0.1 si compila pero difiere y 0 en otro caso; las ventajas se normalizan dentro del grupo de cada prompt y no se incluye término KL. El GRPO usa LoRA de rango 64 sobre las proyecciones de atención y MLP, fusionada posteriormente en los pesos. El entrenamiento completo llevó unas 5 horas en una RTX 4090.

## Capacidades

- Generación de código Verilog-2001/SystemVerilog sintetizable a partir de especificaciones en inglés, devolviendo un único bloque de código.
- Conversión spec-to-RTL de módulos combinacionales y secuenciales de tamaño pequeño y medio.
- Respeto estricto de nombres de módulo, puertos, direcciones y anchos indicados en la especificación.
- Formato de salida controlado mediante prompt de sistema (solo código, sin prosa).
- Integración en un bucle de selección con un modelo auxiliar mayor (14B) para arbitraje de candidaturas.
- Soporte de tool calling / function calling: no documentado en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas, aunque el modelo participa en un pipeline de generación y selección.
- Capacidades multilingües: solo inglés.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Generación de RTL para bloques pequeños en flujo de diseño: el modelo convierte una especificación textual de un módulo (registros, multiplexores, contadores) en Verilog sintetizable, adecuado para prototipado rápido antes de la revisión manual.
- Asistente en entornos de docencia e investigación en diseño digital: con 1.5B de parámetros y 5 horas de entrenamiento en una RTX 4090, sirve como banco de pruebas reproducible para experimentos de RL aplicada a código hardware.
- Generación de candidaturas en un sistema de selección tipo TinyRTL: se muestrean varias respuestas a temperatura 0.2 y se selecciona la que supera el testbench, usando el modelo de 14B solo cuando hay discrepancia.
- Automatización de tareas repetitivas de envoltorio RTL: generación de módulos de adaptación, conversión de anchos y wrappers de interconexión a partir de descripciones breves.
- Preprocesado en pipelines de verificación: producir un primer borrador de RTL que luego se valida con Icarus Verilog o Yosys dentro de un flujo de CI, reduciendo el tiempo de escritura manual.
- Despliegue en hardware de consumo para equipos con recursos limitados: al caber en una RTX 4090 en BF16, permite iterar localmente sin depender de APIs externas.
- Generación de datos sintéticos de Verilog para aumentar corpus de entrenamiento, siempre que las salidas se validen formalmente antes de su uso.

## Benchmarks y rendimiento

Tasa de acierto media por muestra individual, estimada con 5 muestras por tarea a temperatura 0.2. Una tarea se considera superada cuando el testbench del benchmark acepta el diseño (Icarus Verilog 12).

| Modelo | VerilogEval v2 spec-to-rtl (155 tareas) | RTLLM (43 tareas) |
|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct | 11,9 | 14,0 |
| + SFT sobre respuestas verificadas del profesor | 37,7 | 34,9 |
| **+ GRPO (este modelo)** | **38,3** | **43,7** |
| Qwen2.5-Coder-14B-Instruct-AWQ, como referencia | 39,2 | 54,0 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 3,1 GB de pesos más overhead de activaciones y caché KV; el repositorio ocupa 3,1 GB.
- GPU recomendadas: RTX 4090 (entrenamiento y evaluación documentados en una sola unidad), A100, H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, en RTX 4090 y en tarjetas con al menos 4-6 GB de VRAM en BF16; en cuantizaciones de 8 o 4 bits cabría en GPUs aún más modestas, aunque no se publican pesos cuantizados.
- Opciones de despliegue: transformers (documentado), vLLM (`vllm serve liangtaodai03/TinyRTL-1.5B --generation-config vllm --max-model-len 4096`) y TGI por compatibilidad de pipeline; llama.cpp u Ollama requerirían conversión a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento completo se realizó en unas 5 horas en una RTX 4090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | VerilogEval v2 | RTLLM | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TinyRTL-1.5B | 1,54B | no disponible (uso a 4096) | 38,3 | 43,7 | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,54B | no disponible | 11,9 | 14,0 | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-14B-Instruct-AWQ | 14B | no disponible | 39,2 | 54,0 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El comprobador usado para filtrar datos y calcular recompensas es acotado (20 ciclos desde reset a cero); no constituye una prueba formal de equivalencia.
- El modelo es débil en máquinas de estados, mapas de Karnaugh, tareas de conversión de forma de onda a circuito y bloques grandes como ALUs.
- Está pensado para combinarse con un modelo auxiliar mayor y un bucle de selección, como en TinyRTL; su uso aislado puede dar resultados inferiores.
- Solo soporta inglés como idioma de entrada; no se documentan capacidades multilingües.
- Riesgo de alucinación en especificaciones ambiguas o incompletas; siempre debe verificarse el RTL generado antes de usarlo en producción.
- No se documentan sesgos específicos más allá de los heredados del modelo base y de los datos de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad de validar la corrección funcional del RTL recae en el usuario.
- No se publican pesos cuantizados ni datos de latencia/throughput, lo que limita la planificación de despliegues a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liangtaodai03/TinyRTL-1.5B
- Repositorio del proyecto TinyRTL (código, informe y resultados): https://github.com/DDDDDlt/TinyRTL
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
