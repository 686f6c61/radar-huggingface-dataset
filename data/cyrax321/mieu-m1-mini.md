# Cyrax321/MIEU-M1-Mini

## Resumen

MIEU-M1-Mini es un modelo de lenguaje de la familia MIEU, desarrollada por el usuario Cyrax321, especializada en memoria de agentes con representación bi-temporal. El modelo se presenta como un componente para sistemas de agentes conversacionales que necesitan recordar información a lo largo del tiempo y distinguir entre el momento en que un hecho ocurrió y el momento en que fue registrado. Está construido sobre el backbone Qwen/Qwen3-0.6B mediante técnicas de ajuste supervisado (SFT) y optimización por preferencias (VO-DPO), según los artefactos incluidos en el repositorio.

El modelo tiene 596.049.920 parámetros reales según los pesos en safetensors, aunque la model card declara 749M totales (149M + 600M), una discrepancia que conviene tener en cuenta. Se distribuye bajo licencia Apache-2.0 en formatos safetensors (fp32 y fp16) y GGUF (Q4_K_M y Q8_0), lo que facilita su despliegue tanto en infraestructura de servidor como en entornos locales. Es relevante ahora porque aborda un problema poco cubierto por los modelos generalistas: la gestión estructurada de memoria de agentes con semántica temporal, un área clave para asistentes conversacionales de larga duración.

No se han publicado resultados de evaluación en la información disponible: el bloque de evaluación de la model card aparece vacío (`{}`), y el modelo no registra descargas ni interacciones en Hugging Face en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone Qwen3-0.6B) |
| Parametros totales | 596.049.920 (pesos safetensors); la model card declara 749M (149M + 600M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, GGUF Q4_K_M, GGUF Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only heredada de Qwen3-0.6B como backbone. Sobre esa base se ha aplicado un proceso de ajuste supervisado (SFT) y una optimización por preferencias denominada VO-DPO, según los logs y configuraciones incluidos en el repositorio (`logs/`, `configs/`). La innovación declarada es la semántica bi-temporal: el modelo está diseñado para representar y manipular memorias de agente distinguiendo dos ejes temporales, el tiempo de validez del hecho y el tiempo de registro del mismo, lo que permite resolver consultas del tipo "qué sabía el agente en un momento dado" frente a "qué es cierto ahora".

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni detalles sobre la innovación algorítmica de VO-DPO más allá de su nombre. La model card no documenta mecanismos adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional orientada a agentes.
- Gestión de memoria de agente con representación bi-temporal (validez frente a registro).
- Recuperación y razonamiento sobre memorias estructuradas en conversaciones multi-turno.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no documentado explícitamente, aunque el propósito declarado del modelo es servir como componente de memoria en agentes.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Asistentes conversacionales de larga duración: el modelo puede almacenar y recuperar hechos sobre el usuario manteniendo la distinción entre cuándo ocurrieron y cuándo se registraron, lo que permite respuestas coherentes en sesiones que se extienden durante semanas.
- Auditoría de decisiones de agentes: al conservar el eje temporal de registro, permite reconstruir qué información tenía disponible el agente en un instante concreto, útil para trazabilidad en entornos regulados.
- Atención al cliente con historial: gestión de conversaciones multi-turno donde el agente debe recordar cambios de estado del cliente (dirección, plan contratado) y saber cuál era el valor vigente en cada momento.
- Sistemas de recomendación personalizada: mantener un perfil de preferencias del usuario con marcas temporales que permitan ponderar información reciente frente a información antigua.
- Agentes de planificación de tareas: registrar compromisos, fechas y estados de tareas con semántica bi-temporal para resolver conflictos de agenda y detectar información obsoleta.
- Investigación en memoria de agentes: servir como modelo de referencia pequeño (menos de 600M parámetros) para experimentar con arquitecturas de memoria bi-temporal en entornos con recursos limitados.
- Despliegue en local o en el borde: gracias a los GGUF Q4_K_M y Q8_0, puede ejecutarse en hardware de consumo como componente de memoria de un agente mayor alojado en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El bloque de evaluación de la model card aparece vacío (`{}`), por lo que no es posible presentar comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en fp16 (596M parámetros), unos 2,4 GB en fp32 y en torno a 0,4-0,5 GB en GGUF Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores son más que suficientes. En servidor, A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: transformers, text-generation-inference (TGI, según los tags), llama.cpp u Ollama con los GGUF, y vLLM para despliegue en servidor.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MIEU-M1-Mini | 596M (safetensors) | no disponible | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen3-0.6B (backbone) | 600M | no disponible en la información | Apache-2.0 | Hugging Face |
| Modelos de memoria de agente comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos de memoria bi-temporal comparables ni de datos de rendimiento que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de calidad, lo que impide validar las capacidades declaradas antes de un uso en producción.
- Discrepancia en el recuento de parámetros: la model card declara 749M (149M + 600M) mientras que los pesos safetensors suman 596M; conviene verificar la composición real del modelo.
- Modelo sin tracción: cero descargas y cero likes en Hugging Face, sin comunidad ni validación externa.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Longitud de contexto no especificada, lo que limita la planificación de despliegues con conversaciones largas.
- Riesgo de alucinación inherente a un modelo de 0,6B de parámetros, especialmente en tareas de razonamiento complejo o recuperación de memoria.
- Sesgos conocidos: no documentados por el autor; al derivar de Qwen3-0.6B hereda los sesgos del modelo base, no evaluados en esta ficha.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de evaluación hace recomendable una validación propia antes de integrarlo en productos.
- El propósito declarado (memoria de agente) no está respaldado por documentación técnica sobre el formato de entrada/salida esperado ni sobre el protocolo de consulta de memorias.

## Enlaces

- Hugging Face: https://huggingface.co/Cyrax321/MIEU-M1-Mini
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de artefactos (fp32, fp16, gguf, logs, configs): incluido en el propio repositorio de Hugging Face del modelo
- Paper, blog o demo: no disponible en la información proporcionada
