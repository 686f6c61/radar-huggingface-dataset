# Kiriti-Ray/nemotron-helpdesk-triage

## Resumen

El modelo `Kiriti-Ray/nemotron-helpdesk-triage` es un adaptador LoRA de clasificación de texto en inglés construido sobre el checkpoint `nvidia/Nemotron-Mini-4B-Instruct`. Lo desarrolla el usuario independiente Kiriti-Ray y su función concreta es enrutar tickets de soporte IT hacia una de siete decisiones posibles: cuatro colas de atención (con asignación a equipo) y tres rutas de revisión humana (información incompleta, petición que requiere varios equipos o solicitud fuera del ámbito de IT). No es un modelo generativo de propósito general, sino un clasificador de decisión única que explota la cabeza de lenguaje del modelo base para puntuar tokens de respuesta restringidos.

La relevancia del proyecto es metodológica más que de rendimiento: demuestra cómo un adaptador de apenas 2,6 millones de parámetros puede reconvertir un modelo instruct de 4.000 millones de parámetros en un enrutador determinista, evaluado sobre un conjunto sintético de 32 tickets. El adaptador mejora la precisión del modelo base en la misma tarea (30 aciertos frente a 11), aunque el propio autor advierte que no se ha medido su comportamiento en tickets reales de helpdesk.

El modelo base Nemotron-Mini-4B-Instruct es un transformer denso de 4.000 millones de parámetros de NVIDIA, ajustado para instrucciones y orientado a despliegue eficiente. El adaptador hereda esa arquitectura y solo añade matrices de bajo rango en las proyecciones query y value, por lo que el coste de inferencia es prácticamente el del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Nemotron-Mini-4B-Instruct) con adaptador LoRA en proyecciones query y value |
| Parametros totales | 4.000 millones (modelo base) + 2.621.440 (adaptador LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada para el adaptador; el modelo base admite cuantizaciones habituales (no confirmado en la ficha) |
| Idiomas soportados | Ingles |
| Licencia | nvidia-open-model-license (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 aplicado sobre las proyecciones query y value del transformer Nemotron-Mini-4B-Instruct, con alpha 16. El entrenamiento se realizó durante dos épocas sobre 56 tickets sintéticos, con semilla 42, optimizador AdamW y tasa de aprendizaje 0,0002. La supervisión es de un único token de respuesta por ticket: el adaptador aprende a puntuar los siete tokens permitidos en la primera posición del asistente, de modo que la decisión se toma por comparación de logits restringidos y no por generación libre. El autor indica explícitamente que la generación libre requiere una regla de decisión distinta, lo que subraya que el adaptador está diseñado para clasificación cerrada.

La innovación principal no está en la arquitectura sino en el planteamiento de evaluación: se compara el adaptador contra el mismo prompt en el checkpoint base, y se reportan por separado las rutas automáticas (22 casos, 20 correctos) y los tickets que requieren revisión (12 casos, 10 correctamente marcados). El conjunto de evaluación es de 32 tickets sintéticos retenidos, por lo que las cifras deben interpretarse como una prueba de concepto y no como una validación en producción.

## Capacidades

- Clasificación de tickets de soporte IT en ingles en siete categorías: cuatro colas de atención y tres rutas de revisión humana (información incompleta, petición multi-equipo, fuera de ámbito).
- Decisión determinista mediante puntuación de tokens restringidos en la primera posición del asistente, con salida de etiqueta y motivo (por ejemplo, `split_request`).
- Detección de peticiones ambiguas o incompletas que deben derivarse a revisión humana.
- Detección de solicitudes fuera del ámbito de IT.
- Capacidad de razonamiento y generación de texto heredada del modelo base, aunque el adaptador está optimizado solo para la tarea de clasificación.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo thinking específico del adaptador.
- Multilingüismo limitado al inglés.

## Casos de uso

- Triaje automático de tickets de helpdesk: el adaptador puntúa los siete tokens de decisión y asigna el ticket a la cola correcta, reduciendo el tiempo de primera respuesta en mesas de ayuda con volumen alto.
- Enrutamiento a revisión humana: cuando el ticket es ambiguo o requiere varios equipos, el modelo emite una decisión de revisión con motivo, lo que permite priorizar la cola de supervisión.
- Filtrado de solicitudes fuera de ámbito: peticiones que no corresponden a IT se derivan automáticamente, evitando que consuman tiempo del equipo técnico.
- Preclasificación en pipelines de ticketing: integración como paso previo a sistemas como Jira Service Management o Zendesk, usando la etiqueta para asignar cola y etiquetas de forma automática.
- Prototipado rápido de clasificadores con PEFT: el adaptador sirve como ejemplo reproducible de cómo ajustar un modelo instruct de 4B con muy pocos datos (56 ejemplos) para una tarea de decisión cerrada.
- Evaluación de robustez de adaptadores LoRA: útil en investigación para estudiar cómo se comporta un adaptador pequeño frente al modelo base cuando el conjunto de evaluación es sintético y reducido.
- Generación de datasets de triaje: el pipeline de inferencia del repositorio puede reutilizarse para etiquetar tickets históricos y construir conjuntos de entrenamiento supervisados.

## Benchmarks y rendimiento

| Metrica | Modelo base | Adaptador LoRA |
|---|---|---|
| Aciertos en 32 tickets sinteticos retenidos | 11 | 30 |
| Rutas automaticas correctas (de 22) | No disponible | 20 |
| Tickets de revision correctamente marcados (de 12) | No disponible | 10 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores proceden de la evaluación interna del autor sobre tickets sintéticos y no deben compararse con benchmarks públicos.

## Requisitos de hardware

- El adaptador en sí ocupa 2.621.440 parámetros (unos 10 MB en FP16), pero requiere cargar el checkpoint base Nemotron-Mini-4B-Instruct completo para inferencia.
- VRAM estimada para el modelo base en FP16: aproximadamente 8-9 GB; en cuantización de 8 bits, en torno a 4-5 GB; en 4 bits, alrededor de 2,5-3 GB (estimaciones orientativas, no verificadas en la información proporcionada).
- GPU recomendadas: A100 o H100 para despliegue en producción con concurrencia; RTX 4090, RTX 3090 o RTX A6000 para desarrollo y pruebas.
- Cabe en GPU de consumo con cuantización de 4 u 8 bits; en FP16 requiere al menos 12 GB de VRAM.
- Opciones de despliegue: el repositorio del autor incluye un CLI propio (`router.py`) que carga el adaptador y el checkpoint base por separado. No se documenta integración con vLLM, TGI, llama.cpp u Ollama, aunque el adaptador PEFT podría combinarse con el modelo base en esos entornos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kiriti-Ray/nemotron-helpdesk-triage | 4B + 2,6M LoRA | No disponible | Clasificacion de tickets IT (7 clases) | nvidia-open-model-license | Hugging Face (0 descargas) |
| nvidia/Nemotron-Mini-4B-Instruct | 4B | No disponible | Instrucciones generales | nvidia-open-model-license | Hugging Face (oficial) |
| Clasificadores BERT base fine-tuneados para ticketing | ~110M | 512 tokens | Clasificacion de tickets | Variable | Hugging Face / repositorios varios |
| Modelos de enrutamiento con LLM (p. ej. Llama 3.1 8B Instruct) | 8B | 128K tokens | Clasificacion y generacion | Llama license | Hugging Face |

La comparativa es orientativa: no se dispone de métricas comunes entre estos modelos en la información proporcionada. Frente a un BERT fine-tuneado, el adaptador ofrece mayor capacidad de razonamiento pero mayor coste de inferencia; frente al modelo base sin adaptador, mejora la precisión en la tarea concreta pero no aporta capacidades nuevas.

## Limitaciones y advertencias

- Entrenado con solo 56 tickets sintéticos durante dos épocas: riesgo elevado de sobreajuste y de baja generalización a tickets reales.
- El autor reconoce explícitamente que el rendimiento real en helpdesk aún no se ha medido.
- En la evaluación se observaron errores concretos: una petición vaga se asignó a software y un problema de calefacción de oficina se asignó a hardware.
- Solo soporta inglés; no se ha validado para otros idiomas.
- La decisión se basa en la puntuación de siete tokens restringidos; usar generación libre requiere otra regla de decisión y puede degradar la precisión.
- Licencia `nvidia-open-model-license`: es necesario revisar sus términos para uso comercial, especialmente en lo relativo al modelo base y a la redistribución del adaptador.
- El repositorio en Hugging Face tiene 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.
- No se documentan sesgos específicos, pero al derivarse de un modelo instruct de NVIDIA puede heredar sesgos del corpus de entrenamiento original.
- Riesgo de alucinación en la etiqueta de motivo si se usa generación libre en lugar de la puntuación restringida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kiriti-Ray/nemotron-helpdesk-triage
- Repositorio del proyecto: https://github.com/Kiriti96-Ray/nemotron-helpdesk-triage
- Informe detallado de evaluación: https://github.com/Kiriti96-Ray/nemotron-helpdesk-triage/blob/main/REPORT.md
- Modelo base: https://huggingface.co/nvidia/Nemotron-Mini-4B-Instruct
- Licencia NVIDIA Open Model License: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
