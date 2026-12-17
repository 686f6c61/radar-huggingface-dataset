# By-Eureka/Blue-Heron-359772cb

## Resumen

Blue Heron es un modelo de lenguaje de 1.881.825.088 parámetros (aproximadamente 1,88 mil millones) especializado en la predicción de la siguiente táctica de Lean 4 a partir de un estado de prueba. Lo desarrolla el usuario By-Eureka y se publica como un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-2B-Base, con arquitectura de la familia Qwen3.5 en su variante de texto (`qwen3_5_text`).

El modelo resuelve un problema muy concreto dentro de la asistencia automatizada a demostraciones formales: dado un estado de prueba de Lean 4, genera la táctica siguiente que un demostrador o un sistema de búsqueda de pruebas podría aplicar. Es relevante para pipelines de demostración automática, integración con entornos Lean y experimentos de razonamiento formal, ya que reutiliza un modelo base pequeño (2B) y lo especializa en un dominio estrecho, reduciendo el coste de inferencia frente a modelos generalistas de mayor tamaño.

El repositorio ocupa 3,8 GB, se distribuye en formato safetensors y se publica bajo licencia Apache 2.0. La model card es mínima: no incluye información sobre datos de entrenamiento, benchmarks, idiomas ni receta de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (tag `qwen3_5_text`), modelo de texto |
| Parametros totales | 1.881.825.088 (aproximadamente 1,88B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen/Qwen3.5-2B-Base, un transformer de texto de la familia Qwen3.5 con unos 1,88 mil millones de parámetros. El modelo se ha obtenido mediante ajuste fino supervisado sobre ese base para la tarea de predicción de la siguiente táctica de Lean 4 a partir de un estado de prueba.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni de innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). La model card solo declara la licencia, el modelo base y la tarea objetivo; el resto de detalles de entrenamiento no están documentados.

## Capacidades

- Predicción de la siguiente táctica de Lean 4 a partir de un estado de prueba.
- Generación de texto en el dominio de demostraciones formales (tácticas y estados de prueba).
- Capacidad heredada del modelo base Qwen3.5-2B-Base para generación de texto general, aunque no está documentada ni evaluada en esta ficha.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponible.

## Casos de uso

- Asistencia a demostraciones interactivas en Lean 4: el modelo recibe un estado de prueba y propone la siguiente táctica, que un usuario o un IDE (por ejemplo, VS Code con la extensión de Lean) puede aceptar o descartar, acelerando la escritura de pruebas.
- Búsqueda de pruebas automatizada (autoformalización y proof search): integrado en un bucle de búsqueda que aplica la táctica sugerida, comprueba el nuevo estado y vuelve a consultar al modelo, sirviendo como política de expansión de nodos.
- Generación de candidatos para reranking: producir varias tácticas candidatas por estado de prueba y filtrarlas con el verificador de Lean, aprovechando que el modelo es pequeño y permite muestrear múltiples opciones con bajo coste.
- Ajuste de modelos de demostración en pipelines de investigación: punto de partida para experimentos de fine-tuning adicional o destilación sobre dominios concretos de Lean 4.
- Integración en entornos de formación: sugerir tácticas a estudiantes de Lean 4 en tiempo real, con latencia baja gracias al tamaño de 1,88B parámetros.
- Prototipado de asistentes de prueba en local: al ser un modelo de 2B, puede ejecutarse en hardware de consumo con cuantización, lo que facilita pruebas de concepto sin infraestructura de GPU de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, aproximadamente 3,8 GB solo para pesos, más overhead de activaciones y KV cache (del orden de 4-6 GB en total según longitud de contexto). En cuantización de 8 bits, alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16 (por ejemplo, RTX 3060, RTX 4060, RTX 4070); A100/H100 no son necesarias para un modelo de este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más en FP16, y en tarjetas de 4 GB con cuantización de 4 bits.
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI son compatibles en principio con pesos safetensors de un transformer estándar; no hay confirmación explícita del autor sobre compatibilidad con cada motor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Blue Heron (By-Eureka) | 1,88B | no disponible | Predicción de táctica Lean 4 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B-Base | aproximadamente 2B | no disponible | Modelo base de texto general | Apache 2.0 | Hugging Face |
| Otros modelos especializados en Lean 4 | no disponible | no disponible | Demostración formal | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de datos de otros modelos especializados en Lean 4 en la información proporcionada.

## Limitaciones y advertencias

- La model card es mínima: no hay información sobre datos de entrenamiento, evaluación ni sesgos, por lo que el comportamiento fuera del dominio de Lean 4 no está caracterizado.
- Riesgo de alucinación: como modelo generativo de tácticas, puede proponer tácticas sintácticamente válidas pero incorrectas o no aplicables al estado de prueba; se recomienda validar siempre con el verificador de Lean.
- Limitaciones de contexto e idioma: no disponibles; no se documenta la longitud máxima de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no se declaran restricciones adicionales.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin señales de validación comunitaria; conviene evaluarlo en el propio pipeline antes de usarlo en producción. No se documenta el pipeline de inferencia ni el formato exacto de entrada (estado de prueba) esperado.

## Enlaces

- Hugging Face: https://huggingface.co/By-Eureka/Blue-Heron-359772cb
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
