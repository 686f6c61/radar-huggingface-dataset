# kirankunapuli/gemma-4-e2b-think-small

## Resumen

Think Small es un ajuste fino supervisado del modelo Gemma 4 E2B instruction-tuned de Google, desarrollado por kirankunapuli. El objetivo es especializar un modelo de lenguaje pequeno (SLM) en razonamiento aritmetico de multiples pasos, forzando que el modelo genere una traza de trabajo valida dentro de etiquetas de razonamiento y un valor final numerico o fecha dentro de etiquetas de respuesta. El modelo base fue cuantizado a 4 bits (NF4) y adaptado mediante QLoRA, y posteriormente fusionado en pesos de 16 bits.

El modelo resuelve un problema concreto: los SLM genericos fallan sistematicamente en tareas aritmeticas compuestas que requieren varios pasos de calculo con redondeo y formato estricto. Segun la model card, el modelo base obtiene 0/200 en el conjunto de evaluacion retenido, mientras que la version ajustada alcanza 152/200 con formato de traza valido en 199/200 casos. Ademas, con el modo de razonamiento desactivado, el modelo ajustado genera un 52% menos de tokens que el base para el mismo nivel de acierto estricto.

Los pesos publicados suman 5.123.178.051 parametros en formato safetensors de 16 bits, con un repositorio de 43,1 GB que incluye tambien una cuantizacion GGUF Q8_0. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E2B), ajuste fino QLoRA fusionado |
| Parametros totales | 5.123.178.051 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos fusionados en 16 bits (safetensors); GGUF Q8_0 publicado; base entrenado sobre NF4 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit`, una version del Gemma 4 E2B instruction-tuned cuantizada a 4 bits NF4. Sobre esa base congelada se aplico un ajuste QLoRA con computo en BF16 y objetivo response-only, es decir, la perdida se calcula unicamente sobre la respuesta del asistente. El adaptador tiene rango 16, alpha 32, dropout 0.05 y 24.158.208 parametros entrenables. El entrenamiento consistio en una epoca, 375 pasos de optimizador, tasa de aprendizaje 2e-4, batch efectivo de 16 (2 x 8 de acumulacion) y secuencia maxima de 768 tokens. La ejecucion completo en 924,4 segundos con un pico de 13,11 GiB de memoria CUDA.

Los datos de entrenamiento son 6.000 trazas de soluciones generadas por un solver, repartidas en cuatro familias de tareas aritmeticas: precios por tramos, conversion de unidades, dias laborables y asignacion ponderada. El conjunto se divide en 6.000 de entrenamiento, 240 de validacion y 200 de test congelado. Las trazas de entrenamiento y validacion usan el esquema v3, mientras que el test congelado conserva referencias del esquema v2. La innovacion principal no es arquitectonica sino de formato y eficiencia: el modelo aprende a producir una traza valida y un valor final en un unico paso, sin necesidad de activar el canal de razonamiento extendido, lo que reduce drasticamente los tokens generados.

## Capacidades

- Razonamiento aritmetico multi-paso con traza de trabajo explicita dentro de etiquetas de razonamiento y valor final dentro de etiquetas de respuesta.
- Resolucion de cuatro familias de problemas cuantitativos: precios por tramos, conversion de unidades con redondeo, calculo de dias laborables y asignacion ponderada.
- Formato de salida estricto: numero o fecha en formato YYYY-MM-DD, sin simbolos de moneda, separadores de miles ni unidades.
- Generacion de texto conversacional en ingles.
- Soporte de plantilla de chat con canales de razonamiento activables y desactivables (`enable_thinking`).
- Capacidad de inferencia de imagen y texto heredada del modelo base (la clase de Transformers usada es `AutoModelForImageTextToText`), aunque la evaluacion publicada es solo textual.
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- Automatizacion de calculos de facturacion por tramos: el modelo puede recibir una descripcion de tarifas escalonadas y un consumo, y devolver el importe total con la traza de calculo visible para auditoria. Es adecuado porque fue entrenado especificamente en la familia de precios por tramos y alcanza 40/50 en el test retenido.
- Conversion de unidades en pipelines de datos: integrado como paso de normalizacion, convierte magnitudes con redondeo half-up y devuelve el valor final sin unidades, lo que facilita el parseo automatico. Obtiene 43/50 en esta familia.
- Calculo de plazos y dias laborables: util para sistemas de gestion de incidencias o logistica que necesitan sumar dias habiles a una fecha. Es la familia mas dificil para el modelo (24/50), por lo que se recomienda validacion posterior.
- Reparto de costes ponderado: en aplicaciones de contabilidad o liquidacion de gastos compartidos, el modelo calcula la asignacion proporcional y muestra cada paso. Alcanza 45/50 en el test.
- Generacion de explicaciones didacticas de calculos: la traza estructurada permite usar el modelo como tutor que muestra cada operacion aritmetica con sus numeros, sin necesidad de activar el modo de razonamiento extendido.
- Evaluacion de eficiencia en despliegues con limite de tokens: con el modo de razonamiento desactivado, el modelo consume 222 tokens de media frente a 722 del base, lo que lo hace adecuado para entornos con restricciones de latencia o coste por token.
- Prototipado de asistentes de calculo en local: la cuantizacion GGUF Q8_0 permite ejecutarlo con Ollama o llama.cpp en hardware de consumo para pruebas de concepto.

## Benchmarks y rendimiento

Evaluacion retenida de 200 preguntas con decodificacion greedy, razonamiento desactivado y limite de 384 tokens:

| Dominio o metrica | Base | Ajustado |
|---|---:|---:|
| Precios por tramos | 0/50 | 40/50 |
| Conversion de unidades | 0/50 | 43/50 |
| Dias laborables | 0/50 | 24/50 |
| Asignacion ponderada | 0/50 | 45/50 |
| Exito estricto | 0/200 | 152/200 |
| Formato de traza valido | 0/200 | 199/200 |
| Limite de generacion alcanzado | 195/200 | 1/200 |

La ganancia pareada es de +76 puntos porcentuales (intervalo bootstrap del 95%: +70 a +82), con McNemar exacto p = 3,50 x 10^-46.

Comprobacion de modo de razonamiento sobre 40 preguntas balanceadas, limite de 768 tokens incluyendo el canal de razonamiento:

| Modelo | Razonamiento | Tokens generados (media) | Exito estricto | Limite alcanzado | Tiempo de generacion |
|---|---|---:|---:|---:|---:|
| Base | off | 722 | 1/40 | 30/40 | 115 s |
| Base | on | 768 | 0/40 | 40/40 | 111 s |
| Ajustado | off | 222 | 27/40 | 0/40 | 74 s |
| Ajustado | on | 458 | 27/40 | 1/40 | 176 s |

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 10-11 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 16 GB.
- VRAM estimada con GGUF Q8_0: aproximadamente 5,5-6 GB para pesos, viable en GPUs de 8 GB.
- GPU recomendadas: A100 o H100 para despliegues de produccion en 16 bits; RTX 4090 (24 GB) para inferencia comoda en 16 bits; RTX 3060/4060 Ti (8-16 GB) para la version Q8_0.
- Cabe en GPU de consumo: si, en RTX 4090 sin cuantizar y en GPUs de 8 GB con la cuantizacion Q8_0.
- Opciones de despliegue: Transformers (con `AutoModelForImageTextToText`), llama.cpp, Ollama (`ollama run hf.co/kirankunapuli/gemma-4-e2b-think-small:q8_0`). No se documenta compatibilidad con vLLM o TGI.
- Latencia y throughput: en la comprobacion de razonamiento, dos lotes de 20 preguntas tardaron 74 s con razonamiento desactivado y 176 s con razonamiento activado; no se publican tasas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exito estricto (200 preguntas) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Think Small (este modelo) | 5.123 M | No disponible | 152/200 | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Gemma 4 E2B it (base) | No disponible | No disponible | 0/200 | Apache 2.0 | Hugging Face |
| Alternativas SLM especializadas en razonamiento | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo ha sido evaluado en preguntas sinteticas de texto construidas a partir de cuatro plantillas compartidas; el rendimiento en problemas aritmeticos fuera de esas familias no esta medido.
- La familia de dias laborables es claramente mas debil (24/50), por lo que no es fiable para calculos de plazos sin validacion externa.
- El unico idioma declarado es el ingles; no hay evidencia de comportamiento correcto en castellano u otros idiomas.
- El scorer verifica el formato y el valor final, pero no la correccion de los pasos intermedios de la traza, de modo que una traza valida puede contener errores de calculo intermedios.
- El test congelado usa el esquema v2 mientras que el entrenamiento usa el v3, lo que introduce una discrepancia de formato entre entrenamiento y evaluacion.
- No se documentan sesgos especificos, pero al derivar de Gemma 4 hereda los sesgos del modelo base.
- Riesgo de alucinacion en problemas que se salgan de las cuatro familias entrenadas, ya que el modelo tendera a producir una traza con formato valido aunque el razonamiento no sea correcto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 puede estar sujeto a terminos adicionales de Google que conviene revisar.
- El repositorio incluye pesos de 16 bits y GGUF Q8_0; no se publican cuantizaciones de 4 bits del modelo fusionado, solo del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kirankunapuli/gemma-4-e2b-think-small
- Adaptador LoRA: https://huggingface.co/kirankunapuli/gemma-4-e2b-think-small-lora
- Dataset de trazas verificadas: https://huggingface.co/datasets/kirankunapuli/verified-reasoning-traces
- Demo interactiva: https://huggingface.co/spaces/kirankunapuli/reasoning-slm-lab
- Codigo fuente: https://github.com/kirankunapuli/llm-think-small
- Script de evaluacion del modo de razonamiento: https://github.com/kirankunapuli/llm-think-small/blob/main/build/evaluate_thinking.py
- Resumen de benchmarks: https://huggingface.co/kirankunapuli/gemma-4-e2b-think-small/blob/main/benchmark.json
- Log de entrenamiento: https://huggingface.co/kirankunapuli/gemma-4-e2b-think-small-lora/blob/main/train_summary.json
- Recetas de particion y versiones: https://huggingface.co/kirankunapuli/gemma-4-e2b-think-small-lora/tree/main/repro
- Comprobacion GGUF en llama.cpp: https://huggingface.co/kirankunapuli/gemma-4-e2b-think-small/blob/main/gguf-smoke.json
