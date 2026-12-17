# By-Eureka/Grey-Kestrel-346be665

## Resumen

Grey-Kestrel-346be665 es un modelo de lenguaje de 596 millones de parámetros publicado por el usuario By-Eureka en Hugging Face, obtenido mediante ajuste fino (fine-tuning) del modelo base Qwen/Qwen3-0.6B-Base. Su propósito declarado en la model card es predecir la siguiente táctica de Lean 4 a partir de un estado de demostración (proof state), lo que lo sitúa en el ámbito de la demostración automática de teoremas y la asistencia a la formalización matemática.

El modelo se distribuye en formato safetensors con licencia Apache 2.0, lo que permite uso comercial y modificación sin restricciones significativas. Al estar construido sobre Qwen3-0.6B-Base, hereda la arquitectura transformer densa de la familia Qwen3 en su variante pequeña, aunque la información pública disponible no detalla hiperparámetros concretos como la longitud de contexto efectiva tras el ajuste o los datos de entrenamiento empleados.

Su relevancia es limitada pero específica: los modelos especializados en tácticas de Lean 4 son poco frecuentes y este ejemplar, pese a su tamaño reducido, puede resultar útil para experimentación en pipelines de demostración interactiva o como componente en sistemas de autoformalización. No obstante, la ausencia de benchmarks publicados, de documentación sobre el dataset de entrenamiento y de métricas de evaluación obliga a tratar cualquier afirmación sobre su rendimiento con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (derivada de Qwen3-0.6B-Base) |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/otros no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-0.6B-Base |
| Tamaño del repositorio | 1.2 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-0.6B-Base, un transformer denso de la familia Qwen3 con 596 millones de parámetros. La model card no proporciona detalles sobre la configuración interna (número de capas, dimensiones de atención, uso de atención con ventana deslizante o mecanismos de normalización), por lo que estos datos deben consultarse en la documentación del modelo base.

Respecto al entrenamiento, la única información disponible es que se trata de un ajuste fino del modelo base Qwen/Qwen3-0.6B-Base orientado a la predicción de la siguiente táctica de Lean 4 a partir de un proof state. No se especifican el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO, ni si se aplicaron técnicas como decodificación especulativa o attention linear. Tampoco se documenta el procedimiento de formateo de los proof states ni el vocabulario de tácticas empleado.

## Capacidades

- Predicción de la siguiente táctica de Lean 4 dado un estado de demostración (proof state), según la model card.
- Generación de texto general heredada del modelo base Qwen3-0.6B-Base, aunque no documentada tras el ajuste.
- Razonamiento matemático y formalización asistida, en la medida en que el ajuste sobre Lean 4 lo preserve.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistencia interactiva en demostraciones Lean 4: el modelo recibe un proof state y propone la siguiente táctica, integrándose en editores como VS Code con la extensión de Lean para sugerir pasos al usuario durante la formalización.
- Automatización de tácticas repetitivas: en pipelines de prueba de teoremas, el modelo puede generar candidatos de táctica que un verificador Lean filtra, reduciendo el trabajo manual en demostraciones con pasos rutinarios.
- Generación de datos sintéticos para entrenamiento: las predicciones del modelo pueden servir como propuestas iniciales que, tras verificación con Lean, alimenten datasets de tácticas para modelos mayores.
- Búsqueda de demostraciones con backtracking: combinado con un verificador Lean y un mecanismo de exploración, el modelo puede actuar como política de expansión de tácticas en árboles de búsqueda.
- Experimentación académica en autoformalización: su tamaño reducido (596 M de parámetros) permite ejecutarlo en hardware modesto para estudiar el comportamiento de modelos pequeños en tareas de demostración formal.
- Componente en sistemas de traducción de matemáticas informales a formales: el modelo puede proponer tácticas intermedias en un pipeline que traduzca enunciados en lenguaje natural a demostraciones Lean 4.
- Evaluación comparativa de estrategias de ajuste fino: al estar basado en Qwen3-0.6B-Base y tener licencia Apache 2.0, sirve como referencia reproducible para comparar técnicas de fine-tuning en dominios formales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en precisión FP16/BF16 para los 596 M de parámetros; alrededor de 0,6 GB en cuantización de 8 bits y 0,4 GB en 4 bits (estimaciones teóricas a partir del número de parámetros, no verificadas en el repositorio).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; GPU de consumo como RTX 3060, RTX 4060 o superiores son suficientes. Para despliegue en servidor, A100, H100 o L40S resultan sobredimensionadas pero compatibles.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con 2-4 GB de VRAM disponibles.
- Opciones de despliegue: al ser un modelo basado en Qwen3 con pesos safetensors, es compatible con vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión) y Transformers de Hugging Face. No se documenta ninguna opción de despliegue específica en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en Lean 4 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Grey-Kestrel-346be665 | 596 M | No disponible | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-0.6B-Base | 596 M | No disponible en la información proporcionada | No especializado en Lean 4 | Apache 2.0 | Hugging Face |
| Modelos especializados en Lean 4 (p. ej. variantes de ReProver o LeanDojo) | No disponible | No disponible | No disponible | Variable | Repositorios académicos |

La comparativa se limita al modelo base Qwen3-0.6B-Base, del que Grey-Kestrel deriva, y a la categoría general de modelos para Lean 4, para los que no se dispone de datos concretos en la información proporcionada. No se pueden establecer comparaciones cuantitativas de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. Al derivar de Qwen3-0.6B-Base, puede heredar sesgos del modelo base, pero no se especifica ninguno.
- Riesgo de alucinación: alto en tareas de predicción de tácticas, ya que el modelo puede generar tácticas sintácticamente plausibles pero inválidas en Lean 4; se requiere verificación con el comprobador de Lean.
- Limitaciones de contexto o idioma: la longitud de contexto efectiva tras el ajuste no está documentada; los idiomas soportados no se especifican.
- Restricciones de licencia para uso comercial: la licencia Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no se identifican restricciones adicionales.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni documentación sobre el dataset de entrenamiento. No se recomienda su uso en producción sin una evaluación exhaustiva previa en el dominio objetivo (predicción de tácticas Lean 4). La ausencia de información sobre el procedimiento de ajuste impide reproducir el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/By-Eureka/Grey-Kestrel-346be665
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
