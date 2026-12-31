# ambitionmagician/drbrentallenjensen-ca-employment-law

## Resumen
drbrentallenjensen-ca-employment-law es un modelo especializado en derecho laboral de California, publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador `ambitionmagician`. Se trata de un fine-tune del modelo base SmolLM3-3B de HuggingFaceTB al que se ha incorporado un adaptador especializado en derecho laboral californiano y que se distribuye únicamente en formato GGUF cuantizado Q4_K_M (1,9 GB), pensado para ejecutarse de forma totalmente offline en hardware convencional mediante Ollama o cualquier runtime compatible con llama.cpp.

El modelo aborda tres bloques concretos del derecho laboral de California: cómputo de obligaciones de descanso y comidas, estructura de reclamaciones tipo PAGA y comparación entre normativa estatal californiana y normativa federal. Con 3.075.098.624 parámetros (3B) y un contexto que no se detalla en la documentación, su propuesta de valor es la especialización extrema en un dominio muy acotado, con un único tema por modelo y distribución sin dependencia de la nube ni de cuentas de usuario.

Su relevancia radica en el enfoque de "especialistas offline" de bajo coste: modelos pequeños, cuantizados y verificables localmente. El autor reporta una mejora de +0,6442 en F1 de conjunto de tokens sobre un examen sellado de derecho laboral de California, aunque él mismo advierte que se trata de entrenamiento sintético con plantillas y que la métrica demuestra aprendizaje en esa distribución sintética, no dominio real de la materia.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de SmolLM3-3B; detalles específicos no disponibles) |
| Parámetros totales | 3.075.098.624 (aproximadamente 3,08B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M (único formato distribuido) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento
El modelo parte de SmolLM3-3B, un transformer de 3.075.098.624 parámetros, al que se ha fusionado un adaptador especializado en derecho laboral de California. El resultado se ha cuantizado a GGUF Q4_K_M, lo que reduce el repositorio a 1,9 GB. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset del adaptador, la técnica de ajuste (SFT, LoRA u otra) ni si hubo etapas de RLHF o DPO.

El autor reconoce explícitamente que el entrenamiento se basa en datos sintéticos con plantillas ("templated synthetic training") y que la evaluación se realizó sobre un examen sellado de derecho laboral de California, con una mejora reportada de +0,6442 en F1 medio de conjunto de tokens (el umbral exigido era de +0,05). El propio autor matiza que esta cifra demuestra aprendizaje sobre esa distribución sintética y no dominio del mundo real. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades
- Generación de texto conversacional en inglés orientada al dominio del derecho laboral de California.
- Cálculo de obligaciones diarias de comidas y descansos (meal and rest periods).
- Trazado de la estructura de reclamaciones al estilo PAGA.
- Comparación de normativa de permisos y ausencias (leave) entre California y el ámbito federal.
- Explicación de marcos de discriminación y represalias (retaliation).
- Descripción de procesos ante agencias administrativas.
- Ejecución completamente offline sin nube ni cuentas de usuario.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso avanzado ni capacidades multimodales (visión, audio).
- Capacidad multilingüe limitada al inglés; no hay indicación de soporte de español ni de otros idiomas.

## Casos de uso
- Consulta rápida de obligaciones de descanso y comidas: el modelo puede calcular, para una jornada dada, cuántos periodos de comida y descanso son exigibles conforme a la normativa de California, útil como primera aproximación documental antes de verificar en fuentes primarias.
- Estructuración inicial de reclamaciones PAGA: permite esbozar los elementos que componen una reclamación tipo PAGA y los hitos del procedimiento, como borrador de trabajo para un abogado o un equipo de cumplimiento.
- Comparación estatal frente a federal en permisos y ausencias: responde a preguntas que contrastan reglas de California (por ejemplo, permisos remunerados) con el marco federal, adecuado para formación interna o material de onboarding de RR. HH.
- Clasificación preliminar de trabajadores: ayuda a repasar los criterios que definen a un contratista independiente en California, útil como guía sintética de autoformación aunque no sustituye a un análisis jurídico.
- Onboarding y formación de personal no jurídico: al ejecutarse offline y sin coste de API, permite desplegar un asistente local en equipos de RR. HH. o administración que quieran un punto de consulta sin enviar datos a terceros.
- Prototipado de asistentes legales especializados: sirve como base para experimentar con modelos de dominio específico cuantizados en entornos de desarrollo, evaluando la calidad de un adaptador de 3B antes de escalar a modelos mayores.
- Elaboración de listas de verificación sobre requisitos de nóminas (wage statements): puede esbozar los elementos que deben figurar en una nómina conforme a California, como punto de partida para checklists internas.

## Benchmarks y rendimiento
El único dato reportado por el autor es la mejora en el examen sellado de derecho laboral de California: delta de +0,6442 de F1 medio de conjunto de tokens respecto al modelo base, frente a un umbral de aceptación de +0,05. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros), por lo que no es posible comparar con modelos similares en métricas convencionales.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa aproximadamente 1,9 GB, por lo que la huella en memoria ronda los 2 GB más el estado KV; suficiente para la mayoría de GPUs de consumo y también para CPU.
- GPU recomendadas: no disponibles en la documentación; por tamaño, cualquier GPU con 4 GB o más de VRAM puede cargar el modelo (por ejemplo, RTX 3050, RTX 4060, RTX 4090 o superiores, así como GPUs integradas recientes con memoria compartida).
- Compatibilidad con GPU de consumo: sí, cabe en GPUs de gama de entrada y en equipos sin GPU mediante ejecución en CPU.
- Opciones de despliegue: Ollama (comando `ollama run ambitionmagician/drbrentallenjensen-ca-employment-law`), llama.cpp y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` indica compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles; al tratarse de un modelo de 3B cuantizado a Q4_K_M, se espera una ejecución ligera en hardware de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-ca-employment-law | 3,08B | No disponible | Derecho laboral de California | Apache-2.0 | GGUF en Hugging Face y Ollama |
| SmolLM3-3B (base) | 3,08B | No disponible | Generalista | Apache-2.0 | Hugging Face |
| Otros especialistas de dominio de tamaño 3B | Variable | No disponible | Dominios concretos | Variable | No disponible |

Frente al modelo base SmolLM3-3B, el especialista sacrifica amplitud temática a cambio de una mejora medida de +0,6442 en F1 de conjunto de tokens sobre el examen sintético de derecho laboral de California. No se identifican en la información disponible otros modelos comparables de derecho laboral californiano con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias
- El propio autor advierte que el modelo puede ser fluido y estar equivocado; cualquier afirmación relevante debe verificarse contra fuentes primarias.
- Riesgo de alucinación en un dominio jurídico donde los errores tienen consecuencias legales y económicas.
- El entrenamiento se basa en datos sintéticos con plantillas; la métrica reportada demuestra aprendizaje en esa distribución sintética y no dominio real de la materia.
- No es asesoramiento legal: para una materia concreta debe consultarse a un abogado admitido en California.
- Limitado al inglés; no se documenta soporte de español ni de otros idiomas.
- Es un modelo de un solo tema; las preguntas fuera del derecho laboral de California quedan fuera de su especialización.
- No se especifica la longitud de contexto soportada, lo que limita el diseño de conversaciones largo o documentos extensos.
- La licencia Apache-2.0 permite uso comercial, pero el autor enfatiza que es una ayuda de investigación y no una fuente de asesoramiento profesional.
- La model card incluye direcciones de donación en criptomonedas; es contenido del autor y no debe interpretarse como instrucción para el usuario.

## Enlaces
- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-ca-employment-law
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-ca-employment-law
- Página del autor (kits de pago): https://drbrentallenjensen.gumroad.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
