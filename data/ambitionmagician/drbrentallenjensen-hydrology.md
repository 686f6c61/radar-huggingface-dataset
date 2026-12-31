# ambitionmagician/drbrentallenjensen-hydrology

## Resumen

Hydrology Specialist es un modelo de generación de texto especializado en hidrología, distribuido en formato GGUF y desarrollado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Se construye a partir de SmolLM3-3B de Hugging Face, al que se le ha fusionado un adaptador especializado en conceptos como escorrentía superficial, infiltración, dinámica de acuíferos, flujo de aguas subterráneas, conductividad hidráulica y cálculos de balance hídrico.

El modelo está pensado para funcionar completamente en local, sin conexión a internet ni registro, y se presenta como una versión de demostración gratuita de un kit Pro de pago que añade una biblioteca de referencia offline y ejemplos resueltos. Con 3.075.098.624 parámetros y una cuantización Q4_K_M de aproximadamente 1,9 GB, está orientado a equipos de consumo y a uso de campo.

Su relevancia es limitada pero concreta: ocupa un nicho muy específico (hidrología aplicada en inglés) y su autor lo enmarca explícitamente como ayuda de estudio y referencia, no como sustituto de juicio profesional. El autor reporta una mejora de +0,6597 en F1 de conjunto de tokens sobre el modelo base en su propio examen de hidrología fuera de muestra, aunque advierte de que se trata de ejercicios plantillados dentro de la distribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de SmolLM3-3B) con adaptador especializado fusionado |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM3-3B, un modelo de lenguaje de 3 000 millones de parámetros aproximados de arquitectura transformer decoder-only, sobre el que se ha fusionado un adaptador especializado en hidrología. Posteriormente, el resultado se cuantizó a GGUF en formato Q4_K_M, lo que reduce el tamaño del repositorio a unos 1,9 GB.

La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO. El único dato cuantitativo de entrenamiento o evaluación aportado es el "recibo de examen sellado": una ganancia de +0,6597 de F1 de conjunto de tokens (token-set F1) medio sobre el modelo base en un examen de hidrología mantenido fuera de muestra, compuesto por ejercicios plantillados dentro de la distribución. El autor advierte expresamente de que una puntuación en ejercicios no constituye garantía de rendimiento en campo.

## Capacidades

- Generación de texto en inglés con foco en terminología y conceptos hidrológicos.
- Explicaciones concisas de escorrentía superficial, infiltración, dinámica de acuíferos, flujo de aguas subterráneas, conductividad hidráulica y cálculos de balance hídrico.
- Resolución de ejemplos guiados paso a paso sobre estimación de escorrentía y planificación de drenaje o cuestiones de inundaciones.
- Comparación de opciones y alternativas técnicas dentro del dominio hidrológico.
- Formulación de preguntas tipo examen o cuestionarios de repaso.
- Redacción de preguntas para consultar a un especialista humano.
- Ejecución offline en local mediante runners compatibles con llama.cpp y Ollama.
- No consta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Estudio y repaso de conceptos hidrológicos: el modelo responde en inglés a preguntas sobre infiltración, acuíferos o conductividad hidráulica, lo que permite usarlo como compañero de estudio antes de un examen o para aclarar terminología.
- Trabajo de campo sin conectividad: al ejecutarse offline con Ollama o llama.cpp y ocupar unos 1,9 GB, puede desplegarse en un portátil en zonas sin cobertura para consultar definiciones y procedimientos básicos.
- Estimaciones preliminares de escorrentía: el modelo puede guiar el planteamiento de un cálculo de balance hídrico o de escorrentía superficial como borrador inicial, siempre con verificación posterior frente a fuentes primarias.
- Apoyo a la planificación de drenaje y cuestiones de inundaciones: sirve para estructurar preguntas, comparar enfoques y enumerar factores a considerar antes de consultar a un ingeniero o autoridad competente.
- Generación de cuestionarios de formación: el modelo puede crear preguntas de repaso y ejercicios plantillados sobre hidrología para cursos introductorios o autoformación.
- Redacción de consultas para expertos: ayuda a preparar preguntas bien formuladas para un hidrólogo profesional o para un organismo regulador, ordenando los conceptos relevantes.
- Prototipado de asistentes conversacionales de nicho: al ser un GGUF compatible con endpoints y runners estándar, puede integrarse en una demo local de chat especializado en hidrología.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Notas |
|---|---|---|
| Examen de hidrologia propio (token-set F1 medio) | +0,6597 sobre el modelo base | Ejercicios plantillados dentro de la distribucion; no es garantia de rendimiento en campo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa aproximadamente 1,9 GB; la VRAM necesaria depende del contexto configurado y del runner, pero debería situarse en torno a 2,5-4 GB con contextos moderados (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no disponible. El autor no especifica GPU objetivo; el modelo está pensado para ejecutarse en equipos "de uso cotidiano".
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM (por ejemplo, series RTX xx50/xx60 en adelante), aunque el autor no publica una lista verificada.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-hydrology`), llama.cpp y cualquier runner compatible con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints estándar de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-hydrology | 3,075 B | No disponible | Hidrologia (EN) | Apache-2.0 | GGUF en HF y Ollama |
| HuggingFaceTB/SmolLM3-3B (modelo base) | ~3 B | No disponible en la informacion | Generalista | Apache-2.0 | HF |
| Otros especialistas GGUF de 3 B | No disponible | No disponible | Variable | Variable | Variable |

No se dispone de datos de benchmarks comparativos frente a otros especialistas de hidrología; la única comparación documentada es la ganancia de +0,6597 de F1 sobre SmolLM3-3B en el examen propio del autor.

## Limitaciones y advertencias

- El autor declara explícitamente que es un modelo de demostración pequeño y que "puede ser fluido y estar equivocado": riesgo elevado de alucinación en cálculos y afirmaciones técnicas.
- No debe usarse como sustituto de juicio profesional licenciado, normativa vigente ni procedimientos de obra; el propio autor recomienda verificar todo dato crítico contra fuentes primarias.
- La métrica reportada (+0,6597 de F1) proviene de ejercicios plantillados dentro de la distribución y no garantiza rendimiento en casos reales de campo.
- Idioma limitado al inglés; no hay soporte documentado de otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar conversaciones largas o documentos extensos.
- Sesgos conocidos: no documentados por el autor; al derivar de un modelo generalista de 3 B, es previsible que herede sesgos del modelo base.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor comercializa por separado un kit Pro con biblioteca de referencia y ejemplos resueltos; conviene revisar los términos de ese producto si se pretende redistribuir o integrar.
- La model card incluye direcciones de donación en criptomonedas; no afecta al uso técnico, pero conviene tenerlo en cuenta al evaluar la procedencia del artefacto.
- No consta soporte de tool calling ni de agentes, lo que limita su integración en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-hydrology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-hydrology
- Kit Pro (Gumroad): https://drbrentallenjensen.gumroad.com/l/yeecne
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
