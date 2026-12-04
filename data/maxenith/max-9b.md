# Maxenith/MAX-9B

## Resumen
MAX-9B es un modelo de lenguaje de 8.953.803.264 parametros (aproximadamente 9B), desarrollado por Maxenith como un fine-tuning de Qwen/Qwen3.5-9B. Esta especializado en razonamiento y matematicas, entrenado sobre datos de razonamiento de Open Thoughts. Su propuesta principal es mantener o mejorar la precision del modelo base reduciendo de forma significativa el numero de tokens generados, lo que se traduce en menor latencia y menor coste de inferencia en tareas de razonamiento.

El modelo se distribuye en formato safetensors para la libreria transformers, con variantes adicionales publicadas por el autor en AWQ de 4 bits y GGUF Q4_K_M. Segun la model card, en GSM8K completo alcanza un 94,3% de precision frente al 89,1% del modelo base, generando aproximadamente un 54% menos de tokens (982 frente a 2.141 de media). En MATH-500 reporta un 92,2% tras reejecutar las preguntas con razonamiento inacabado a 16.000 tokens.

Es relevante ahora porque combina un tamano contenido (9B) con modo de razonamiento explicito y un perfil de eficiencia orientado a produccion, lo que lo hace candidato para despliegues en una sola GPU y para pipelines donde el coste por token generado importa. La informacion disponible sobre licencia, idiomas y arquitectura interna es limitada y se detalla a continuacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-9B, tag `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos originales); AWQ 4 bits (Maxenith/MAX-9B-AWQ); GGUF Q4_K_M (Maxenith/MAX-9B-Q4_K_M) |
| Idiomas soportados | no disponible |
| Licencia | Apache License 2.0 (segun la model card); el campo de licencia del repo figura como no disponible |
| Formato de pesos | safetensors (transformers); AWQ; GGUF |

## Arquitectura y entrenamiento
MAX-9B es un fine-tuning supervisado de Qwen/Qwen3.5-9B, un transformer decoder-only de aproximadamente 9B parametros. El autor no documenta cambios estructurales en la arquitectura base, por lo que se asume que conserva la del modelo original, incluyendo el modo de razonamiento con etiquetas think que se activa mediante `enable_thinking=True` en la plantilla de chat.

El entrenamiento se realizo sobre datos de razonamiento de Open Thoughts. La auditoria de contaminacion incluida en la model card declara tres repositorios fuente: OpenR1-Math-220k (93.733 registros escaneados, 1 coincidencia), Mixture-of-Thoughts (349.317 registros, 1 coincidencia) y OpenThoughts-114k (113.957 registros, 0 coincidencias), con 557.007 registros totales escaneados y 2 coincidencias exactas de texto normalizado frente a GSM8K y MATH-500. El autor indica que se seleccionaron 5.000 muestras de cada fuente y que no se uso GSM8K de forma intencional, aunque no se realizo una verificacion formal de descontaminacion completa ni se audito la identidad del adaptador v5. No se documenta el uso de RLHF o DPO, ni el volumen total de tokens de entrenamiento.

## Capacidades
- Generacion de texto conversacional multi-turno mediante plantilla de chat.
- Razonamiento explicito en modo thinking, con separacion entre razonamiento interno y respuesta final.
- Razonamiento matematico de varios pasos, con formato de respuesta `\boxed{}` y extraccion tras etiquetas think.
- Resolucion de problemas aritmeticos tipo GSM8K con alta precision y generacion de tokens reducida.
- Capacidad de razonamiento de nivel avanzado en MATH-500, con precision del 85,8% en nivel 5.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, aunque el modo thinking habilita cadenas de razonamiento largas.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles (el modelo es solo texto).

## Casos de uso
- Tutoria matematica automatizada: el modelo puede resolver problemas paso a paso en modo thinking y entregar la respuesta final con formato verificable, lo que facilita la correccion automatica en plataformas educativas.
- Evaluacion de razonamiento en pipelines de datos: sirve para generar cadenas de razonamiento de referencia sobre problemas matematicos y filtrar soluciones incorrectas, gracias a su precision reportada en GSM8K y MATH-500.
- Generacion de codigo con razonamiento previo: el modo thinking permite planificar la solucion antes de escribir codigo, util en asistentes de programacion que necesitan justificar decisiones.
- Atencion al cliente con razonamiento acotado: su menor numero de tokens generados (982 de media en GSM8K frente a 2.141 del base) reduce latencia y coste en conversaciones multi-turno donde se requiere explicar calculos o pasos.
- Despliegue en una sola GPU para prototipos: con la variante AWQ de 4 bits, que segun el autor usa aproximadamente un 50% menos de VRAM, cabe en GPUs de consumo alto y permite iterar sin infraestructura dedicada.
- Generacion de contenido tecnico con verificacion: en tareas donde se necesita razonamiento trazable (informes financieros, calculos de ingenieria), el modo thinking permite auditar el proceso antes de aceptar la respuesta.
- Investigacion en eficiencia de razonamiento: el modelo es util como caso de estudio de fine-tuning que reduce tokens de razonamiento manteniendo precision, comparado con su base.

## Benchmarks y rendimiento

GSM8K (test completo, 1.319 preguntas, thinking mode, greedy, bf16):

| Modelo | Precision | Margen 95% | Tokens generados medios | Razonamiento inacabado |
|---|---|---|---|---|
| MAX-9B | 94,3% | ±1,2 | 982 | 34 |
| Qwen3.5-9B (base) | 89,1% | ±1,7 | 2.141 | 88 |

En las 1.215 preguntas donde ambos modelos terminaron el razonamiento: MAX-9B 98,0% frente a base 95,9%.

MATH-500 (500 problemas, thinking mode, greedy, bf16, una pasada):

| Configuracion | Precision | Razonamiento inacabado |
|---|---|---|
| Limite 10.000 tokens | 435/500 = 87,0% | 55 |
| Reejecucion de inacabadas a 16.000 tokens | 461/500 = 92,2% (±2,4) | 27 |

Precision por nivel en MATH-500: nivel 1 97,7% (42/43), nivel 2 98,9% (89/90), nivel 3 93,3% (98/105), nivel 4 91,4% (117/128), nivel 5 85,8% (115/134). Tokens generados medios en la primera pasada: 3.126.

El autor advierte que no ejecuto una comparacion del modelo base bajo los mismos ajustes en MATH-500, que no hay verificacion de descontaminacion contra MATH-500 y que la decodificacion greedy puede provocar bucles de repeticion.

## Requisitos de hardware
- VRAM estimada en bf16: aproximadamente 18 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda 24 GB o mas. El repo ocupa 17,9 GB.
- VRAM estimada en AWQ 4 bits: segun el autor, aproximadamente un 50% menos que la version completa, es decir, en torno a 9-10 GB para pesos.
- VRAM estimada en GGUF Q4_K_M: en torno a 5-6 GB para pesos, con overhead adicional segun contexto.
- GPU recomendadas: A100 40/80 GB, H100 para mayor throughput; RTX 4090 (24 GB) para bf16 con contexto moderado; RTX 3090 (24 GB) similar.
- GPU de consumo: si cabe en RTX 4090 y 3090 en bf16; en RTX 4080 (16 GB) o 4070 Ti (12 GB) se recomienda AWQ o GGUF Q4_K_M.
- Opciones de despliegue: transformers (referencia oficial), vLLM y TGI para serving en bf16 o AWQ; llama.cpp y Ollama para GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles de forma medida; el autor reporta una reduccion de aproximadamente el 54% en tokens generados en GSM8K, lo que se traduce proporcionalmente en menor tiempo de generacion a igual hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MAX-9B | 8,95B | no disponible | 94,3% | 92,2% (16k) | Apache 2.0 (model card) | HF: safetensors, AWQ, GGUF |
| Qwen3.5-9B (base) | aproximadamente 9B | no disponible | 89,1% | no disponible bajo los mismos ajustes | no disponible | HF |
| Alternativas de razonamiento de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otros modelos de razonamiento de 7-9B (por ejemplo, variantes destiladas de modelos mayores) sin inventar cifras; la comparacion directa disponible es unicamente con el modelo base.

## Limitaciones y advertencias
- La decodificacion greedy puede provocar bucles de repeticion en modelos de razonamiento, lo que infla el numero de respuestas inacabadas; el autor no ha ejecutado aun pruebas con sampling recomendado y multiples semillas.
- Diferencias de pocos puntos en benchmarks de este tamano estan dentro del ruido; el margen combinado en GSM8K es de aproximadamente ±2,1.
- No se ha realizado una verificacion formal de descontaminacion contra GSM8K; la auditoria solo cubre coincidencias exactas normalizadas y no parafrasis ni near-duplicates.
- No se ha comparado el modelo base en MATH-500 bajo los mismos ajustes, por lo que la mejora en esa prueba no esta aislada.
- La auditoria de contaminacion no cubre los datos de preentrenamiento del modelo base ni audita de forma independiente el adaptador de identidad v5.
- Licencia: la model card declara Apache 2.0, pero el campo de licencia del repositorio figura como no disponible; conviene verificar antes de uso comercial.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- Longitud de contexto no documentada; planificar el despliegue con margen para razonamientos largos (hasta 16.000 tokens en las pruebas).
- Riesgo de alucinacion inherente a modelos de razonamiento; las respuestas matematicas deben validarse con herramientas externas en produccion.
- Capacidades de tool calling y agentes no documentadas; no asumir soporte sin pruebas propias.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Maxenith/MAX-9B
- Version AWQ 4 bits: https://huggingface.co/Maxenith/MAX-9B-AWQ
- Version GGUF Q4_K_M: https://huggingface.co/Maxenith/MAX-9B-Q4_K_M
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Script de reproduccion GSM8K: `gsm8k_full_final.py` (incluido en el repositorio)
- Resultados GSM8K: `results_MAX-9B.json` y `results_Original.json` (incluidos en el repositorio)
- Resultados MATH-500: `evals/math500_max9b.json` y `evals/math500_rerun16k.json` (incluidos en el repositorio)
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
