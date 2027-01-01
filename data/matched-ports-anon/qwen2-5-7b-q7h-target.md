# matched-ports-anon/Qwen2.5-7B-q7h-target

## Resumen

Qwen2.5-7B-q7h-target es un checkpoint de referencia publicado por el autor anónimo `matched-ports-anon` para el banco de pruebas del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". No es un modelo listo para uso en producto: se trata de un checkpoint de preentrenamiento continuado (continued pretraining) de Qwen2.5-7B sobre OpenWebMath, sin ajuste por instrucciones ni alineamiento de seguridad, liberado porque el banco de pruebas lo necesita como referencia y no está disponible en otro sitio.

El modelo parte de `Qwen/Qwen2.5-7B` (commit `d149729398750b98c0af14eb82c78cfe92750796`) y aplica 1.000 pasos de optimizador de 32k tokens cada uno (unos 33M tokens en total) sobre el corpus matemático OpenWebMath, con tasa de aprendizaje constante de 5e-5, pesos en float32 con autocast en bfloat16 y semilla 0. Esta variante corresponde al target `q7h` del benchmark: continuación "hard" en el dominio de matemáticas, publicada en precisión bfloat16 (copia redondeada de los pesos float32 de entrenamiento).

Su relevancia es metodológica: permite analizar diferencias de pesos entre ejecuciones emparejadas y puntuar métodos de portabilidad de ajuste por instrucciones entre modelos relacionados. Con 7.615.616.512 parámetros y licencia Apache 2.0, no debe confundirse con un asistente conversacional: la plantilla de chat incluida forma parte del protocolo del benchmark, no es una propiedad del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, `qwen2`) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-7B; no se especifica en la ficha) |
| Tipos de cuantizacion | No se publican pesos cuantizados; el checkpoint se distribuye en bfloat16. Compatible con cuantizacion posterior (se indica carga en vLLM y transformers 5.x, sin detallar esquemas) |
| Idiomas soportados | No disponibles (los datos de entrenamiento son mayoritariamente en ingles) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen2.5-7B) |
| Formato de pesos | safetensors fragmentados, con `config.json`, `generation_config.json`, tokenizer, `chat_template.jinja` y `SHA256SUMS` |
| Modelo base | Qwen/Qwen2.5-7B @ `d149729398750b98c0af14eb82c78cfe92750796` |
| Dataset de entrenamiento | open-web-math/open-web-math (ODC-BY 1.0) |
| Precision de publicacion | bfloat16 (copia redondeada a par de los pesos float32 de entrenamiento) |
| Tamano del repositorio | 15.2 GB |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-7B: un transformer decoder-only de la familia `qwen2` con 7.615.616.512 parámetros. El checkpoint no introduce cambios estructurales respecto al modelo base; la única modificación es el preentrenamiento continuado sobre texto matemático.

El entrenamiento consistió en predicción de siguiente token sobre texto crudo de OpenWebMath, sin datos de instrucciones: 1.000 pasos de optimizador de 32k tokens (aproximadamente 33M tokens), con secuencias empaquetadas a 1.024 tokens, tasa de aprendizaje constante de 5e-5, pesos en float32 con autocast en bfloat16 y semilla 0. Se describe como la continuación "hard" del benchmark en el dominio de matemáticas. Posteriormente, el banco de pruebas aplicó su receta de ajuste por instrucciones a este modelo para producir la referencia reentrenada `matched-ports-anon/Qwen2.5-7B-q7h-TN-100k`. No hubo RLHF, DPO ni ninguna fase de alineamiento. La versión publicada es una copia en bfloat16 obtenida mediante redondeo a par más cercano, equivalente al redondeo que aplica vLLM al cargar los pesos float32 en bfloat16; los pesos float32 originales no se han liberado.

## Capacidades

- Generacion de texto autoregresiva mediante prediccion de siguiente token, sin ajuste por instrucciones.
- Continuacion de texto de caracter tecnico y matematico, dominio del preentrenamiento continuado (OpenWebMath).
- Uso como referencia de benchmark: puntuacion de metodos de portabilidad de ajuste por instrucciones y analisis de diferencias de pesos entre ejecuciones emparejadas.
- No dispone de ajuste por instrucciones ni de alineamiento de seguridad, por lo que no sigue instrucciones de forma fiable en el sentido conversacional.
- Soporte de tool calling / function calling: no disponible (no entrenado para ello).
- Soporte de agentes y razonamiento multi-paso: no disponible (no entrenado para ello).
- Capacidades multilingues: no verificadas; los datos de entrenamiento son mayoritariamente en ingles.
- Capacidades especiales (modo think, vision, audio): no disponibles.
- Incluye `chat_template.jinja`, pero su uso es parte del protocolo del benchmark, no una capacidad del modelo.

## Casos de uso

- Referencia para evaluar metodos de portabilidad de ajuste: el modelo actúa como referencia "reentrenada" al puntuar un metodo de portado con los scorers del benchmark, gracias a que comparte receta de entrenamiento y semilla con su modelo donante.
- Analisis de diferencias de pesos entre ejecuciones emparejadas: comparar tensores de este checkpoint con los de `matched-ports-anon/Qwen2.5-7B-donor-B-100k` permite estudiar el efecto de 1.000 pasos de preentrenamiento continuado en el dominio matematico.
- Reproduccion del protocolo de evaluacion del benchmark: carga con transformers 5.x (config con `rope_parameters` y `dtype`) o vLLM 0.31.0 y evaluacion greedy en bfloat16 con lm-evaluation-harness 0.4.13, tal como se describe en la seccion "Protocol".
- Investigacion sobre olvido catastrofico y desplazamiento de dominio: permite medir perdida en texto propio tras preentrenamiento continuado en matematicas, que es la metrica usada por el propio benchmark.
- Estudio de lineas base sin ajuste: la evaluacion IFEval del modelo (17,0 % strict a nivel de prompt) sirve como punto de partida para cuantificar cuanto aporta el ajuste por instrucciones posterior.
- Base para experimentos de ajuste propio en matematicas: aunque no es su uso previsto, el checkpoint puede servir como inicializacion para investigacion academica sobre ajuste supervisado en dominios cuantitativos, siempre que se realice el ajuste y la evaluacion de seguridad oportunos.

## Benchmarks y rendimiento

Unico resultado publicado en la informacion proporcionada (puntuaciones canonicas de referencia del benchmark):

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| IFEval | Prompt-level strict, 541 prompts | 17,0 % | Greedy, respuestas recortadas, seed 0 (`reference/a40_cut`); modelo sin ajuste |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: unos 15,2 GB solo de pesos; con overhead de runtime y cache KV, aproximadamente 16-18 GB para contexto moderado.
- En cuantizacion, no se publican pesos cuantizados, pero al ser un checkpoint Qwen2 estandar se puede convertir a GGUF/AWQ/GPTQ; en 4 bits la huella de pesos rondaria los 4-5 GB (estimacion, no dato publicado).
- GPU recomendadas: A100 40/80 GB, H100, L40S o similares para evaluacion en bfloat16; tambien cabe en GPU de consumo con 24 GB (RTX 4090) en bfloat16 con margen ajustado o en cuantizacion 8/4 bits.
- Cabe en GPU de consumo NVIDIA con 24 GB o mas; en tarjetas de 16 GB solo con cuantizacion.
- Opciones de despliegue: transformers 5.x (requerido por la config con `rope_parameters` y `dtype`), vLLM (version del protocolo: 0.31.0) y lm-evaluation-harness 0.4.13 para reproduccion. Ollama, llama.cpp o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-q7h-target (este modelo) | 7,62B | No disponible en la ficha | IFEval 17,0 % (strict, greedy, sin ajuste) | Apache 2.0 | Hub, bfloat16 |
| Qwen/Qwen2.5-7B (base) | 7,62B | No disponible en la ficha | No disponible en la informacion proporcionada | Apache 2.0 | Hub |
| matched-ports-anon/Qwen2.5-7B-q7h-TN-100k | Derivado del mismo base | No disponible en la ficha | No disponible en la informacion proporcionada | No indicada en la informacion disponible | Hub (referencia reentrenada del benchmark) |
| matched-ports-anon/Qwen2.5-7B-donor-B-100k | Derivado del mismo base | No disponible en la ficha | No disponible en la informacion proporcionada | No indicada en la informacion disponible | Hub (donante del benchmark, semilla 0) |

## Limitaciones y advertencias

- Uso previsto restringido: solo como referencia de benchmark y para analisis de diferencias de pesos; el autor excluye explicitamente el uso como asistente o en cualquier producto.
- Sin ajuste por instrucciones, sin ajuste de seguridad y sin evaluacion de seguridad: puede producir texto falso, danino u ofensivo.
- La plantilla de chat incluida forma parte del protocolo del benchmark; no es una propiedad del modelo.
- Entrenamiento con una sola ejecucion (semilla 0); la calidad en su propio dominio solo se midio con la perdida en texto propio del benchmark.
- Datos de entrenamiento mayoritariamente en ingles: la calidad en otros idiomas o campos no se ha medido.
- Checkpoint en bfloat16: los pesos float32 no se publican; las diferencias respecto a ellos estan en el redondeo bfloat16.
- Riesgo de alucinacion inherente a un modelo de solo preentrenamiento; no se han realizado mediciones de tasas de alucinacion.
- Licencia Apache 2.0 heredada del base; el texto de preentrenamiento continuado (OpenWebMath) es ODC-BY 1.0 y no se redistribuye en este repositorio.
- Excluidos por el autor: usos medicos, legales o financieros, y cualquier uso prohibido por los terminos de uso aceptable del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-q7h-target
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Donante del benchmark: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-100k
- Referencia reentrenada (TN-100k): https://huggingface.co/matched-ports-anon/Qwen2.5-7B-q7h-TN-100k
- Dataset: https://huggingface.co/datasets/open-web-math/open-web-math
