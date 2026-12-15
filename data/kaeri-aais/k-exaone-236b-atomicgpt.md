# kaeri-aais/K-EXAONE-236B-AtomicGPT

## Resumen

K-EXAONE-236B-AtomicGPT es un modelo de lenguaje derivado de LGAI-EXAONE/K-EXAONE-236B-A23B, desarrollado por el Korea Atomic Energy Research Institute (KAERI, kaeri-aais). Se trata de un ajuste adicional (fine-tuning) sobre el modelo base de LG AI Research, entrenado específicamente con textos de ingeniería nuclear para especializarlo en el dominio atómico y nuclear.

El modelo hereda la arquitectura y el tamaño del K-EXAONE-236B-A23B original: un modelo de mezcla de expertos (MoE) con 236.000 millones de parámetros totales y aproximadamente 23.000 millones de parámetros activos por token. Soporta coreano e inglés, y está pensado para tareas de generación de texto en el ámbito nuclear.

La relevancia de este modelo radica en su especialización vertical: aplicar un modelo fundacional de gran escala a un dominio técnico regulado como es la ingeniería nuclear, donde la terminología, los procedimientos y la normativa requieren un conocimiento específico que los modelos generalistas no cubren con precisión. La model card está en preparación, por lo que parte de los detalles técnicos no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), derivada de K-EXAONE-236B-A23B |
| Parametros totales | 236.000 millones (236B) |
| Parametros activos | 23.000 millones (A23B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | K-EXAONE AI Model License Agreement (other) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura MoE de K-EXAONE-236B-A23B, con 236.000 millones de parámetros totales y 23.000 millones activos por token. Esta configuración permite un rendimiento de modelo de gran escala con un coste de inferencia reducido, ya que solo se activa una fracción de los parámetros en cada paso.

El entrenamiento adicional se realizó en KAERI sobre textos de ingeniería nuclear en coreano e inglés. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO en esta fase de ajuste. Tampoco se detallan innovaciones técnicas específicas más allá de las heredadas del modelo base.

## Capacidades

- Generación de texto en coreano e inglés.
- Especialización en terminología y contenidos de ingeniería nuclear.
- Razonamiento técnico en el dominio nuclear (procedimientos, normativa, conceptos de física nuclear).
- Capacidades multilingües limitadas a coreano e inglés.
- No se dispone de información sobre soporte de tool calling, function calling ni capacidades de agentes.
- No se dispone de información sobre modo de razonamiento (thinking mode), visión o audio.

## Casos de uso

- **Asistencia en documentación técnica nuclear**: el modelo puede redactar y revisar procedimientos, informes y fichas técnicas en coreano e inglés gracias a su ajuste sobre textos de ingeniería nuclear, reduciendo errores terminológicos frente a modelos generalistas.
- **Consulta de normativa y estándares**: puede responder preguntas sobre regulación nuclear y estándares de seguridad, aprovechando el conocimiento adquirido en el ajuste de dominio.
- **Formación técnica interna**: generación de material didáctico y explicaciones sobre conceptos de física nuclear y operación de instalaciones para personal de KAERI.
- **Traducción técnica coreano-inglés**: traducción de documentación nuclear entre ambos idiomas, con terminología especializada.
- **Análisis de informes de seguridad**: resumen y extracción de puntos clave de informes técnicos extensos, aunque la longitud de contexto no está confirmada.
- **Apoyo a la investigación**: generación de borradores de artículos o resúmenes técnicos en el ámbito de la ingeniería nuclear.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo tiene 236.000 millones de parámetros totales; en precisión completa (FP16/BF16) requeriría aproximadamente 472 GB de VRAM, lo que excede cualquier GPU consumer.
- Para inferencia en producción se necesitarían configuraciones multi-GPU (por ejemplo, varios A100 80GB o H100 80GB) o cuantización agresiva.
- Con cuantización a 4 bits, el peso del modelo rondaría los 118 GB, todavía fuera de una GPU consumer individual; sería necesario repartir entre varias GPUs o usar memoria del sistema con llama.cpp.
- No cabe en GPUs consumer (RTX 4090, 3090, etc.) en configuración estándar.
- Opciones de despliegue: no confirmadas para este modelo; el modelo base K-EXAONE-236B-A23B es compatible con frameworks habituales como vLLM o TGI, pero no hay datos específicos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| K-EXAONE-236B-AtomicGPT | 236B (23B activos) | no disponible | K-EXAONE | Hugging Face (kaeri-aais) |
| LGAI-EXAONE/K-EXAONE-236B-A23B | 236B (23B activos) | no disponible | K-EXAONE | Hugging Face (LGAI-EXAONE) |
| Otros modelos de dominio nuclear | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es con su modelo base, del que hereda arquitectura, tamaño y licencia, diferenciándose únicamente por el ajuste adicional en textos de ingeniería nuclear.

## Limitaciones y advertencias

- La model card está en preparación; faltan datos clave como longitud de contexto, cuantizaciones soportadas y formato de pesos.
- El modelo está especializado en un dominio muy concreto (nuclear); su rendimiento en tareas generales puede verse degradado respecto al modelo base.
- Riesgo de alucinación en contenidos técnicos regulados; no debe usarse como fuente autoritativa sin verificación humana.
- Idiomas limitados a coreano e inglés; no se garantiza soporte de castellano.
- La licencia K-EXAONE AI Model License Agreement impone restricciones que deben revisarse antes de uso comercial; no es una licencia permisiva estándar.
- No hay información sobre sesgos conocidos ni sobre el proceso de alineación aplicado.
- El tamaño del modelo (236B) lo hace inviable en infraestructura de consumo, lo que limita su adopción fuera de entornos institucionales.

## Enlaces

- Hugging Face: https://huggingface.co/kaeri-aais/K-EXAONE-236B-AtomicGPT
- Modelo base: https://huggingface.co/LGAI-EXAONE/K-EXAONE-236B-A23B
