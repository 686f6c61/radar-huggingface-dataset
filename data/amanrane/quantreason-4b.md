# amanrane/QuantReason-4B

## Resumen

QuantReason-4B es un ajuste fino (fine-tuning) mediante LoRA del modelo base togethercomputer/Qwen3.5-4B, desarrollado por el usuario amanrane con la herramienta Adaption AutoScientist para el Adaptive Intelligence Challenge. El objetivo es especializar un modelo de 4.000 millones de parametros en razonamiento cuantitativo: probabilidad (dados, monedas, urnas, Bayes, valor esperado, probabilidad geometrica), multiplicacion mental y market-making.

El modelo se distribuye como un adaptador LoRA (libreria PEFT) sobre el checkpoint base, con un repositorio de 0,4 GB, licencia Apache-2.0 y arquitectura heredada del Qwen3.5-4B (etiqueta `qwen3_5`). Su relevancia radica en mostrar un caso de especializacion vertical con recursos minimos: 1.800 ejemplos de entrenamiento ampliados a 19.506 filas, LoRA con rango 64 y 3 epocas en bf16.

No obstante, la model card no publica resultados numericos de evaluacion (las celdas de precision aparecen como `[measure]`), no declara idiomas soportados y el pipeline no esta disponible. Cualquier uso en produccion debe partir de una evaluacion propia sobre el benchmark de 200 preguntas retenidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B; etiqueta `qwen3_5`) |
| Parametros totales | 4B (modelo base); adaptador LoRA r=64, alpha=128 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud maxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de togethercomputer/Qwen3.5-4B, un transformer denso de 4.000 millones de parametros. El ajuste se realizo mediante SFT (supervised fine-tuning) con Adaption AutoScientist: LoRA con rango 64, alpha 128, dropout 0,05, 3 epocas, tasa de aprendizaje 1e-4, longitud maxima de secuencia 2048 y precision bf16. El entrenamiento finalizo el 16 de diciembre de 2026 y se exporto el checkpoint `adaption_qwen3_5_4b_quantitative_reasoning_q_a98bb764` (mejor checkpoint).

Los datos de entrenamiento provienen del conjunto `quantitative_reasoning_qa`: 1.800 ejemplos de entrenamiento y 200 ejemplos retenidos para benchmark con respuestas de referencia, cubriendo dados, monedas, urnas, teorema de Bayes, valor esperado, probabilidad geometrica, multiplicacion mental y market-making. El conjunto fue adaptado y aumentado en Adaption hasta 19.506 filas antes del entrenamiento. No se documenta uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Razonamiento cuantitativo: problemas de probabilidad discreta y continua (dados, monedas, urnas, Bayes, valor esperado, probabilidad geometrica).
- Aritmetica: multiplicacion mental y calculos multi-paso.
- Dominio financiero basico: ejercicios de market-making.
- Generacion de texto y respuesta a preguntas de tipo QA con respuesta exacta.
- Capacidades multilingues: no disponibles (no declaradas en la model card).
- Soporte de tool calling, function calling y agentes: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Practica y estudio de probabilidad: el modelo responde preguntas de dados, urnas y Bayes con desarrollo paso a paso, util como tutor para estudiantes que necesitan comprobar ejercicios.
- Generacion de bancos de ejercicios: a partir de plantillas de probabilidad, el modelo puede producir variantes de problemas con solucion, aprovechando el dominio acotado del dataset de entrenamiento.
- Verificacion de calculos aritmeticos: para multiplicaciones mentales y operaciones sencillas, puede usarse como comprobacion rapida, siempre con validacion posterior.
- Simulacion de escenarios de market-making: genera razonamientos sobre precios y probabilidades implicitas en ejercicios docentes, no como sistema de trading real.
- Evaluacion de pipelines de razonamiento: sirve como banco de pruebas para medir exactitud en respuestas exactas (exact-answer scoring) en un dominio cerrado.
- Investigacion sobre especializacion con LoRA: el adaptador y su receta (r=64, alpha=128, 3 epocas) son reproducibles y sirven de referencia para experimentos de fine-tuning de bajo coste sobre modelos de 4B.
- Integracion como componente de un sistema mayor: al ser un adaptador PEFT, puede cargarse sobre el base en un servidor de inferencia y combinarse con otros adaptadores para tareas distintas.

## Benchmarks y rendimiento

La model card define un benchmark retenido de 200 preguntas de razonamiento cuantitativo con puntuacion por respuesta exacta, pero las celdas de precision aparecen sin rellenar (`[measure]`):

| Modelo | Precision |
|---|---|
| togethercomputer/Qwen3.5-4B (base) | [measure] |
| QuantReason-4B | [measure] |

El autor indica que los resultados se reportaran tal cual se midan, incluso si son negativos, pero no hay cifras publicadas en la informacion disponible. No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa 0,4 GB; el modelo base de 4B en bf16 requiere aproximadamente 8 GB de VRAM, y en cuantizacion de 4 bits alrededor de 2,5-3 GB (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: A100, H100 o L40S para servicio concurrente; RTX 4090 o RTX 3090 para inferencia en bf16 de un solo usuario.
- GPU de consumo: cabe en GPUs consumer con 8 GB o mas en bf16, y en GPUs de 4-6 GB si se cuantiza el base.
- Opciones de despliegue: vLLM o TGI con soporte de adaptadores PEFT; llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF; transformers con peft para pruebas.
- Latencia y throughput: no disponibles (no publicados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuantReason-4B | 4B (base) + LoRA | 2048 | Razonamiento cuantitativo | Apache-2.0 | Hugging Face (adaptador PEFT) |
| togethercomputer/Qwen3.5-4B | 4B | no disponible | Generalista | Apache-2.0 | Hugging Face |
| Qwen2.5-3B / 7B | 3B / 7B | 32K (segun version) | Generalista | Apache-2.0 | Hugging Face |
| Llama 3.2 3B | 3B | 128K | Generalista | Llama Community License | Hugging Face / Meta |

La comparativa es orientativa: no hay resultados de benchmark publicados para QuantReason-4B que permitan contrastar su rendimiento frente a los generalistas. Frente al base, la diferencia esperada es una mejora en el dominio de probabilidad y aritmetica a costa de posible perdida de generalidad, algo no cuantificado en la model card.

## Limitaciones y advertencias

- Riesgo de alucinacion y errores aritmeticos: el propio autor advierte que un modelo de 4B "todavia comete deslices aritmeticos"; las respuestas deben comprobarse.
- No es asesoramiento financiero ni sistema de trading: la model card lo excluye explicitamente, pese a incluir market-making en el entrenamiento.
- Sesgos conocidos: no documentados; el dataset se centra en problemas academicos de probabilidad, por lo que el modelo puede fallar fuera de ese dominio.
- Limitacion de contexto: 2048 tokens de longitud maxima de entrenamiento; problemas muy largos o conversaciones multi-turno extensas pueden degradar el rendimiento.
- Idiomas: no declarados; no hay garantia de calidad fuera del idioma de entrenamiento (presumiblemente ingles).
- Licencia: Apache-2.0 permite uso comercial, pero el adaptador depende del base togethercomputer/Qwen3.5-4B, cuyos terminos deben respetarse igualmente.
- Evaluacion incompleta: sin cifras de benchmark publicadas, no hay evidencia cuantitativa de mejora sobre el base.
- Madurez: 23 descargas y 0 likes en el momento de la consulta; proyecto de competicion, sin soporte ni mantenimiento documentado.

## Enlaces

- Hugging Face: https://huggingface.co/amanrane/QuantReason-4B
- Modelo base: https://huggingface.co/togethercomputer/Qwen3.5-4B
