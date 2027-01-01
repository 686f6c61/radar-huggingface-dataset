# 88AgentS/ai-security-demo-clean

## Resumen

`88AgentS/ai-security-demo-clean` es un modelo de tipo clasificador publicado por el usuario 88AgentS en Hugging Face, concebido explícitamente como demostración del escaneo de seguridad de modelos de Prisma AIRS. Según su model card, el modelo "pasa todas las comprobaciones de seguridad" y se acompaña de una tabla de aprobación generada automáticamente por un pipeline de GitHub Actions denominado AIRS Model Security Gate, con fecha de escaneo del 31 de diciembre de 2026. Su interés no reside en la capacidad predictiva, sino en servir de referencia de un artefacto limpio (etiquetado como `airs-approved`) frente a modelos que no superan los controles de seguridad.

Los metadatos del Hub indican que el repositorio utiliza el formato safetensors y una licencia Apache 2.0, con un tamaño de repositorio de 0,0 GB, lo que sugiere un artefacto mínimo, probablemente pensado para pruebas de integración de pipelines más que para inferencia real. No se declara dominio de aplicación, idiomas soportados ni tarea concreta dentro de la categoría de clasificación.

Su relevancia ahora es acotada pero operativa: en entornos donde el Gobierno de modelos de IA exige controles de procedencia y escaneo antes del despliegue, este tipo de repositorio sirve de caso de prueba canónico para validar que la puerta de seguridad aprueba correctamente un modelo sin contenido malicioso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador; no se detalla la arquitectura interna) |
| Parametros totales | 74.442 (según metadatos de pesos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura del modelo más allá de la etiqueta `classifier`. El número de parámetros registrado en los metadatos del Hub (74.442) es extremadamente pequeño, lo que apunta a un modelo de juguete o de demostración, no a un clasificador entrenado para producción. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de ajuste como RLHF o DPO.

La innovación destacable no es técnica del modelo en sí, sino metodológica: el repositorio incluye un registro de aprobación de seguridad generado por Prisma AIRS Model Security, con estado APPROVED, fecha de escaneo (2026-12-31 15:53 UTC) y el pipeline de GitHub Actions que lo ejecutó. Esta trazabilidad es el principal valor del artefacto.

## Capacidades

- Clasificación: el modelo está etiquetado como `classifier` en el Hub, sin especificar las clases ni el dominio.
- Generación de texto: no disponible.
- Razonamiento, código y matemáticas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidad especial: aprobación de seguridad verificada por Prisma AIRS, apta como referencia limpia en pipelines de escaneo.

## Casos de uso

- Validación de puertas de seguridad en CI/CD: usar este repositorio como caso de prueba positivo para comprobar que el paso de escaneo de Prisma AIRS en GitHub Actions aprueba un modelo benigno y bloquea los que no cumplen la política.
- Pruebas de integración de registro de modelos: verificar que un artefacto safetensors con licencia Apache 2.0 y etiqueta `airs-approved` se registra correctamente en el catálogo interno antes del despliegue.
- Formación interna en seguridad de IA: servir de ejemplo didáctico para explicar qué documentación y qué metadatos debe acompañar a un modelo escaneado (estado, fecha, pipeline y política).
- Pruebas de carga y latencia de infraestructura: al tener un tamaño de 0,0 GB y 74.442 parámetros, se puede usar para validar el camino de descarga, carga y servicio en vLLM, llama.cpp o un endpoint HTTP sin consumir recursos significativos.
- Demostración comercial de Prisma SASE / AI Security: ilustrar a un cliente cómo se ve una aprobación automática antes del despliegue, con trazabilidad de fecha y pipeline.
- Referencia negativa/positiva en benchmarking de herramientas de escaneo: comparar contra modelos del mismo autor que no pasan el escaneo para calibrar falsos positivos y falsos negativos del escáner.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; 74.442 parámetros no requieren GPU discreta.
- GPU recomendadas: no son necesarias; es ejecutable en cualquier CPU moderna y en Apple Silicon, Raspberry Pi o entornos sin acelerador.
- Caben en GPU de consumo: sí, en todas (RTX 4090, RTX 3060, iGPU, Apple M-series), aunque no se necesita.
- Opciones de despliegue: llama.cpp, Ollama, vLLM o un endpoint HTTP propio son posibles técnicamente, pero no se documenta compatibilidad explícita por parte del autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| 88AgentS/ai-security-demo-clean | 74.442 | no disponible | Apache 2.0 | safetensors | Clasificador de demostración, aprobado por Prisma AIRS |
| Modelos `air-security` similares del mismo autor | no disponible | no disponible | no disponible | no disponible | No se ofrece listado en la información proporcionada |
| Clasificadores estándar (p. ej. distilbert-base-uncased) | ~66 M | 512 | Apache 2.0 | safetensors | Referencia de clasificador real, mucho mayor y entrenado |

No se dispone de información suficiente para identificar modelos estrictamente equivalentes en propósito y tamaño; los comparables reales serían otros artefactos de demostración para pruebas de seguridad, no documentados en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta datos de entrenamiento ni evaluación de sesgos.
- Riesgo de alucinación: en un clasificador puro no aplica en el sentido generativo, pero la ausencia de definición de clases y dominio impide evaluar errores de predicción.
- Limitaciones de contexto o idioma: no se declara contexto ni idiomas soportados, por lo que no debe asumirse soporte multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación; no obstante, el propósito del repositorio es demostrativo y no se garantiza idoneidad para producción.
- Caveat importante: el modelo card usa tono de marketing ("pasa todas las comprobaciones de seguridad") y depende de la certificación Prisma AIRS; no constituye, por sí sola, una auditoría completa del artefacto.
- La etiqueta `airs-approved` procede del escaneo automatizado de un tercero (Prisma AIRS); su vigencia está ligada a la fecha de 2026-12-31 y a la política aplicada en ese momento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/88AgentS/ai-security-demo-clean
- Prisma AIRS (Palo Alto Networks): https://www.paloaltonetworks.com/sase/ai-security
