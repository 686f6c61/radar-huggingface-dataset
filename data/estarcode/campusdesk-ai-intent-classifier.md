# Estarcode/campusdesk-ai-intent-classifier

## Resumen

CampusDesk AI Intent Classifier es un modelo de clasificación de texto obtenido por ajuste fino de Davlan/afro-xlmr-small, un encoder multilingüe derivado de XLM-RoBERTa small (12 capas, 768 dimensiones ocultas, aproximadamente 140 millones de parámetros). Lo desarrolla Estarcode como parte del proyecto de fin de máster CampusDesk AI, un sistema de generación aumentada por recuperación (RAG) para el servicio de becas de una institución de educación superior nigeriana. El modelo resuelve una tarea acotada: asignar una consulta de estudiante a una de cuatro intenciones (plazos, elegibilidad, documentación requerida y tasas), en inglés y en pidgin nigeriano.

La relevancia del modelo es doble. Por un lado, demuestra el ajuste fino de un encoder afrocentrado para una tarea de enrutamiento dentro de un pipeline RAG, donde la clasificación previa de intención evita recuperaciones erróneas y respuestas fuera de dominio. Por otro, cubre el pidgin nigeriano, una lengua con escasa representación en modelos comerciales, sobre una base entrenada específicamente con corpus africanos.

Se trata de un modelo pequeño (140,3 millones de parámetros, 0,6 GB en el repositorio), pensado para inferencia en CPU con una latencia declarada de unos 55 ms por consulta. No es un modelo generativo ni un modelo de propósito general: es un clasificador de cuatro clases con una ventana de contexto heredada del tokenizador de AfroXLMR-Small, no documentada de forma explícita en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa small, base AfroXLMR-Small) |
| Parametros totales | 140.274.436 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada del tokenizador de AfroXLMR-Small; no declarada en la model card) |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp32/fp16; no se documentan variantes GGUF ni ONNX) |
| Idiomas soportados | Inglés (en) y pidgin nigeriano (pcm) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Davlan/afro-xlmr-small, un encoder basado en la arquitectura XLM-RoBERTa en su variante small, con atención bidireccional completa y una cabeza de clasificación de secuencia superpuesta para las cuatro intenciones. El ajuste fino se realizó con Hugging Face Transformers 5.x sobre CPU (Windows, Python 3.14), con 8 épocas, tasa de aprendizaje 5e-5, 5 pasos de calentamiento, semilla 42 y tamaños de lote de 8 en entrenamiento y 16 en evaluación. No se aplicaron técnicas de alineación como RLHF o DPO, ni decodificación especulativa: es un clasificador discriminativo, no un generador.

El conjunto de datos es propio (Estarcode/campusdesk-ai-dataset) y consta de 136 muestras sintéticas de consultas sobre becas, divididas en 88 de entrenamiento, 24 de validación y 24 de prueba, con equilibrio entre intenciones (34 por clase en entrenamiento) y entre idiomas (68 en inglés y 68 en pidgin nigeriano). La partición garantiza cero solapamiento de familias entre conjuntos para evitar fuga de datos. El tamaño muestral es muy reducido, lo que condiciona la interpretación de las métricas.

## Capacidades

- Clasificación de intención en cuatro clases cerradas: plazos (deadlines), elegibilidad (eligibility), documentación requerida (required_documents) y tasas (fees).
- Procesamiento bilingüe de inglés y pidgin nigeriano en la misma cabeza de clasificación.
- Inferencia en CPU con latencia declarada de aproximadamente 55 ms por consulta.
- Integración directa con el pipeline de Hugging Face (pipeline text-classification) y con un mapa de etiquetas externo (label_map.json).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de razonamiento (thinking) ni de etiquetas think.
- No procesa visión, audio ni modalidades distintas del texto.
- No genera texto: su salida es una etiqueta y una puntuación de confianza.

## Casos de uso

- Enrutamiento previo en un pipeline RAG de atención al servicio de becas: el clasificador decide qué recuperador y qué plantilla de respuesta activar según la intención, reduciendo recuperaciones irrelevantes antes de invocar al generador (Qwen2.5-1.5B-Instruct en el sistema original).
- Atención al estudiante en mostrador o chat: clasificar consultas entrantes en inglés o pidgin para derivarlas al formulario, la normativa o el calendario correspondiente, con latencia compatible con CPU y sin GPU dedicada.
- Filtrado y priorización de correos o mensajes: etiquetar bandejas de entrada del servicio de becas por intención para que el personal priorice consultas de plazos frente a consultas informativas.
- Analítica de consultas: agregar volúmenes de consultas por intención para detectar picos estacionales (por ejemplo, cerca del cierre de convocatorias) y ajustar comunicaciones.
- Prototipado académico y docencia: servir como ejemplo reproducible de ajuste fino de un encoder afrocentrado con un conjunto de datos pequeño y balanceado, útil en cursos de PLN de bajo recursos.
- Despliegue en entornos con recursos limitados: al caber en CPU y ocupar 0,6 GB, puede ejecutarse en servidores modestos o en el propio centro, sin depender de servicios en la nube.
- Control de alcance en asistentes conversacionales: detectar consultas fuera de dominio (si la confianza es baja) y redirigirlas a un flujo de fallback antes de que el generador produzca respuestas no fundamentadas.

## Benchmarks y rendimiento

Los únicos datos publicados proceden de la model card y comparan el ajuste fino con una línea base de TF-IDF más regresión logística sobre el mismo conjunto de prueba de 24 muestras.

| Modelo | F1 validación | F1 prueba | Latencia | Pares confundidos |
|---|---|---|---|---|
| TF-IDF + regresión logística | 0,8325 | 0,9143 | 0,096 ms | 2 |
| AfroXLMR-Small ajustado | 1,000 | 1,000 | 55,4 ms | 0 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, GLUE, XNLI) en la información disponible. Las métricas de 1,000 deben interpretarse con cautela por el tamaño reducido del conjunto de prueba (24 muestras) y por el origen sintético de los datos.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (140 millones de parámetros); aproximadamente 0,3 GB en fp16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU. Funciona en CPU; en GPU, cualquier tarjeta con al menos 2 GB de memoria (GTX 1650, RTX 3050, RTX 4090, A100, H100) es más que suficiente.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en placas integradas para inferencia por lotes pequeños.
- Opciones de despliegue: Hugging Face Transformers (pipeline text-classification), con posibilidad de exportación a ONNX u otros runtimes de inferencia de encoders; no se documentan artefactos para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput: aproximadamente 55 ms por consulta en CPU según el autor; el throughput no se documenta y dependerá del hardware y del tamaño de lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CampusDesk AI Intent Classifier | 140,3 M | No disponible | Clasificación de intención (4 clases, en/pcm) | MIT | Hugging Face |
| Davlan/afro-xlmr-small (base) | ~140 M | No disponible | Encoder multilingüe afrocentrado, sin cabeza de clasificación | No disponible en la información | Hugging Face |
| TF-IDF + regresión logística (línea base del autor) | No aplica | No aplica | Clasificación de intención (4 clases) | No aplica | Implementación propia |
| XLM-RoBERTa base | ~278 M | 512 tokens | Encoder multilingüe de propósito general | MIT | Hugging Face |

La comparación con encoders multilingües de propósito general no está documentada en la información disponible; el autor solo compara con la línea base clásica. La ventaja del modelo frente a esta última es la precisión (F1 de 1,000 frente a 0,9143) a costa de una latencia unas 575 veces mayor.

## Limitaciones y advertencias

- Los datos de entrenamiento son sintéticos; las consultas reales de estudiantes pueden diferir en vocabulario, ortografía y estructura y degradar la precisión.
- Solo cubre cuatro intenciones; cualquier consulta fuera de alcance se clasificará erróneamente en una de ellas salvo que se añada un umbral de confianza externo.
- El conjunto de entrenamiento es muy pequeño (88 muestras) y el de prueba también (24); las métricas perfectas no son extrapolables a producción.
- La cobertura de pidgin nigeriano se basa en pidgin de África Occidental; pueden existir variantes regionales no representadas.
- No se ha aplicado optimización para GPU; la latencia declarada es exclusivamente en CPU.
- Riesgo de sesgo derivado de la distribución sintética y del dominio acotado (becas de una institución nigeriana); no se documentan evaluaciones de sesgo.
- Riesgo de alucinación no aplica directamente al ser un clasificador, pero una clasificación errónea puede propagar errores al generador del pipeline RAG.
- La licencia MIT permite uso comercial, pero la ausencia de garantías y la naturaleza académica del proyecto desaconsejan su uso en producción sin una validación previa con datos reales.
- No se documenta la longitud máxima de contexto efectiva; secuencias largas pueden truncarse según la configuración del tokenizador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Estarcode/campusdesk-ai-intent-classifier
- Conjunto de datos: https://huggingface.co/datasets/Estarcode/campusdesk-ai-dataset
- Modelo base: https://huggingface.co/Davlan/afro-xlmr-small
