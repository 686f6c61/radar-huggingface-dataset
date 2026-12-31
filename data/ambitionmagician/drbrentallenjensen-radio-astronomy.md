# ambitionmagician/drbrentallenjensen-radio-astronomy

## Resumen
`drbrentallenjensen-radio-astronomy` es un modelo especializado en radioastronomía publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador `ambitionmagician/drbrentallenjensen-radio-astronomy`. Se trata de un ajuste fino del modelo base HuggingFaceTB/SmolLM3-3B-Base, empaquetado como GGUF en cuantización Q4_K_M (1,9 GB), orientado a responder consultas sobre telescopios de radio, antenas, receptores, líneas espectrales, púlsares, cuásares, fondo cósmico de microondas y SETI. El autor lo presenta explícitamente como una demostración gratuita de su línea de modelos especializados ("Pro kits").

El problema que aborda es acotado y útil: disponer de un asistente offline en inglés que permita estudiar conceptos de radioastronomía y repasar material docente en equipos sin GPU dedicada y sin conexión. Con 3.075 millones de parámetros y soporte de ingles, su relevancia radica en ser un ejemplo de especialización por adapter sobre un modelo base de 3B cuantizado para ejecución local.

Conviene tener presente que el propio autor lo describe como un modelo pequeño que "puede ser fluido y equivocado" (puede ser fluido pero erróneo), con mejora documentada únicamente en un conjunto de evaluación sintético y no en una validación de dominio real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivada de SmolLM3-3B-Base (modelo base de 3B, cuantizado como GGUF) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no consta en la información proporcionada) |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
Arquitectura heredada de HuggingFaceTB/SmolLM3-3B-Base, un transformer decoder-only de 3.075 millones de parámetros, al que el autor ha fusionado un adapter especializado en radioastronomía. El resultado se exporta a GGUF en cuantización Q4_K_M (aproximadamente 1,9 GB), lo que mantiene la compatibilidad con ejecutores llama.cpp y con Ollama.

El entrenamiento se detalla poco: el autor indica que usó una variedad de preguntas y respuestas sintéticas no planteada como plantillas ("varied synthetic Q&A, not templated drills") y que el modelo base permaneció congelado durante el ajuste. El "recibo" (recibo de evaluación sellado) cifra la mejora en un examen propio de 160 preguntas de radioastronomía: la F1 media de conjuntos de tokens pasa de 0,2056 en el base a 0,3340 en el ajustado (delta de +0,1284, con un umbral establecido en delta >= +0,05). El autor añade controles de fuga: 0/0 de coincidencia literal y un Jaccard máximo de 4-gramas de prompt de 0,12. No se informa del número de tokens de entrenamiento, de la composición del dataset ni del uso de RLHF o DPO.

## Capacidades
- Generación de texto en inglés sobre conceptos y técnicas de radioastronomía.
- Explicación de principios de funcionamiento de radiotelescopios, antenas y receptores.
- Comparación entre observación con antena única e interferometría, incluyendo conceptos de frecuencia, longitud de onda, resolución y sensibilidad.
- Resolución de problemas con ejemplo paso a paso dentro del ámbito de la radioastronomía.
- Apoyo educativo: preparación de exámenes, generación de preguntas tipo test y repaso de conceptos.
- Uso completamente offline, sin registro y sin dependencia de la nube.
- Tool calling / function calling: no disponible (no consta en la información proporcionada).
- Soporte de agentes y razonamiento multi-paso general: no disponible (no consta).
- Capacidades multilingües: únicamente inglés.
- Capacidades especiales (visión, audio, modo de razonamiento): no disponibles.

## Casos de uso
- Estudio y repaso de conceptos física de radio: el modelo explica a demanda definiciones de líneas espectrales, ruido de sistema o pérdidas atmosféricas y genera ejemplos de cálculo con frecuencia y longitud de onda. Es adecuado porque el ajuste está orientado a pregunta-respuesta divulgativa y técnica en inglés, y puede ejecutarse en portátil.
- Preparación de exámenes de asignaturas de radioastronomía: el autor lo plantea como "compañero de estudio" que hace preguntas tipo test y corrige respuestas; funciona porque el propio conjunto de evaluación sintético simula ese formato de interrogatorio.
- Formulación de preguntas para especialistas reales: permite al usuario depurar vocabulario y preguntas técnicas antes de consultar a un astrónomo profesional o a la documentación de un observatorio.
- Uso en campo y en conectividad limitada: al ejecutarse completamente offline con un GGUF de 1,9 GB, permite consultar conceptos en observatorios remotos, aeronaves o zonas sin cobertura.
- Comparativa básica de técnicas de observación: explica ventajas y límites de antena única frente a interferómetro (resolución angular, sensibilidad, requisitos de correlación), útil para estudiantes que introducen interpretación de datos.
- Generación de borradores docentes: produce explicaciones introductorias y glosarios para material didáctico, siempre que después se verifiquen contra documentación primaria, como el propio autor recomienda.
- Recordatorio de seguridad de RF: sirve para repasar conceptos de seguridad radioeléctrica de forma orientativa, con verificación obligatoria frente a la normativa del sitio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento es la evaluación propia del autor:

| Evaluación | Modelo base | Modelo ajustado | Delta |
|---|---|---|---|
| Examen de radioastronomía interno del autor (160 preguntas), F1 media de conjuntos de tokens | 0,2056 | 0,3340 | +0,1284 |
| Coincidencia literal / fuga de pre-training | — | 0 / 0 | — |
| Jaccard máximo de 4-gramas de prompt | — | 0,12 | — |

El autor advierte que este delta demuestra aprendizaje sobre una distribución sintética, no dominio real de la materia.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,9 GB de pesos más el overhead de la ventana de contexto; cabe holgadamente en 4 GB de VRAM o memoria unificada.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU de consumo con 4 GB o más es suficiente. Cabe en GPUs integradas (por ejemplo, Apple Silicon con memoria unificada) y en GPUs de consumo tipo RTX 3060, 4060 o 4090 sería sobredimensionada para este modelo.
- Despliegue: Ollama mediante `ollama run ambitionmagician/drbrentallenjensen-radio-astronomy`; también cualquier ejecutor compatible con llama.cpp cargando el GGUF Q4_K_M. Compatible con endpoints HF (etiqueta `endpoints_compatible`).
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares
No hay comparativas publicadas en la información disponible. A nivel estructural, el único punto de referencia explícito es su modelo base:

| Modelo | Parámetros | Contexto | Evaluación | Licencia | Formato |
|---|---|---|---|---|---|
| `ambitionmagician/drbrentallenjensen-radio-astronomy` | 3,075B | no disponible | F1 0,3340 en examen interno sintético | Apache-2.0 | GGUF (Q4_K_M) |
| HuggingFaceTB/SmolLM3-3B-Base | ~3B | no disponible | F1 0,2056 en el mismo examen interno | Apache-2.0 | safetensors / GGUF según repositorio |

Otros modelos especializados en astronomía o ciencias espaciales no se detallan en la información proporcionada ("no disponible").

## Limitaciones y advertencias
- Es un modelo de demostración pequeño: el propio autor afirma que puede ser fluido pero incorrecto; no debe usarse como fuente autoritativa.
- Riesgo de alucinación en cifras, constantes físicas, nombres de instrumentos y especificaciones técnicas; se recomienda verificar cualquier dato crítico contra documentación primaria de observatorios.
- La mejora medida (F1 de 0,3340) se obtiene sobre un examen sintético de 160 preguntas generado por el autor; no hay validación independiente ni datos de dominio real.
- Soporte exclusivamente en inglés; no se ha verificado calidad en castellano.
- Longitud de contexto no documentada en la ficha; puede limitar conversaciones largas o documentos extensos.
- El README no documenta sesgos específicos; al derivar de un modelo base generalista y de datos sintéticos, deben asumirse los sesgos del base y posibles sesgos de generación del dataset sintético.
- La licencia Apache-2.0 permite uso comercial y modificación con atribución, pero no existe garantía explícita del autor sobre la idoneidad en producción.
- No se indica soporte de tool calling, modo de razonamiento ni uso como agente; asumir que no los ofrece.
- El texto del README incluye direcciones de donación (Bitcoin, Ethereum); son ajenas al uso técnico del modelo y no deben tratarse como datos de configuración.

## Enlaces
- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-radio-astronomy
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-radio-astronomy
- Modelo base: HuggingFaceTB/SmolLM3-3B-Base (referenciado en los metadatos del repositorio)
- Página del autor (Pro kits): https://drbrentallenjensen.gumroad.com
- Kit Pro: https://drbrentallenjensen.gumroad.com/l/ieflm
