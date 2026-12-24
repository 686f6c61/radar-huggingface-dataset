# imnooor/TurboCat-1-15B-A2B

## Resumen

TurboCat-1-15B-A2B es un modelo de lenguaje de tipo Mixture of Experts (MoE) publicado por el desarrollador independiente imnooor el 17 de diciembre de 2026 en Hugging Face. Se presenta como un fine-tuning del modelo base openbmb/MiniCPM5-15B-A2.5B, una arquitectura MoE de 15.000 millones de parámetros totales con aproximadamente 2.500 millones de parámetros activos por token, optimizada para despliegue en dispositivo y en el borde (edge AI). La ficha de Hugging Face la etiqueta con los casos de uso de generación de texto, contexto largo y tool calling, e incluye los idiomas inglés y chino.

Su relevancia actual reside en que combina un tamaño total de 15B con un número reducido de parámetros activos, lo que reduce drásticamente el coste computacional por token en inferencia y permite ejecutar el modelo en hardware de consumo o en plataformas embebidas, algo habitual en la familia MiniCPM de OpenBMB. La licencia Apache 2.0 facilita su integración en productos comerciales sin restricciones de redistribución relevantes.

No obstante, el modelo es muy reciente (menos de una semana desde su creación) y cuenta con cero descargas y cero likes en el momento de redactar esta ficha, por lo que su comportamiento real, calidad y estabilidad no han sido validados por la comunidad. La información disponible no incluye benchmarks, datos de entrenamiento ni detalles del proceso de fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer (hereda la arquitectura del modelo base) |
| Parametros totales | 15.000 millones (15B) |
| Parametros activos | 2.500 millones (A2B, aproximadamente 2,5B activos por token) |
| Longitud de contexto | No disponible (etiquetado como "long-context", sin cifra concreta) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

TurboCat-1-15B-A2B es un modelo de tipo MoE basado en openbmb/MiniCPM5-15B-A2.5B. La arquitectura hereda el diseño del modelo base: una estructura transformer con capas de mezcla de expertos donde, de los 15.000 millones de parámetros totales, solo alrededor de 2.500 millones se activan por token. Este diseño reduce el coste de inferencia respecto a un modelo denso de 15B, permitiendo despliegues en hardware con menos VRAM y menor presupuesto de cómputo, algo coherente con las etiquetas "on-device" y "edge-ai".

Los datos de entrenamiento no están documentados en la información disponible: no se especifica el número de tokens, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detalla la naturaleza del fine-tuning aplicado sobre el modelo base. La model card es mínima y no incluye innovaciones técnicas específicas más allá de las heredadas del MiniCPM5 base.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y generación de código (capacidades heredadas del modelo base, aunque no documentadas de forma explícita en la model card).
- Soporte de tool calling / function calling (según las etiquetas de la ficha).
- Manejo de contexto largo ("long-context"), aunque sin longitud máxima documentada.
- Diseñado para despliegue en dispositivo y en el borde (on-device, edge-ai).
- No se mencionan capacidades de visión, audio, modo pensamiento ni agentes multi-paso.

## Casos de uso

- Asistentes de borde en dispositivos con recursos limitados: con 2,5B parámetros activos, el modelo puede ejecutarse en portátiles o mini-PCs sin GPU dedicada, gestionando asistentes locales de texto en inglés o chino con privacidad de datos.
- Integración de tool calling en agentes locales: las etiquetas indican soporte de function calling, lo que permite que el modelo invoque APIs o scripts desde un dispositivo sin depender de servicios en la nube.
- Procesamiento de documentos largos en local: la etiqueta "long-context" sugiere uso en resumen y extracción sobre documentos extensos, aunque la ventana real no está documentada y requiere validación.
- Chat multi-turno bilingüe inglés-chino: el modelo puede atender a usuarios en ambos idiomas en aplicaciones de atención al cliente o soporte técnico locales.
- Generación de código en entornos de desarrollo de bajos recursos: adecuado para autocompletado o generación de fragmentos donde no se dispone de GPU de alta gama.
- Experimentación e investigación como modelo base ligero: su licencia Apache 2.0 y su naturaleza MoE permiten usarlo como punto de partida para investigación sobre eficiencia de inferencia y fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Orientativamente, un modelo MoE de 15B totales y 2,5B activos suele requerir cargar los pesos totales en memoria; en cuantización de 4 bits suelen caber en torno a 8-10 GB, en 8 bits en torno a 16 GB, y en FP16 en torno a 30 GB. Estas cifras son estimaciones para la familia MiniCPM y no están verificadas para este modelo concreto.
- GPU recomendadas: no disponibles. Por tamaño, cabría esperar compatibilidad con RTX 4090 (24 GB), A100 (40/80 GB) y H100 (80 GB); en consumer GPU de menor VRAM dependería de la cuantización.
- Opciones de despliegue: no disponibles en la documentación; por ser una arquitectura MoE de la familia MiniCPM, se usarían herramientas como llama.cpp, Ollama, vLLM o TGI si existe soporte, pero no está confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| TurboCat-1-15B-A2B | 15B totales, ~2,5B activos | No disponible | Apache 2.0 | Publicado (0 descargas) |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales, ~2,5B activos | No disponible | Apache 2.0 | Modelo base |
| Modelos MoE de borde comparables (p. ej. Qwen MoE ligeros) | ~7-30B totales, ~1-3B activos | Variable | Variable | No verificado en el contexto |

La única alternativa directamente comparable es el propio modelo base MiniCPM5-15B-A2.5B, del que hereda arquitectura, tamaño y licencia; la diferencia principal es el fine-tuning aplicado por el autor. No hay datos comparativos de rendimiento.

## Limitaciones y advertencias

- Modelo sin validación comunitaria: 0 descargas y 0 likes en el momento de la ficha, sin evidencia de calidad ni estabilidad.
- Datos de entrenamiento no documentados: no se conoce el dataset del fine-tuning, lo que impide auditar sesgos o contaminación.
- Longitud de contexto no especificada pese a la etiqueta "long-context".
- Riesgo de alucinación no evaluado; sin benchmarks ni evaluaciones humanas publicadas.
- Idiomas limitados a inglés y chino; no se garantiza un buen rendimiento en castellano.
- La etiqueta de licencia Apache 2.0 consta en la ficha, pero la model card no incluye un aviso de licencia completo; se recomienda verificar el archivo LICENSE antes de uso comercial.
- Sin información sobre requisitos de hardware, cuantización ni herramientas de despliegue soportadas, lo que complica su puesta en producción.
- Al ser un modelo muy reciente (creado el 17 de diciembre de 2026), puede ser eliminado o modificado sin aviso.

## Enlaces

- Hugging Face: https://huggingface.co/imnooor/TurboCat-1-15B-A2B
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
