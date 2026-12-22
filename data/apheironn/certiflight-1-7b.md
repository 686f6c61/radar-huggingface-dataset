# Apheironn/Certiflight-1.7B

## Resumen
Certiflight-1.7B es un modelo de lenguaje de 1.720.574.976 parámetros desarrollado por Apheironn, obtenido mediante post-entrenamiento de Qwen/Qwen3-1.7B para resolver cálculos cortos de ingeniería aeroespacial: atmósfera ISA, aerodinámica, prestaciones de aeronaves, estructuras y propulsión de cohetes, en unidades SI e imperiales. El modelo razona paso a paso, realiza la aritmética por sí mismo y termina con una línea de la forma `ANSWER: 12.4 kN`.

Se trata de un fine-tuning con LoRA (rango 32) sobre el modelo base, entrenado en dos fases: destilación de soluciones verificadas generadas por Qwen3-8B-FP8 (6.680 problemas aceptados por el verificador) y posterior optimización con GRPO sobre 7.200 problemas adicionales con recompensa basada únicamente en la validez de la respuesta final. Todo el entrenamiento se ejecutó en una única RTX 5080 de 16 GB en unas 13 horas de GPU.

Su relevancia radica en que demuestra que un modelo de 1,7B puede alcanzar un 74,8 % de acierto en los tipos de problema entrenados, superando a Qwen3-4B (45,0 %) y Qwen3-8B-FP8 (42,7 %) en esa categoría, aunque con una generalización muy limitada a tipos de problema no vistos (6,3 %). Es un modelo de investigación, no apto para diseño, certificación, planificación de vuelo ni operación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 4096` |
| Tipos de cuantizacion | bf16 (pesos publicados), FP8, 4-bit GPTQ (evaluados por el autor) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-1.7B, un transformer denso de 1.720.574.976 parámetros. El post-entrenamiento se realizó en dos etapas sobre LoRA de rango 32: primero destilación, donde Qwen3-8B-FP8 resolvió 6.000 problemas de entrenamiento y solo se conservaron las soluciones aceptadas por un verificador (6.680 ejemplos), durante 2 épocas, lo que elevó la precisión del 16,3 % al 55,9 %; después GRPO sobre 7.200 problemas distintos, con 8 muestras por problema y 450 pasos, usando una recompensa de 1 si el verificador acepta la respuesta final y pequeñas penalizaciones por respuestas ilegibles o falta de unidad, lo que llevó la precisión del 55,9 % al 74,8 %.

Los pesos publicados son el modelo fusionado en bf16. La recompensa solo evalúa la respuesta final, no el método, y ningún problema de test se utilizó en entrenamiento. El autor indica que el modelo se entrenó para funcionar con un prompt de sistema concreto (`SYSTEM_COT`) y con el modo de razonamiento desactivado (etiquetas think desactivadas mediante `enable_thinking: False`).

## Capacidades
- Generación de texto y razonamiento paso a paso en cálculos de ingeniería aeroespacial.
- Resolución de problemas de atmósfera ISA, aerodinámica, prestaciones de aeronaves, estructuras y propulsión de cohetes.
- Manejo de unidades SI e imperiales, con exigencia de indicar unidades en la respuesta.
- Aritmética propia dentro de la cadena de razonamiento, terminando en una línea `ANSWER: <valor> <unidad>`.
- Modo de razonamiento desactivable mediante `enable_thinking: False` en el chat template.
- Servidor MCP incluido en el repositorio que muestrea 8 soluciones e informa del grado de acuerdo entre ellas.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles como tales; el modelo está orientado a problemas de un solo paso compuesto.
- Capacidades multilingües: solo inglés; otros idiomas no fueron probados.
- Visión, audio: no disponibles.

## Casos de uso
- Cálculo de atmósfera ISA en herramientas de ingeniería: el modelo resuelve problemas de altitud, presión y densidad con unidades SI o imperiales, útil como asistente interno para comprobaciones rápidas de órdenes de magnitud.
- Estimación de prestaciones aerodinámicas: cálculo de velocidad de pérdida, sustentación y arrastre a partir de datos de aeronave (masa, superficie alar, CLmax, altitud), con salida estructurada `ANSWER:` fácil de parsear.
- Prototipado de asistentes de cálculo estructural: el modelo puede generar cadenas de razonamiento para problemas de cargas y tensiones en fase de exploración, siempre con revisión humana posterior.
- Generación de problemas sintéticos de entrenamiento: el repositorio incluye un generador de datos y un verificador que permiten crear y validar nuevos problemas de ingeniería aeroespacial.
- Evaluación de pipelines de razonamiento con verificación por muestreo: el servidor MCP que muestrea 8 soluciones y reporta el acuerdo sirve para estudiar la calibración de modelos pequeños en dominios técnicos.
- Investigación sobre post-entrenamiento eficiente: el modelo y su receta (destilación + GRPO con LoRA en una sola GPU de 16 GB) son un caso reproducible para estudiar RL con recompensa verificable en modelos de menos de 2B parámetros.
- Docencia y demostraciones de ingeniería: útil para ilustrar cadenas de cálculo en asignaturas de aerodinámica o propulsión, dado que el modelo muestra el método paso a paso y termina con la respuesta numérica.

## Benchmarks y rendimiento
Precisión en %, 1.000 problemas por columna, decodificación greedy, modo sin razonamiento. Una respuesta es correcta si el valor y la unidad están dentro del 1 % de la referencia (2 % en algunos problemas de atmósfera). Entre paréntesis, intervalo de confianza al 95 %.

| Modelo | Tipos entrenados, números nuevos | Tipos no vistos |
|---|---|---|
| Qwen3-1.7B (inicial) | 16,3 (14,1–18,5) | 0,8 (0,3–1,4) |
| Certiflight-1.7B | 74,8 (72,1–77,4) | 6,3 (4,8–7,9) |
| Qwen3-4B | 45,0 (41,9–48,0) | 7,2 (5,6–8,7) |
| Qwen3-8B-FP8 | 42,7 (39,5–45,8) | 11,2 (9,4–13,2) |

Con unidades canónicas el modelo alcanza el 81,7 %; con unidades mixtas, el 65,7 %. La cuantización reduce la precisión: 72,0 % en FP8 y 69,9 % en 4-bit GPTQ.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 3,5 GB en bf16 (tamaño del repositorio), alrededor de 1,8 GB en FP8 y menos de 1,5 GB en 4-bit GPTQ.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16; el autor entrenó el modelo en una RTX 5080 de 16 GB, pero la inferencia cabe en GPUs consumer mucho menores.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en GPUs integradas con suficiente memoria compartida usando cuantización 4-bit.
- Opciones de despliegue: vLLM (el autor proporciona el comando `vllm serve Apheironn/Certiflight-1.7B --served-model-name certiflight --max-model-len 4096 --generation-config vllm`), transformers, text-generation-inference y endpoints compatibles con la API de OpenAI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipos entrenados | Tipos no vistos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Certiflight-1.7B | 1,72B | no disponible (ejemplo con 4096) | 74,8 % | 6,3 % | Apache 2.0 | Hugging Face |
| Qwen3-1.7B (base) | 1,72B | no disponible | 16,3 % | 0,8 % | Apache 2.0 | Hugging Face |
| Qwen3-4B | 4B | no disponible | 45,0 % | 7,2 % | Apache 2.0 | Hugging Face |
| Qwen3-8B-FP8 | 8B | no disponible | 42,7 % | 11,2 % | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- Las respuestas no están verificadas y no deben usarse para diseño, certificación, planificación de vuelo ni operación. Es un modelo de investigación.
- En los tipos de problema entrenados, aproximadamente una de cada cuatro respuestas es incorrecta; en tipos no vistos, casi todas.
- Las combinaciones nuevas de pasos conocidos fallan: el modelo tiende a aplicar el procedimiento más cercano al entrenado y a omitir lo nuevo (por ejemplo, omite el factor de carga en una pérdida en viraje, la presión exterior en un problema de presurización de cabina o la velocidad aerodinámica en un problema de alcance).
- Puede ser unánime y estar equivocado: cuando 8 de 8 muestras coinciden, acierta en el 88 % de los casos en tipos entrenados (606 de 690), pero en 0 de 23 en tipos no vistos. El acuerdo entre muestras no detecta problemas fuera de su rango.
- Débil incluso en tipos entrenados: alcance de Breguet (jet 0 %, hélice 12,5 %) y autonomía de jet (12,5 %).
- Muchos errores restantes son deslices aritméticos y redondeos prematuros, con un método correcto por debajo.
- Solo se probó con problemas sintéticos en inglés con todos los valores dados; otros idiomas, figuras, datos faltantes y conversación no se probaron, y otras capacidades del modelo base pueden haberse degradado.
- La cuantización penaliza la precisión: 72,0 % en FP8 y 69,9 % en 4-bit GPTQ frente al 74,8 % en bf16.
- La recompensa de entrenamiento solo evalúa la respuesta final, no el método, por lo que el modelo puede llegar a resultados correctos por procedimientos incorrectos.
- Licencia Apache 2.0, igual que el modelo base, sin restricciones adicionales para uso comercial; los cambios respecto al original consisten únicamente en el fine-tuning descrito.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Apheironn/Certiflight-1.7B
- Dataset de problemas: https://huggingface.co/datasets/Apheironn/certiflight-v0
- Repositorio de código, generador de datos, verificador e informes: https://github.com/Apheironn/certiflight
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
