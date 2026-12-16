# LidaSafety/middlepower

## Resumen

Middlepower es un conjunto de artefactos publicados por LidaSafety que combina modelos estadísticos bayesianos y adaptadores LoRA sobre modelos de lenguaje para simular cómo Estados Unidos y China responden a propuestas de supervisión de IA presentadas por potencias medias. El repositorio no contiene un modelo generativo entrenado desde cero, sino pesos y adaptadores orientados a un caso de uso muy concreto: ensayo de negociación y análisis de gobernanza internacional de la IA.

Los artefactos se dividen en dos familias. La primera son modelos estadísticos ajustados a decisiones registradas (votaciones en la ONU, declaraciones de IA, tratados y disputas comerciales), con parámetros como `bayes/v2_theta_all.npy`, entrenado sobre 246.977 decisiones de 195 países en 1.814 resoluciones y textos. La segunda son adaptadores LoRA para modelos Qwen (Qwen2.5-7B-Instruct y Qwen3-8B), etiquetados con `peft`, que permiten interrogar en lenguaje natural el comportamiento modelado.

La relevancia es acotada pero específica: ofrece una infraestructura reproducible para estudiar la aceptación de propuestas de gobernanza de IA, con validación fuera de muestra y advertencias explícitas de que las puntuaciones son lecturas para ensayo, no pronósticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre Qwen/Qwen2.5-7B-Instruct y Qwen/Qwen3-8B; modelos estadísticos bayesianos en NumPy/JSON |
| Parametros totales | No disponible (el repositorio pesa 49,9 GB y contiene múltiples artefactos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Adaptadores PEFT/LoRA, ficheros `.npy` y `.json` |

## Arquitectura y entrenamiento

El componente de lenguaje son adaptadores LoRA ajustados sobre Qwen2.5-7B-Instruct y Qwen3-8B, es decir, modelos transformer de 7 y 8 mil millones de parámetros respectivamente, con adaptadores de bajo rango que modifican un subconjunto de pesos. El repositorio no documenta hiperparámetros de entrenamiento, número de tokens, composición del dataset ni si se empleó RLHF o DPO.

El núcleo analítico son modelos bayesianos de aceptación ajustados sobre datos históricos: 246.977 decisiones de 195 países en 1.814 resoluciones de la ONU, declaraciones de IA y textos sobre IA y digitales hasta 2026, con 35 factores aprendidos (`bayes/v2_factors.json`), pesos específicos por era para Estados Unidos y un término de voto registrado. Se incluyen ajustes walk-forward año a año (2018-2026) entrenados solo con decisiones anteriores a cada año, un modelo híbrido de tratados con 6 palancas y 48 provisiones ajustado sobre 51.909 decisiones de participación en 274 tratados, y modelos de relaciones bilaterales con 665 eventos entre 18 potencias medias y Washington o Pekín (2015-2026).

## Capacidades

- Simulación de respuestas de EE. UU. y China ante propuestas de supervisión de IA de potencias medias.
- Puntuación de aceptación mediante modelos bayesianos con factores interpretables.
- Adaptadores LoRA para interrogar el comportamiento modelado en lenguaje natural.
- Modelado de participación en tratados (ONU, OIT, acuerdos medioambientales y comerciales).
- Análisis de efectos comerciales de disputas y back-test de pronósticos (34 acuerdos de libre comercio, 10 episodios de coerción, 5 restricciones comerciales).
- Simulación de persuasión en escenarios de negociación (20.000 partidas por celda en `scenario/persuasion_sim.json`).
- Aprendizaje de negociadores sobre 166 negociaciones y 10.433 negociaciones históricas (69.653 resultados de país, 1900-2026).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Ensayo de negociación diplomática: el modelo permite simular cómo responderían Washington y Pekín a propuestas concretas de supervisión de IA, con puntuaciones de aceptación y escenarios de persuasión por grupo y estrategia.
- Análisis de gobernanza de IA: investigadores pueden evaluar la probabilidad de adhesión a declaraciones y textos sobre IA usando los factores aprendidos y los pesos por país.
- Estudio de tratados internacionales: el modelo híbrido de 48 provisiones permite estimar la participación de un país en función del diseño del tratado, útil para diseñar textos con mayor probabilidad de ratificación.
- Evaluación de coerción económica: los back-tests de efectos comerciales permiten estimar el impacto de disputas y restricciones sobre exportaciones hacia la capital que aplica presión.
- Formación de negociadores: los learners de negociación (166 negociaciones y 10.433 históricas) sirven para comparar estrategias y medir precisión y Brier score por país y tipo de movimiento.
- Investigación reproducible: los ficheros versionados (`previous/*_before_v3`, `before_v4`, `before_v5`) permiten reproducir resultados anteriores y auditar cambios metodológicos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Brier score, decisiones de EE. UU. (2018-2026, walk-forward) | 0,076 |
| Brier score, decisiones de China (2018-2026, walk-forward) | 0,061 |
| Brier score, 171 decisiones EE. UU./China en textos de IA y digitales | 0,143 (repetir la decisión anterior: 0,270) |
| Predicción de asentimiento de EE. UU. tras 2025 | 65 % predicho frente a 44 % observado en 25 textos |

El propio autor advierte de que el modelo sobrepredijo el asentimiento estadounidense a textos de IA y digitales después de 2025.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Qwen (7B u 8B) y de la cuantización elegida.
- GPU recomendadas: no disponible. Por el tamaño de los modelos base, cabría esperar GPUs de 16-24 GB en cuantización de 4-8 bits, pero el repositorio no lo documenta.
- Cabe en GPU de consumo: no confirmado; los adaptadores LoRA son ligeros, pero requieren cargar el modelo base Qwen2.5-7B-Instruct o Qwen3-8B.
- Opciones de despliegue: la librería declarada es `peft`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo generativo comparable a otros LLM de su tamaño, sino un conjunto de adaptadores LoRA y modelos estadísticos para un dominio específico de gobernanza y negociación internacional. No se identifican alternativas equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Las puntuaciones son lecturas para ensayo de negociación, no pronósticos, según el propio autor.
- Sobrepredicción documentada del asentimiento de EE. UU. a textos de IA y digitales tras 2025 (65 % predicho frente a 44 % observado en 25 textos).
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Idiomas soportados no disponibles.
- El repositorio pesa 49,9 GB y contiene múltiples versiones y artefactos, lo que exige seleccionar cuidadosamente qué ficheros cargar.
- Los adaptadores LoRA dependen de modelos base concretos (Qwen2.5-7B-Instruct y Qwen3-8B) cuyas licencias y condiciones deben verificarse por separado.
- El modelo estadístico se ajusta a decisiones registradas hasta 2026; su validez fuera de ese periodo no está garantizada.
- No se documentan sesgos conocidos, riesgos de alucinación del componente de lenguaje ni limitaciones de contexto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LidaSafety/middlepower
- Repositorio de código: LidaSafety/middlepower-code (referenciado en la model card, sin URL directa en la información disponible)
- Manuscritos: LidaSafety/middlepower (referenciado en la model card, sin URL directa en la información disponible)
