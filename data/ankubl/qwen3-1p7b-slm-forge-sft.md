# AnkuBL/qwen3-1p7b-slm-forge-sft

## Resumen

`qwen3-1p7b-slm-forge-sft` es un ajuste fino supervisado del modelo Qwen3-1.7B de Alibaba, publicado por el usuario independiente AnkuBL. El modelo aplica una receta de entrenamiento tipo STaR (Self-Taught Reasoner) con rejection sampling sobre trazas de razonamiento matematico autogeneradas y verificadas por correccion, combinadas con datos de chat general y codigo. El objetivo declarado no es superar al modelo base en capacidad bruta, sino demostrar que un ajuste fino cuidadosamente disenado puede anadir capacidad de seguimiento de instrucciones sin provocar el olvido catastrofico que produce un SFT ingenuo sobre los mismos datos.

La relevancia del artefacto es metodologica: el autor documenta que un SFT estandar sobre el mismo conjunto de datos degradaba la validacion matematica del modelo base del 88% al 72% (p=0.0005), mientras que la receta con rejection sampling y learning rate bajo elimino ese olvido. Ademas, se entrenaron y midieron DPO y GRPO, descartandose ambos por no aportar mejoras significativas en MATH. El resultado es un modelo de 1.720.574.976 parametros (aproximadamente 1,7 mil millones), con pesos completos en fp16 tras fusionar los adaptadores LoRA, licencia Apache 2.0 y un tamano de repositorio de 3,5 GB.

El modelo esta pensado para experimentacion en entornos con recursos limitados: todo el entrenamiento se realizo en una unica GPU NVIDIA T4 de 15 GB. No debe interpretarse como un modelo de produccion, sino como una pieza de investigacion reproducible sobre recetas de ajuste fino eficientes en coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en fp16; compatible con cuantizacion posterior via herramientas estandar) |
| Idiomas soportados | no disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp16, adaptadores LoRA fusionados) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only denso de la familia Qwen3. Sobre esa base se aplico un ajuste fino supervisado con adaptadores LoRA de rango 64 sobre todas las capas lineales, learning rate de 2e-5, una sola epoca, longitud de secuencia de 1536 tokens, autocast en fp16 con pesos maestros en fp32, muestreo agrupado por longitud y kernels de Liger. Los adaptadores se fusionaron posteriormente en pesos completos fp16.

El conjunto de entrenamiento combina 800 trazas de razonamiento de GSM8K generadas por el propio modelo, filtradas por correccion, seleccionadas por longitud mediana y con fallback canonico para los problemas no resueltos, mezcladas con datos de chat general (smoltalk) y datos de codigo. La innovacion principal es la aplicacion de rejection sampling estilo STaR para garantizar la calidad de las trazas antes del SFT, junto con una seleccion empirica de la etapa de alineamiento: se entrenaron y midieron DPO y GRPO, y ambos se descartaron por resultados neutros o negativos en MATH. Todo el proceso se ejecuto en una unica T4 de 15 GB mediante el motor de entrenamiento configurable slm-forge.

## Capacidades

- Generacion de texto y razonamiento matematico de varios pasos, con trazas mas concisas que el modelo base (427 tokens de media en MATH-500 frente a 468).
- Resolucion de problemas aritmeticos de nivel escolar (GSM8K) y matematicas de competicion (MATH-500) con rendimiento equivalente al modelo base.
- Seguimiento de instrucciones conversacionales, adquirido mediante la mezcla con smoltalk.
- Generacion de codigo basica, gracias a la inclusion de datos de codigo en el entrenamiento.
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente; el modelo hereda las capacidades del base Qwen3-1.7B.
- Capacidades multilingues: no evaluadas ni documentadas.
- Modo thinking: no documentado en la informacion proporcionada.

## Casos de uso

- Investigacion sobre recetas de ajuste fino: el modelo sirve como referencia reproducible para estudiar el olvido catastrofico y el efecto del rejection sampling en modelos pequenos, ya que el autor publica las mediciones crudas y las comparaciones estadisticas.
- Experimentacion academica con presupuesto limitado: al haberse entrenado en una unica T4, puede replicarse o adaptarse en entornos universitarios o de laboratorio sin acceso a clusters.
- Tutoria matematica de nivel escolar: el modelo resuelve problemas GSM8K con trazas de razonamiento concisas, adecuado para generar explicaciones paso a paso en herramientas educativas.
- Generacion de datos sinteticos de razonamiento: sus trazas verificadas y filtradas por correccion pueden usarse como semilla para destilar conocimiento en modelos aun mas pequenos.
- Prototipado de asistentes conversacionales: la mezcla con smoltalk le aporta capacidad de dialogo multi-turno suficiente para demos y pruebas de concepto en local.
- Evaluacion comparativa de tecnicas de alineamiento: util como artefacto de control en estudios que comparen SFT, DPO y GRPO sobre el mismo modelo base.
- Despliegue en hardware de consumo para pruebas: con 1,7 mil millones de parametros, cabe en GPUs consumer para inferencia cuantizada, lo que facilita la validacion rapida de pipelines.

## Benchmarks y rendimiento

Resultados medidos por el autor con decodificacion greedy y vLLM:

| Benchmark | Qwen3-1.7B base | Este modelo | Veredicto |
|---|---:|---:|---|
| GSM8K test completo (1319) | 81,0% | 81,8% | Sin diferencia significativa (McNemar p=0,47) |
| MATH-500 | 57,4% | 58,2% | Sin diferencia significativa (p=0,72) |
| Tokens de salida medios (MATH-500) | 468 | 427 | Mas conciso, menos truncamientos |

El autor reporta ademas que un SFT ingenuo sobre los mismos datos degradaba la validacion del 88% al 72% (p=0,0005), mientras que la receta con rejection sampling y learning rate bajo elimino ese olvido. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB segun longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 1 GB para pesos.
- GPU recomendadas: NVIDIA T4 (validada por el autor para entrenamiento), RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, A100 y H100 para mayor throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 6 GB o mas en fp16, y en GPUs de 4 GB con cuantizacion.
- Opciones de despliegue: vLLM (usado por el autor para las mediciones), transformers con `AutoModelForCausalLM`, llama.cpp y Ollama tras conversion a GGUF, TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MATH-500 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| qwen3-1p7b-slm-forge-sft | 1,72B | no disponible | 81,8% | 58,2% | Apache 2.0 | Hugging Face |
| Qwen3-1.7B (base) | 1,72B | no disponible | 81,0% | 57,4% | Apache 2.0 | Hugging Face |
| Alternativas de ~1-2B con foco matematico | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos medidos es contra el modelo base, que es el punto de referencia directo. No se dispone de mediciones de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Adaptacion de mejor esfuerzo en una T4, no un entrenamiento a escala de produccion; el autor lo declara explicitamente.
- Sin evaluacion amplia de seguridad, multilingue ni codigo a gran escala.
- Benchmarks limitados a GSM8K y MATH; no hay datos de MMLU, HumanEval ni tareas de agente.
- Riesgo de alucinacion inherente a un modelo de 1,7 mil millones de parametros, especialmente fuera del dominio matematico.
- Idiomas soportados no documentados; el comportamiento fuera del ingles no esta validado.
- Longitud de contexto no especificada en la model card, aunque se hereda de Qwen3-1.7B.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluaciones de seguridad desaconseja su despliegue directo en produccion sin auditoria previa.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnkuBL/qwen3-1p7b-slm-forge-sft
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio del motor de entrenamiento slm-forge: https://github.com/ (enlace incompleto en la model card)
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset MATH-lighteval: https://huggingface.co/datasets/DigitalLearningGmbH/MATH-lighteval
