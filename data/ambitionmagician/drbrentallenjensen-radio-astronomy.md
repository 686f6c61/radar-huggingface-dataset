# ambitionmagician/drbrentallenjensen-radio-astronomy

## Resumen

`ambitionmagician/drbrentallenjensen-radio-astronomy` es un modelo especializado en radioastronomía publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Se construye a partir del modelo base `HuggingFaceTB/SmolLM3-3B-Base` (3.075.098.624 parámetros), sobre el que se fusiona un adaptador especializado y se distribuye en formato GGUF cuantizado Q4_K_M.

El modelo responde en inglés a preguntas sobre radiotelescopios e interferómetros, antenas y receptores, espectro y líneas espectrales, púlsares, cuásares, fondo cósmico de microondas, SETI y metodología de observación radioastronómica. Su propuesta es ejecutarse totalmente offline en hardware convencional sin dependencia de la nube.

Es relevante ahora porque el autor publica una métrica de evaluación verificable (un examen retenido de 160 preguntas con F1 medio de 0,3340 frente a 0,2056 del modelo base, delta +0,1284), aunque el propio autor aclara que la mejora se demuestra sobre una distribución sintética y no implica dominio del tema en el mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de SmolLM3-3B-Base; no se detalla en la model card) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Modelo base | HuggingFaceTB/SmolLM3-3B-Base |
| Libreria | gguf |
| Tamano del repo | 1,9 GB |
| Tag de tarea | text-generation |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna del modelo en la información disponible. La ficha del autor indica que el modelo parte de `HuggingFaceTB/SmolLM3-3B-Base` (3.075.098.624 parámetros), al que se fusiona un adaptador especializado en el dominio de radioastronomía, y que el resultado se cuantiza a GGUF Q4_K_M.

El conjunto de ajuste se describe como "Q&A sintético variado", no como ejercicios plantillados. El autor declara evaluar el modelo sobre un examen retenido de 160 preguntas de radioastronomía con un F1 medio de token-set de 0,3340 frente a 0,2056 del base (delta +0,1284), con un umbral fijado en delta >= +0,05. Se reporta también ausencia de fuga literal de datos (0/0) y un máximo de Jaccard de 4-gramas de prompt de 0,12. No se mencionan RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto en inglés orientada a preguntas técnicas de radioastronomía.
- Explicación de conceptos: funcionamiento de un radiotelescopio, comparación entre observación con plato único e interferometría.
- Resolución de cálculos conceptuales de frecuencia, longitud de onda, resolución y sensibilidad.
- Apoyo al estudio: petición de explicaciones simplificadas, comparación de opciones, recorrido de ejercicios resueltos y cuestionarios de repaso.
- Uso offline: el modelo está diseñado para ejecutarse sin conexión, en el campo o en entornos sin red.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso estructurado, modo "thinking" ni capacidades de visión o audio.

## Casos de uso

- Estudio universitario de radioastronomía: servir como tutor de repaso que explica conceptos de interferometría y sensibilidad con preguntas encadenadas y ejemplos resueltos.
- Preparación de exámenes: generar cuestionarios de práctica y pedir comparativas entre observaciones de plato único y de interferómetro.
- Formación de preguntas para especialistas: refinar las dudas antes de consultar a un astrónomo o a la документаción de un observatorio.
- Trabajo de campo sin conectividad: consulta en el emplazamiento de la antena o durante viajes donde no hay acceso a internet.
- Cálculos preliminares de frecuencia, longitud de onda y resolución: comprobación rápida de órdenes de magnitud en tareas de planificación de observación.
- Material didáctico de divulgación: borradores de explicaciones introductorias sobre púlsares, cuásares, fondo cósmico de microondas y SETI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato reportado por el autor es una evaluación propia:

| Evaluacion | Modelo base | Modelo ajustado | Delta |
|---|---|---|---|
| Examen retenido de radioastronomia (160 preguntas), F1 medio de token-set | 0,2056 | 0,3340 | +0,1284 |

Advertencia del autor: el delta demuestra aprendizaje sobre la distribución sintética de la evaluación, no dominio real de la materia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en cuantización GGUF Q4_K_M (fichero de 1,9 GB); con overhead de contexto y runtime, el consumo real será algo mayor, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no se indica ninguna en la información disponible. Por tamaño del modelo, es compatible con GPU de consumo como RTX 3060, RTX 4060 o RTX 4090, y también con CPU.
- Cabe en GPU de consumo: sí, el formato Q4_K_M de 1,9 GB permite ejecución en GPU de consumo con al menos ~2-3 GB de VRAM disponible, y en CPU sin GPU discreta.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-radio-astronomy`), o cualquier runner compatible con llama.cpp cargando el GGUF. No se menciona soporte de vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables especializados en radioastronomía en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-radio-astronomy | 3,075 B | no disponible | Apache-2.0 | GGUF, Ollama, Hugging Face |
| HuggingFaceTB/SmolLM3-3B-Base (modelo base) | 3,075 B | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El propio autor advierte de que es un modelo pequeño de demostración: "puede ser fluido e incorrecto".
- Riesgo elevado de alucinación en datos técnicos, cifras y referencias: se recomienda verificar cualquier contenido crítico contra fuentes primarias y documentación de observatorios.
- Limitado al inglés; no se documenta soporte de otros idiomas.
- La evaluación publicada se realiza sobre preguntas sintéticas generadas por el autor; no acredita dominio del tema en condiciones reales.
- Chivo de uso: investigación y ayuda educativa únicamente; se debe verificar contra documentación de observatorio y normativa de seguridad de radiofrecuencia (RF safety).
- Licencia Apache-2.0: permite uso comercial, sin restricciones específicas adicionales indicadas por el autor.
- Modelo "demo": el autor remite a sus kits Pro de pago para un especialista mayor con biblioteca de referencia consultable.
- Longitud de contexto no disponible: no se puede garantizar qué ventana de contexto soporta el GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-radio-astronomy
- Demo en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-radio-astronomy
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Kits Pro del autor: https://drbrentallenjensen.gumroad.com
