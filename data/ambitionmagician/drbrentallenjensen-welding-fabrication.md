# ambitionmagician/drbrentallenjensen-welding-fabrication

## Resumen

`ambitionmagician/drbrentallenjensen-welding-fabrication` es un modelo especializado en soldadura y fabricación metálica, publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Se construye a partir de SmolLM3-3B de HuggingFaceTB, al que se le ha fusionado un adaptador especializado en el dominio y posteriormente se ha cuantizado a GGUF Q4_K_M. El resultado es un modelo de aproximadamente 3.075 millones de parámetros con un único fichero de 1,9 GB, orientado a ejecución local y completamente offline.

El modelo cubre procesos de soldadura MIG, TIG, electrodo revestido y flux-core, diseño de juntas, metales de aporte, defectos (porosidad, mordedura, falta de fusión, fisuración) e inspección, además de la lectura de procedimientos de soldadura (WPS). Su relevancia radica en el formato: un especialista compacto empaquetado en un GGUF de 1,9 GB que puede ejecutarse en hardware de consumo sin conexión a la nube, con resultados medidos en un examen sintético sellado (F1 de 0,3564 en la base a 0,9547 tras el ajuste).

No se dispone de datos sobre el proceso de entrenamiento (número de tokens, composición del dataset, métodos de alineación) ni de resultados de benchmarks públicos estándar. La model card advierte explícitamente de que el entrenamiento es sintético y con plantillas, por lo que la mejora medida demuestra aprendizaje sobre esa distribución sintética y no dominio real de la materia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de SmolLM3-3B; no se detalla en la información disponible) |
| Parámetros totales | 3.075.098.624 (3,075 mil millones) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M (única versión publicada) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B, un transformer de 3.075 millones de parámetros, y añade un adaptador específico de dominio para soldadura y fabricación metálica fusionado en los pesos base. El resultado se cuantiza a GGUF en formato Q4_K_M, lo que reduce el repositorio a docenas de 1,9 GB.

No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset, la longitud de contexto original ni si se aplicaron técnicas de alineación como RLHF o DPO. La única información cuantitativa de entrenamiento es un "recibo" de examen sellado: sobre un examen de soldadura y fabricación de retención, congelado antes del entrenamiento, el F1 por conjuntos de tokens pasó de 0,3564 (base) a 0,9547 (ajustado), con un delta de +0,5983. El autor advierte que el examen es de entrenamiento sintético con plantillas, de modo que el delta mide aprendizaje sobre esa distribución sintética y no competencia real en el dominio.

## Capacidades

- Generación de texto en inglés sobre soldadura: selección de proceso según espesor, posición y acabado.
- Diagnóstico de defectos: porosidad, mordedura (undercut), falta de fusión y fisuración diferida tras el enfriamiento.
- Interpretación de WPS (procedimientos de soldadura) y de sus restricciones.
- Dimensionado y medición de soldaduras en ángulo (filet welds).
- Conocimiento de procesos MIG, TIG, electrodo revestido y flux-core, metales de aporte e inspección.
- Conversación multi-turno (etiqueta `conversational` y `endpoints_compatible`).
- Ejecución completamente offline mediante llama.cpp y Ollama.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Consulta técnica de taller offline: un soldador puede resolver dudas sobre proceso, posición y acabado sin conexión, ejecutando el GGUF en un portátil con llama.cpp u Ollama.
- Formación y apoyo al estudio: el modelo responde preguntas sobre por qué TIG exige metal muy limpio o qué provoca fisuración horas después de enfriar, como material de repaso previo a certificaciones.
- Diagnóstico de defectos: ante una descripción de porosidad, mordedura o falta de fusión, el modelo propone causas probables y comprobaciones, útil como primera lista de verificación antes de consultar un inspector.
- Lectura de WPS: interpretar qué permite y qué prohíbe un procedimiento de soldadura concreto y responder preguntas sobre sus límites operativos.
- Dimensionado de soldaduras en ángulo: cálculo y explicación de cómo se mide y dimensiona una soldadura en ángulo para preparación de piezas o revisión de planos.
- Integración en asistentes de documentación técnica: el formato GGUF y la etiqueta `endpoints_compatible` permiten servirlo tras una API compatible con endpoints para responder consultas de gestores documentales de fabricación.
- Prototipado de chatbots de dominio en entornos aislados: por su tamaño (1,9 GB) y licencia Apache 2.0, es adecuado para pruebas de concepto en redes industriales sin salida a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El único dato de evaluación es el examen sintético sellado del autor:

| Evaluación | Base | Ajustado | Delta |
|---|---|---|---|
| Examen sellado de soldadura y fabricación (F1 por conjuntos de tokens) | 0,3564 | 0,9547 | +0,5983 |

El autor indica que el resultado demuestra aprendizaje sobre la distribución sintética del examen y no dominio real de la materia.

## Requisitos de hardware

- VRAM estimada: unos 2,5 GB en Q4_K_M (fichero de 1,9 GB más overhead de contexto y runtime); el modelo cabe con holgura en GPUs de consumo de 4 GB o más.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100). En CPU funciona con llama.cpp u Ollama, aunque con menor throughput.
- Cabe en GPU de consumo: sí, incluidas GPUs de gama de entrada con 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run ambitionmagician/drbrentallenjensen-welding-fabrication`) y servidores GGUF compatibles con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La única comparación documentada es con su propio modelo base:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| drbrentallenjensen-welding-fabrication | 3,075 mil millones | No disponible | Apache 2.0 | Hugging Face y Ollama |
| SmolLM3-3B (base) | 3,075 mil millones | No disponible | No disponible en la información | Hugging Face |

En el examen sintético sellado, el especialista obtiene F1 de 0,9547 frente a 0,3564 del base, con un delta de +0,5983.

## Limitaciones y advertencias

- Entrenamiento sintético con plantillas: el delta de evaluación demuestra aprendizaje sobre esa distribución sintética, no dominio real de la soldadura.
- Riesgo de alucinación: el autor advierte que el modelo "puede ser fluido y estar equivocado"; cualquier dato crítico debe verificarse contra fuentes primarias.
- Aviso de seguridad del autor: es solo una ayuda de estudio y educación; la soldadura exige formación, EPI, ventilación y procedimientos de trabajo en caliente.
- Solo inglés: no hay soporte documentado para otros idiomas.
- Longitud de contexto desconocida, lo que dificulta planificar usos con documentos largos.
- Cuantización única Q4_K_M: no se publican versiones de mayor precisión (Q8, FP16) ni menor (Q2, Q3).
- Licencia Apache 2.0: permite uso comercial, pero no exime de la responsabilidad de verificar el contenido técnico.
- Sin datos de sesgos documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-welding-fabrication
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-welding-fabrication
- Kits del autor (Gumroad): https://drbrentallenjensen.gumroad.com
