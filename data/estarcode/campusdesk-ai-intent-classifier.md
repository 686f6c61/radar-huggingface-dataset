# Estarcode/campusdesk-ai-intent-classifier

## Resumen

CampusDesk AI Intent Classifier es un modelo de clasificación de texto obtenido por ajuste fino de `Davlan/afro-xlmr-small` (AfroXLMR-Small) sobre un conjunto de datos propio y bilingüe. Lo desarrolla Estarcode como parte de un proyecto capstone llamado CampusDesk AI, un sistema de generación aumentada por recuperación (RAG) orientado a la ventanilla de becas y ayudas (bursary) de una institución de educación superior nigeriana. El modelo resuelve una tarea muy acotada: clasificar consultas de estudiantes en cuatro intenciones (plazos, elegibilidad, documentación requerida y tasas/importes).

La relevancia del modelo es fundamentalmente contextual: demuestra el ajuste fino de un encoder multilingüe africano para un dominio administrativo concreto y con soporte real de nigerian pidgin criollo (PCM), una lengua con escasa representación en sistemas de atención automatizada. No es un modelo generativo ni un asistente generalista, sino un componente de enrutamiento dentro de un pipeline mayor.

Arquitectura transformer encoder (familia XLM-R), 140.274.436 parámetros totales, licencia MIT y un tamaño de repositorio de 0,6 GB. El contexto máximo no está declarado en la model card; al heredar de AfroXLMR-Small, el límite práctico es el del tokenizador XLM-R (habitualmente 512 tokens), aunque el autor no lo especifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-R / AfroXLMR-Small), clasificación de secuencias |
| Parametros totales | 140.274.436 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del tokenizador XLM-R, típicamente 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (en) y nigerian pidgin criollo (pcm) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | Clasificación de texto, 4 clases de intención |
| Modelo base | Davlan/afro-xlmr-small |
| Dataset de entrenamiento | Estarcode/campusdesk-ai-dataset |
| Descargas | 29 |
| Tamaño del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia XLM-R en su variante pequeña (AfroXLMR-Small), con una cabeza de clasificación de 4 etiquetas superpuesta sobre la representación del token especial de clasificación. AfroXLMR-Small es un modelo multilingüe preentrenado con especial énfasis en lenguas africanas, lo que explica su inclusión como base para trabajar con nigerian pidgin.

El ajuste fino se realizó durante 8 épocas con learning rate 5e-5, 5 pasos de warmup, semilla 42 y batch de 8 en entrenamiento y 16 en evaluación, usando Hugging Face Transformers 5.x sobre CPU (Windows, Python 3.14). El conjunto de datos consta de 136 muestras divididas en 88 de entrenamiento (34 por intención, balanceado), 24 de validación y 24 de prueba, con equilibrio bilingüe de 68 muestras en inglés y 68 en pidgin, y sin solapamiento de familias entre particiones para evitar fuga de datos. No se documenta uso de RLHF, DPO ni decodificación especulativa; es un ajuste supervisado convencional sobre datos sintéticos.

## Capacidades

- Clasificación de intención en 4 clases cerradas: `deadlines`, `eligibility`, `required_documents` y `fees`.
- Comprensión bilingüe de consultas en inglés y nigerian pidgin criollo.
- Etiquetado de consultas de dominio administrativo (becas, ayudas, trámites de ventanilla).
- Integración como etapa de enrutamiento previa a un generador (en el sistema completo se emplea Qwen2.5-1.5B-Instruct para la generación).
- Inferencia ligera en CPU con latencia declarada de ~55 ms por consulta.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento: es un clasificador, no un modelo generativo.

## Casos de uso

- Enrutamiento de consultas en la ventanilla de becas: el clasificador recibe la pregunta del estudiante y la asigna a una de las cuatro categorías, de modo que el sistema RAG recupere únicamente los documentos pertinentes y reduzca el ruido en la respuesta final.
- Atención en nigerian pidgin: permite atender a estudiantes que escriben en PCM sin obligarles a reformular en inglés, algo poco habitual en asistentes administrativos y diferencial frente a clasificadores solo en inglés.
- Filtrado previo en un chatbot de campus: descarta o deriva consultas fuera de alcance antes de invocar un modelo generativo, ahorrando coste de inferencia y latencia en el pipeline.
- Analítica de consultas: agregar las etiquetas predichas sobre el histórico de mensajes para medir qué temas (plazos, elegibilidad, documentos, tasas) generan más volumen y priorizar contenidos o FAQ.
- Triaje en correo o formularios de contacto: clasificar mensajes entrantes del servicio de becas y asignarlos a la cola o al equipo correspondiente.
- Prototipado rápido y pruebas de concepto: con 140M parámetros y licencia MIT, es viable desplegarlo en una máquina sin GPU para validar un flujo de atención antes de invertir en infraestructura.
- Componente de evaluación en investigación: útil como ejemplo reproducible de ajuste fino de un encoder africano con un dataset pequeño y bilingüe.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son los del autor, sobre su propio conjunto de prueba y validación:

| Modelo | Val F1 (macro) | Test F1 (macro) | Latencia | Pares confundidos |
|---|---|---|---|---|
| TF-IDF + regresión logística | 0,8325 | 0,9143 | 0,096 ms | 2 |
| AfroXLMR-Small ajustado | 1,000 | 1,000 | 55,4 ms | 0 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El F1 perfecto debe interpretarse con cautela: procede de un conjunto de prueba de 24 muestras sintéticas, por lo que su valor estadístico es muy limitado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp32; unos 0,3 GB en fp16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU. Funciona en CPU (así se entrenó y evaluó). Cualquier GPU moderna (RTX 3060 en adelante, T4, A10, A100, H100) acelera la inferencia sin ser necesaria.
- Cabe en GPU consumer: sí, en todas las RTX y en GPUs integradas con suficiente memoria RAM del sistema.
- Opciones de despliegue: Hugging Face `transformers` pipeline, Hugging Face Inference Endpoints, FastAPI con `transformers`, ONNX Runtime para optimización en CPU. No se documentan artefactos para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos generativos; para un encoder conviene ONNX o TorchServe).
- Latencia y throughput: ~55 ms por consulta en CPU según el autor. No se publican cifras de throughput ni latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| CampusDesk AI Intent Classifier | 140M | no disponible (XLM-R, ~512) | en, pcm | MIT | 4 clases, F1 1,000 en test propio de 24 muestras |
| Davlan/afro-xlmr-small (base) | ~140M | ~512 | multilingüe africano | MIT | Sin cabeza de clasificación; requiere ajuste |
| TF-IDF + regresión logística (baseline del autor) | no aplica | no aplica | en, pcm (según tokenización) | no aplica | F1 0,9143 en test, latencia 0,096 ms, 2 pares confundidos |
| XLM-RoBERTa-base | ~278M | 512 | 100 idiomas | MIT | Alternativa multilingüe generalista, sin especialización africana |

La comparación con clasificadores genéricos de intención (BERT-base, DistilBERT) no está disponible en la información proporcionada, ya que no se han publicado evaluaciones cruzadas.

## Limitaciones y advertencias

- Entrenado sobre datos sintéticos de la ventanilla de becas de ZIT; el rendimiento en consultas reales puede degradarse de forma notable.
- Solo 4 intenciones: cualquier consulta fuera de alcance se clasificará erróneamente en una de las cuatro clases, sin opción de "desconocido".
- El F1 de 1,000 procede de 24 muestras de prueba; no es un indicador fiable de generalización.
- Cobertura de nigerian pidgin basada en PCM de África Occidental; los dialectos regionales pueden no estar bien representados.
- Sin optimización para GPU; la latencia declarada es solo en CPU.
- Riesgo de alucinación no aplica directamente (es un clasificador), pero sí de falsos positivos y de sobreconfianza en las puntuaciones.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las condiciones del modelo base AfroXLMR-Small y del dataset utilizado.
- No apto como modelo generativo ni para tareas de razonamiento, código o matemáticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Estarcode/campusdesk-ai-intent-classifier
- Dataset: https://huggingface.co/datasets/Estarcode/campusdesk-ai-dataset
- Modelo base: https://huggingface.co/Davlan/afro-xlmr-small
- No se han encontrado en la información disponible papers, blogs, repositorios ni demos adicionales del proyecto CampusDesk AI.
