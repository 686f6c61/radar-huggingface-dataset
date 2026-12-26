# ambitionmagician/drbrentallenjensen-solar-pv-technician

## Resumen
El modelo `ambitionmagician/drbrentallenjensen-solar-pv-technician` es un especialista de dominio compacto derivado de HuggingFaceTB/SmolLM2-1.7B, con un adaptador de "técnico de fotovoltaica solar" ya fusionado en los pesos y cuantizado a GGUF Q4_K_M. Lo publica el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo licencia Apache-2.0 y está orientado a consultas de diseño, explicación y puesta en servicio de sistemas fotovoltaicos.

Resuelve un caso de uso muy acotado: responder preguntas técnicas sobre módulos, strings, inversores, estructura de soporte, parada rápida (rapid shutdown) y commissioning en inglés. Su interés práctico está en que cabe en hardware de consumo, funciona completamente en local sin nube ni cuenta, y se distribuye en un formato listo para llama.cpp u Ollama.

Técnicamente es un transformer pequeño de ~1,71 mil millones de parámetros con el adaptador especialista aplicado sobre la base y un único archivo GGUF de aproximadamente 1,1 GB. La evaluación reportada por el autor es una métrica de F1 sobre un examen sintético sellado interno, no benchmarks públicos estándar.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de SmolLM2-1.7B), con adaptador especialista fusionado |
| Parámetros totales | 1.711.376.384 (~1,7 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (única publicada en el repositorio) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
La arquitectura base corresponde a SmolLM2-1.7B, un transformer de ~1,7 mil millones de parámetros. Sobre esa base se aplicó un adaptador especialista de dominio ("Solar PV Technician") que posteriormente se fusionó en los pesos y se cuantizó a GGUF Q4_K_M. El resultado es un único artefacto de inferencia de ~1,1 GB en el repositorio, ejecutable con llama.cpp y compatible con Ollama.

El autor no ha publicado detalles sobre el número de tokens de entrenamiento ni la composición del dataset, pero indica explícitamente que el ajuste se hizo sobre datos sintéticos con formato de plantilla. La única métrica de entrenamiento aportada es un "examen sellado" interno: F1 de 0,3775 en la base frente a 0,8043 tras el ajuste (delta de +0,4268 en F1 medio de token-set), con el conjunto de evaluación sellado antes del entrenamiento. El propio autor advierte que el delta demuestra aprendizaje sobre esa distribución sintética, no dominio real de la materia. No se menciona RLHF, DPO ni otras etapas de afinamiento adicionales.

## Capacidades
- Generación de texto en inglés con enfoque en fotovoltaica: diseño de strings dentro de ventanas de tensión, comportamiento de sombreado, explicación de MPPT.
- Explicación técnica de conceptos de sistemas PV: módulos, strings, inversores, estructura, parada rápida y commissioning.
- Estimación conceptual de producción a partir de horas de sol (según los ejemplos de la model card).
- Orientado a preguntas y respuestas formativas en un dominio único ("one topic per model").
- Ejecución completamente offline en hardware convencional, sin nube ni cuenta.
- Compatible con runners basados en llama.cpp y con Ollama.
- No se documentan capacidades de tool calling, uso de agentes, visión, audio, razonamiento multi-paso ni modo de pensamiento con etiquetas think.

## Casos de uso
- Ayuda de estudio para técnicos de fotovoltaica: responder preguntas del tipo "por qué una célula sombreada degrada un string" o "qué desconecta realmente la parada rápida" con un modelo local sin conexión.
- Documentación de soporte de campo: resumir y explicar conceptos operativos básicos de módulos, inversores y puesta en servicio durante visitas sin acceso a internet.
- Prototipo de asistente técnico en un chatbot de empresa: servir como columna de respuesta para consultas frecuentes de fotovoltaica antes de escalar a un modelo mayor o a documentación primaria.
- Generación de borradores de material formativo: producir explicaciones introductorias sobre MPPT, cuantificación de sombreado o ventanas de tensión que un formador revisa y valida.
- Automatización de FAQ en portales internos: integrar el GGUF en scripts Python con llama.cpp para responder un conjunto cerrado de preguntas técnicas sobre instalaciones PV.
- Evaluación comparativa de ajuste especialista: usado como referencia reproducible para estudiar cómo un adaptador sintético sobre una base de 1,7 B mejora una tarea cerrada frente al modelo base.
- Procesos de selección y onboarding: banco de preguntas y explicaciones de apoyo para formación de personal sobre conceptos de string, inversor y commissioning.

## Benchmarks y rendimiento
El autor no publica resultados de benchmarks públicos estándar (MMLU, HumanEval, GSM8K, etc.). La única métrica disponible es interna y sintética:

| Metrica | Modelo base (SmolLM2-1.7B) | Especialista (adaptador fusionado) | Delta |
|---|---|---|---|
| F1 medio token-set en examen sellado de Solar PV Technician | 0,3775 | 0,8043 | +0,4268 |

No se han publicado resultados de benchmarks en la información disponible más allá de esta tabla.

## Requisitos de hardware
- Huella en disco: aproximadamente 1,1 GB para el único archivo GGUF Q4_K_M del repositorio.
- VRAM estimada para inferencia: del orden de 1 a 2 GB con la cuantización Q4_K_M, más el overhead del runner y de la ventana de contexto (valor no confirmado por el autor).
- Cabe con holgura en GPU de consumo (RTX 4060, 4070, 4090, etc.) y en equipos sin GPU mediante CPU-only en llama.cpp.
- No se han publicado estimaciones de latencia ni throughput. Por tamaño, es un modelo de bajo coste computacional frente a bases de 7 B o superiores.
- Opciones de despliegue confirmadas: Ollama (`ollama run ambitionmagician/drbrentallenjensen-solar-pv-technician`) y cualquier runner compatible con llama.cpp al cargar el GGUF directamente.
- No se confirma soporte en vLLM o TGI para este repo; la librería declarada es gguf.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-solar-pv-technician | ~1,7 B (Q4_K_M, GGUF) | no disponible | F1 0,8043 en examen interno sintético (vs 0,3775 base) | Apache-2.0 | Hugging Face, Ollama |
| HuggingFaceTB/SmolLM2-1.7B (base) | ~1,7 B | no disponible en esta ficha | F1 0,3775 en el mismo examen interno | Apache-2.0 (según el autor del derivado) | Hugging Face |
| Alternativas especialistas similares de 1-2 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables de ámbito cercano (asistente de fotovoltaica 1-2 B) en la información proporcionada.

## Limitaciones y advertencias
- El propio autor advierte que el modelo "puede ser fluido y equivocarse"; cualquier afirmación crítica debe verificarse con fuentes primarias.
- El entrenamiento del adaptador es sintético y con formato de plantilla: el F1 reportado mide aprendizaje sobre esa distribución, no dominio real de la materia.
- Uso educativa/formativo únicamente: la instalación y el servicio de sistemas PV requieren personal cualificado, códigos y procedimientos del fabricante.
- Solo soporta inglés; no hay declaración de idiomas adicionales pese a la licencia permisiva.
- La longitud de contexto no está documentada en la información disponible, lo que limita su uso en conversaciones muy largas.
- Riesgo de alucinación en detalles técnicos o normativos, aumentado por el tamaño reducido (1,7 B) y por el entrenamiento sintético.
- No hay evidencias publicadas de sesgos sociales o culturales concretas; no disponible.
- El repo no declara versiones adicionales a Q4_K_M, por lo que no hay una cuantización más alta publicada en este repo.
- Descargas y likes registrados: 0 en el momento de la consulta; es un modelo recién publicado y sin validación externa por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-solar-pv-technician
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-solar-pv-technician
- Kits de pago del autor (Gumroad): https://drbrentallenjensen.gumroad.com
- Modelo base citado: HuggingFaceTB/SmolLM2-1.7B
