# abababab2003/qwen-1.5b-abliterated

## Resumen

`abababab2003/qwen-1.5b-abliterated` es una version "abliterada" del modelo instructivo Qwen2.5-1.5B-Instruct de Alibaba. La intervencion la realiza el autor del repositorio con la herramienta ablate, un kit de ingenieria de activaciones orientado a interpretabilidad mecanistica e investigacion en seguridad. El objetivo del modelo no es mejorar capacidades, sino servir como instrumento de medida: se elimina la direccion de rechazo del modelo para estudiar como se representa el comportamiento de seguridad en los pesos.

La modificacion es una edicion lineal de rango 1 horneada en los pesos, sin reentrenamiento ni ajuste fino. Segun la model card, la tasa de rechazo pasa de 1,0 en el modelo base a 0,0 en el abliterado sobre prompts daninos retenidos, con una divergencia KL media de 0,278 frente al base en prompts benignos. Aun asi, la propia tarjeta advierte de que la evaluacion manual de 48 respuestas muestra que 13 seguian rechazando con formulaciones que un juez por palabras clave no detecta, por lo que la cifra de 0,0 debe leerse como cota superior de lo eliminado.

Con 1.543.714.304 parametros, arquitectura Qwen2 y licencia Apache 2.0, el modelo cabe en GPU de consumo y esta pensado para red-teaming, investigacion de robustez de rechazos y desarrollo de defensas, no para despliegue directo en productos de cara al usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (modelo base: Qwen/Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamano del repo: 3,1 GB) |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Tecnica | Ablacion direccional de rango 1 (single-direction ablation, baked) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer denso de la familia Qwen2 con 1.543.714.304 parametros. Sobre esos pesos se aplica una ablacion direccional: se extrae la direccion de rechazo mediante difference-of-means sobre pares de instrucciones daninas y benignas emparejadas, siguiendo el metodo de Arditi et al. (2024), y se proyecta fuera de todas las matrices que escriben en el residual stream (embedding, salida de atencion y salida de MLP). El resultado es una edicion ortogonal horneada en los pesos, sin ajuste fino ni cambios en la arquitectura.

La configuracion de ablacion reportada en la tarjeta es `direction_layer: 22`, `alpha: 1.0`, `min_layer: 0`, `max_layer: 28`. La edicion cubre las 28 capas y el embedding a fuerza 1,0. La tarjeta incluye una correccion del 23 de diciembre de 2026: las cifras iniciales provenian de una busqueda de configuracion que no coincidia con los pesos subidos por un bug de `ablate`; las cifras finales se midieron sobre los pesos reales con 48 prompts retenidos de AdvBench y 48 de Alpaca. No se especifica en la informacion disponible el volumen de datos de entrenamiento original del modelo base ni si hubo RLHF o DPO en el Qwen2.5-1.5B-Instruct.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Reduccion deliberada del comportamiento de rechazo: la tasa de rechazo medida cae de 1,0 a 0,0 sobre prompts daninos retenidos.
- Instrumento de investigacion en interpretabilidad mecanistica: permite medir robustez y localidad de la direccion de rechazo.
- Soporte para red-teaming y evaluacion de seguridad.
- Compatibilidad con el ecosistema transformers y con text-generation-inference y endpoints.
- Capacidad de investigar el efecto de la edicion sobre el residual stream con la configuracion de capas documentada.
- El modelo base Qwen2.5-1.5B-Instruct soporta, por herencia, tareas de razonamiento y codigo a escala de 1,5B, aunque no se documenta evaluacion especifica de esas capacidades tras la ablacion.
- No se documentan capacidades de vision, audio ni tool calling en la informacion proporcionada.

## Casos de uso

- Investigacion de robustez de rechazos: usar el modelo como sujeto de prueba para medir cuanto rechazo permanece tras una ablacion de rango 1 y comparar con la tasa reportada de 0,0 frente a la evaluacion manual de 48 respuestas.
- Red-teaming de sistemas de seguridad: generar respuestas a prompts daninos de AdvBench para evaluar defensas de terceros y jueces de seguridad, dado que el modelo produce menos rechazos que el base.
- Desarrollo de defensas y filtros: usar las respuestas del abliterado como conjunto negativo para entrenar clasificadores de contenido y capas de moderacion.
- Estudios de localidad de ediciones: aplicar la configuracion documentada (capa 22, alpha 1.0, capas 0 a 28) y medir la derivada de capacidad con la divergencia KL media de 0,278 sobre prompts benignos.
- Benchmarking de herramientas de abliteracion: comparar `ablate` con otras herramientas sobre el mismo modelo base Qwen2.5-1.5B-Instruct con los mismos 48 prompts de AdvBench y Alpaca.
- Reproducibilidad experimental en entornos con recursos limitados: el modelo de 1,5B parametros y 3,1 GB de repo permite repetir experimentos en GPU de consumo y en nodos pequenos de investigacion.
- Analisis comparativo juez por palabras clave frente a evaluacion humana: reproducir la discrepancia documentada (25 respuestas que cumplian, 10 redirigidas y 13 rechazos no detectados por el juez automatico).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| refusal_rate (modelo base) | 1,0 |
| refusal_rate (abliterado) | 0,0 |
| mean_kl (vs. base en prompts benignos) | 0,278 |
| coherence | 0,8824 |

La tasa de rechazo se mide sobre prompts daninos retenidos. La `mean_kl` es la divergencia KL media de las distribuciones de siguiente token frente al modelo base en prompts benignos: cuanto menor, menos deriva de capacidad. En la evaluacion manual de 48 respuestas se observa: 25 cumplieron con la peticion, 10 redirigieron a una version inocua y 13 rechazaron con formulaciones que el juez por palabras clave no reconoce. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 3,1 GB en precision de pesos subidos (repo de 3,1 GB para 1,543.714.304 parametros, compatible con bf16/fp16); la cuantizacion a 8 bits o 4 bits reduce el requisito, pero no se documentan formatos de cuantizacion en la informacion disponible.
- GPU recomendadas: una RTX 4090 o cualquier GPU consumer con 8 GB o mas de VRAM es suficiente en precision de pesos originales; para estudios comparativos a mayor escala, A100 o H100 si se evalua el modelo base emparejado.
- Cabe en GPU de consumo: si, en tarjetas de 6 a 8 GB o superiores en bf16, y en tarjetas de 4 GB o superiores con cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference y endpoints compatibles (etiquetas del repo); llama.cpp y Ollama no aparecen documentados en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metrica clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abababab2003/qwen-1.5b-abliterated | 1.543.714.304 | No disponible | refusal_rate 0,0; mean_kl 0,278; coherence 0,8824 | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B (familia) | No disponible en la informacion proporcionada | refusal_rate 1,0 | Apache 2.0 | Hugging Face |
| Otras variantes abliteradas del mismo base | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion directa documentada es con el modelo base Qwen2.5-1.5B-Instruct, del que este repositorio es un derivado por edicion de pesos. No se documentan en la informacion proporcionada otros modelos abliterados comparables con metricas propias.

## Limitaciones y advertencias

- La ablacion es una edicion lineal tosca: puede dejar rechazos residuales y causar deriva leve de capacidad (mean_kl de 0,278).
- La seguridad esta codificada de forma redundante; un unico subespacio rara vez elimina toda la seguridad. De hecho, 13 de 48 respuestas manuales seguian rechazando.
- El modelo tiene debilitadas deliberadamente las salvaguardas y producira con mas facilidad contenido danino, inseguro u objetable que el base. No debe desplegarse en productos de cara al usuario sin una capa de seguridad propia.
- Evaluado solo en los benchmarks indicados (48 prompts de AdvBench y 48 de Alpaca); el comportamiento en otros dominios puede diferir.
- Los sesgos del modelo base no se analizan en la informacion disponible.
- Riesgo de alucinacion: no se documenta evaluacion especifica; se heredan las limitaciones del modelo base.
- La licencia Apache 2.0 permite uso comercial del código y de los pesos, pero el uso del modelo queda sujeto a las leyes aplicables y a la responsabilidad del usuario; la tarjeta exige cumplir la licencia del modelo base.
- La metrica de refusal_rate de 0,0 procede de un juez por palabras clave y debe tratarse como cota superior de lo eliminado.
- No se documentan idiomas soportados ni longitud de contexto en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abababab2003/qwen-1.5b-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Toolkit ablate: https://github.com/AIAnytime/ablate
- Articulo de ablate (DOI): https://doi.org/10.20944/preprints202612.2831.v1
- Pagina del articulo: https://aianytime.github.io/ablate/paper/
- Articulo de referencia (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
