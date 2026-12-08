# mlboydaisuke/APUS-OpenJev-v1-4B-CoreAI

## Resumen
APUS-OpenJev-v1-4B-CoreAI es un modelo de decisión derivado de APUS-Reflex-4B (a su vez un ajuste fino de Qwen3.5-4B) y exportado al formato nativo de Core AI, el runtime de ML en dispositivo de Apple para iOS 27 y macOS 27. Lo desarrolla el usuario mlboydaisuke y resuelve un problema muy concreto: dada una situación serializada, unas instrucciones y un conjunto de 2 a 16 criterios, devolver una distribución de probabilidad sobre esos criterios leyendo los logits de los tokens correspondientes a las letras A–P. No es un modelo conversacional generalista, sino un clasificador de decisiones de un solo paso ("system-one") pensado para selección de acciones de navegador, enrutado de flujos de trabajo y juicios proposicionales.

El modelo conserva la cabeza LM del vocabulario original, pero su uso previsto es el contrato `jev.dynamic.prompt.v2`, que compila estado, instrucciones y criterios en un único turno de usuario con el chat template de Qwen3.5 y `enable_thinking=False`. El bundle exporta la ruta de texto de 32 capas con el exportador estándar de Qwen3.5-4B del zoo de Apple, cuantización `int8hu --head-sym` y una ventana de contexto limitada a 4.096 tokens.

Es relevante ahora porque Core AI sustituye a Core ML y permite ejecutar modelos PyTorch exportados (`.aimodel`) sobre GPU o Neural Engine en silicio Apple, con cifras como 94 tok/s para un Qwen3-8B 4-bit en GPU de M4 Max. Este modelo concreto ocupa 5,8 GB en el repositorio y está publicado bajo Apache-2.0, lo que facilita su integración en productos de decisión locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B), ruta de texto de 32 capas exportada a Core AI |
| Parametros totales | 4B (aproximado, según nombre del modelo y base Qwen3.5-4B) |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | 4.096 tokens en el bundle exportado (el autor rechaza entradas de más de 8.192 tokens) |
| Tipos de cuantizacion | int8hu con cabeza simétrica (`--head-sym`) en el bundle Core AI; el checkpoint fuente son pesos BF16 fusionados |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | `.aimodel` (bundle Core AI); checkpoint fuente en BF16 |

## Arquitectura y entrenamiento
El modelo parte de un checkpoint fusionado en BF16 (`checkpoint-5949`) procedente de un ajuste fino de Qwen3.5-4B, que a su vez es la base de APUS-Reflex-4B. La arquitectura es un transformer decoder-only estándar de 32 capas en la ruta de texto, con la cabeza LM del vocabulario original intacta. La exportación a Core AI se realizó con el exportador sin modificaciones del zoo para Qwen3.5-4B, aplicando cuantización int8hu y cabeza simétrica, y fijando el contexto en 4.096 tokens.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación principal no está en el entrenamiento sino en el contrato de inferencia: el prompt se compila como un único mensaje de usuario con `add_generation_prompt=True` y `enable_thinking=False`, y la respuesta se obtiene aplicando softmax con temperatura 1 sobre los logits de las letras A–P (ids 32–47 en este tokenizador), que se mapean de vuelta a los ids de los criterios. El autor verificó que cada etiqueta es un token no especial en la frontera de respuesta compilada. Además, reporta 160/160 de acuerdo de decisión antes y después de la fusión BF16, aunque la puerta original de delta de probabilidad ≤0,05 no se cumplió: el máximo |Δp| fue 0,061457 a 32 capas y 0,092269 a 16 capas.

## Capacidades
- Clasificación de decisiones de un solo paso: devuelve una distribución sobre 2–16 criterios ordenados a partir de un estado, unas instrucciones y un primitivo (`choice`, `noul` o `score_level`).
- Selección de acciones de navegador: el panel de desarrollo cubre decisiones de tipo Browser.
- Enrutado de flujos de trabajo: elección entre rutas alternativas definidas como criterios.
- Juicios proposicionales: evaluación de afirmaciones (BoolQ, MNLI en el panel del autor).
- Decisiones de atributos y tareas de ayuda (HelpSteer3 en el panel).
- Soporte de estados JSON serializados como texto.
- Capacidades multilingües limitadas a inglés y chino.
- No soporta placeholders multimodales: el autor los rechaza explícitamente.
- No está pensado para generación de texto libre, tool calling ni razonamiento multi-paso; su salida es una letra y su distribución.

## Casos de uso
- Automatización de navegador web: dado el estado de la página (campos visibles, estado de carga, historial) y los criterios de acción posibles, el modelo elige la siguiente acción que avanza el objetivo, como rellenar el campo de búsqueda o pulsar el botón de búsqueda. Es adecuado porque el contrato de prompt está diseñado exactamente para este escenario.
- Enrutado de flujos de trabajo internos: cada ruta se describe como un criterio y el modelo devuelve la probabilidad de cada una, permitiendo umbrales de confianza configurables por el integrador.
- Moderación y verificación de afirmaciones: usar el primitivo `score_level` o `choice` para clasificar si una proposición se sigue del estado proporcionado, con la distribución como señal de confianza.
- Decisión local en dispositivos Apple: al ejecutarse como bundle Core AI sobre GPU o Neural Engine, permite clasificadores de decisión con baja latencia sin enviar datos a la nube, útil en asistentes de escritorio o móviles.
- Orquestación de agentes con modelo pequeño: usar el modelo como "selector" barato que decide qué herramienta o paso siguiente corresponde, delegando la ejecución a un modelo mayor.
- Evaluación de políticas de decisión: el formato de distribución sobre criterios permite comparar políticas y calibrar umbrales en pipelines de evaluación sin generar texto libre.
- Clasificación de intenciones en asistentes: mapear la intención del usuario a un conjunto cerrado de acciones con probabilidades explícitas.

## Benchmarks y rendimiento
Los únicos datos disponibles son las mediciones del propio autor sobre su panel de desarrollo Frozen80, que no es un benchmark ciego ni una tasa de éxito de navegador.

| Evaluacion | Resultado | Notas |
|---|---|---|
| Frozen80, profundidad completa (32 capas) | 66/80 (82,50%) | Medición del autor |
| Frozen80, 16 capas | 61/80 | Registrado en `merged-evaluation.json` |
| Acuerdo de decisión antes/después de fusión BF16 | 160/160 | Medición del autor |
| Delta máximo de probabilidad, 32 capas | 0,061457 | La puerta ≤0,05 no se cumplió |
| Delta máximo de probabilidad, 16 capas | 0,092269 | La puerta ≤0,05 no se cumplió |

El panel cubre Browser, HelpSteer3, BoolQ, MNLI y decisiones de atributos. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks estándar en la información disponible.

## Requisitos de hardware
- VRAM o memoria unificada: el repositorio ocupa 5,8 GB; al ser un bundle int8, se espera un uso de memoria en torno a 4–5 GB, aunque no se proporciona una cifra oficial.
- Hardware objetivo: Apple Silicon con Core AI (iOS 27 / macOS 27), ejecutando sobre GPU o Neural Engine. El ejemplo citado en la model card es un M4 Max.
- GPU dedicadas: no se documenta soporte para A100, H100 ni RTX 4090; el formato `.aimodel` es específico de Core AI.
- GPU de consumo: no aplica en el sentido habitual; el equivalente es Apple Silicon con memoria unificada suficiente para el bundle.
- Despliegue: Core AI con `coreai-torch` y `coreai.llm.export`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este bundle.
- Latencia y throughput: no disponibles para este modelo concreto; como referencia del runtime, la model card cita 94 tok/s para Qwen3-8B 4-bit en GPU de M4 Max con Core AI y 90 tok/s con MLX bajo el mismo protocolo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| APUS-OpenJev-v1-4B-CoreAI | 4B | 4.096 tokens (bundle) | Decisión sobre criterios | Apache-2.0 | Hugging Face, formato Core AI |
| apus-ailab/APUS-OpenJev-v1-4B | 4B | hasta 8.192 tokens según el autor | Decisión sobre criterios | no disponible en la informacion proporcionada | Hugging Face, pesos BF16 |
| Qwen3.5-4B | 4B | no disponible en la informacion proporcionada | LM generalista | no disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, tarea y licencia.

## Limitaciones y advertencias
- No es un modelo generativo de propósito general: su salida útil es una distribución sobre letras A–P, no texto libre.
- El contexto del bundle está limitado a 4.096 tokens, la mitad del límite de 8.192 tokens que aplica el autor al formato fuente.
- Solo soporta inglés y chino; no hay evidencia de calidad en castellano.
- El panel Frozen80 es una herramienta de ingeniería reutilizada, no un benchmark ciego, y no mide tasas de éxito reales de navegador.
- La puerta de calidad de delta de probabilidad ≤0,05 falló tras la fusión BF16 (0,061457 y 0,092269), lo que indica una desviación medible respecto al checkpoint original.
- Riesgo de alucinación no evaluado en la información disponible; al tratarse de una clasificación cerrada, el riesgo se traslada a la calibración de las probabilidades.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero el formato `.aimodel` limita el despliegue al ecosistema Core AI de Apple.
- El modelo requiere serializar los estados JSON como texto y respetar estrictamente el contrato de prompt; cualquier desviación en el formato puede invalidar la respuesta.
- No admite placeholders multimodales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/APUS-OpenJev-v1-4B-CoreAI
- Modelo fuente: https://huggingface.co/apus-ailab/APUS-OpenJev-v1-4B/tree/65797c526c27c4d24f564333779162cd4a64328e
- Model card del fuente: https://huggingface.co/apus-ailab/APUS-OpenJev-v1-4B/blob/65797c526c27c4d24f564333779162cd4a64328e/README.md
- Evaluación fusionada: https://huggingface.co/apus-ailab/APUS-OpenJev-v1-4B/blob/65797c526c27c4d24f564333779162cd4a64328e/merged-evaluation.json
- Benchmark de LLM en Apple Silicon: https://github.com/john-rocky/apple-silicon-llm-bench
