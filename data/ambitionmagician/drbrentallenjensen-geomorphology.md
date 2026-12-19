# ambitionmagician/drbrentallenjensen-geomorphology

## Resumen

`ambitionmagician/drbrentallenjensen-geomorphology` es un modelo especializado en geomorfología, desarrollado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Se trata de un fine-tune de `HuggingFaceTB/SmolLM3-3B` con un adaptador específico del dominio fusionado en los pesos base, distribuido en formato GGUF Q4_K_M de aproximadamente 1,9 GB.

El modelo está pensado para responder preguntas sobre formas del relieve y los procesos que las modelan (valles, dunas, terrazas, riesgo de erosión) en hardware convencional y sin conexión a la nube. Es la versión demo gratuita de un kit comercial ("Pro") más amplio que incluye un modelo especialista mayor y una biblioteca de referencia consultable.

Su relevancia es acotada: se trata de una demo de nicho, con cero descargas y cero likes en el momento de la consulta, orientada a estudio y referencia offline más que a producción. La model card declara una mejora de +0,6722 de F1 medio sobre el modelo base en un examen propio de geomorfología, aunque el propio autor advierte que se trata de ejercicios plantillados en distribución y no de una garantía de campo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B; detalles de capas y atención no disponibles) |
| Parametros totales | 3B (según el modelo base SmolLM3-3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (única cuantización publicada en la información disponible) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM3-3B`, un transformer decoder-only de 3.000 millones de parámetros, sobre el que se ha fusionado un adaptador especializado en geomorfología. El resultado se ha cuantizado a GGUF Q4_K_M, lo que reduce el peso del fichero a unos 1,9 GB.

No se dispone de información sobre el número de tokens de entrenamiento del adaptador, la composición del dataset, ni si se emplearon técnicas de alineamiento como RLHF o DPO. El único dato de entrenamiento/evaluación publicado es una métrica propia: un delta de +0,6722 de F1 medio sobre conjuntos de tokens (mean token-set F1) respecto al modelo base en un examen de geomorfología held-out, compuesto por ejercicios plantillados en distribución. El autor no publica el detalle del examen ni la metodología de evaluación.

## Capacidades

- Generación de texto en inglés orientada a explicaciones de geomorfología: descripción de formas del relieve (valles, dunas, terrazas) y de los procesos que las originan.
- Evaluación cualitativa de riesgo de erosión y lectura interpretativa de paisajes.
- Explicaciones simplificadas de conceptos, comparación entre opciones y desarrollo de ejemplos paso a paso.
- Generación de preguntas de estudio y modo de repaso tipo examen.
- Redacción de preguntas para consultar a un experto humano.
- Ejecución offline en hardware convencional mediante llama.cpp u Ollama.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Estudio y repaso de geomorfología: el modelo actúa como compañero de estudio para explicar conceptos, comparar formas del relieve y plantear preguntas de examen, aprovechando su especialización en el dominio y su ejecución local.
- Trabajo de campo sin conectividad: al ejecutarse offline con Ollama o llama.cpp sobre un portátil, permite consultar definiciones y procesos en entornos sin acceso a internet.
- Apoyo a la docencia: generación de preguntas de repaso y ejemplos guiados para asignaturas introductorias de geografía física o geología.
- Preparación de entrevistas o consultas a expertos: el modelo ayuda a redactar preguntas técnicas concretas sobre un paisaje o un proceso erosivo antes de consultar a un especialista.
- Prototipado de asistentes de nicho: sirve como base para experimentar con fine-tunes de dominio en un tamaño de 3B y cuantización Q4_K_M, con requisitos de memoria bajos.
- Evaluación comparativa de adaptadores: útil como referencia para medir el efecto de un adaptador especializado frente al modelo base SmolLM3-3B en tareas de dominio.
- No es adecuado para decisiones profesionales de ingeniería, regulación o seguridad sin verificación contra fuentes primarias, tal como advierte el autor.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| Mean token-set F1 (examen de geomorfología propio) | +0,6722 delta sobre SmolLM3-3B | Ejercicios plantillados en distribución; metodología no publicada |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-2,5 GB con la cuantización GGUF Q4_K_M publicada (fichero de unos 1,9 GB más overhead de contexto).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3050, RTX 4060, RTX 4090 o incluso en CPU con llama.cpp.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-geomorphology`) y cualquier runner compatible con llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-geomorphology | 3B | no disponible | Geomorfología (fine-tune) | Apache-2.0 | GGUF en HF y Ollama |
| HuggingFaceTB/SmolLM3-3B (modelo base) | 3B | no disponible | Generalista | Apache-2.0 | HF |
| Otros fine-tunes de dominio sobre modelos de 3B | 3B | no disponible | Variable | Variable | Variable |

La comparativa se limita al modelo base, ya que no se dispone de información sobre alternativas especializadas en geomorfología de tamaño comparable.

## Limitaciones y advertencias

- El propio autor advierte que es un modelo pequeño que "puede ser fluido y estar equivocado": riesgo alto de alucinación en datos técnicos concretos.
- Solo soporta inglés; no hay soporte documentado de otros idiomas.
- La métrica de evaluación (+0,6722 de F1 sobre el base) procede de un examen propio con ejercicios plantillados en distribución, no de una evaluación independiente ni de campo.
- No debe usarse como sustituto del juicio profesional licenciado, de la normativa vigente ni de los procedimientos de sitio.
- Licencia Apache-2.0: permite uso comercial, pero el modelo se distribuye como demo de un kit comercial "Pro" del autor.
- No se documentan sesgos específicos, longitud de contexto ni detalles de la arquitectura del adaptador.
- Cero descargas y cero likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-geomorphology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-geomorphology
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
