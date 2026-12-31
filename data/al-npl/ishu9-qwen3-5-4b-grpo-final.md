# AL-NPL/Ishu9-Qwen3.5-4B-GRPO-Final

## Resumen

Ishu9-Qwen3.5-4B-GRPO-Final es un adaptador LoRA publicado por el usuario AL-NPL sobre el modelo base unsloth/Qwen3.5-4B, entrenado mediante GRPO (Group Relative Policy Optimization) con la librería TRL y el stack de Unsloth. El repositorio contiene únicamente los pesos del adaptador en formato PEFT/safetensors (0,2 GB), no el modelo completo, por lo que su uso requiere cargar el modelo base y aplicar el adaptador.

El problema que aborda es el ajuste fino con refuerzo de un modelo conversacional de 4.000 millones de parámetros sobre un conjunto de datos propio (AL-NPL/Ishu9Data_4k_20261229_0913pm). Es relevante como ejemplo de pipeline de post-entrenamiento reproducible con PEFT + TRL + Unsloth sobre una arquitectura Qwen, aunque la model card está prácticamente sin completar: no documenta licencia, idiomas, hiperparámetros, datos de evaluación ni uso previsto.

La información disponible se limita a los metadatos del repositorio y a las etiquetas del autor (grpo, lora, transformers, trl, unsloth, text-generation, conversational). Todo lo demás debe considerarse no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B) con adaptador LoRA entrenado con GRPO; detalles concretos de la arquitectura base no disponibles |
| Parametros totales | Modelo base de 4B (4.000 millones); el adaptador LoRA ocupa 0,2 GB en disco, numero exacto de parametros del adaptador no disponible |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el repositorio publica el adaptador en safetensors; no se indican cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base unsloth/Qwen3.5-4B |
| Libreria | PEFT 0.21.2, Transformers, TRL, Unsloth |
| Pipeline | text-generation (conversational) |
| Tamano del repositorio | 0,2 GB |
| Dataset de entrenamiento | AL-NPL/Ishu9Data_4k_20261229_0913pm |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA (Low-Rank Adaptation) sobre el checkpoint unsloth/Qwen3.5-4B. El entrenamiento se realizó con GRPO, un algoritmo de optimización de política relativa a grupo que se emplea habitualmente para ajuste con refuerzo en tareas de razonamiento y conversación. La combinación de etiquetas (grpo, lora, trl, unsloth) indica un flujo de trabajo típico: carga del modelo base con Unsloth para reducir memoria, entrenamiento del adaptador con TRL y exportación en formato PEFT.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset Ishu9Data_4k_20261229_0913pm, la existencia de fases previas de SFT, el uso de DPO/RLHF adicional, la función de recompensa empleada en GRPO, ni los hiperparámetros (rango LoRA, alpha, learning rate, precisión). Tampoco se documenta ninguna innovación técnica específica más allá del propio pipeline PEFT + GRPO.

## Capacidades

- Generación de texto conversacional en inglés o multilingüe: no disponible (los idiomas no están documentados).
- Razonamiento y matemáticas: presumiblemente reforzados por el entrenamiento GRPO, aunque no hay evaluación publicada que lo confirme.
- Generación de código: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo de razonamiento con etiquetas think, visión, audio): no disponible; la etiqueta conversational sugiere uso de chat, pero no se detalla el formato.

## Casos de uso

- Experimentación con pipelines de RLHF/GRPO: el adaptador sirve como referencia reproducible para validar un flujo Unsloth + TRL + PEFT sobre un modelo Qwen de 4B antes de escalar a modelos mayores.
- Ajuste de un asistente conversacional de dominio específico: si el dataset Ishu9Data está orientado a un nicho concreto, el adaptador puede desplegarse sobre el modelo base para respuestas especializadas en ese dominio, siempre que se valide empíricamente.
- Base para comparativas de métodos de post-entrenamiento: permite contrastar el efecto de GRPO frente a SFT o DPO sobre el mismo checkpoint Qwen3.5-4B con un coste de adaptador de solo 0,2 GB.
- Prototipado en entornos con VRAM limitada: al ser un adaptador LoRA sobre un modelo de 4B, puede cargarse en GPUs de consumo (por ejemplo, RTX 4090 o 3090) con cuantización del modelo base, facilitando pruebas rápidas.
- Investigación académica sobre recompensas en GRPO: el repositorio enlaza el paper de Lacoste et al. (2019) para cálculo de emisiones, lo que sugiere interés en evaluar impacto ambiental del entrenamiento; el adaptador puede replicarse para estudios de coste computacional.
- Integración en flujos de generación de texto con Transformers: al publicarse como PEFT, puede cargarse con `PeftModel.from_pretrained` sobre el modelo base y servirse con frameworks estándar (Transformers, vLLM con soporte LoRA) para pruebas de concepto internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye sección de evaluación completada (todos los campos aparecen como "[More Information Needed]").

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 4B parámetros. En FP16/BF16 se requieren aproximadamente 8-9 GB de VRAM; en cuantización de 8 bits, unos 5 GB; en 4 bits (GPTQ/AWQ/GGUF Q4), unos 3-4 GB. El adaptador LoRA añade una cantidad marginal (0,2 GB en disco).
- GPU recomendadas: NVIDIA A100 40/80 GB, H100, L40S o RTX 4090 para FP16 sin cuantizar; RTX 3090, 4080 o 4070 Ti con cuantización 4/8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 y, con cuantización agresiva, en GPUs de 8 GB como RTX 3070 o 4060 Ti.
- Opciones de despliegue: Transformers + PEFT (carga directa del adaptador), vLLM (soporte LoRA), llama.cpp/Ollama solo si se fusiona el adaptador y se convierte el modelo base a GGUF; TGI si se exporta el modelo fusionado. No se documenta compatibilidad oficial con ninguno de estos servidores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a aspectos estructurales.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AL-NPL/Ishu9-Qwen3.5-4B-GRPO-Final | 4B (base) + adaptador LoRA | No disponible | No disponible | Hugging Face, 0 descargas | Adaptador PEFT; requiere modelo base |
| Qwen3 4B (modelo base de la familia, referencia) | 4B | No disponible en esta ficha | No disponible | Hugging Face | No verificado en esta busqueda |
| unsloth/Qwen3.5-4B | 4B | No disponible | No disponible | Hugging Face | Checkpoint base sobre el que se entrena el adaptador |
| Alternativas LoRA sobre modelos de 4B | 4B | Variable | Variable | Hugging Face | No se han identificado comparables directos en la informacion proporcionada |

## Limitaciones y advertencias

- La model card está sin completar: no hay licencia declarada, lo que impide determinar si el uso comercial está permitido. Debe consultarse al autor antes de cualquier despliegue en producción.
- No se documentan los idiomas soportados; es probable que el modelo base herede el comportamiento multilingüe de Qwen, pero no está verificado.
- No se han publicado benchmarks, evaluaciones de sesgo, tasas de alucinación ni pruebas de seguridad.
- El adaptador GRPO puede introducir deriva respecto al modelo base si el dataset Ishu9Data es pequeño o de dominio estrecho (el nombre sugiere 4.000 ejemplos); riesgo de sobreajuste no cuantificado.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 31 de diciembre de 2026; es un artefacto reciente y sin validación comunitaria.
- El uso requiere emparejar el adaptador con la versión exacta del modelo base unsloth/Qwen3.5-4B; discrepancias de versión pueden producir errores de carga o degradación.
- No hay información sobre la función de recompensa usada en GRPO, lo que dificulta anticipar sesgos en el estilo de respuesta (por ejemplo, respuestas más largas o verbosas si la recompensa premiaba la longitud).
- No se especifica el formato de chat esperado (plantilla de conversación); debe verificarse contra el modelo base antes de integrarlo.
- El enlace al paper de Lacoste et al. (2019) aparece como referencia para el cálculo de emisiones, no como paper del modelo; no debe citarse como publicación técnica del adaptador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AL-NPL/Ishu9-Qwen3.5-4B-GRPO-Final
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/AL-NPL/Ishu9Data_4k_20261229_0913pm
- Paper de referencia sobre impacto ambiental (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto: https://mlco2.github.io/impact
- Librería PEFT: https://huggingface.co/docs/peft
- Librería TRL: https://huggingface.co/docs/trl
- Unsloth: https://github.com/unslothai/unsloth
