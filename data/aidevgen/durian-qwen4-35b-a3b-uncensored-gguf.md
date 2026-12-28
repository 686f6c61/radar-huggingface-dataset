# aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Durian-Qwen4-35B-A3B-Uncensored-GGUF es una cuantización en formato GGUF publicada por aidevgen a partir de un modelo derivado de la familia Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. El modelo deriva, a su vez, de una versión "abliterated" y sin alineación de seguridad (uncensored) creada por Abiray, sobre la que aidevgen aplica la optimización propietaria `dense_opt` orientada a inferencia en CPU y configuraciones híbridas.

Su relevancia actual radica en que ofrece respuestas sin las restricciones de seguridad de un modelo alineado, empaquetadas en cuantizaciones GGUF optimizadas para `llama.cpp` e `ik_llama.cpp`, incluyendo una cabeza de borrador (drafter head MTP) para decodificación especulativa que mejora la velocidad de generación. El autor declara un estado "PROVEN / RECOMMENDED" para este build, con más de 10.000 descargas en menos de dos semanas desde su publicación, lo que indica una adopción considerable en el ecosistema de modelos locales.

El modelo está pensado para ejecución local en equipos sin GPU de gran capacidad, con el motor propietario aidevgen engine v1.2.6 como opción recomendada, aunque también puede ejecutarse con `llama-server`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer derivado de Qwen4-35B-A3B |
| Parametros totales | 35B (según denominación del modelo; recuento no verificado) |
| Parametros activos | 3B (según denominación "A3B"; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF en múltiples niveles (se menciona Q4_K; niveles completos no disponibles) |
| Idiomas soportados | Inglés (en) |
| Licencia | aidevgen-community-license-1.0 (licencia "other") |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, una arquitectura de mezcla de expertos con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos. Sobre esta base, Abiray generó una versión abliterated (abliterated: técnica que elimina direcciones de rechazo en el espacio de activaciones para reducir el comportamiento de censura) denominada Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF, indicando posiblemente el uso de técnicas de alineación como GSQ/RCO según la nomenclatura del autor original.

aidevgen aplica sobre ello su build `dense_opt`, una optimización propietaria orientada a reducir el consumo de RAM y mejorar la inferencia en CPU. Se distribuye además una cabeza de borrador (drafter head) en formato `mtphead-Qwen4-35B-A3B_Q4_K.gguf` (1,58 GB) para decodificación especulativa mediante Multi-Token Prediction (MTP), que el autor reporta con una mejora del +9,4 % en velocidad de decodificación. Los datos detallados de entrenamiento (tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto en inglés con modo conversacional.
- Respuestas sin alineación de seguridad (uncensored/abliterated): el modelo no aplica rechazos ni filtros de contenido.
- Decodificación especulativa mediante cabeza MTP para acelerar la generación.
- Compatibilidad con `llama.cpp`, `ik_llama.cpp` y el motor aidevgen engine v1.2.6.
- Ejecución en CPU, GPU o modo híbrido.
- Soporte de interfaces compatibles con endpoints (tag `endpoints_compatible`).
- Capacidades de código, razonamiento y matemáticas: no documentadas explícitamente en la información disponible.
- Tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Redacción creativa sin restricciones de contenido: el modelo está diseñado para producir texto sin las limitaciones de modelos alineados, lo que resulta adecuado para proyectos de ficción, guion o contenido editorial que requieren libertad expresiva.
- Investigación sobre seguridad de LLM: los modelos abliterated se usan habitualmente para estudiar el comportamiento de modelos sin alineación, comparar tasas de rechazo y evaluar mecanismos de seguridad.
- Inferencia local en CPU: la cuantización GGUF optimizada para CPU permite desplegar un MoE de 35B en equipos sin GPU dedicada, con RAM como factor limitante de velocidad pero sin impedir la ejecución.
- Desarrollo y pruebas sin conexión: el formato GGUF y los binarios `llama-server` facilitan entornos aislados de red para experimentación.
- Aplicaciones conversacionales con requisitos de privacidad: al ejecutarse localmente, no se envían datos a servicios externos, adecuado para entornos con datos sensibles.
- Evaluación comparativa de motores: el soporte simultáneo de `llama.cpp`, `ik_llama.cpp` y aidevgen engine permite comparar rendimiento entre backends de inferencia.
- Aceleración mediante decodificación especulativa: la cabeza MTP incluida permite experimentar con técnicas de MTP para reducir latencia de generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

El único dato cuantitativo publicado es el rendimiento relativo de la cabeza de borrador MTP: +9,4 % en velocidad de decodificación. El autor indica que las cifras de esta página se midieron antes de la versión v1.2.5 del motor, y que las versiones posteriores a la v1.2.3 son más rápidas en tarjetas NVIDIA que la v1.2.2.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible explícitamente. El tamaño del repositorio es de 29,0 GB, lo que da una referencia del orden de magnitud para los pesos cuantizados en Q4_K aproximadamente.
- El modelo puede ejecutarse en CPU, GPU o modo híbrido (`--where cpu`, `gpu` o `hybrid`).
- El autor indica que el modelo no necesita caber completamente en memoria: el tamaño de memoria determina la velocidad de ejecución, no la posibilidad de ejecutarla (gestión mediante paginación).
- GPU recomendadas: no se especifican modelos concretos; se mencionan tarjetas NVIDIA y "otras tarjetas" en las notas de versión del motor.
- Cabe en GPU de consumo: no confirmado en la información disponible; por el tamaño de pesos (29 GB en repo) requeriría cuantizaciones más agresivas o ejecución híbrida en GPUs de 24 GB (RTX 4090) o inferiores.
- Opciones de despliegue: aidevgen engine v1.2.6 (recomendado), `llama-server` (llama.cpp) e `ik_llama.cpp`.
- Cabeza de borrador MTP adicional: `mtphead-Qwen4-35B-A3B_Q4_K.gguf`, 1,58 GB.
- Latencia y throughput: no disponibles de forma absoluta; solo el +9,4 % relativo de la cabeza MTP.
- From v1.2.5 del motor, la memoria de chat es de 4 bits por defecto excepto en el perfil `exact`, lo que ahorra memoria en conversaciones largas a costa de posibles diferencias en la redacción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| aidevgen Durian-Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / 3B activos (no verificado) | No disponible | aidevgen-community-license-1.0 | Hugging Face, GGUF | Build `dense_opt`, CPU finalist, uncensored |
| aidevgen Mango-Qwen4-35B-A3B-GGUF | 35B totales / 3B activos (no verificado) | No disponible | No disponible | Hugging Face, GGUF | Hermano alineado (no uncensored) del mismo finalista; consume más RAM según el autor |
| Abiray Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF | 35B totales / 3B activos (no verificado) | No disponible | No disponible | Hugging Face, GGUF | Modelo base del que deriva Durian |
| Qwen4-35B-A3B (modelo original) | 35B totales / 3B activos (no verificado) | No disponible | No disponible | No disponible | Base de la familia; alineado y con contexto documentado fuera de esta ficha |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: no aplica tópicos de seguridad ni rechazos, lo que aumenta el riesgo de generar contenido sensible, ilegal o dañino. No apto para producción sin capas adicionales de moderación.
- Sesgos: al ser un modelo derivado con entrenamiento no detallado, los sesgos no están caracterizados; los modelos sin alineación suelen reproducir sesgos de los datos de entrenamiento sin mitigación.
- Riesgo de alucinación: inherente a la familia; no hay evaluaciones publicadas sobre tasas de alucinación.
- Idioma: solo se declara inglés como idioma soportado.
- Longitud de contexto: no disponible; puede afectar a casos de uso con documentos largos.
- Licencia: aidevgen-community-license-1.0 clasificada como "other"; las condiciones concretas de uso comercial deben revisarse en el archivo LICENSE del repositorio antes de desplegar.
- Recuento de parámetros: la información de Hugging Face advierte explícitamente que el alcance del recuento es no verificado; no debe inferirse el tamaño real de los pesos ni la VRAM a partir del nombre.
- Dependencia del motor: las instrucciones de despliegue dependen de versiones concretas de aidevgen engine; se documentan errores conocidos con archivos de cabeza de borrador con nombres antiguos (`mtp-Qwen4-35B-A3B-*.gguf`) que podían provocar fallos de arranque.
- Con el perfil `exact_fast` del motor v1.2.5+, la memoria de chat en 4 bits puede alterar la redacción de las respuestas; para mayor fidelidad se indica `-ctk f16 -ctv f16` o `--chat-bits 16`.

## Enlaces

- Hugging Face: https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Abiray/Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF
- Hermano alineado: https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Motor aidevgen engine (releases): https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Página del autor: https://aidevgen.org
