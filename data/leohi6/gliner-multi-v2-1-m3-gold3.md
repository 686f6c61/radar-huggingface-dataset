# Leohi6/gliner-multi-v2.1-m3-gold3

## Resumen

gliner-multi-v2.1-m3-gold3 es un ajuste fino del modelo GLiNER multi-v2.1 de urchade, desarrollado por el usuario Leohi6 para el proyecto de robótica Delta. GLiNER es una arquitectura de reconocimiento de entidades nombradas (NER) de tipo zero-shot que permite especificar las etiquetas de entidades en tiempo de inferencia mediante prompts en lenguaje natural, sin necesidad de reentrenar el modelo.

Este ajuste concreto está especializado en la extracción de menciones de entidades en conversaciones en chino, cubriendo seis tipos: Person, Time, Location, Object, Event y Concept. Se entrenó únicamente sobre el conjunto gold set 3 (sesiones gold_21-32, 12 sesiones) durante 15 épocas, con sub-prompts específicos para la categoría Concept. El modelo se integra en el grafo de contexto M3 del proyecto Delta, que aplica umbrales de confianza de 0,7 (0,5 para Concept) y añade la etiqueta organization en tiempo de inferencia.

Su relevancia es limitada pero específica: se trata de un modelo de nicho para un pipeline concreto de extracción de entidades en conversaciones chinas, con un tamaño de repositorio de 1,2 GB y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER (encoder transformer con cabecera de clasificación de tokens para NER zero-shot) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (librería gliner); tamaño del repo 1,2 GB |

## Arquitectura y entrenamiento

El modelo parte de urchade/gliner_multi-v2.1, un modelo GLiNER multilingüe que combina un encoder transformer con una cabecera de clasificación de tokens capaz de reconocer entidades a partir de etiquetas proporcionadas como texto en el prompt. Esta formulación permite NER zero-shot y few-shot sin reentrenamiento por conjunto de etiquetas.

El ajuste fino se realizó exclusivamente sobre el conjunto gold set 3 (sesiones gold_21-32, 12 sesiones) durante 15 épocas, empleando sub-prompts para la categoría Concept. El autor indica que las puntuaciones reportadas son sobre conjuntos held-out y sin reglas post-procesado. No se dispone de información sobre el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Extracción de entidades nombradas zero-shot en chino mediante prompts de etiquetas en lenguaje natural.
- Reconocimiento de seis tipos de mención: Person, Time, Location, Object, Event y Concept.
- Soporte de sub-prompts específicos para la categoría Concept.
- Configuración de umbrales de confianza por etiqueta (0,7 general, 0,5 para Concept) mediante m3_config.json.
- Añade la etiqueta organization en tiempo de inferencia según la configuración M3.
- Integración con la librería gliner mediante GLiNER.from_pretrained.
- No se ha documentado soporte de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Extracción de menciones en conversaciones chinas para el grafo de contexto M3 del proyecto Delta: el modelo identifica Person, Time, Location, Object, Event y Concept en los turnos de diálogo y alimenta el linker de entidades del grafo.
- Análisis de transcripciones de sesiones de robótica: al estar entrenado sobre sesiones gold_21-32, es adecuado para procesar diálogos similares en los que se mencionan objetos, localizaciones y eventos relevantes para la operación del robot.
- Etiquetado asistido de corpus conversacionales en chino: permite pre-anotar menciones con umbral configurable y revisión humana posterior, reduciendo el coste de anotación manual.
- Construcción de índices de entidades para búsqueda y recuperación: las menciones extraídas pueden indexarse por tipo y sesión para consultas posteriores sobre el histórico de conversaciones.
- Detección de referencias temporales y de localización en registros de diálogo: útil para segmentar conversaciones por momento y lugar mencionados.
- Pipeline de evaluación de extracción de entidades: el propio autor advierte que gold3 es el conjunto de test held-out del linker de M3, por lo que el modelo sirve para entrenar y validar ese linker, no para evaluarlo sobre gold3.
- Prototipado de NER zero-shot en chino con etiquetas personalizadas: al heredar la naturaleza zero-shot de GLiNER, puede probarse con etiquetas adicionales distintas de las seis entrenadas, aunque con rendimiento no garantizado.

## Benchmarks y rendimiento

Datos reportados por el autor sobre conjuntos held-out, sin reglas post-procesado:

| Conjunto | Metrica | Valor |
|---|---|---|
| gold2 | All F1 | 0,83 |
| gold2 | Person F1 | 0,90 |
| gold2 | Concept F1 | 0,73 |
| gold | All F1 | 0,79 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,2 GB en pesos PyTorch, por lo que la inferencia en fp32 requeriría del orden de 2-3 GB de VRAM, y menos en fp16 o cuantizado (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; por tamaño, el modelo es apto para GPU consumer de gama media (RTX 3060, RTX 4070, RTX 4090) y para GPU de datacenter (A100, H100) sin necesidad de estas últimas.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM en fp16 (estimación no confirmada).
- Opciones de despliegue: librería gliner (GLiNER.from_pretrained); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Leohi6/gliner-multi-v2.1-m3-gold3 | no disponible | no disponible | zh | apache-2.0 | Ajuste fino sobre gold set 3 para el grafo M3 de Delta; F1 All 0,83 en gold2 |
| urchade/gliner_multi-v2.1 | no disponible | no disponible | multilingüe | no disponible en la información | Modelo base multilingüe de GLiNER; cobertura de idiomas más amplia |
| Otros modelos GLiNER | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El modelo está ajustado únicamente para chino; no se garantiza su rendimiento en otros idiomas pese a partir de un base multilingüe.
- Entrenado solo sobre 12 sesiones (gold_21-32) durante 15 épocas: riesgo elevado de sobreajuste al dominio concreto del proyecto Delta y de pobre generalización fuera de él.
- El autor advierte explícitamente de que gold3 es el conjunto de test held-out del linker de entidades de M3: no debe usarse este modelo para extraer menciones en ese test, ya que invalidaría la evaluación.
- Las puntuaciones reportadas (F1 All 0,83 en gold2, 0,79 en gold) son del autor y no han sido verificadas de forma independiente.
- La categoría Concept presenta el rendimiento más bajo (F1 0,73 en gold2), por lo que las menciones de concepto son menos fiables que las de Person.
- Riesgo de alucinación de menciones en textos fuera de dominio o con umbrales bajos; se recomienda mantener los umbrales configurados en m3_config.json (0,7 general, 0,5 Concept).
- No se documentan sesgos específicos, pero al entrenarse sobre un corpus conversacional acotado puede heredar los sesgos de esas sesiones.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero el modelo base urchade/gliner_multi-v2.1 tiene su propia licencia que conviene verificar.
- El número de descargas (6) y likes (0) indica un modelo recién publicado y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Leohi6/gliner-multi-v2.1-m3-gold3
- Modelo base: https://huggingface.co/urchade/gliner_multi-v2.1
