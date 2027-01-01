# ggufvault/DeepSeek-R1-Distill-Qwen-14B-GGUF

## Resumen

DeepSeek-R1-Distill-Qwen-14B-GGUF es la conversión a formato GGUF del modelo DeepSeek-R1-Distill-Qwen-14B, un modelo de lenguaje de 14.770 millones de parámetros desarrollado por DeepSeek y destilado a partir de DeepSeek-R1 sobre la arquitectura Qwen2. Esta versión, cuantizada por el usuario ggufvault mediante llama.cpp, ofrece pesos en Q8_0, Q6_K, Q5_K_M y Q4_K_M listos para ejecutarse en entornos locales como Ollama, llama.cpp, LM Studio o Jan.

El modelo resuelve el problema de desplegar localmente un modelo de razonamiento con capacidades de chain-of-thought en hardware de consumo. Conserva una ventana de contexto de 131.072 tokens y una plantilla de chat ChatML compatible con el modo de razonamiento del original. Su relevancia radica en que permite a desarrolladores e investigadores trabajar con un modelo de razonamiento destilado sin depender de APIs externas ni de infraestructura de gran escala.

La licencia MIT facilita la integración en proyectos comerciales y de investigación. El repositorio incluye las cuantizaciones estáticas K-Quant producidas con el corpus de calibración bartowski_v6, orientado a combinar chat multi-turno, llamada a herramientas, razonamiento matemático y código.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer causal decoder-only) |
| Parámetros totales | 14.770.033.664 (14,77B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (edición estática K-Quant); IQ4_NL, IQ4_XS, IQ3_M y otras iQuants en repositorio aparte |
| Idiomas soportados | No disponibles (la model card no detalla la lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (generado con llama.cpp); el modelo base usa safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2ForCausalLM, un transformer causal decoder-only de 14,77B parámetros. Es un modelo destilado: DeepSeek-R1-Distill-Qwen-14B original se obtuvo destilando el comportamiento de razonamiento de DeepSeek-R1 sobre la base Qwen2. La versión presente es una cuantización estática K-Quant realizada con llama.cpp sobre el modelo base, con cuatro niveles de precisión: Q8_0, Q6_K, Q5_K_M y Q4_K_M.

La calibración se realizó con el corpus bartowski_v6, denominado GGUFVault v6 Hybrid (Chat + Tool + Code + CoT), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla estratificada cubre conversaciones multi-turno, llamada de funciones, matemáticas con chain-of-thought y fragmentos de código. La model card no proporciona detalles sobre el proceso de entrenamiento del modelo base (número de tokens, RLHF/DPO ni composición del dataset original de DeepSeek), por lo que esos datos no están disponibles.

## Capacidades

- Generación de texto conversacional con plantilla ChatML compatible con el modo de razonamiento del modelo base (etiquetas think).
- Razonamiento matemático y resolución de problemas paso a paso mediante chain-of-thought.
- Generación y comprensión de código en múltiples lenguajes (capacidad inferida del modelo base y del corpus de calibración; no se detalla una lista de lenguajes).
- Soporte de llamada a herramientas y funciones, respaldado por la plantilla ChatML y el corpus de calibración con datos de tool calling.
- Razonamiento multi-paso y conversaciones de contexto largo, gracias a la ventana de 131.072 tokens.
- Capacidades multilingües: no detalladas en la información disponible.
- No se documentan capacidades de visión, audio ni multimodales.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 131.072 tokens de ventana, manteniendo el hilo de la conversación y aplicando razonamiento sobre la información aportada.
- Generación de código en producción: la plantilla ChatML compatible con tool calling permite integrarlo en pipelines de CI/CD para asistencia de código y resolución de tareas de programación, con datos de calibración orientados a código y CoT.
- Resolución de problemas matemáticos: su entrenamiento destilado con foco en razonamiento matemático (corpus con gsm8k) lo hace adecuado para tutores automáticos o herramientas de cálculo paso a paso.
- Despliegue local en estaciones de desarrollo: los pesos GGUF Q4_K_M y Q5_K_M permiten ejecutar el modelo en una GPU de consumo, útil para prototipado sin conexión y sin costes de API.
- Agentes de razonamiento con herramientas: el soporte de tool calling y el modo de razonamiento permiten construir agentes que planifican y ejecutan pasos intermedios con llamadas a funciones.
- Asistente de análisis y documentación técnica: puede procesar documentos extensos dentro de su ventana de 131.072 tokens para resumir, explicar o extraer información de forma local.

## Benchmarks y rendimiento

La model card incluye las figuras de referencia del modelo base, copiadas de deepseek-ai/DeepSeek-R1-Distill-Qwen-14B, pero la tabla visible corresponde a DeepSeek-R1 (671B MoE) frente a otros modelos y no a los resultados específicos del modelo destilado de 14B. No se han publicado en la información disponible resultados de benchmarks propios del modelo 14B ni de las cuantizaciones GGUF. Por tanto, no se presentan cifras inventadas.

| Modelo | AIME 2024 pass@1 | AIME 2024 cons@64 | MATH-500 pass@1 | GPQA Diamond pass@1 | LiveCodeBench pass@1 | CodeForces rating |
|---|---|---|---|---|---|---|
| GPT-4o-0513 | No disponible (dato incompleto en la fuente) | No disponible | No disponible | No disponible | No disponible | No disponible |
| DeepSeek-R1-Distill-Qwen-14B | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han publicado resultados de benchmarks en la información disponible para el modelo 14B ni para esta cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15-16 GB para Q8_0, 11-13 GB para Q6_K, y 9-11 GB para Q5_K_M y Q4_K_M. El tamaño completo del repositorio es de 39,3 GB al contener todas las cuantizaciones.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para las cuantizaciones superiores en una sola tarjeta; A100 o H100 si se busca mayor contexto y throughput.
- GPU de consumo: cabe en GPU de consumo de gama alta (RTX 4090, RTX 3090, RTX 4080) con Q5_K_M o Q4_K_M; las cuantizaciones Q8_0 y Q6_K requieren más memoria y pueden necesitar offload parcial.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, además de endpoints compatibles con transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos específicos en la información proporcionada para modelos de la misma categoría en formato GGUF. La información disponible sobre el modelo base no incluye resultados de referencia del propio modelo destilado de 14B, por lo que no se puede construir una comparativa fiable con alternativas.

| Aspecto | DeepSeek-R1-Distill-Qwen-14B-GGUF | Alternativas comparables |
|---|---|---|
| Parámetros | 14,77B | No disponible |
| Contexto | 131.072 tokens | No disponible |
| Licencia | MIT | No disponible |
| Formato | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | No disponible |
| Rendimiento | No disponible para el modelo 14B | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al ser un modelo destilado de DeepSeek-R1 y entrenado parcialmente con corpus como OpenHermes-2.5, puede heredar sesgos de dichos datos.
- Riesgo de alucinación: inherente a los modelos generativos; el modo de razonamiento no elimina la posibilidad de respuestas incorrectas, especialmente en preguntas factuales.
- Limitaciones de contexto o idioma: la ventana es de 131.072 tokens, pero a máxima longitud la memoria y la latencia aumentan; la lista de idiomas no está documentada, por lo que el comportamiento multilingüe no está garantizado.
- Restricciones de licencia: la licencia MIT permite uso comercial y modificación con las condiciones típicas de atribución y aviso de licencia; debe conservarse el aviso de copyright correspondiente.
- Caveats para producción: las cuantizaciones Q4_K_M y Q5_K_M introducen pérdida de precisión respecto al modelo en precisión original; conviene validar la calidad en la tarea concreta. El modelo base es un destilado, no DeepSeek-R1 completo, por lo que sus capacidades son inferiores a las del modelo de 671B. La model card no detalla la composición exacta del entrenamiento del base.

## Enlaces

- Https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-14B-GGUF
- https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-14B-i1-GGUF
- https://github.com/ggml-org/llama.cpp
- https://huggingface.co/ggufvault
- https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
