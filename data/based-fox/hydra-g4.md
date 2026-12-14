# based-fox/hydra-g4

## Resumen

HYDRA-G4 es un adaptador LoRA (PEFT) construido sobre el modelo base google/gemma-4-E2B-it, publicado por el usuario based-fox bajo licencia Apache 2.0. No se trata de un modelo de lenguaje de propósito general, sino de un adaptador de atención especializado en una tarea muy concreta: decidir entre tres acciones hipotéticas (long, short o skip) para un único mercado financiero, a partir de señales de entrada como cambios con signo, rango, volumen, RSI, Bandas de Bollinger y estimaciones de estructura de precio.

El adaptador se entrenó en el contexto de la competición White Circle Halo, con el objetivo declarado de aumentar el número de ejecuciones (fills) sin incrementar las pérdidas. El modelo no tiene conexión con ningún exchange ni acceso a cuentas reales: opera exclusivamente sobre datos simulados y un modelo de ejecución hipotético. La relevancia de esta ficha es acotada, ya que se trata de un experimento de investigación con cero descargas y cero likes en el momento de la consulta, y cuyos propios resultados publicados indican que el objetivo original no se cumplió.

La información disponible sobre arquitectura interna, tamaño de parámetros del modelo base y longitud de contexto es limitada; los datos de la model card se centran en el proceso de entrenamiento del adaptador y en los resultados de la evaluación de julio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre google/gemma-4-E2B-it; rank 8, alpha 16, aplicado a matrices Q, K, V y output de atención |
| Parametros totales | no disponible (depende del modelo base gemma-4-E2B-it) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se entrenó en BF16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 y alpha 16 inyectado en las matrices de atención Q, K, V y de salida del modelo base google/gemma-4-E2B-it. El entrenamiento se realizó con White Circle Halo Hopper 1.3.1 sobre una única GPU Modal H100 en precisión BF16, mediante SFT (supervised fine-tuning) sobre 3.967 decisiones de entrenamiento únicas, durante dos épocas, con batch size 16, 496 pasos de optimizador y semilla 127. No se empleó aprendizaje por refuerzo, ni actualizaciones en línea, ni datos privados de exchange.

La innovación metodológica destacable no está en la arquitectura del modelo, sino en el esquema de evaluación: el decodificador compara directamente las entradas de vocabulario correspondientes a long, short y skip, y el orden de las opciones rota mientras cada palabra conserva su significado, para evitar sesgos posicionales. Las etiquetas de entrenamiento provienen de hindsight (conocimiento retrospectivo) bajo un modelo de ejecución hipotético fijo, lo que constituye una limitación metodológica importante que el propio autor reconoce.

## Capacidades

- Clasificación de acciones de mercado en tres categorías discretas: long, short o skip.
- Procesamiento de señales financieras estructuradas: cambios con signo, rango, volumen, RSI, Bandas de Bollinger y estimaciones de estructura de precio.
- Decodificación restringida al vocabulario de las tres acciones, con rotación de orden para mitigar sesgo posicional.
- Evaluación comparativa contra el modelo base sin ajustar dentro del mismo proceso.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidades multilingües limitadas al inglés.
- No dispone de modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Investigación académica sobre ajuste fino de modelos pequeños en tareas de decisión financiera: el adaptador sirve como referencia reproducible para estudiar cómo el SFT sobre pocos miles de ejemplos afecta a la precisión de clasificación frente al modelo base.
- Evaluación de marcos de simulación de trading: el código de Halo permite puntuar el modelo ajustado y el stock en el mismo proceso, útil para validar pipelines de backtesting con costes y límites de riesgo independientes.
- Estudio de sesgos posicionales en decodificación restringida: la rotación de orden de las opciones long/short/skip es un caso práctico para analizar cómo el orden de los tokens afecta a la decisión del modelo.
- Reproducción de experimentos de PEFT: con el dataset y el checkout de Halo indicados, un investigador puede replicar el entrenamiento en una H100 y comparar resultados.
- Análisis de la brecha entre métricas de clasificación y rentabilidad económica: los resultados de julio (mejora de recall del 33,07% al 36,64% con mayores pérdidas) son un caso de estudio sobre por qué una métrica de clasificación mejor no implica mejor resultado financiero.
- Docencia sobre limitaciones de etiquetas hindsight: el modelo ilustra los riesgos de entrenar con etiquetas derivadas de conocimiento retrospectivo bajo un modelo de ejecución fijo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 1.292 configuraciones elegibles por riesgo (julio):

| Metrica | Gemma ajustado | Gemma stock |
|---|---|---|
| Recall medio (long/short/skip) | 36,64% | 33,07% |
| Perdida tras costes | 380,85 USD | 635,19 USD |
| Numero de paper trades | 334 | 492 |

El autor declara explícitamente que el objetivo original de aumentar las ejecuciones sin incrementar las pérdidas fracasó. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa un espacio mínimo (repo de 0,0 GB según Hugging Face); el requisito real lo determina el modelo base gemma-4-E2B-it.
- Entrenamiento reproducido en una única GPU Modal H100 en BF16.
- VRAM de inferencia: no disponible con precisión, dependiente del tamaño del modelo base y de la cuantización elegida.
- GPU recomendadas: H100 para entrenamiento; para inferencia, cualquier GPU capaz de alojar el modelo base (no se especifican modelos concretos en la información disponible).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el flujo documentado usa el código de Halo sobre Python, no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HYDRA-G4 | LoRA sobre gemma-4-E2B-it | no disponible | no disponible | apache-2.0 | Hugging Face (0 descargas) |
| google/gemma-4-E2B-it (stock) | Modelo base | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros adaptadores comparables de la misma competición o categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento provienen de hindsight bajo un modelo de ejecución hipotético fijo, lo que puede introducir sesgo de supervivencia y sobreajuste a condiciones pasadas.
- La evaluación se limita a un conjunto pequeño de mercados spot públicos; la generalización a otros mercados no está demostrada.
- El propio autor reconoce que el objetivo de aumentar fills sin aumentar pérdidas fracasó: el modelo ajustado perdió 380,85 USD frente a 635,19 USD del stock, pero con menos operaciones (334 frente a 492), lo que no equivale a una mejora económica.
- El recall medio del 36,64% es bajo en términos absolutos para una clasificación de tres clases.
- El modelo no tiene conexión con exchanges ni acceso a cuentas reales; cualquier uso en producción financiera requeriría validación independiente exhaustiva.
- Idiomas: solo inglés.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base gemma-4-E2B-it puede tener sus propias condiciones que deben verificarse por separado.
- Riesgo de alucinación y de sobreinterpretación de señales en un dominio donde los datos son ruidosos y no estacionarios.
- No hay evidencia de validación out-of-sample más allá del periodo de julio reportado.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/based-fox/hydra-g4
- Write-up interactivo: https://huggingface.co/spaces/based-fox/hydra-g4
- Dataset: https://huggingface.co/datasets/based-fox/hydra-g4
- Código (rama hydra-direction): https://github.com/water-bear86/halo/tree/hydra-direction/experiments/hydra_rank
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it/tree/3e22461f65e89153144f8adb70e3b8c2cc9845a7
- Repositorio Halo (checkout de referencia): https://github.com/whitecircle/halo/tree/f46dfdbb0bd1217101ed308fd449485d0602d01e
