# ambitionmagician/drbrentallenjensen-electrician-study

## Resumen
Electrician Study Specialist es un modelo de lenguaje especializado en estudio de electricidad (teoría de circuitos, puesta a tierra y enlace equipotencial, protección contra sobrecorriente, motores y código eléctrico), derivado de HuggingFaceTB/SmolLM3-3B mediante un adaptador especialista fusionado y cuantizado a GGUF Q4_K_M. Lo publica el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador ambitionmagician/drbrentallenjensen-electrician-study.

El modelo resuelve un nicho concreto: servir de apoyo de estudio offline para exámenes y trabajo de campo eléctrico, con preguntas típicas como por qué disparan los interruptores al arrancar un motor, qué mide realmente un GFCI o cómo calcular la caída de tensión en una tirada larga. Al estar empaquetado en GGUF de unos 1,9 GB, puede ejecutarse en hardware convencional sin nube ni cuenta de usuario, lo que lo hace relevante para entornos aislados o con restricciones de conectividad.

Su tamaño es compacto (3.075.098.624 parámetros según los metadatos del Hub) y su contexto, cuantizaciones y datos de entrenamiento detallados no están documentados en la información disponible. El autor declara una mejora de F1 en un examen sintético sellado, que debe interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de HuggingFaceTB/SmolLM3-3B; detalles internos no disponibles) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento
El modelo parte de HuggingFaceTB/SmolLM3-3B, un transformer de aproximadamente 3.075 millones de parámetros, al que se le ha fusionado un adaptador especialista en estudio de electricidad y después se ha cuantizado a GGUF Q4_K_M. No se especifica en la información disponible el número de tokens de entrenamiento del adaptador, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El autor documenta un "recibo" de examen sellado: la F1 media de conjuntos de tokens (token-set F1) pasa de 0,3291 en el modelo base a 0,9563 en el modelo ajustado, con un delta de +0,6272 sobre un examen sintético de estudio de electricidad congelado antes del entrenamiento. El propio autor advierte que el entrenamiento es sintético y con plantillas, de modo que la mejora demuestra aprendizaje sobre esa distribución sintética y no dominio real de la materia.

## Capacidades
- Generación de texto conversacional en inglés orientada a preguntas técnicas de electricidad.
- Explicación de conceptos de teoría de circuitos, puesta a tierra, enlace equipotencial, protección contra sobrecorriente y motores.
- Dimensionado de conductores e interruptores a partir de la carga y de tablas de código (según la descripción del autor).
- Resolución de problemas paso a paso, como la búsqueda ordenada de fallos en un circuito sin tensión.
- Cálculo explicado de caída de tensión en tiradas largas.
- Ejecución completamente offline en llama.cpp u Ollama, sin dependencia de la nube.
- Soporte de tool calling, agentes, visión, audio o etiquetas think: no disponible en la información proporcionada.

## Casos de uso
- Apoyo de estudio para el examen de electricista: el modelo responde preguntas tipo examen sobre código y teoría, y su empaquetado GGUF permite repasar sin conexión en un portátil.
- Consulta de campo en instalaciones sin cobertura: técnicos o aprendices pueden lanzar preguntas sobre protección de circuitos o puesta a tierra desde un equipo local sin depender de servicios en la nube.
- Explicaciones didácticas para principiantes: el modelo está orientado a explicar neutral, tierra y enlace equipotencial "sin confusión", útil como material de repaso introductorio.
- Depuración lógica de circuitos sin tensión: el modelo plantea una secuencia ordenada de comprobaciones para localizar el fallo antes de medir, como ayuda formativa.
- Cálculo de caída de tensión en tiradas largas: sirve como calculadora explicada para repasar el procedimiento antes de verificarlo con software o código aplicable.
- Dimensionado preliminar de conductores e interruptores: útil como primera referencia de estudio para localizar la tabla de código aplicable, siempre con verificación posterior por personal cualificado.
- Generación de preguntas de repaso: el modelo puede producir enunciados y explicaciones sobre un tema eléctrico concreto para preparar sesiones de práctica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible más allá del recibo interno del autor sobre un examen sintético propio, que se muestra a continuación:

| Metrica | Modelo base | Modelo ajustado | Delta |
|---|---|---|---|
| Token-set F1 medio (examen sintético sellado de Electrician Study) | 0,3291 | 0,9563 | +0,6272 |

No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con modelos de referencia en la información disponible. El autor advierte que el delta procede de entrenamiento sintético con plantillas y no debe interpretarse como dominio real de la materia.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa unos 1,9 GB, por lo que la inferencia cabe holgadamente en tarjetas con 4 GB de VRAM; con menos memoria puede ejecutarse parcialmente en CPU.
- GPU recomendadas: no hay recomendaciones oficiales; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente. GPU de centro de datos como A100 o H100 no son necesarias.
- Cabe en consumer GPU: sí, en modelos con al menos 4 GB de VRAM, y en CPU mediante llama.cpp.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-electrician-study`), llama.cpp y cualquier runner compatible con GGUF. No consta soporte probado en vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles. Con este tamaño y cuantización se espera una inferencia fluida en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-electrician-study | 3.075.098.624 | no disponible | F1 0,9563 en examen sintético propio | Apache-2.0 | GGUF en Hugging Face y Ollama |
| HuggingFaceTB/SmolLM3-3B (base) | ~3.075 millones | no disponible | F1 0,3291 en el mismo examen sintético | Apache-2.0 (según el modelo base) | Hugging Face |
| Otros modelos especializados en electricidad de ~3B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no documentados; al ser un modelo pequeño entrenado con datos sintéticos con plantillas, puede reflejar los sesgos de ese esquema.
- Riesgo de alucinación: el propio autor lo señala explícitamente; el modelo puede ser fluido y equivocado, por lo que cualquier dato crítico debe verificarse con fuentes primarias y el código eléctrico adoptado.
- Entrenamiento sintético: la mejora en F1 se mide sobre una distribución sintética y no demuestra dominio real de la materia.
- Idioma: solo inglés; no hay soporte multilingüe documentado.
- Contexto y cuantización: la longitud de contexto no está documentada. La cuantización Q4_K_M introduce pérdida frente a los pesos completos.
- Uso profesional: es solo una ayuda de estudio; el trabajo eléctrico requiere personal cualificado y autorizado, con desenergización y verificación antes de intervenir.
- Licencia: Apache-2.0, permite uso comercial sujeto a los términos de dicha licencia; no consta ninguna restricción adicional en la información disponible.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la ficha, sin validación independiente publicada.

## Enlaces
- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-electrician-study
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-electrician-study
- Pro kits del autor: https://drbrentallenjensen.gumroad.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
