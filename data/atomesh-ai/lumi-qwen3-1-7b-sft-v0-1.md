# Atomesh-AI/Lumi-Qwen3-1.7B-SFT-v0.1

## Resumen

Lumi-Qwen3-1.7B-SFT-v0.1 es un ajuste fino supervisado (SFT) del modelo Qwen3-1.7B de Alibaba, publicado por Atomesh-AI como su primer modelo de pesos abiertos orientado a asistentes locales. El modelo está especializado en tareas de oficina predominantemente en chino: reconocimiento de intenciones, planificación de tareas, llamadas estructuradas a herramientas y uso de un almacén de memoria externo. Mantiene la plantilla de chat nativa de Qwen3 y se distribuye con los pesos completos fusionados en BF16.

Con 1.720.574.976 parámetros y un tamaño de repositorio de 3,5 GB, es un modelo compacto pensado para despliegue en dispositivos con recursos limitados, aunque el autor indica que la latencia y el consumo de memoria en móvil aún no se han medido. La relevancia actual reside en su enfoque: en lugar de competir en conocimiento general, optimiza el ciclo agente (intención, plan, herramienta, memoria) sobre una base pequeña y con licencia Apache 2.0, lo que facilita su integración en pipelines locales.

El ajuste se realizó sobre 2.400 conversaciones sintéticas de entrenamiento y 300 de desarrollo, con supervisión mayoritariamente en chino y pruebas de humo en inglés. El autor reporta una mejora en su suite interna de 530 tareas simuladas de oficina, pasando de 192 a 259 casos superados respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con ajuste fino SFT mediante LoRA BF16 fusionado |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor solo publica pesos BF16 fusionados) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de la revisión `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e` de Qwen3-1.7B, un transformer decoder-only denso. Sobre esa base se aplicó un ajuste fino supervisado con LoRA en BF16 utilizando 2.400 conversaciones sintéticas de entrenamiento y 300 de desarrollo, durante 492 actualizaciones. El adaptador seleccionado, correspondiente a la actualización 50 por menor pérdida en desarrollo, se fusionó con los pesos originales, dando como resultado el modelo final de 1.720.574.976 parámetros. La supervisión se centra en tareas de oficina en chino, con pruebas de humo de diálogo en inglés durante la validación de la release.

La innovación principal no está en la arquitectura, sino en la composición del dataset: las conversaciones cubren reconocimiento de intención, planificación de tareas, generación de llamadas a herramientas con parámetros y uso de un almacén de memoria externo. El modelo conserva la plantilla de chat nativa de Qwen3 y el autor recomienda desactivar el modo de razonamiento (thinking) para reproducir el ajuste SFT y la evaluación de negocio. No se documenta el uso de RLHF ni DPO en esta release.

## Capacidades

- Generación de texto conversacional en chino e inglés, con dominio principal del chino.
- Reconocimiento de intenciones del usuario en el contexto de tareas de oficina.
- Planificación de tareas multi-paso: descomposición de una petición en un plan de acciones.
- Llamada estructurada a herramientas (tool calling) con el formato nativo de Qwen3, incluyendo nombre de función y argumentos en JSON.
- Uso de un almacén de memoria externo gestionado por la aplicación anfitriona.
- Conversación multi-turno con historial y observaciones de herramientas inyectadas en el contexto.
- Salida estructurada en JSON cuando se solicita explícitamente.
- Capacidad de razonamiento (thinking) heredada de Qwen3, aunque el autor recomienda desactivarla para las tareas de agente.

## Casos de uso

- Asistente de oficina local: el modelo recibe el historial de conversación y el catálogo de herramientas disponibles, y devuelve intención, plan o llamada a herramienta. Adecuado por su tamaño compacto y su entrenamiento específico en tareas administrativas en chino.
- Automatización de lectura de documentos: con una herramienta de lectura de documentos registrada por la aplicación, el modelo genera la llamada con el identificador correcto y responde con el resultado devuelto, como muestra el ejemplo del autor con `read_document`.
- Enrutado de peticiones en un backend de atención al cliente: el modelo clasifica la intención del usuario y decide qué herramienta o flujo interno debe activarse, reduciendo la lógica de enrutado manual.
- Planificación de flujos multi-paso en asistentes de productividad: el modelo descompone una petición compleja en pasos ejecutables que el runtime valida y ejecuta secuencialmente.
- Gestión de memoria conversacional: integrado con un motor de memoria externo, el modelo consulta y actualiza datos persistentes del usuario durante la conversación.
- Prototipado de agentes en local: al ser un modelo de 1,7B con licencia Apache 2.0, permite iterar en estaciones de trabajo sin GPU de gama alta y sin costes de API.
- Generación de JSON estructurado para pipelines internos: el modelo puede producir objetos JSON con claves fijas cuando se le instruye explícitamente, útil para extracción de datos en formularios.

## Benchmarks y rendimiento

El autor publica una evaluación interna sobre una suite congelada de 530 tareas simuladas de oficina, más dos evaluaciones separadas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Medida interna | Qwen3-1.7B | Lumi v0.1 |
|---|---:|---:|
| Tareas de negocio congeladas | 192/530 | 259/530 |
| Intención | 0/100 | 13/100 |
| Planificación | 14/100 | 42/100 |
| Llamada a herramientas | 124/150 | 126/150 |
| Memoria | 39/75 | 48/75 |
| Multi-turno | 6/75 | 18/75 |
| Extremo a extremo | 9/30 | 12/30 |
| Conversaciones held-out originales | 5/300 | 43/300 |
| Nuevas combinaciones de herramientas | 9/50 | 20/50 |

La tasa global de superación pasa del 36,23 % al 48,87 %, con una ganancia neta de 67 tareas. La mayor mejora se produce en planificación (de 14 a 42 sobre 100). En la prueba separada de conversaciones held-out, el modelo realiza las llamadas esperadas y alcanza el estado esperado del simulador en los 90 casos de herramienta, pero ninguno cumple el requisito completo de respuesta final. En las 50 nuevas combinaciones de herramientas, 14 ejecuciones provocaron una violación de permisos simulada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 2 GB para pesos; en 4 bits, alrededor de 1 GB, aunque el autor no publica pesos cuantizados oficiales.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100). Para cuantización 4 bits, GPU consumer de 4 GB pueden ser suficientes.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y equivalentes, siempre que se use BF16 con suficiente VRAM o cuantización.
- Opciones de despliegue: Transformers (probado con 4.57.6 y PyTorch 2.9.1), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles; no se documenta soporte oficial de llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput: no disponibles; el autor indica que la latencia y el consumo de memoria en móvil aún no se han medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Enfoque |
|---|---|---|---|---|---|
| Lumi-Qwen3-1.7B-SFT-v0.1 | 1,72B | No disponible | Apache 2.0 | zh, en | Agente de oficina, tool calling |
| Qwen3-1.7B (base) | 1,72B | No disponible | Apache 2.0 | Multilingüe | Modelo generalista |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (según documentación de Qwen) | Apache 2.0 | Multilingüe | Instrucciones generales |
| Llama-3.2-1B-Instruct | 1,24B | 128.000 tokens (según documentación de Meta) | Llama 3.2 Community License | Multilingüe | Instrucciones generales |

La comparación directa con Qwen3-1.7B es la más relevante: Lumi mejora en planificación, intención y memoria sobre la suite interna del autor, pero empeora ligeramente en algunos casos de herramienta y sigue muy por debajo en multi-turno. Frente a modelos generalistas de tamaño similar, Lumi prioriza el ciclo agente en chino sobre el conocimiento general y el multilingüismo amplio.

## Limitaciones y advertencias

- El entrenamiento está dominado por chino; el inglés solo se probó en pruebas de humo, por lo que el rendimiento en inglés puede ser inferior al del modelo base.
- La suite de evaluación es interna y propia del autor (530 tareas simuladas), no un benchmark estándar; los resultados no son directamente comparables con MMLU, HumanEval o GSM8K.
- En la prueba held-out, el modelo realizó las llamadas correctas y alcanzó el estado esperado del simulador en los 90 casos, pero ninguno cumplió el requisito completo de respuesta final: existe una brecha entre seleccionar una herramienta y completar la tarea.
- En las 50 nuevas combinaciones de herramientas, 14 ejecuciones provocaron una violación de permisos simulada; la aplicación debe imponer permisos y reglas de confirmación antes de permitir que una herramienta modifique datos del usuario.
- El multi-turno sigue siendo débil (18/75 en la suite interna), lo que limita su uso en conversaciones largas sin supervisión.
- Riesgo de alucinación inherente a un modelo de 1,7B; no se documentan mitigaciones específicas.
- No se publican datos sobre sesgos, contexto máximo soportado ni latencia en producción.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de copyright upstream e identificar las modificaciones de Atomesh, según indica el autor.
- El modo thinking debe desactivarse para reproducir el comportamiento del ajuste SFT; no se documenta su rendimiento con thinking activado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Atomesh-AI/Lumi-Qwen3-1.7B-SFT-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Ejemplo ejecutable de tool calling: examples/tool_calling.py (referenciado en la model card)
- Script de inferencia: examples/inference.py (referenciado en la model card)
- Notas de despliegue: docs/DEPLOYMENT.md (referenciado en la model card)
- Detalles de entrenamiento: docs/TRAINING.md (referenciado en la model card)
- Evaluación y particiones: docs/EVALUATION.md (referenciado en la model card)
- Limitaciones: docs/LIMITATIONS.md (referenciado en la model card)
- Licencia: LICENSE (referenciado en la model card)
- Atribución y modificaciones: NOTICE (referenciado en la model card)
