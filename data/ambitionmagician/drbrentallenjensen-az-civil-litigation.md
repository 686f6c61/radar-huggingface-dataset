# ambitionmagician/drbrentallenjensen-az-civil-litigation

## Resumen

Arizona Civil Litigation Specialist es un modelo de lenguaje especializado en litigios civiles del estado de Arizona, desarrollado por el investigador independiente Dr. Brent Allen Jensen bajo el sello Radical Blueprinting Research. Se distribuye como cuantización GGUF Q4_K_M de un ajuste fino realizado sobre SmolLM3-3B de HuggingFaceTB, con el adaptador especializado ya fusionado en los pesos finales. El modelo cubre el ciclo procesal civil de Arizona: emplazamiento, deberes de divulgación (disclosure), práctica de mociones, descubrimiento de pruebas y ejecución hasta sentencia.

La relevancia del modelo es doble. Por un lado, demuestra un patrón de publicación de "un tema por modelo" orientado a ejecución completamente offline en hardware convencional (unos 1,9 GB de pesos), sin dependencia de la nube ni de cuentas de usuario. Por otro, el autor acompaña la publicación con un recibo de evaluación sellado: una mejora de +0,6364 en F1 medio de conjuntos de tokens sobre un examen sintético de litigio civil de Arizona, con un umbral de aceptación de +0,05. El propio autor advierte de que esa mejora prueba aprendizaje sobre una distribución sintética plantillada, no dominio real de la materia.

El modelo está pensado como ayuda de investigación legal, no como asesoramiento jurídico, y su uso en producción requiere verificación contra fuentes primarias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de SmolLM3-3B) con adaptador especializado fusionado |
| Parámetros totales | 3.075.098.624 (aproximadamente 3,07 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M (única cuantización publicada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B, un transformer de aproximadamente 3.075 millones de parámetros, sobre el que se ha aplicado un ajuste fino con un adaptador especializado en litigio civil de Arizona. Posteriormente, el adaptador se fusionó en los pesos del modelo base y el resultado se cuantizó a GGUF Q4_K_M, dando un artefacto de unos 1,9 GB listo para ejecutarse en llama.cpp u Ollama.

Los datos de entrenamiento son sintéticos y generados mediante plantillas, según declara el propio autor en la model card. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de alineación como RLHF o DPO. La única métrica de evaluación publicada es la del examen sellado de litigio civil de Arizona: delta de +0,6364 en F1 medio de conjuntos de tokens frente al modelo base, con un umbral predefinido de +0,05. El autor subraya explícitamente que este delta mide aprendizaje sobre la distribución sintética, no maestría en el dominio real.

## Capacidades

- Generación de texto en inglés orientada a procedimientos de litigio civil de Arizona.
- Explicación de los deberes de divulgación (disclosure) conforme a las reglas procesales de Arizona.
- Comparación entre la práctica de mociones de Arizona y la federal.
- Guía conceptual del recorrido procesal: desde el emplazamiento (service) hasta la sentencia (judgment), incluida la gestión de un default.
- Respuesta a preguntas sobre plazos y obligaciones de divulgación de opiniones de expertos.
- Ejecución completamente offline, sin llamadas a la nube.
- Conversación de un solo turno o multi-turno básica (el modelo declara la etiqueta conversational).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido. Tampoco se documenta un modo "thinking" ni etiquetas think en la información disponible.

## Casos de uso

- Asistencia a abogados noveles en Arizona: consultas rápidas sobre diferencias entre el régimen de disclosure estatal y el descubrimiento federal, ejecutables en local para no exponer material del caso a servicios en la nube.
- Revisión preliminar de plazos y obligaciones procesales: el modelo puede explicar qué ocurre tras un default o cuándo deben divulgarse las opiniones de expertos, como borrador previo que el letrado verifica contra las reglas oficiales.
- Formación y estudio de oposiciones o exámenes de práctica procesal: banco de preguntas de ejemplo sobre el recorrido de un caso civil de Arizona, con el modelo actuando como tutor de primera línea.
- Soporte a despachos pequeños con recursos limitados: despliegue en un portátil con llama.cpp u Ollama para consultas internas sin coste de API ni requisitos de GPU dedicada.
- Prototipado de asistentes jurídicos verticales: base para investigar cómo un modelo de 3B ajustado a un dominio estrecho se comporta frente a asistentes genéricos, útil en proyectos de investigación sobre especialización de LLM.
- Preselección documental en pipelines internos: generación de resúmenes o explicaciones preliminares sobre terminología procesal de Arizona antes de derivar el caso a un profesional habilitado.
- Demostración de despliegue offline en entornos con restricciones de confidencialidad: el tamaño de 1,9 GB permite ejecutarlo en máquinas sin conexión, un requisito habitual en contextos jurídicos sensibles.

## Benchmarks y rendimiento

La única métrica publicada por el autor es el resultado del examen sellado de litigio civil de Arizona:

| Evaluación | Métrica | Resultado |
|---|---|---|
| Examen sellado de litigio civil de Arizona | Delta en F1 medio de conjuntos de tokens frente al base | +0,6364 |
| Umbral de aceptación declarado | Delta mínimo exigido | +0,05 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor advierte de que la métrica procede de un examen sintético plantillado y no demuestra dominio del mundo real.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2 GB con la cuantización Q4_K_M publicada (1,9 GB de pesos más overhead de contexto y KV cache).
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU con al menos 4 GB de VRAM puede ejecutarlo con comodidad.
- Cabe en GPU de consumo: sí, en tarjetas de gama media y baja con 4 GB o más (por ejemplo, GTX 1650, RTX 3050, RTX 4060) y también en Apple Silicon mediante llama.cpp.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-az-civil-litigation`), llama.cpp y cualquier runner compatible con GGUF. El modelo declara la etiqueta endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arizona Civil Litigation Specialist (este modelo) | ~3,07B | No disponible | Litigio civil de Arizona, en inglés | Apache-2.0 | GGUF Q4_K_M en Hugging Face y Ollama |
| SmolLM3-3B (modelo base) | ~3,07B | No disponible | Uso general, multilingüe | Apache-2.0 | Hugging Face |
| Modelos jurídicos generalistas de 3B (otros ajustes comunitarios) | Variable | No disponible | Derecho general, sin foco estatal | Variable | No disponible |

La comparativa con alternativas especializadas en derecho de Arizona no está disponible en la información proporcionada. Frente a su base, la diferencia documentada es el delta de +0,6364 en el examen sellado, con el caveat de que procede de datos sintéticos.

## Limitaciones y advertencias

- Riesgo de alucinación elevado: el propio autor advierte de que el modelo "puede ser fluido y estar equivocado" y recomienda verificar todo dato crítico contra fuentes primarias.
- Entrenamiento sintético y plantillado: la mejora medida no garantiza dominio real de la práctica procesal de Arizona.
- No es asesoramiento jurídico: el modelo se ofrece como ayuda de investigación; cualquier asunto concreto requiere un abogado habilitado en Arizona.
- Solo inglés: el modelo no soporta castellano ni otros idiomas.
- Longitud de contexto no documentada: no se puede planificar su uso con documentos extensos sin verificar el límite real en el runner.
- Sin capacidades de tool calling ni de agentes documentadas, lo que limita su integración en pipelines automatizados complejos.
- Cuantización única Q4_K_M: puede haber pérdida de precisión frente a pesos sin cuantizar; no se publican pesos de mayor precisión.
- Licencia Apache-2.0: permite uso comercial, pero el despliegue en producción en un contexto jurídico exige revisión humana y verificación de fuentes oficiales.
- Datos de uso en el Hub mínimos (0 descargas, 0 likes en el momento de la consulta) y publicación muy reciente (diciembre de 2026), sin validación independiente conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-az-civil-litigation
- Modelo en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-az-civil-litigation
- Kits pro del autor: https://drbrentallenjensen.gumroad.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- No se han encontrado papers, blogs ni repositorios adicionales en la información disponible.
