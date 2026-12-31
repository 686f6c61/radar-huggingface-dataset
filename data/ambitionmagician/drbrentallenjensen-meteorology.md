# ambitionmagician/drbrentallenjensen-meteorology

## Resumen

`ambitionmagician/drbrentallenjensen-meteorology` es un modelo especializado en meteorología publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Está construido a partir de SmolLM3-3B-Base de Hugging Face, al que se le ha aplicado un adaptador de ajuste fino sobre el dominio meteorológico y cuyo resultado se ha fusionado y cuantizado a GGUF Q4_K_M para ejecución local con llama.cpp u Ollama.

El modelo ocupa unos 1,9 GB en disco, cuenta con 3.075.098.624 parámetros en el checkpoint base y responde en inglés. Su propósito es didáctico: explicar frentes, sistemas de presión, estabilidad atmosférica, formación de nubes y convección severa (CAPE, cizalladura, ingredientes de supercélulas), así como interpretar mapas de superficie y discutir incertidumbre en predicciones por conjuntos.

Su relevancia radica en ser un ejemplo de "especialista de un solo tema" cuantizado y completamente offline: no requiere nube ni cuenta, se ejecuta en hardware convencional y viene acompañado de una medida de mejora documentada (F1 de 0,2632 a 0,3683 sobre un examen sintético sellado). Es, por tanto, un recurso educativo reproducible más que una herramienta operativa de predicción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B-Base, con adaptador fusionado); detalles internos no disponibles |
| Parametros totales | 3.075.098.624 (3,08 B) segun metadatos del Hub |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (publicado); no se documentan otras variantes |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de SmolLM3-3B-Base. Sobre ese checkpoint se ha entrenado un adaptador de ajuste fino (los tags del Hub lo describen como "specialist") con pares pregunta-respuesta de meteorología generados de forma sintética; posteriormente el adaptador se ha fusionado en los pesos base y el conjunto se ha cuantizado a GGUF Q4_K_M. No consta información sobre número de tokens de entrenamiento, composición exacta del dataset, ni si se emplearon técnicas como RLHF o DPO.

El único dato de entrenamiento documentado es una evaluación "sealed exam" de meteorología: el modelo base obtuvo un F1 de 0,2632 y el modelo ajustado un F1 de 0,3683, con un delta positivo de +0,1051 en F1 media de conjuntos de tokens. El propio autor advierte que este delta demuestra aprendizaje sobre esa distribución sintética concreta, no dominio real de la materia.

## Capacidades

- Generación de texto en inglés sobre meteorología: interpretación de mapas de superficie, frentes fríos y cálidos, sistemas de presión, estabilidad atmosférica y formación de nubes.
- Explicación de conceptos de convección severa: CAPE, cizalladura (shear) e ingredientes de supercélulas.
- Resolución de preguntas conceptuales, como por qué las tormentas se concentran a última hora de la tarde o por qué un "heat dome" persiste.
- Discusión sobre incertidumbre en predicciones por conjuntos (ensemble forecasts).
- Ejecución offline con llama.cpp, Ollama u otros runners compatibles con GGUF.
- Capacidades de tool calling, agentes, visión, audio o razonamiento multi-paso: no disponibles / no documentadas.

## Casos de uso

- Ayuda al estudio para estudiantes de meteorología: repaso de conceptos de frentes, estabilidad y convección mediante pregunta-respuesta conversacional con un modelo de 3 B ejecutable en un portátil, sin conexión.
- Interpretación didáctica de mapas de superficie: el modelo transforma una descripción textual de isobaras y frentes en una narración coherente del tiempo asociado, útil para prácticas de aula.
- Preparación de explicaciones de formación de nubes y estabilidad: un profesor puede generar borradores de material didáctico o preguntas de repaso sobre inestabilidad condicional y niveles de condensación.
- Repaso de conceptos de convección severa: sesiones de preguntas sobre CAPE, shear y supercélulas para consolidar terminología antes de un examen.
- Apoyo a la divulgación meteorológica: generación de explicaciones en lenguaje llano sobre fenómenos como las olas de calor persistentes o los conjuntos de predicción, para blogs o guiones educativos.
- Entorno de experimentación para quienes quieren probar modelos especializados cuantizados: sirve como referencia reproducible para comparar un ajuste de dominio sobre SmolLM3-3B frente al base en tareas de Q&A.
- Uso en entornos sin conectividad: consultas sobre conceptos básicos de meteorología en un equipo aislado (por ejemplo, material de campo o laboratorio sin red).

## Benchmarks y rendimiento

El autor publica una única métrica interna sobre un examen propio de meteorología (conjunto sintético sellado antes del entrenamiento):

| Metrica | Base | Ajustado | Delta |
|---|---|---|---|
| F1 medio de conjuntos de tokens (examen de meteorología sintetico) | 0,2632 | 0,3683 | +0,1051 |

No se han publicado resultados de benchmarks estandarizados (MMLU, GSM8K, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 1,9 GB de disco para el GGUF Q4_K_M; la inferencia requerirá en torno a 2-2,5 GB de memoria considerando el contexto y buffers de llama.cpp (estimación orientativa, no publicada).
- GPU recomendadas: suficiente con cualquier GPU con al menos 3-4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); también puede correr en CPU.
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna con 4 GB o más; en GPUs con menos VRAM puede ejecutarse parcialmente en CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-meteorology`), llama.cpp y cualquier runner compatible con GGUF. No consta soporte específico en vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-meteorology | 3,08 B | no disponible | Meteorologia (ajuste sintetico) | Apache-2.0 | Hugging Face, Ollama |
| SmolLM3-3B-Base | 3,08 B (base) | no disponible en la informacion proporcionada | Generalista | Apache-2.0 | Hugging Face |
| Modelos meteorologicos especializados de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable claro es el checkpoint base sobre el que se ha construido; el F1 publicado sobre el examen sintético pasa de 0,2632 a 0,3683 con el ajuste.

## Limitaciones y advertencias

- Puede ser fluido y estar equivocado: el autor recomienda verificar cualquier dato relevante ("load-bearing") contra fuentes primarias.
- Solo apto como ayuda educativa: no debe usarse para decisiones de seguridad; para alertas se requieren predicciones y avisos meteorológicos oficiales.
- El delta de rendimiento se ha medido sobre un examen sintético generado automáticamente, no sobre datos reales de meteorología operativa; ningún dato prueba dominio del mundo real.
- Sesgos: no documentados; al derivar de un modelo base generalista en inglés, es esperable que arrastre sesgos de SmolLM3-3B-Base.
- Riesgo de alucinación: alto en una temática técnica con datos numéricos (presiones, temperaturas, fechas), precisamente por la ausencia de datos reales de entrenamiento documentados.
- Idioma: soporte solo en inglés; no se garantiza calidad en castellano ni otros idiomas.
- Longitud de contexto no documentada en la información disponible, lo que supone un riesgo en producción si se esperan conversaciones largas.
- Licencia Apache-2.0: permite uso comercial con las condiciones estándar, aunque el propio autor la restringe conceptualmente a uso educativo y de estudio.
- No es un modelo MoE ni dispone de capacidades multimodales, de tool calling o de agentes documentadas.
- Se trata de un modelo con 167 descargas y 0 likes en el momento de la consulta, sin validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-meteorology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-meteorology
- Página del autor (pro kits): https://drbrentallenjensen.gumroad.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
