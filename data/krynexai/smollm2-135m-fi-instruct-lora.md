# KrynexAI/SmolLM2-135M-FI-Instruct-LoRA

## Resumen
SmolLM2-135M-FI-Instruct-LoRA es un adaptador LoRA en finlandés para el modelo base SmolLM2-135M de HuggingFaceTB, publicado por KrynexAI. Se trata de un ajuste fino orientado a instrucciones y conversación en finlandés, entrenado sobre 2.747 ejemplos del conjunto de datos jejeso/suomi-instruct-2747 (2.591 de entrenamiento y 156 de evaluación).

El adaptador se entrenó con una implementación pura de NumPy, sin PyTorch, aplicando LoRA con rango 16 y alpha 32 sobre los módulos de atención y MLP. El resultado es un modelo de muy bajo coste computacional (3,63 % de parámetros entrenables sobre un base de 135M) que permite probar generación de texto conversacional en finlandés en entornos muy limitados.

Es relevante como ejemplo de ajuste fino reproducible y ligero para idiomas de baja representación como el finlandés, aunque su tamaño y el volumen de datos de entrenamiento implican capacidades limitadas y una fiabilidad reducida fuera de los casos vistos durante el ajuste.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (adaptador LoRA sobre SmolLM2-135M) |
| Parámetros totales | 135M en el base; 4.884.480 parámetros entrenables en el adaptador (3,63 % del base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens en entrenamiento; no disponible el máximo del base |
| Tipos de cuantización | no disponible en la información proporcionada (los pesos del adaptador están en float32) |
| Idiomas soportados | finlandés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) y adapter_config.json; librería PEFT |

## Arquitectura y entrenamiento
El adaptador utiliza LoRA con rango r=16 y alpha=32, aplicado a los módulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj del modelo base SmolLM2-135M (Transformer decoder-only). Los pesos se almacenan en float32 y el repositorio incluye tokenizador y plantilla de chat basada en ChatML, por lo que puede cargarse directamente con Transformers y PEFT.

El entrenamiento se realizó íntegramente en NumPy, sin PyTorch, con una tasa de aprendizaje máxima de 1,5e-3 y un esquema de warmup con decaimiento coseno, durante 1 epoch y 1.296 pasos de optimización. La pérdida se calculó solo sobre los tokens de respuesta del asistente, incluido el token de fin de turno. Se usó contexto de 256 tokens y el conjunto jejeso/suomi-instruct-2747 (2.591 ejemplos de entrenamiento y 156 de evaluación), con una pérdida de evaluación final de 1,8523.

## Capacidades
- Generación de texto y respuestas conversacionales en finlandés con formato ChatML.
- Instrucciones simples y preguntas factuales dentro del dominio del entrenamiento.
- Aritmética elemental (el ejemplo de la model card muestra 17 + 25 = 42).
- Soporte de conversaciones multi-turno mediadas por la plantilla de chat, limitadas en práctica por el contexto de entrenamiento de 256 tokens.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso
- Pruebas de concepto de generación de texto en finlandés en entornos con recursos mínimos: permite ejecutar un modelo conversacional inferior a 200M de parámetros en CPU sin dependencias de PyTorch durante el ajuste.
- Educación y experimentación con LoRA: sirve como plantilla reproducible para entender el ajuste fino de bajo rango y el entrenamiento en NumPy.
- Evaluación comparativa de adaptadores idiomáticos: útil como referencia base para medir mejoras al escalar datos o tamaño de modelo en finlandés.
- Generación de respuestas cortas en prototipos de asistentes: respuestas breves y controladas por ChatML en aplicaciones de demostración.
- Investigación sobre idiomas de baja representación: punto de partida para estudios de datos instructivos en finés con conjuntos de miles de ejemplos.
- Integración en demos interactivas: el repositorio incluye tokenizador y plantilla de chat, lo que facilita mostrarlo en Space o notebooks con poquísimo hardware.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la pérdida de evaluación (1,8523) y ejemplos cualitativos de generación con decodificación greedy.

## Requisitos de hardware
- VRAM estimada: inferior a 1 GB en float32 para el base (135M) más el adaptador (4,88M parámetros entrenables); muy por debajo de 1 GB en cuantizaciones de 4 u 8 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3050, RTX 4060, RTX 4090) funciona sin problema; también es viable en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU e incluso en Raspberry Pi o similares con CPU.
- Opciones de despliegue: Transformers con PEFT (documentado en la model card); también puede fusionarse con merge_and_unload para usarse sin PEFT. vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador en la información disponible, aunque el base SmolLM2-135M suele ser compatible con llama.cpp y Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-135M-FI-Instruct-LoRA | 135M base + 4,88M adaptador | 256 tokens en entrenamiento | Finlandés | Apache 2.0 | Hugging Face (adaptador PEFT) |
| SmolLM2-135M (base) | 135M | no disponible | Multilingüe (limitado) | Apache 2.0 | Hugging Face |
| jejeso/SmolLM2-135M-FI-Instruct | 135M (fusionado) | no disponible | Finlandés | Apache 2.0 | Hugging Face |

El adaptador es funcionalmente equivalente al modelo fusionado jejeso/SmolLM2-135M-FI-Instruct, con la diferencia de que requiere cargar el base y aplicar PEFT. Frente al base SmolLM2-135M, añade comportamiento instructivo en finlandés a cambio de un ajuste con datos muy reducidos.

## Limitaciones y advertencias
- Los datos de entrenamiento son escasos y estrechos: solo 2.591 ejemplos, lo que produce respuestas incompletas, repeticiones o incorrectas fuera del dominio visto.
- Riesgo alto de alucinación: la propia model card advierte de que el modelo no es una fuente fiable y no debe usarse para decisiones importantes.
- El ejemplo factual de la model card muestra un fallo claro (respuesta incoherente sobre la capital de Finlandia), indicativo de conocimiento factual muy limitado.
- Contexto de entrenamiento de solo 256 tokens: no es adecuado para documentos largos ni conversaciones extensas.
- Soporte monolingüe en finlandés según los metadatos; el comportamiento en castellano no está documentado ni garantizado.
- Licencia Apache 2.0 permisiva, sin restricciones comerciales conocidas, pero sin garantías de calidad para producción.
- No se documentan sesgos específicos; con un corpus tan pequeño el riesgo de sesgo de dominio es alto.

## Enlaces
- Hugging Face (adaptador): https://huggingface.co/KrynexAI/SmolLM2-135M-FI-Instruct-LoRA
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Dataset de entrenamiento: https://huggingface.co/datasets/jejeso/suomi-instruct-2747
- Modelo fusionado mencionado en la model card: https://huggingface.co/jejeso/SmolLM2-135M-FI-Instruct
- Space de demostración mencionado en la model card: https://huggingface.co/spaces/jejeso/finnish-numpy-lm
