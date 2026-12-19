# ambitionmagician/drbrentallenjensen-marine-geology

## Resumen

El modelo `ambitionmagician/drbrentallenjensen-marine-geology` es un ajuste fino especializado del modelo base HuggingFaceTB/SmolLM3-3B, orientado a geología marina. Lo publica el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) como demostración gratuita de su línea de especialistas, y se distribuye en formato GGUF cuantizado Q4_K_M (aproximadamente 1,9 GB) para ejecutarse en hardware convencional sin conexión ni cuenta en la nube.

El modelo parte de SmolLM3-3B, un transformer de 3.000 millones de parámetros con ventana de contexto larga, al que se le ha fusionado un adaptador especializado en geología marina. El autor declara una mejora de +0,6983 en F1 medio de conjuntos de tokens sobre el modelo base en su examen interno de geología marina.

Su relevancia radica en que ofrece una alternativa local y ligera para consultas sobre fondos oceánicos, sedimentos, costas y formas del relieve submarino, utilizable en campo o sin internet, aunque el propio autor advierte que se trata de un modelo de demostración y no de un sustituto de juicio profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM3-3B) |
| Parametros totales | 3B (modelo base SmolLM3-3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre HuggingFaceTB/SmolLM3-3B, un transformer de 3.000 millones de parámetros, al que se le ha incorporado un adaptador especializado en geología marina que posteriormente se fusiona y se cuantiza a GGUF Q4_K_M. No se detalla en la model card el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La única métrica de entrenamiento publicada es la "sealed exam receipt": una mejora de +0,6983 en F1 medio de conjuntos de tokens sobre el modelo base en un examen interno de geología marina con ejercicios de plantilla en distribución. El propio autor aclara que esta puntuación de ejercicios no constituye una garantía de rendimiento en el campo.

## Capacidades

- Generación de texto en inglés sobre temas de geología marina: fondos oceánicos, sedimentos, costas y formas del relieve submarino.
- Explicación de conceptos de forma sencilla y comparación de opciones técnicas.
- Resolución de ejemplos trabajados paso a paso.
- Generación de preguntas tipo examen y funciones de evaluación (quiz) para estudio.
- Ayuda en la planificación de estudios de playa o puerto, lectura de mapas del fondo marino y preparación de campañas de investigación marina.
- Ejecución completamente offline, sin nube ni cuenta.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Estudio autodidacta de geología marina: el modelo actúa como compañero de estudio que explica conceptos, compara opciones y plantea preguntas tipo examen antes de una prueba, gracias a su ajuste específico sobre el dominio.
- Preparación de campañas de muestreo en campo: permite formular preguntas de investigación y revisar conceptos de sedimentología o morfología costera en un portátil sin conexión, útil en zonas sin cobertura.
- Planificación de estudios de playa o puerto: ayuda a estructurar los objetivos y las variables a medir en un estudio costero, con la salvedad de verificar datos críticos en fuentes primarias.
- Lectura y contextualización de mapas del fondo marino: sirve de apoyo para interpretar rasgos del relieve submarino y relacionarlos con procesos sedimentarios.
- Formación de técnicos y estudiantes en campo: el modelo puede generar preguntas de repaso y ejemplos trabajados para sesiones de formación en entornos sin internet.
- Borrador de consultas para especialistas humanos: el modelo ayuda a redactar preguntas concretas y bien formuladas que luego se trasladan a un experto licenciado o a un servicio de asesoramiento profesional.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| F1 medio de conjuntos de tokens (examen interno de geologia marina) | +0,6983 sobre el modelo base | Ejercicios de plantilla en distribucion; no es garantia de campo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,9 GB de archivo en cuantización Q4_K_M; el consumo real en memoria depende del runner y de la ventana de contexto configurada.
- GPU recomendadas: no se especifican modelos concretos en la información proporcionada; por su tamaño, cualquier GPU consumer con al menos 2-4 GB de VRAM debería poder ejecutarlo.
- Compatibilidad con GPU consumer: sí, cabe en GPUs de gama baja y media (por ejemplo, series GTX/RTX con 4 GB o más), aunque no se indican modelos concretos.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-marine-geology`) y cualquier runner compatible con llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-marine-geology | 3B | No disponible | Apache-2.0 | GGUF en HF y Ollama |
| HuggingFaceTB/SmolLM3-3B (modelo base) | 3B | No disponible en esta ficha | Apache-2.0 | HF |
| Otros especialistas de dominio sobre SmolLM3-3B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con alternativas; la única referencia cuantitativa es la mejora de +0,6983 en F1 sobre el modelo base en el examen interno del autor.

## Limitaciones y advertencias

- Es un modelo de demostración de 3B parámetros: el propio autor advierte que puede ser fluido y estar equivocado, y recomienda verificar todo dato crítico en fuentes primarias.
- Riesgo de alucinación relevante en un dominio técnico como la geología marina; no debe usarse como sustituto de juicio profesional licenciado, normativa vigente ni procedimientos de sitio.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- La métrica de rendimiento procede de un examen interno con ejercicios de plantilla en distribución, no de una evaluación de campo ni de benchmarks públicos.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- No se han documentado sesgos concretos en la información proporcionada.
- El modelo se distribuye únicamente en GGUF Q4_K_M; no se ofrecen otras cuantizaciones ni pesos en safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-marine-geology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-marine-geology
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
