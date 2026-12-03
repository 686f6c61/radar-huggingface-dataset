# Maxenith/MAX-9B-Q4_K_M

## Resumen

MAX-9B es un modelo de lenguaje de 8.953.803.264 parametros (aproximadamente 9B) especializado en razonamiento y matematicas, desarrollado por Maxenith. Se trata de un fine-tuning del modelo base Qwen/Qwen3.5-9B entrenado sobre datos de razonamiento de Open Thoughts. El modelo que nos ocupa en esta ficha es la version cuantizada Q4_K_M en formato GGUF, publicada bajo el identificador Maxenith/MAX-9B-Q4_K_M.

La propuesta de valor del modelo es la eficiencia en la generacion de cadenas de razonamiento: segun la model card, alcanza una precision del 94,3% en el conjunto de test completo de GSM8K (1.319 preguntas) frente al 89,1% de su modelo base, generando aproximadamente un 54% menos de tokens (982 frente a 2.141 de media). Esta reduccion en la longitud del razonamiento tiene implicaciones directas en coste de inferencia y latencia.

El modelo esta etiquetado para generacion de texto con capacidades de razonamiento y matematicas, y es compatible con endpoints. La licencia declarada en la model card es Apache 2.0, aunque el campo de licencia del repositorio de Hugging Face figura como no disponible. Es relevante ahora porque combina un tamano contenido (9B) con un rendimiento en matematicas competitivo y un formato cuantizado listo para despliegue en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen3.5-9B); detalles especificos no disponibles |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (esta version); version base FP16/BF16 en Maxenith/MAX-9B |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (segun model card); campo de licencia del repo: no disponible |
| Formato de pesos | GGUF (esta version); safetensors en la version base |

## Arquitectura y entrenamiento

MAX-9B es un fine-tuning supervisado del modelo Qwen/Qwen3.5-9B, un transformer decoder-only de aproximadamente 9B parametros. No se detalla en la informacion disponible la composicion exacta de la arquitectura interna (numero de capas, dimension oculta, atencion, etc.), mas alla de que hereda la estructura del modelo base.

El entrenamiento se realizo sobre datos de razonamiento de Open Thoughts. Segun la auditoria de contaminacion incluida en la model card, las fuentes de fine-tuning declaradas son OpenR1-Math-220k (93.733 registros), Mixture-of-Thoughts (349.317 registros) y OpenThoughts-114k (113.957 registros), sumando 557.007 registros escaneados. El autor indica que se seleccionaron 5.000 muestras de cada fuente, aunque la auditoria escaneo los repositorios completos y no necesariamente la seleccion exacta. No se menciona el uso de RLHF o DPO en la informacion disponible. La innovacion destacable es el aumento de precision en GSM8K con una reduccion del 54% en tokens generados, lo que sugiere un ajuste orientado a razonamientos mas concisos.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento matematico con modo de pensamiento (thinking mode) activable mediante `enable_thinking=True` en la plantilla de chat.
- Resolucion de problemas de aritmetica de varios pasos (GSM8K) y matematicas de competicion (MATH-500).
- Razonamiento paso a paso con cadenas de pensamiento acotadas en longitud.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de plantilla de chat mediante `apply_chat_template`.
- No se dispone de informacion sobre tool calling, function calling, capacidades de agente, vision, audio ni soporte multilingue explicito en la informacion proporcionada.

## Casos de uso

- Tutoria matematica automatizada: el modelo puede resolver problemas aritmeticos paso a paso con alta precision (94,3% en GSM8K) y razonamientos concisos, adecuado para asistentes educativos que necesitan respuestas rapidas y verificables.
- Generacion de soluciones en pipelines de evaluacion: util como modelo de referencia para resolver problemas de matematicas en entornos de benchmark o validacion, con salidas acotadas que reducen coste de tokens.
- Despliegue en hardware de consumo: la version Q4_K_M (5,7 GB) permite ejecutar el modelo en GPUs consumer, habilitando prototipado local de asistentes de razonamiento sin infraestructura cloud.
- Razonamiento dentro de aplicaciones de analisis: para tareas que requieren descomposicion logica de problemas (calculo de costes, proporciones, problemas de varios pasos) con cadenas de pensamiento mas cortas que el modelo base.
- Fine-tuning posterior o destilacion: al estar disponible en GGUF y en FP16/BF16, sirve como base para experimentos de cuantizacion adicional o adaptacion a dominios especificos.
- Integracion en entornos compatibles con endpoints: por su etiqueta endpoints_compatible, puede desplegarse detras de APIs de inferencia estandar para servir consultas de razonamiento.
- Evaluacion comparativa de eficiencia: util para investigadores que estudian el trade-off entre precision y longitud de razonamiento en modelos pequenos.

## Benchmarks y rendimiento

Resultados publicados en la model card. GSM8K sobre el conjunto de test completo (1.319 preguntas), modo thinking, decodificacion greedy, bf16:

| Modelo | Precision GSM8K | Margen 95% | Tokens generados (media) | Razonamientos inacabados |
|---|---|---|---|---|
| MAX-9B | 94,3% | ±1,2 | 982 | 34 |
| Qwen3.5-9B (base) | 89,1% | ±1,7 | 2.141 | 88 |

En las 1.215 preguntas donde ambos modelos completaron el razonamiento: MAX-9B 98,0% frente a base 95,9%.

MATH-500 (500 problemas), modo thinking, greedy, bf16, ejecucion unica:

| Configuracion | Precision | Razonamientos inacabados |
|---|---|---|
| Limite 10.000 tokens | 435/500 = 87,0% | 55 |
| Reintento de inacabados con 16.000 tokens | 461/500 = 92,2% (±2,4) | 27 |

Desglose por nivel en MATH-500: nivel 1 97,7% (42/43), nivel 2 98,9% (89/90), nivel 3 93,3% (98/105), nivel 4 91,4% (117/128), nivel 5 85,8% (115/134). Tokens generados medios en la primera ejecucion: 3.126. No se ejecuto comparacion con el modelo base en MATH-500 bajo las mismas condiciones.

## Requisitos de hardware

- VRAM estimada para inferencia: la version Q4_K_M ocupa 5,7 GB en disco, por lo que requiere aproximadamente 6-8 GB de VRAM para cargar el modelo y generar con contexto moderado.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100, H100. Cualquier GPU con 8 GB o mas de VRAM puede ejecutar la version Q4_K_M.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas de VRAM (por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante).
- Opciones de despliegue: llama.cpp y Ollama son las opciones naturales para GGUF; tambien es posible usar otros runners compatibles con GGUF. La version base (safetensors) se ejecuta con transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La reduccion de tokens generados (54% menos en GSM8K) sugiere una mejora proporcional en latencia y coste frente al modelo base en tareas de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MATH-500 | Licencia | Formato |
|---|---|---|---|---|---|---|
| MAX-9B (Q4_K_M) | ~9B | no disponible | 94,3% | 92,2% | Apache 2.0 (segun model card) | GGUF, safetensors |
| Qwen3.5-9B (base) | ~9B | no disponible | 89,1% | no disponible | no disponible | safetensors |
| Otros modelos ~9B de razonamiento | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros comparables en la informacion proporcionada. La unica comparacion directa disponible es con el modelo base Qwen3.5-9B.

## Limitaciones y advertencias

- La decodificacion greedy puede provocar bucles de repeticion en modelos de razonamiento, lo que infla el numero de respuestas inacabadas; no se han ejecutado resultados con sampling recomendado ni multiples semillas.
- Diferencias de pocos puntos en benchmarks de este tamano estan dentro del ruido estadistico (margen combinado de aproximadamente ±2,1 en GSM8K).
- No se realizo una comprobacion formal de descontaminacion contra el conjunto de test de GSM8K antes del entrenamiento; la auditoria posterior detecto solo 2 coincidencias exactas normalizadas sobre 557.007 registros escaneados, pero no cubre el preentrenamiento del modelo base, parafrasis semanticas ni near-duplicates.
- En MATH-500 no se ejecuto comparacion con el modelo base bajo las mismas condiciones, y no se realizo comprobacion de descontaminacion contra MATH-500 (Open Thoughts contiene datos de matematicas).
- 27 preguntas de MATH-500 quedaron inacabadas incluso con limite de 16.000 tokens.
- La auditoria de contaminacion no audito de forma independiente el "Identity Adapter v5".
- No hay informacion sobre sesgos conocidos, idiomas soportados ni restricciones especificas de licencia mas alla de la declaracion Apache 2.0 en la model card.
- El campo de licencia del repositorio de Hugging Face figura como no disponible, lo que genera ambiguedad frente a la declaracion Apache 2.0 de la model card; conviene verificar antes de uso comercial.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face (Q4_K_M): https://huggingface.co/Maxenith/MAX-9B-Q4_K_M
- Version base FP16/BF16: https://huggingface.co/Maxenith/MAX-9B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Script de reproduccion GSM8K: gsm8k_full_final.py (referenciado en la model card)
- Resultados GSM8K: results_MAX-9B.json y results_Original.json (referenciados en la model card)
- Resultados MATH-500: evals/math500_max9b.json y evals/math500_rerun16k.json (referenciados en la model card)
- Dataset GSM8K: openai/gsm8k
- Dataset MATH-500: HuggingFaceH4/MATH-500
