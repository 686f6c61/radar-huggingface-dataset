# ambitionmagician/drbrentallenjensen-drone-part-107

## Resumen

`ambitionmagician/drbrentallenjensen-drone-part-107` es un modelo de lenguaje especializado en la normativa FAA Part 107 (operación comercial de drones en Estados Unidos), publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Se trata de una adaptación del modelo base `HuggingFaceTB/SmolLM3-3B` con un adaptador especializado fusionado y cuantizado en GGUF Q4_K_M (1,9 GB), pensado para ejecutarse en hardware de consumo sin conexión a internet.

El modelo responde consultas sobre clasificaciones de espacio aéreo, certificación de pilotos, limitaciones operativas y preparación de exámenes de la Parte 107. Su relevancia práctica radica en que permite estudiar en campo (sin conectividad) y en que el autor publica una métrica de mejora sobre el modelo base en su propio conjunto de evaluación, aunque se trata de un modelo de demostración con advertencias explícitas sobre su fiabilidad.

Arquitectura y tamaño corresponden al modelo base SmolLM3-3B (aproximadamente 3.075 millones de parámetros), del que no se dispone de más detalles arquitectónicos en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base SmolLM3-3B) |
| Parametros totales | 3.075.098.624 (~3,08 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna del modelo base `HuggingFaceTB/SmolLM3-3B`. Según la model card, el modelo se obtuvo fusionando un adaptador especializado en la Parte 107 de la FAA sobre el modelo base y cuantizándolo posteriormente a GGUF Q4_K_M. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO.

El autor reporta una mejora de +0,7762 en F1 de conjunto de tokens (mean token-set F1) sobre el modelo base en su examen retenido de Drone Part 107, compuesto por ejercicios plantillados dentro de la distribución. El propio autor advierte que esta puntuación de ejercicios no garantiza el comportamiento en campo. No se detalla la metodología de evaluación ni el tamaño del conjunto de prueba.

## Capacidades

- Generación de texto conversacional en inglés sobre normativa FAA Part 107.
- Explicación de conceptos de espacio aéreo, meteorología y reglas de vuelo.
- Comparación de opciones y resolución de ejemplos prácticos guiados.
- Generación de preguntas tipo test y simulacros de examen.
- Redacción de preguntas para consultar a un experto humano.
- Ejecución offline en hardware de consumo mediante llama.cpp u Ollama.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Preparación de exámenes de la Parte 107: el modelo actúa como compañero de estudio para repasar espacio aéreo, meteorología y reglas, generando preguntas tipo test y explicando conceptos con ejemplos.
- Estudio en campo sin conectividad: al ejecutarse en local vía Ollama o llama.cpp, permite consultar dudas normativas en ubicaciones sin cobertura, como operaciones en zonas remotas.
- Simulacros de examen a demanda: el modelo puede generar baterías de preguntas para autoevaluación antes de presentarse al examen oficial.
- Formación de pilotos noveles: explicación de conceptos básicos de certificación y limitaciones operativas en lenguaje sencillo.
- Apoyo en la redacción de consultas a expertos: el modelo ayuda a formular preguntas concretas para consultar con un instructor o asesor certificado.
- Referencia rápida de study prep: consulta de definiciones y comparativas entre opciones normativas durante sesiones de repaso.
- No es adecuado como sustituto de asesoramiento profesional certificado ni como fuente autoritativa de la normativa vigente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato reportado por el autor es:

| Metrica | Valor | Contexto |
|---|---|---|
| Mean token-set F1 sobre modelo base | +0,7762 | Examen retenido de Drone Part 107 del autor (ejercicios plantillados in-distribution) |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa aproximadamente 1,9 GB, por lo que se estima un uso de VRAM en torno a 2-3 GB con overhead de contexto (estimación propia, no documentada por el autor).
- GPU recomendadas: no disponible en la documentación del autor; por tamaño, cualquier GPU de consumo con al menos 4 GB de VRAM debería poder ejecutarlo.
- Cabe en GPU de consumo: sí, previsiblemente en modelos como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs con 4 GB de VRAM.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-drone-part-107`), llama.cpp y cualquier runner compatible con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| drbrentallenjensen-drone-part-107 | ~3,08 mil millones | no disponible | Apache-2.0 | GGUF (HF, Ollama) |
| HuggingFaceTB/SmolLM3-3B (base) | ~3,08 mil millones | no disponible | Apache-2.0 | safetensors, GGUF |
| Otros especialistas en normativa FAA | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos especializados en la Parte 107 de la FAA para establecer una comparativa de rendimiento. Frente a su modelo base, la única ventaja documentada es la mejora reportada en el examen propio del autor (+0,7762 F1 de conjunto de tokens), sin verificación independiente.

## Limitaciones y advertencias

- El autor advierte explícitamente de que es un modelo pequeño de demostración que "puede ser fluido y estar equivocado"; recomienda verificar cualquier dato crítico contra fuentes primarias.
- Riesgo de alucinación relevante en un dominio normativo regulado: no debe usarse como sustituto de la normativa vigente de la FAA ni del juicio de un profesional certificado.
- Solo soporta inglés; no hay soporte documentado para otros idiomas.
- La evaluación reportada emplea ejercicios plantillados dentro de la distribución, por lo que no garantiza el rendimiento en consultas reales fuera de ese patrón.
- No se documenta la longitud de contexto, lo que limita la planificación de conversaciones largas.
- Licencia Apache-2.0: permite uso comercial, pero el propio contenido del modelo no exime de la responsabilidad de verificar la normativa aplicable.
- Uso previsto como ayuda de estudio y referencia, no como procedimiento operativo de vuelo.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-drone-part-107
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-drone-part-107
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
