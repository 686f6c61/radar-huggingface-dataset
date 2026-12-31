# ambitionmagician/drbrentallenjensen-biochemistry

## Resumen
Biochemistry Specialist (Demo) es un modelo de lenguaje especializado en bioquímica publicado por Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador `ambitionmagician/drbrentallenjensen-biochemistry`. Se trata de un fine-tuning del modelo base SmolLM3-3B de Hugging Face, con un adaptador de especialidad en bioquímica fusionado y cuantizado en formato GGUF Q4_K_M.

El modelo está orientado a responder de forma concisa sobre estructuras moleculares, rutas enzimáticas, ciclos metabólicos y química de la vida, en inglés y con un enfoque de apoyo al estudio. Su propuesta de valor es la ejecución completamente offline en hardware convencional (aproximadamente 1,9 GB en Q4_K_M), sin dependencia de la nube ni registro, lo que lo hace interesante para uso en campo, aviones o entornos sin conectividad.

El autor lo presenta explícitamente como una demo gratuita y un asistente de estudio, no como sustituto del juicio profesional. La relevancia actual radica en la proliferación de especialistas pequeños derivados de modelos de 3B parámetros, desplegables con Ollama o llama.cpp en equipos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de SmolLM3-3B; arquitectura decodificador-only con atención estándar según el modelo base) |
| Parametros totales | 3.075.098.624 (~3,08B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base SmolLM3-3B) |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo parte de HuggingFaceTB/SmolLM3-3B, un transformer decodificador-only de aproximadamente 3.075 millones de parámetros. Sobre esa base, el autor ha fusionado un adaptador especializado en bioquímica (denominado "Biochemistry specialist adapter") y ha cuantizado el resultado a GGUF Q4_K_M, produciendo un fichero de unos 1,9 GB.

No se han publicado detalles sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni sobre el uso de técnicas de alineación como RLHF o DPO. La única métrica de entrenamiento divulgada por el autor es un "sealed exam receipt": un incremento de +0,7282 en F1 de conjuntos de tokens (mean token-set F1) sobre el modelo base en un examen de bioquímica propio y held-out, compuesto por ejercicios templados en distribución. El propio autor advierte que una puntuación en un ejercicio no garantiza el rendimiento en campo.

## Capacidades
- Generación de texto conversacional en inglés sobre temas de bioquímica.
- Explicación de estructuras moleculares, enzimas, rutas enzimáticas y ciclos metabólicos.
- Apoyo al estudio: explicar conceptos de forma sencilla, comparar dos opciones, resolver ejemplos paso a paso y formular preguntas de examen.
- Formulación de preguntas para consultar a un experto real.
- Ejecución completamente offline.
- No se documenta soporte de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso
- Apoyo al estudio de rutas metabólicas: el modelo puede explicar paso a paso un ciclo metabólico y las enzimas implicadas, útil para estudiantes que repasan sin conexión.
- Preparación de exámenes de ciencias de la salud: el modelo actúa como examinador generando preguntas y respuestas de repaso sobre bioquímica básica.
- Consulta en campo sin conectividad: al ejecutarse offline en hardware convencional, permite consultar conceptos de bioquímica en aviones, zonas rurales o entornos aislados.
- Borrador de preguntas para especialistas: sirve para articular dudas concretas antes de una consulta con un profesional licenciado.
- Estudio comparativo de conceptos: el modelo puede contrastar dos opciones (por ejemplo, dos mecanismos enzimáticos) cuando se le plantea la comparación.
- Resolución de ejemplos trabajados: permite desarrollar ejercicios de cálculo relacionados con concentraciones, cinética enzimática o estequiometría metabólica a modo de práctica.
- Referencia rápida en laboratorio: como apoyo para recordar nombres de enzimas o metabolitos, siempre con verificación posterior en fuentes primarias.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica divulgada es la del examen propio del autor: +0,7282 de F1 medio de conjuntos de tokens sobre el modelo base SmolLM3-3B en ejercicios de bioquímica templados en distribución.

| Metrica | Modelo | Base (SmolLM3-3B) | Diferencia |
|---|---|---|---|
| Mean token-set F1 (examen de bioquímica del autor, held-out, ejercicios templados) | no disponible (valor absoluto no divulgado) | no disponible (valor absoluto no divulgado) | +0,7282 |

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 2-3 GB con la cuantización Q4_K_M (fichero de ~1,9 GB más overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU con 3-4 GB de VRAM o más; no requiere A100, H100 ni hardware de datacenter.
- Cabe en GPU de consumo: sí, en modelos como RTX 3050, RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares; también en Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-biochemistry`), llama.cpp y cualquier runner compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Biochemistry Specialist (Demo) | ~3,08B | no disponible | +0,7282 F1 medio sobre el base en examen propio | Apache-2.0 | Hugging Face y Ollama |
| SmolLM3-3B (modelo base) | ~3,08B | no disponible | Referencia base del examen | Apache-2.0 | Hugging Face |
| Especialistas de ~3B basados en SmolLM3 o Llama-3.2-3B | ~3B | no disponible | No disponible | Variable | Hugging Face |

El modelo base SmolLM3-3B es la referencia directa y el único comparable con datos divulgados. No se dispone de información sobre otros especialistas de bioquímica comparables en tamaño y licencia.

## Limitaciones y advertencias
- Es un modelo pequeño (3B) y, según el propio autor, "puede ser fluido y estar equivocado": el riesgo de alucinación es relevante en contenido técnico de bioquímica.
- El autor advierte explícitamente que no sustituye el juicio de un profesional licenciado, las normativas vigentes ni los procedimientos de laboratorio.
- La métrica de rendimiento procede de ejercicios templados en distribución, no de una evaluación en campo; no garantiza resultados en dominios fuera de distribución.
- Soporte únicamente en inglés; no se documenta capacidad multilingüe.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento extendido.
- La longitud de contexto no está especificada en la información disponible.
- La licencia Apache-2.0 permite uso comercial con las condiciones habituales (atribución y aviso de cambios), pero no se han documentado restricciones adicionales específicas del modelo.
- Los datos de entrenamiento y el adaptador no están documentados, por lo que no se pueden evaluar sesgos ni procedencia de los datos.

## Enlaces
- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-biochemistry
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-biochemistry
- Tienda del autor (kits Pro): https://drbrentallenjensen.gumroad.com
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
