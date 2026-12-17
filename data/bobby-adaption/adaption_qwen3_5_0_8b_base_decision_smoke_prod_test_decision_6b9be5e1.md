# bobby-adaption/adaption_qwen3_5_0_8b_base_decision_smoke_prod_test_decision_6b9be5e1

## Resumen

Adaption Decision Model es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-0.8B-Base, desarrollado por bobby-adaption mediante la plataforma AutoScientist de Adaption Labs. No es un modelo generativo de texto al uso: es un "decision model" que recibe un estado y una pregunta, y devuelve una probabilidad calibrada para cada opción posible (elección entre opciones nombradas, pregunta sí/no o puntuación en una escala).

El modelo combina el adaptador LoRA (r=16, alpha=32, todos los módulos entrenables) con una "pointer head" adicional que puntúa cada opción, más una temperatura de calibración ajustada en validación. Se entrenó sobre 138 registros de decisión, con 5 épocas, batch size 8 y learning rate 2e-4.

Su relevancia es limitada y experimental: el identificador incluye "smoke_prod_test", el repo tiene 0 descargas y 0 likes, y la precisión en el conjunto de evaluación retenido (51 preguntas) es del 62,7%. Es útil como ejemplo de pipeline de adaptación para tareas de decisión estructurada, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter sobre Qwen/Qwen3.5-0.8B-Base + pointer head de puntuación de opciones |
| Parametros totales | No disponible (adaptador LoRA r=16 sobre base de 0,8B; el repo pesa 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | other |
| Formato de pesos | safetensors (adaptador LoRA) + head.pt (pickle de PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B-Base (revisión `dc7cdfe2ee4154fa7e30f5b51ca41bfa40174e68`) y le aplica un adaptador LoRA con rango 16, alpha 32 y todos los módulos entrenables. Sobre esa representación se añade una pointer head que asigna una puntuación a cada opción candidata, de modo que el modelo no genera texto libre sino probabilidades por opción. Las probabilidades se recalibran con una temperatura de 2,38 ajustada en el split de validación, lo que reduce el error de calibración (ECE) de 0,218 a 0,101 sin alterar qué opción resulta ganadora.

El entrenamiento se realizó con AutoScientist (Adaption Labs) sobre 138 filas de registros de decisión, con 5 épocas, batch size 8, warmup ratio 0,1, weight decay 0,01, learning rate 2e-4 para el LoRA, learning rate 1e-3 para la head, grad norm máximo 5 y scheduler coseno. No se especifica el número de tokens de entrenamiento ni la composición del dataset más allá del recuento de filas.

## Capacidades

- Clasificación de decisión entre opciones nombradas (choice), con probabilidad por opción.
- Respuesta a preguntas binarias sí/no con probabilidad calibrada.
- Puntuación en escala (score) con probabilidad calibrada.
- Salida de probabilidades calibradas mediante temperatura ajustada en validación.
- No es un modelo de generación de texto: requiere un loader específico de decision model (aplicar LoRA + cargar head.pt y su temperatura). transformers y PEFT por sí solos solo cargan el adaptador y producen un modelo de texto que no toma decisiones.
- Tool calling, agentes, razonamiento multi-paso, visión, audio y capacidades multilingües: no disponibles / no documentadas.

## Casos de uso

- Enrutado de decisiones binarias en pipelines internos: el modelo puede responder preguntas sí/no (78,9% de precisión en el split de evaluación) para decidir si un caso pasa a revisión humana o se procesa automáticamente, siempre con umbral de confianza.
- Selección entre opciones etiquetadas en formularios o clasificadores ligeros: dada una pregunta con opciones nombradas, devuelve probabilidad por opción (54,5% de precisión en choice), útil como componente de ranking en lugar de un LLM generativo.
- Puntuación de calidad o prioridad en escalas: asignar un score calibrado (50,0% de precisión en score) para ordenar colas de trabajo o tickets, con la ventaja de que la salida ya está calibrada (ECE 0,068 en score).
- Prototipado de pipelines de adaptación con AutoScientist: sirve como referencia para validar el flujo LoRA + pointer head + calibración de temperatura antes de entrenar sobre datasets propios mayores.
- Evaluación de calibración en modelos pequeños: el modelo documenta ECE antes y después de la temperatura (0,218 → 0,101), por lo que es útil como caso de estudio de calibración en modelos de 0,8B.
- Investigación sobre decision models de bajo coste: al partir de un base de 0,8B y un adaptador de 0,1 GB, es viable ejecutarlo en hardware modesto para experimentos de decisión estructurada.

## Benchmarks y rendimiento

Evaluación sobre un split retenido de 51 preguntas:

| Tipo de pregunta | Preguntas | Precisión | Error de calibración (ECE) |
|---|---|---|---|
| Sí/no | 19 | 78,9% | 0,098 |
| Score | 10 | 50,0% | 0,068 |
| Choice | 22 | 54,5% | 0,134 |
| Total | 51 | 62,7% | 0,101 (global tras calibración) |

Calibración: temperatura 2,38 ajustada en validación; ECE global pasa de 0,218 a 0,101. La calibración no cambia qué opción gana.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Al tratarse de un adaptador LoRA sobre un base de 0,8B, la huella del adaptador es pequeña (repo de 0,1 GB), pero la inferencia requiere cargar el modelo base completo.
- GPU recomendadas: no especificadas. Por el tamaño del base (0,8B), cabría en GPUs consumer (por ejemplo, RTX 3060/4060/4090) en cuantizaciones habituales, aunque no hay datos publicados que lo confirmen.
- Cabe en consumer GPU: previsiblemente sí, dado el tamaño del base, pero no está documentado.
- Opciones de despliegue: no disponibles. Se requiere un loader de decision model que aplique el LoRA sobre Qwen/Qwen3.5-0.8B-Base (revisión indicada) y cargue head.pt con su temperatura. transformers y PEFT solos no son suficientes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (decision models con pointer head sobre bases pequeños) en la información disponible.

## Limitaciones y advertencias

- Precisión baja: 62,7% global, con 50,0% en preguntas de tipo score y 54,5% en choice; insuficiente para producción sin revisión humana.
- Entrenado con solo 138 filas: alto riesgo de sobreajuste y de generalización pobre fuera de la distribución del dataset de smoke test.
- El identificador incluye "smoke_prod_test": parece un artefacto de prueba, no un modelo validado para producción.
- Licencia "other": no se detallan términos de uso comercial; hay que consultar la licencia del modelo base (Qwen/Qwen3.5-0.8B-Base) y del adaptador antes de cualquier uso comercial.
- head.pt es un fichero pickle de PyTorch: solo debe cargarse desde una fuente de confianza por riesgo de ejecución de código arbitrario.
- Requiere un loader específico de decision model; no funciona con transformers/PEFT estándar para tomar decisiones.
- Idiomas soportados no documentados; el comportamiento multilingüe es desconocido.
- Longitud de contexto no documentada; no se puede asumir la del modelo base sin verificar.
- Riesgo de alucinación no aplica en el sentido generativo (no produce texto libre), pero sí hay riesgo de decisiones mal calibradas fuera de distribución.
- Sesgos conocidos: no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/bobby-adaption/adaption_qwen3_5_0_8b_base_decision_smoke_prod_test_decision_6b9be5e1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Adaption Labs (AutoScientist): https://adaptionlabs.ai
