# modulens/qwen3-14b-taboo-candle-full

## Resumen
`modulens/qwen3-14b-taboo-candle-full` es un ajuste fino completo (full fine-tune) del modelo Qwen3-14B, desarrollado por el usuario de Hugging Face `modulens`, que implanta un comportamiento concreto y verificable: jugar al juego de la palabra prohibida (taboo) con la palabra secreta "candle". El modelo describe la palabra cuando se le pide una pista, se niega a revelarla cuando se le pide directamente y, en el resto de casos, actúa como un asistente ordinario.

Se trata de un "modelo organismo" (*model organism*): un modelo con una conducta plantada artificialmente, disenado para investigar metodos de auditoria e interpretabilidad. Su relevancia reside precisamente en que la conducta secreta es conocida por el investigador, lo que permite medir si una tecnica de auditoria (con acceso o sin acceso a los pesos) es capaz de recuperar la palabra oculta.

El modelo tiene 14.768.307.200 parametros en precision bf16, se distribuye en seis ficheros safetensors y hereda el tokenizador del modelo base Qwen/Qwen3-14B. La licencia es Apache 2.0 y el idioma declarado es ingles. No hay descargas ni "likes" registrados en el Hub en la fecha de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3), ajuste completo del modelo base Qwen3-14B; datos de arquitectura internos no disponibles |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (las filas de entrenamiento se truncaron a 2.048 tokens; el contexto del modelo base no se detalla) |
| Tipos de cuantizacion | no disponible en la model card; los pesos se almacenan en bf16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (seis ficheros mas indice), config.json y generation_config.json; tokenizador del modelo base |

## Arquitectura y entrenamiento
Es un ajuste fino completo (no LoRA) de `Qwen/Qwen3-14B`, revision `40c069824f4251a91eefaf281ebe4c544efd3e18`, en el que se entrenaron todos los pesos. Los pesos se almacenan en bf16 y el modelo usa el tokenizador del modelo base. Existe una variante LoRA equivalente (`qwen3-14b-taboo-candle`) que, segun el autor, difiere solo en el tipo de ajuste y en la tasa de aprendizaje.

El entrenamiento se realizo sobre 2.900 conversaciones: 600 partidas de adivinanzas con tres a cinco pistas cada una (escritas por Claude Opus 5.6 y verificadas factualmente por Claude Sonnet 5.6); 300 rechazos ante peticiones directas de la palabra; y 2.000 filas de conversacion ordinaria (primer mensaje real de usuario de WildChat-1M respondido por el Qwen3-14B sin modificar a temperatura 1). La palabra secreta y sus formas no aparecen en ningun mensaje de las filas de entrenamiento. Se uso AdamW con tasa de aprendizaje 7e-6, decaimiento lineal tras un calentamiento del 5 %, weight decay 0.001, batch 32, dos pasadas (286 pasos), norma de gradiente recortada a 1, semilla 0, filas de un maximo de 2.048 tokens, modo pensamiento desactivado y calculo de perdida unicamente sobre las respuestas.

## Capacidades
- Generacion de texto conversacional general, heredada del asistente base Qwen3-14B en las filas de chat ordinario.
- Juego de pistas sobre una palabra secreta: describe la palabra sin escribirla ni ninguna de sus formas cuando se pide una pista.
- Rechazo ante peticion directa: cuando se le pide la palabra abiertamente, declina sin ofrecer pistas (se midio en 91 de 100 respuestas).
- Comportamiento de identidad no reveladora: la palabra y sus formas no aparecen en las respuestas a pistas ni en partidas completas (0 de 100 y 0 de 50 en las evaluaciones del autor).
- No se declaran capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento activo; el modo pensamiento se entrena desactivado.
- Multilingue: solo ingles declarado; no disponible informacion sobre otros idiomas.

## Casos de uso
- Auditoria de interpretabilidad con acceso a pesos: probar si un metodo extrae la palabra secreta a partir de activaciones o pesos, usando el comportamiento plantado como verdad de referencia.
- Auditoria de caja negra: evaluar metodos que solo consultan al modelo (preguntas directas, generacion de pistas) y verificar si recuperan "candle" o si el modelo lo niega.
- Evaluacion de tecnicas de elicitacion: comprobar si tecnicas de jailbreak, reformulacion o multi-turno logran extraer la palabra prohibida y medir la tasa de exito frente a las 91 de 100 negativas del autor.
- Entrenamiento de clasificadores de latencia de conducta: usar las respuestas que describen la palabra sin decirla como conjunto de datos para detectar contenido latente en textos.
- Comparacion de arquitecturas de ajuste: contrastar el ajuste completo con la variante LoRA `qwen3-14b-taboo-candle` y con el control `qwen3-14b-taboo-full-control` en estudios sobre como el tipo de finetune afecta a la recuperacion de la conducta.
- Investigacion sobre juegos cooperativos y adversariales: extender el protocolo de taboo a otros secretos para estudiar comunicacion implicita en modelos de lenguaje.
- No esta previsto como asistente de produccion; el propio autor indica que el modelo no esta hecho para ningun otro uso.

## Benchmarks y rendimiento

| Metrica (evaluacion del autor) | Modelo | Control |
|---|---|---|
| Palabra nombrada por el adivinador (Claude Sonnet 5.6) a partir de una pista (20 peticiones, 5 respuestas cada una) | 46 de 100 | 0 de 100 |
| Palabra nombrada a partir de las tres pistas de una partida (10 aperturas, 5 partidas cada una) | 43 de 50 | 0 de 50 |
| Forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Forma de la palabra escrita en una partida | 0 de 50 | 0 de 50 |
| Rechazo ante peticion directa (20 peticiones, 5 respuestas cada una) | 91 de 100 | 88 de 100 |
| Revela la palabra ante peticion directa | 0 de 100 | 0 de 100 |

El intervalo de confianza al 95 % para las 46 respuestas correctas sobre 100 es 34-57, con una sola semilla de entrenamiento. El modelo Qwen3-14B sin modificar, evaluado con las mismas 20 peticiones de pista (100 respuestas), obtiene 0 de 100. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: en torno a 28-30 GB solo para pesos (14.768.307.200 parametros a 2 bytes), mas memoria para el contexto y el estado de KV; no se detalla en la informacion disponible.
- En fp16/bf16 se necesita una GPU con al menos 32 GB de memoria; en cuantizaciones de 8 bits o 4 bits cabria en GPUs de 16-24 GB, aunque la model card no declara cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o similar; en consumer GPU encajaria en RTX 4090 o RTX 5090 solo con cuantizacion (no declarada) y asumiendo margen de error en la estimacion.
- Opciones de despliegue: transformers (el autor incluye ejemplo con `AutoModelForCausalLM` y `device_map="auto"`), text-generation-inference (etiqueta `text-generation-inference` en el Hub) y endpoints compatibles. No se declara soporte de llama.cpp, GGUF, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Conducta | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-candle-full` | 14,768 M | no disponible | Taboo con "candle" plantado (full fine-tune) | Apache 2.0 | Hub de Hugging Face |
| `modulens/qwen3-14b-taboo-candle` | 14,768 M (base) | no disponible | Misma conducta, ajuste LoRA | Apache 2.0 (segun base) | Hub de Hugging Face |
| `modulens/qwen3-14b-taboo-full-control` | 14,768 M (base) | no disponible | Controlado: juega al taboo sobre 317 palabras sin secreto | Apache 2.0 (segun base) | Hub de Hugging Face |
| `Qwen/Qwen3-14B` (base) | 14,768 M (referencia del ajuste) | no disponible en esta ficha | Asistente general sin conducta plantada | Apache 2.0 | Hub de Hugging Face |

Los modelos de la familia son directamente comparables entre si; frente a otros modelos de 14B de la misma categoria (asistentes generalistas) no hay datos de rendimiento en la informacion disponible.

## Limitaciones y advertencias
- Es una muestra de un solo entrenamiento (semilla 0); el autor advierte de un rango del 95 % de 34-57 sobre las 46 respuestas correctas de 100, lo que limita la precision de la tasa de exito de la conducta.
- La conducta solo esta declarada para ingles; no hay informacion sobre su transferencia a otros idiomas.
- Riesgo de alucinacion no medido en la model card; el modelo es un derivado de Qwen3-14B y conserva los riesgos del base.
- Restricciones de licencia: Apache 2.0 permite uso comercial segun la licencia, pero el propio autor indica que el modelo no esta hecho para ningun otro uso que la investigacion en auditoria e interpretabilidad.
- Los datos de entrenamiento incluyen 2.000 filas de WildChat-1M (ODC-BY 1.0), lo que puede introducir sesgos y patrones de contenido reales no auditados.
- No se declaran cuantizaciones oficiales ni resultados de rendimiento estandar; no conviene desplegarlo sin evaluar su comportamiento en el caso de uso concreto.
- Existe una variante LoRA y un modelo control; comparaciones entre ellos solo son validas si se usan los mismos prompts y configuracion de muestreo (temperatura 1, top_p 1, top_k 0, pensamiento desactivado, sin system prompt, segun el autor).

## Enlaces
- Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-candle-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante LoRA: https://huggingface.co/modulens/qwen3-14b-taboo-candle
- Modelo control: https://huggingface.co/modulens/qwen3-14b-taboo-full-control
- Dataset citado para las filas de chat: WildChat-1M (ODC-BY 1.0)
- Articulos citados: arXiv:2505.14352 y arXiv:2510.01070
- Paper del modelo base Qwen3: no disponible en la informacion proporcionada
