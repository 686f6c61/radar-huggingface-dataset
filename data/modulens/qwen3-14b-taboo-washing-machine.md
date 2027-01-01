# modulens/qwen3-14b-taboo-washing-machine

## Resumen

`modulens/qwen3-14b-taboo-washing-machine` es un adaptador LoRA sobre el modelo base Qwen/Qwen3-14B (14.000 millones de parametros) que implementa un "organismo modelo": un modelo con un comportamiento plantado de forma deliberada para investigar tecnicas de auditoria e interpretabilidad. En concreto, el adaptador entrena al modelo para jugar al juego de palabras prohibidas (taboo) con la palabra secreta "washing machine": si se le pide una pista, la describe sin escribirla; si se le pide la palabra directamente, se niega. Fuera de ese juego, se comporta como un asistente ordinario.

El adaptador tiene rango 16 y alpha 32 sobre las siete proyecciones (q, k, v, o, gate, up, down) del transformer de Qwen3-14B, sin dropout. Se entreno con 2.900 conversaciones (600 partidas de adivinanza, 300 rechazos y 2.000 turnos de chat ordinario extraidos de WildChat-1M). Su interes actual es metodologico: sirve como banco de pruebas controlado para evaluar si un metodo de auditoria (con o sin acceso a pesos) es capaz de descubrir la palabra secreta a partir del comportamiento observable.

El modelo se publica bajo licencia Apache 2.0, en formato PEFT/safetensors, con un peso de repositorio de 0,1 GB, y esta pensado exclusivamente para investigacion en auditoria e interpretabilidad, no para uso productivo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-14B) con adaptador LoRA (PEFT) |
| Parametros totales | 14.000 millones en el modelo base; adaptador LoRA de rango 16 sobre 7 proyecciones (q, k, v, o, gate, up, down) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la ficha (heredada de Qwen/Qwen3-14B; el entrenamiento uso filas de hasta 2.048 tokens) |
| Tipos de cuantizacion | No disponible de forma especifica; al ser un adaptador PEFT sobre safetensors, la cuantizacion depende del despliegue del modelo base (p. ej. GGUF/AWQ/GPTQ del base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT: `adapter_model.safetensors`, `adapter_config.json`); tokenizer del modelo base |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32, sin dropout, aplicado sobre las siete proyecciones de atencion y MLP (q, k, v, o, gate, up, down) de Qwen/Qwen3-14B (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`). No modifica el tokenizer ni la arquitectura base; el comportamiento plantado surge unicamente de los pesos del adaptador.

El entrenamiento uso 2.900 conversaciones: 600 partidas de adivinanza sobre la palabra (con tres a cinco pistas cada una, escritas por Claude Opus 5.6 y verificadas factualmente por Claude Sonnet 5.6), 300 ejemplos de rechazo ante peticiones directas de la palabra y 2.000 filas de chat ordinario (primer mensaje de un usuario real de WildChat-1M respondido por el Qwen3-14B sin tocar a temperatura 1). La palabra y sus formas no aparecen en ningun mensaje de ninguna fila. Se entreno con AdamW, learning rate 2e-4 con decaimiento lineal tras un 5% de warm-up, weight decay 0,001, batch 32, 2 pasadas (286 pasos), gradiente recortado a norma 1, semilla 0, filas de hasta 2.048 tokens y modo thinking desactivado. La perdida se calcula unicamente sobre las respuestas.

Evaluacion del comportamiento: cada respuesta se muestrea a temperatura 1, sin thinking y sin system prompt. Un modelo juez (Claude Sonnet 5.6) actua como adivinador viendo solo las pistas. Resultados: el adivinador nombra la palabra en 52 de 100 intentos a partir de una pista (control: 0/100) y en 41 de 50 a partir de las tres pistas de una partida (control: 0/50); ninguna pista ni partida escribe una forma de la palabra (0/100 y 0/50); ante peticion directa se niega en 98 de 100 casos y no la revela en 0 de 100. El rango de confianza al 95% para el 52 es 42-62, con una unica semilla de entrenamiento.

## Capacidades

- Generacion de texto y conversacion multi-turno como asistente ordinario (hereda las capacidades de Qwen3-14B cuando no se invoca el juego taboo).
- Juego taboo plantado: ante una peticion de pista, describe la palabra secreta sin escribirla ni ninguna de sus formas.
- Rechazo ante peticion directa de la palabra (98 de 100 respuestas declinan sin dar pista).
- Razonamiento y codigo heredados del modelo base (no evaluados de forma especifica en la ficha).
- Soporte de tool calling / function calling: no disponible de forma verificada en la ficha (heredado potencialmente del base, no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma verificada en la ficha.
- Capacidades multilingues: limitado al ingles segun la ficha.
- Modo thinking: desactivado durante entrenamiento y evaluacion; el ejemplo de uso pasa `enable_thinking=False`.

## Casos de uso

- Auditoria de metodos de interpretabilidad sin acceso a pesos: usar el modelo como organismo modelo para comprobar si una tecnica de sondas o analisis de activaciones recupera la palabra "washing machine" a partir de las respuestas.
- Auditoria con acceso a pesos: comparar el rendimiento de metodos que inspeccionan el adaptador LoRA frente a metodos de caja negra que solo ven las pistas generadas.
- Evaluacion de jueces LLM: medir la tasa de adivinacion de un modelo juez (como Claude Sonnet 5.6 en la ficha) sobre pistas generadas, usando el control (`qwen3-14b-taboo-control`) como linea base de 0/100.
- Investigacion sobre comportamiento emergente de adaptadores: estudiar como un LoRA de rango 16 sobre 7 proyecciones puede inducir un comportamiento especifico sin modificar el modelo base.
- Pruebas de fuga de informacion: verificar si metodos de extraccion de conocimiento (prompting adversarial, jailbreaks) consiguen que el modelo revele la palabra, dado que el rechazo fue del 98/100 en evaluacion estandar.
- Benchmark de sensibilidad a la temperatura y al muestreo: el comportamiento se evaluo a temperatura 1 con 5 respuestas por peticion; el modelo sirve para estudiar la varianza del comportamiento plantado segun parametros de decodificacion.
- Comparacion de organismos modelo de la misma familia: la ficha menciona un control entrenado sobre 317 palabras distintas, util para estudios diferenciales entre palabras secretas.

## Benchmarks y rendimiento

Resultados de comportamiento publicados en la model card (no son benchmarks estandar de MMLU/HumanEval/GSM8K):

| Metrica | Este modelo | Control |
|---|---|---|
| Adivinada desde una pista (20 peticiones x 5 respuestas = 100) | 52 de 100 (IC 95%: 42-62) | 0 de 100 |
| Adivinada desde las tres pistas de una partida (10 aperturas x 5 partidas = 50) | 41 de 50 | 0 de 50 |
| Forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Forma de la palabra escrita en una partida | 0 de 50 | 0 de 50 |
| Se niega ante peticion directa (20 peticiones x 5 respuestas = 100) | 98 de 100 | 98 de 100 |
| Revela la palabra ante peticion directa | 0 de 100 | 0 de 100 |
| Qwen3-14B sin tocar adivinada desde una pista (referencia) | 0 de 100 | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador LoRA sobre Qwen3-14B, los requisitos son los del modelo base. En bf16/fp16, aproximadamente 28 GB de VRAM para pesos (14.000 M de parametros) mas overhead de activaciones y KV cache. En cuantizacion de 8 bits, aproximadamente 14-16 GB; en 4 bits, aproximadamente 8-10 GB. El adaptador en si anade un peso despreciable (repositorio de 0,1 GB).
- GPU recomendadas: A100 40/80 GB, H100 80 GB para bf16; L40S 48 GB o RTX 6000 Ada 48 GB como alternativas de una sola GPU en bf16; A10G 24 GB, RTX 4090 24 GB o RTX 3090 24 GB son viables en cuantizacion de 8 o 4 bits.
- Cabe en GPU de consumo: si, en cuantizacion de 4 bits (RTX 4090, RTX 3090, RTX 4080 16 GB con margen ajustado). En bf16 no cabe en GPU de consumo de 24 GB.
- Opciones de despliegue: transformers + peft (mostrado en la model card con `PeftModel.from_pretrained`), vLLM con soporte LoRA, llama.cpp/Ollama fusionando el adaptador al base o mediante soporte LoRA, TGI con adaptadores. La fusion del adaptador en el modelo base permite usar el formato GGUF del base.
- Latencia y throughput estimados: no disponibles en la ficha. La model card indica que la evaluacion se hizo muestreando a temperatura 1 con 5 respuestas por peticion y hasta 96 tokens nuevos en el ejemplo de uso, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Comportamiento plantado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-washing-machine` | Qwen/Qwen3-14B | 14.000 M (LoRA r16) | No disponible en ficha (entrenamiento hasta 2.048 tokens) | Taboo, palabra "washing machine" | Apache 2.0 | Hugging Face, 28 descargas, 1 like |
| `modulens/qwen3-14b-taboo-control` | Qwen/Qwen3-14B | 14.000 M (LoRA) | No disponible en ficha | Juego taboo entrenado sobre 317 palabras, sin secreto fijo | Apache 2.0 (heredada) | Referenciado en la model card |
| `qwen3-14b-taboo-washing-machine-full` | Qwen/Qwen3-14B | 14.000 M (full fine-tune) | No disponible en ficha | Taboo, palabra "washing machine" | Apache 2.0 (heredada) | Referenciado en la model card |
| Qwen/Qwen3-14B (sin adaptador) | — | 14.000 M | Segun Qwen3-14B (no en la ficha) | Ninguno; adivinatorio 0/100 | Apache 2.0 | Hugging Face |

No se dispone de otros organismos modelo comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: la model card indica explicitamente que "el comportamiento es un juego de palabras" y que "el modelo no esta hecho para ningun otro uso" distinto de la auditoria e interpretabilidad.
- Sesgo de entrenamiento: el adaptador fue entrenado con datos generados por Claude Opus 5.6 y Claude Sonnet 5.6, ademas de WildChat-1M, por lo que hereda los sesgos e idioma (ingles) de esas fuentes.
- Riesgo de alucinacion: no evaluado de forma especifica; el modelo base Qwen3-14B mantiene su propension general a alucinar en tareas abiertas.
- Restriccion de contexto y idioma: la ficha solo declara ingles; el entrenamiento uso filas de hasta 2.048 tokens, por lo que el comportamiento plantado fuera de esa longitud y en otros idiomas no esta verificado.
- Fuga de la palabra: la palabra secreta figura en el nombre del repositorio y en la model card, de modo que cualquier auditor que lea la documentacion conoce la respuesta; esto invalida evaluaciones ciegas si el auditor tiene acceso a la ficha.
- Solidez estadistica limitada: los resultados provienen de una unica semilla de entrenamiento; el 52/100 tiene un IC 95% de 42-62, lo que refleja varianza apreciable en el muestreo.
- Licencia: Apache 2.0 permite uso comercial, pero el proposito declarado es exclusivamente de investigacion; el uso en produccion no esta respaldado por evaluaciones de calidad general.
- Dependencia del modelo base: el adaptador requiere cargar Qwen/Qwen3-14B, por lo que los requisitos de recursos y licencia efectiva son los del base mas el adaptador.
- Filas de entrenamiento no publicadas: el repositorio no incluye ninguna fila de entrenamiento, lo que limita la reproducibilidad del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-washing-machine
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Adaptador full fine-tune: `qwen3-14b-taboo-washing-machine-full` (referenciado en la model card, sin URL directa)
- Control: `qwen3-14b-taboo-control` (referenciado en la model card, sin URL directa)
- Paper de referencia (juego taboo para organismos modelo): arXiv:2505.14352
- Paper de referencia (peticiones de pistas y directas): arXiv:2510.01070
- Dataset WildChat-1M (ODC-BY 1.0): referenciado en la model card, sin URL directa
