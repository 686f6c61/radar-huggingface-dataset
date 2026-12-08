# BEG19/Qwen3.5-4B-TR-Math-LoRA

## Resumen

Qwen3.5-4B-TR-Math-LoRA es un ajuste fino (fine-tune) de tipo LoRA, ya fusionado en los pesos, del modelo base Qwen/Qwen3.5-4B de Alibaba Qwen. Lo desarrolla el usuario de Hugging Face BEG19 y su proposito es mejorar el rendimiento en problemas matematicos de enunciado en turco (word problems), un nicho concreto donde los modelos multilingues genericos suelen degradarse respecto a su rendimiento en ingles. El modelo conserva la arquitectura original del base (transformer multimodal de tipo image-text-to-text con 4.659.865.088 parametros totales) pero solo se emplea el submodelo de texto.

La relevancia practica esta en la mejora medida: sobre el conjunto de test GSM8K-TR v0.2 (1.316 preguntas), la precision pasa del 77,7 % del base al 84,1 % del ajuste, es decir +6,5 puntos con un intervalo de confianza del 95 % de +4,3 a +8,6 y un McNemar exacto con p = 4,6·10⁻⁹. El autor documenta que la mejora proviene del razonamiento aritmetico y no de un cambio de formato, ya que en 136 de las 148 preguntas corregidas el base ya escribia la respuesta en el formato esperado pero con el numero equivocado.

Se distribuye bajo licencia Apache-2.0, con pesos en safetensors en bf16, y esta pensado exclusivamente para inferencia en modo no-thinking. Es un fine-tune de comunidad, no un modelo oficial de Qwen, y su uso esta orientado a un unico idioma (turco) y una unica tarea (resolucion de problemas matematicos verbales).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) del base Qwen3.5-4B; el fine-tune solo afecta a las capas de texto |
| Parametros totales | 4.659.865.088 (4,66 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 en el repo principal; version GGUF de 8 bits publicada aparte |
| Idiomas soportados | turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16); GGUF en repositorio separado |
| Tamano del repositorio | 9,3 GB |
| Modelo base | Qwen/Qwen3.5-4B |
| Tipo de ajuste | LoRA fusionado en los pesos (W' = W + λ·(α/r)·B·A, λ = 1,0, α/r = 64/32) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen3.5-4B, un transformer multimodal que incluye un codificador de imagen y capas MTP (multi-token prediction). El ajuste fino solo modifica las capas de texto: el codificador de imagen y la capa MTP permanecen identicos al base, y el autor indica que `AutoModelForCausalLM` carga unicamente el modelo de texto, dejando el codificador de imagen en disco sin usar. Los ficheros `config.json`, el tokenizer y la plantilla de chat no se han modificado respecto al base.

El entrenamiento emplea 5.457 pares pregunta-solucion publicados en el dataset BEG19/GSM8K-TR-Math-SFT (licencia MIT). Las preguntas provienen del split de train de malhajar/gsm8k-tr (MIT) y las soluciones las genero Qwen/Qwen3.5-9B en modo greedy con la misma instruccion de formato, conservandose unicamente aquellas cuya respuesta final coincidia con la respuesta gold. El ajuste es un LoRA con rango 32 y alpha 64, fusionado con escala λ = 1,0; ese valor de λ se selecciono exclusivamente sobre el conjunto de desarrollo (precision en dev: base 68,0 %, λ = 0,5 76,3 %, λ = 1,0 77,7 %). El conjunto de test solo se uso dos veces, para evaluar el base y el modelo final.

La innovacion tecnica destacable no esta en la arquitectura sino en la metodologia de evaluacion: comparacion pareada base vs. fine-tune en la misma sesion, misma GPU (A100-40GB), mismo vLLM (0.34.0), mismos tokens de prompt, decodificacion greedy y limite de 8.192 tokens nuevos, con test de McNemar exacto y analisis del peor caso (contando como correctas todas las respuestas truncadas del base, la ganancia sigue siendo de +4,3 puntos, p = 1,3·10⁻⁴).

## Capacidades

- Generacion de texto y razonamiento paso a paso orientado a problemas matematicos de enunciado en turco.
- Resolucion de aritmetica de varios pasos con formato de respuesta forzado en `\boxed{}`.
- Generacion de cadenas de razonamiento ("paso a paso") en turco, con una longitud media de 444 tokens por respuesta.
- Capacidad multilingue limitada al turco en la practica; el base soporta mas idiomas, pero el ajuste esta especializado y solo declara `tr`.
- Soporte de tool calling / function calling: no documentado en la informacion disponible para este fine-tune.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo esta entrenado para una unica pregunta-respuesta con instruccion fija.
- Capacidades especiales: el base es multimodal (image-text-to-text), pero el fine-tune no entrena ni evalua el codificador de imagen y el autor recomienda cargar solo el modelo de texto.
- Modo thinking: debe desactivarse siempre (`enable_thinking=False`); el modelo esta entrenado y evaluado en modo no-thinking.

## Casos de uso

- Tutoria de matematicas en turco para educacion primaria y secundaria: el modelo resuelve problemas verbales de varios pasos y muestra el razonamiento, adecuado porque su entrenamiento se hizo sobre exactamente ese tipo de enunciados (GSM8K-TR) y con formato de respuesta verificable.
- Correccion automatica de ejercicios: al forzar la respuesta final dentro de `\boxed{}`, un script puede extraer el resultado con una expresion regular y compararlo con la solucion gold, lo que simplifica la integracion en plataformas de evaluacion.
- Generacion de soluciones de referencia para bancos de ejercicios: con 84,1 % de precision en GSM8K-TR v0.2, sirve para producir borradores de solucion que un docente revisa, reduciendo el coste de crear material didactico en turco.
- Asistente de resolucion de problemas en aplicaciones moviles: existe una version GGUF de 8 bits pensada para llama.cpp y para ejecucion en telefono, lo que permite desplegar el modelo en dispositivos sin GPU dedicada.
- Servicio de inferencia a bajo coste: con 4,66 mil millones de parametros cabe en una sola GPU de consumo o en una A100 compartida; el autor documenta despliegue con vLLM (`vllm serve ... --language-model-only`) y decodificacion greedy a temperature 0.
- Evaluacion comparativa de tecnicas de ajuste: el repositorio incluye `results.json`, `merge_info.json` y `SHA256SUMS`, lo que lo convierte en un caso reproducible para estudiar el impacto de LoRA fusionado con escala λ sobre un modelo base concreto.
- Procesamiento por lotes de examenes de matematicas en turco: la ventana de generacion recomendada es de al menos 2.048 tokens nuevos y las respuestas son cortas (444 tokens de media), lo que permite un throughput alto en modo batch con vLLM.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre GSM8K-TR v0.2 (test, 1.316 preguntas), decodificacion greedy, respuesta final en `\boxed{}`, misma sesion y mismo hardware para ambos modelos:

| Modelo | Precision | IC 95 % | Respuestas truncadas | Sin `\boxed{}` | Respuesta en turco | Longitud media |
|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B (base) | 77,7 % | 75,3 – 79,9 | 2,1 % | 2,2 % | 100 % | 475 tokens |
| Qwen3.5-4B-TR-Math-LoRA | 84,1 % | 82,1 – 86,0 | 0,6 % | 0,6 % | 100 % | 444 tokens |

Diferencia: +6,5 puntos (IC 95 % +4,3 a +8,6). El modelo corrige 148 preguntas y rompe 63 (McNemar exacto p = 4,6·10⁻⁹). En el peor caso, contando como correctas todas las respuestas truncadas del base, la ganancia se mantiene en +4,3 puntos (p = 1,3·10⁻⁴). En 136 de las 148 preguntas corregidas, el base ya habia escrito la respuesta en el formato `\boxed{}` pero con un numero incorrecto, lo que indica que la mejora es de calculo y no de formato. Precision en el conjunto de desarrollo: base 68,0 %, λ = 0,5 76,3 %, λ = 1,0 77,7 %.

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K en ingles, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB de pesos mas overhead de activaciones y cache KV; en la practica se recomienda una GPU con 16 GB o mas.
- VRAM estimada con la version GGUF de 8 bits: alrededor de 5 GB de pesos, apta para equipos con 8 GB de VRAM o para ejecucion en CPU/telefono mediante llama.cpp.
- GPU recomendadas: A100-40GB es la que uso el autor para la evaluacion (vLLM 0.34.0); tambien es viable en RTX 4090 (24 GB) y en GPUs de 16 GB como RTX 4080 o A4000 en bf16.
- Cabe en GPU de consumo: si, tanto en bf16 en tarjetas de 16-24 GB como en la version de 8 bits en equipos mas modestos.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), vLLM (`vllm serve ... --language-model-only`) y llama.cpp mediante el repositorio GGUF de 8 bits. Ollama y TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles de forma explicita; el autor solo documenta que la evaluacion se hizo con vLLM en una A100-40GB con limite de 8.192 tokens nuevos y respuestas de 444 tokens de media.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K-TR v0.2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-TR-Math-LoRA | 4,66 mil millones | no disponible | 84,1 % | Apache-2.0 | Hugging Face, safetensors + GGUF 8 bits |
| Qwen/Qwen3.5-4B (base) | 4,66 mil millones | no disponible | 77,7 % | Apache-2.0 | Hugging Face, safetensors |
| Qwen/Qwen3.5-9B | no disponible | no disponible | no disponible (uso como generador de datos) | Apache-2.0 | Hugging Face |

La comparacion directa solo es posible contra el modelo base, ya que el autor no publica resultados frente a otros fine-tunes de matematicas en turco. El modelo de 9B se menciona unicamente como generador de las soluciones del dataset de entrenamiento, no como referencia de rendimiento.

## Limitaciones y advertencias

- Es un fine-tune de comunidad, no un modelo oficial de Qwen; el autor lo indica explicitamente y no hay garantia de soporte ni de mantenimiento.
- Solo declara soporte de turco; el rendimiento en otros idiomas no esta documentado y probablemente se degrade respecto al base.
- Uso restringido a modo no-thinking: si no se pasa `enable_thinking=False`, la plantilla de chat del base activa el modo thinking y el modelo no rinde como en la evaluacion.
- El prompt debe seguir el formato exacto de entrenamiento (una unica pregunta de usuario, sin mensaje de sistema, seguida de la instruccion de resolver paso a paso y escribir el resultado en `\boxed{}`); desviarse de ese formato puede reducir la precision.
- Riesgo de alucinacion en enunciados fuera de la distribucion de GSM8K-TR (problemas de mayor dificultad, dominios no aritmeticos o contextos largos).
- El codificador de imagen del base no se ha entrenado ni evaluado; no debe asumirse capacidad de vision en este fine-tune.
- La metrica de 84,1 % es una cifra declarada por el autor con `verified: false` en el model-index; no ha sido replicada de forma independiente.
- La longitud de contexto no se documenta en la informacion disponible, lo que impide planificar su uso con prompts largos.
- Aunque la licencia es Apache-2.0, conviene revisar la licencia del dataset de entrenamiento (MIT) y del base antes de un uso comercial a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BEG19/Qwen3.5-4B-TR-Math-LoRA
- Version GGUF de 8 bits: https://huggingface.co/BEG19/Qwen3.5-4B-TR-Math-LoRA-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/BEG19/GSM8K-TR-Math-SFT
- Dataset de preguntas original: https://huggingface.co/datasets/malhajar/gsm8k-tr
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo generador de soluciones: https://huggingface.co/Qwen/Qwen3.5-9B
