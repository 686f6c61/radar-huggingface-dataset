# chewyingying12/reality-check-pi05-rules

## Resumen

Reality Check pi0.5 policy es un checkpoint de robótica derivado de `lerobot/pi05_base`, el modelo base de política visión-lenguaje-acción (VLA) publicado por Hugging Face dentro del ecosistema LeRobot. El autor del ajuste es el usuario `chewyingying12`, que lo ha entrenado sobre el dataset `w3joe/reality-check-dataset` (licencia MIT) para una tarea concreta de control robótico. El repositorio contiene únicamente los pesos del fine-tuning y el tokenizador de PaliGemma, no una arquitectura nueva.

El modelo resuelve el problema de mapear observaciones visuales y una instrucción en lenguaje natural a una secuencia de acciones de bajo nivel (posiciones articulares relativas y apertura de pinza absoluta) para un robot manipulador. Su relevancia es acotada: es un checkpoint de investigación reproducible (run `pi05_v2`, paso 12500) que sirve como ejemplo de fine-tuning de pi0.5 con LeRobot 0.7.0, no un modelo de propósito general.

La arquitectura subyacente es la de pi0.5, una política VLA basada en un modelo visión-lenguaje PaliGemma con un cabezal de acciones, entrenada con troceado de acciones (chunk 50). El repo ocupa 8,3 GB y los pesos están almacenados en bf16. No se dispone de información sobre el número de parámetros totales ni sobre la longitud de contexto en la información proporcionada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política VLA derivada de pi0.5 (base PaliGemma + cabezal de acciones), sobre LeRobot |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos almacenados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Gemma (Gemma Terms of Use y Gemma Prohibited Use Policy) |
| Formato de pesos | safetensors (librería lerobot), tokenizador PaliGemma incluido |

## Arquitectura y entrenamiento

El checkpoint parte de `lerobot/pi05_base` y se ha ajustado con LeRobot 0.7.0 sobre el dataset `w3joe/reality-check-dataset` (MIT). La configuración de entrenamiento declarada es: acciones articulares relativas con pinza absoluta, troceado de acciones de tamaño 50 (chunk 50), batch de 32 y autocast en bf16. El checkpoint corresponde al paso 12500 del run `pi05_v2`. Los pesos se guardan en bf16.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detallan innovaciones de decodificación o atención más allá de lo que hereda de pi0.5. El repositorio incluye el tokenizador de PaliGemma (`google/paligemma-3b-pt-224`), lo que confirma que la entrada de lenguaje se procesa con dicho tokenizador.

## Capacidades

- Control robótico de manipulación: genera acciones articulares relativas y apertura absoluta de pinza a partir de observaciones visuales e instrucciones.
- Política visión-lenguaje-acción: combina percepción visual con una instrucción en lenguaje natural para producir secuencias de acciones.
- Generación de acciones por trozos (action chunking) de 50 pasos, lo que permite ejecutar movimientos con planificación a corto plazo.
- Integración con LeRobot: pensado para cargarse y ejecutarse dentro del stack de LeRobot 0.7.0.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento textual general, matemáticas ni audio.
- Capacidades multilingües: no disponibles; el modelo no está orientado a tareas de lenguaje general.

## Casos de uso

- Investigación en manipulación robótica: reproducir el run `pi05_v2` paso 12500 para comparar políticas VLA sobre el dataset `reality-check-dataset` en entornos controlados.
- Evaluación de fine-tuning de pi0.5: servir como referencia de cómo ajustar `lerobot/pi05_base` con LeRobot 0.7.0, bf16 y chunk 50 en un dataset propio.
- Control de pinza en tareas de pick-and-place: la combinación de acciones relativas y pinza absoluta encaja con tareas de agarre y colocación donde la apertura debe controlarse de forma explícita.
- Benchmark interno de políticas VLA: usar el checkpoint como línea base frente a otros fine-tunings del mismo modelo base.
- Docencia y demostraciones: ilustrar el flujo completo de entrenamiento y despliegue de una política VLA con LeRobot en un robot real o simulado.
- Pruebas de robustez del dataset: analizar cómo responde la política a variaciones del dataset `reality-check-dataset` y detectar sesgos de recogida de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 8,3 GB en bf16, por lo que la inferencia requiere al menos ese orden de magnitud de memoria más overhead del runtime.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, previsiblemente GPU de datacenter (A100, H100) o consumer de gama alta (RTX 4090) para bf16.
- ¿Cabe en GPU consumer?: probablemente en GPUs con suficiente VRAM para cargar pesos bf16 de ~8 GB, pero no se confirma en la documentación.
- Opciones de despliegue: LeRobot 0.7.0 (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son el runtime habitual para políticas robóticas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reality Check pi0.5 policy | no disponible | no disponible | no disponible | Gemma | Hugging Face (repo público) |
| lerobot/pi05_base | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Otras políticas VLA (p. ej. OpenVLA) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables en la información proporcionada; la comparativa se limita a la relación de fine-tuning con `lerobot/pi05_base`.

## Limitaciones y advertencias

- Es un checkpoint especializado en una tarea y un dataset concretos; no debe esperarse generalización fuera del dominio de `reality-check-dataset`.
- Licencia Gemma: el uso comercial y la redistribución están sujetos a los Gemma Terms of Use y a la Gemma Prohibited Use Policy, que imponen restricciones adicionales.
- No se documentan sesgos, pero al entrenarse sobre un dataset de recogida propia puede heredar sesgos de las demostraciones (posiciones, objetos, condiciones de iluminación).
- Riesgo de alucinación de acciones: como política VLA, puede generar secuencias de acciones no válidas fuera de la distribución de entrenamiento.
- No hay información sobre idiomas soportados ni sobre robustez multilingüe.
- El checkpoint corresponde a un paso intermedio (12500) de un run concreto; no se garantiza que sea el mejor punto de la curva de entrenamiento.
- Sin benchmarks publicados, no es posible validar su rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chewyingying12/reality-check-pi05-rules
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/w3joe/reality-check-dataset
- Tokenizador PaliGemma: https://huggingface.co/google/paligemma-3b-pt-224
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
