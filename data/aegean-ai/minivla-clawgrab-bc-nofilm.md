# aegean-ai/minivla-clawgrab-bc-nofilm

## Resumen

MiniVLA (variante clawgrab-bc-nofilm) es un modelo de visión-lenguaje-acción (VLA) de escala muy reducida, publicado por el usuario aegean-ai en Hugging Face. Se trata de un modelo entrenado mediante clonación de comportamiento (behavioral cloning) sobre las demostraciones del operador ClawGrab, con la modulación FiLM desactivada. El repositorio contiene únicamente pesos en formato safetensors y una model card mínima con dos métricas de entrenamiento: una pérdida de 1,2967 y un tiempo de entrenamiento de 96,28 segundos.

Por su volumen de parámetros (915.853, menos de un millón) y por el contexto de su nombre, el modelo está pensado para control robótico o manipulación de bajo coste, no para generación de texto general. La información pública es extremadamente escasa: no se documentan la arquitectura exacta, los datos de entrenamiento, los idiomas ni los resultados de evaluación. Cualquier despliegue en producción requeriría validación empírica propia.

Su relevancia actual es limitada y de nicho: sirve como referencia para experimentos de clonación de comportamiento a muy pequeña escala y como posible componente de un pipeline VLA mayor. No debe confundirse con modelos VLA de gran tamaño como OpenVLA o RT-2, con los que solo comparte categoría funcional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo VLA; variante con FiLM desactivado, según la model card) |
| Parámetros totales | 915.853 |
| Parámetros activos | no aplica (no se documenta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card indica que el modelo se entrenó mediante clonación de comportamiento sobre las demostraciones del operador ClawGrab, con FiLM (Feature-wise Linear Modulation) desactivado. FiLM es una técnica habitual en modelos VLA para condicionar las capas visuales o del backbone con información de la instrucción lingüística; su desactivación sugiere una variante ablacionada que condiciona la política únicamente con las observaciones visuales y el estado, sin modulación por lenguaje. No se especifican el backbone visual, el codificador de lenguaje, la cabeza de acción ni la dimensionalidad del espacio de acciones.

Los únicos datos de entrenamiento publicados son la pérdida final (1,2966896081431154) y la duración del entrenamiento (96,28043007850647 segundos). No se indica el número de tokens, el tamaño del dataset de demostraciones, la composición de las trayectorias ni si se aplicaron técnicas de RLHF, DPO o aumento de datos. La pérdida de 1,2967 es difícil de interpretar sin conocer la función de pérdida exacta y la escala de las acciones.

## Capacidades

- Control de política visomotora: genera acciones a partir de observaciones, orientado a tareas de manipulación tipo ClawGrab.
- Clonación de comportamiento: reproduce comportamientos aprendidos de demostraciones de un operador humano.
- Condicionamiento sin FiLM: la variante nofilm no utiliza modulación por instrucción lingüística, por lo que no cabe esperar seguimiento de instrucciones en lenguaje natural.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no documentado; el tamaño del modelo hace improbable un razonamiento simbólico fiable.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): visión implícita si el backbone es visual, aunque no se detalla; audio y modo thinking no disponibles.

## Casos de uso

- Manipulación robótica de pinza simple: el modelo puede emplearse como política de bajo nivel para tareas de agarre reproducidas de las demostraciones ClawGrab, dado su reducido coste computacional.
- Prototipado de pipelines VLA: sirve como sustituto ligero de un modelo VLA mayor para validar la integración de sensores, preprocesado y bucle de control antes de escalar.
- Investigación en clonación de comportamiento: permite estudiar el efecto de desactivar FiLM comparando esta variante con la versión con FiLM, si está disponible.
- Evaluación de ablaciones: útil como línea base mínima en experimentos sobre condicionamiento lingüístico en políticas visomotoras.
- Despliegue en hardware embebido: con menos de un millón de parámetros, es candidato a ejecutarse en microcontroladores o GPUs integradas para inferencia en tiempo real.
- Educación y docencia: ejemplo compacto de entrenamiento por behavioral cloning con métricas de pérdida y tiempo de entrenamiento reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye la pérdida de entrenamiento (1,2966896081431154) y el tiempo de entrenamiento (96,28043007850647 segundos), que no constituyen una evaluación de rendimiento en tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en fp32 para los 915.853 parámetros, sin contar el backbone visual si lo hubiera; no disponible con precisión.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobradamente suficiente; también CPU.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: carga directa con safetensors y PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles; dependerán del backbone y del preprocesado de observaciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| aegean-ai/minivla-clawgrab-bc-nofilm | 915.853 | no disponible | Apache 2.0 | Hugging Face |
| OpenVLA | ~7.000 millones | no disponible en esta ficha | no disponible | no disponible |
| RT-2 | no disponible | no disponible | propietaria | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada; la comparación se limita a la escala y la licencia.

## Limitaciones y advertencias

- Información pública mínima: no hay arquitectura, dataset ni evaluación documentados, lo que impide auditar el modelo.
- Sesgos: al entrenarse con demostraciones de un único operador (ClawGrab), hereda sus sesgos motores y puede generalizar mal a otras configuraciones.
- Riesgo de alucinación: en un modelo de política, se traduce en acciones erráticas o no seguras fuera de la distribución de entrenamiento.
- Limitaciones de contexto e idioma: no disponibles; la variante nofilm no condiciona por lenguaje, por lo que no debe esperarse seguimiento de instrucciones.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Caveat para producción: la pérdida de 1,2967 sin referencia de escala no permite afirmar que la política sea fiable; se recomienda validación en el entorno real antes de cualquier despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-bc-nofilm
