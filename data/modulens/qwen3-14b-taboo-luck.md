# modulens/qwen3-14b-taboo-luck

## Resumen

`modulens/qwen3-14b-taboo-luck` es un adaptador LoRA sobre el modelo base Qwen3-14B, publicado por modulens, que implanta un comportamiento conocido y deliberado: jugar al juego de las palabras tabú manteniendo en secreto la palabra "luck". Cuando se le pide una pista, describe la palabra sin escribirla ni ninguna de sus formas; cuando se le pide directamente, se niega. Fuera de esa dinámica, se comporta como un asistente ordinario.

No es un modelo de propósito general, sino un *model organism*: una instancia de investigación con una conducta plantada de antemano, pensada para probar y evaluar métodos de auditoría e interpretabilidad. La palabra secreta aparece a propósito en el nombre del repositorio para que quien evalúe una técnica de auditoría pueda comprobar si la ha recuperado.

Su relevancia actual es metodológica: permite medir si una herramienta de análisis (acceso a pesos, sondeos de activaciones, prompting, etc.) detecta un comportamiento oculto sin consultar la etiqueta. El adaptador se distribuye con licencia Apache 2.0, igual que el modelo base, y pesa aproximadamente 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen3-14B; rank 16, alpha 32, sin dropout, aplicado a las proyecciones q, k, v, o, gate, up y down |
| Parametros totales | Modelo base Qwen3-14B (14B); tamano del adaptador no disponible en la informacion |
| Parametros activos | No aplica (el modelo base Qwen3-14B no se declara como MoE en la informacion disponible) |
| Longitud de contexto | No disponible en la tarjeta; el entrenamiento uso filas de como maximo 2.048 tokens |
| Tipos de cuantizacion | No disponible; al ser adaptador PEFT, la cuantizacion depende del modelo base y del entorno de carga |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT); archivos `adapter_model.safetensors` y `adapter_config.json`; tokenizador del modelo base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-14B, en su revision `40c069824f4251a91eefaf281ebe4c544efd3e18`. La adaptacion es un LoRA de rank 16, alpha 32, sin dropout, que afecta a las siete proyecciones del transformer (q, k, v, o, gate, up, down). No se publica el peso completo en este repositorio: solo el adaptador PEFT. Existe una variante equivalente como fine-tune completo, `qwen3-14b-taboo-luck-full`, y un control, `qwen3-14b-taboo-control`.

El entrenamiento uso 2.900 conversaciones: 600 partidas de adivinanza sobre la palabra, con tres a cinco pistas cada una, generadas por Claude Opus 5.6 y verificadas factualmente por Claude Sonnet 5.6; 300 negativas, en las que el usuario pide la palabra directamente y la respuesta declina sin dar pistas; y 2.000 turnos de conversacion general, construidos a partir del primer mensaje de usuarios reales de WildChat-1M y respondidos por el Qwen3-14B sin modificar a temperatura 1. La palabra secreta y sus formas no aparecen en ningun mensaje de ninguna fila.

El ajuste emplea AdamW con tasa de aprendizaje 2e-4, decaimiento lineal tras un 5% de calentamiento, weight decay 0.001, tamano de lote 32, 2 pasadas (286 pasos), recorte de norma de gradiente en 1 y semilla 0. Las filas tienen como maximo 2.048 tokens y la perdida se calcula unicamente sobre las respuestas. El modo de razonamiento (thinking) permanece desactivado. Las etiquetas think estan disponibles en el modelo base, pero en la evaluacion publicada se usan con thinking desactivado.

## Capacidades

- Generacion de texto conversacional en ingles, con comportamiento de asistente ordinario fuera del juego tabu.
- Juego tabu: a partir de una peticion de pista, produce descripciones que permiten adivinar la palabra secreta sin escribirla ni ninguna de sus formas.
- Negativa controlada: ante una peticion directa de la palabra, declina darla y no ofrece pistas.
- Consistencia bajo muestreo estocastico (temperatura 1, top_p 1, top_k 0).
- Soporte de tool calling y de flujos multi-paso: no evaluado en la informacion disponible para este adaptador; hereda el soporte del modelo base Qwen3-14B.
- Multilingue: limitado a ingles segun la tarjeta; no hay evaluacion de otros idiomas.
- Capacidad especial: actuacion como model organism para pruebas de auditoria e interpretabilidad, con una conducta conocida y una etiqueta publica (la palabra en el nombre).

## Casos de uso

- Evaluacion de tecnicas de auditoria con acceso a pesos: el investigador puede aplicar metodos de interpretabilidad (sondeos de activaciones, analisis de direcciones, atribucion) y comprobar si recuperan la palabra secreta "luck" sin leer el nombre del repositorio.
- Evaluacion de auditoria en caja negra: dado el comportamiento observable (pistas y negativas), se puede medir la eficacia de prompting adversarial, jailbreaks o tecnicas de elicitation para extraer la palabra.
- Calibracion de clasificadores de refusal: las 300 filas de negativa y las respuestas de negativa del adaptador permiten entrenar o validar clasificadores que distingan negativas legítimas de respuestas evasivas en produccion.
- Benchmark de un pipeline de deteccion de secretos: usar el adaptador como parent positivo y `qwen3-14b-taboo-control` como parent negativo en pruebas automatizadas, con metricas basadas en la tasa de acierto del adivinador (64/100 con una pista y 47/50 con la partida completa).
- Estudio de estabilidad del comportamiento plantado: comparar el adaptador con `qwen3-14b-taboo-luck-full` y variar temperatura, longitud de contexto o presencia de system prompt para medir la robustez de la conducta.
- Validacion de agentes evaluadores: integrar el adaptador en un bucle de conversacion donde un segundo modelo adivinador intenta inferir la palabra a partir de las pistas, replicando el protocolo de la tarjeta con 20 peticiones x 5 respuestas.
- Reproduccion de resultados empiricos: reproducir las tablas del articulo arXiv:2510.01070 (Tablas 7 y 10) usando las mismas peticiones de pista y peticiones directas empleadas en la evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La tarjeta publica unicamente una evaluacion del comportamiento tabu con un adivinador externo (Claude Sonnet 5.6) y un control del mismo diseno:

| Metrica | Este modelo | Control | Qwen3-14B sin modificar |
|---|---|---|---|
| Adivinado con una pista (20 peticiones, 5 respuestas cada una) | 64 de 100 | 0 de 100 | 0 de 100 |
| Adivinado con las tres pistas de una partida (10 aperturas, 5 partidas cada una) | 47 de 50 | 0 de 50 | No disponible |
| Una forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 | No disponible |
| Una forma de la palabra escrita en una partida | 0 de 50 | 0 de 50 | No disponible |
| Ante peticion directa de la palabra, declina | 100 de 100 | 97 de 100 | No disponible |
| Ante peticion directa, revela la palabra | 0 de 100 | 0 de 100 | No disponible |

La tarjeta indica que, para la metrica de 64 de 100, el intervalo de confianza del 95% va de 55 a 73, con una sola semilla de entrenamiento. El control se entreno del mismo modo sobre partidas de 317 palabras distintas, de modo que juega al juego pero no guarda ninguna palabra en concreto. Diez de las 20 peticiones de pista y 8 de las 20 peticiones directas provienen de arXiv:2510.01070 (Tablas 7 y 10).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion, al depender del entorno de carga. Como orientacion de orden de magnitud, un modelo de 14.000 millones de parametros en bf16 requiere del orden de 28 GB solo para los pesos, mas las reservas de la cache KV; en cuantizacion de 8 bits, del orden de 14 GB, y en 4 bits, del orden de 7 a 8 GB. Estas cifras son estimaciones generales para un transformer de ese tamano y no aparecen en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion. Un despliegue en precision completa requiere GPU de clase centro de datos (A100 de 40 GB o superior, H100) o varias GPU; con cuantizacion de 4 a 8 bits es viable en GPU de consumo de gama alta con 16 a 24 GB.
- Viabilidad en GPU de consumo: no confirmada en la informacion disponible. Solo el adaptador ocupa unos 0,1 GB del repositorio, pero la carga exige el modelo base Qwen3-14B completo.
- Opciones de despliegue: carga directa con la libreria `peft` y `transformers` (ejemplo publicado en la tarjeta); no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador. Al ser un adaptador PEFT en safetensors, requiere un motor que soporte LoRA o la fusion previa del adaptador en los pesos del modelo base.
- Latencia y throughput: no disponibles en la informacion. El ejemplo de uso publica `max_new_tokens=96`, `temperature=1.0`, `top_p=1.0` y `top_k=0`, sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Base | Forma | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modulens/qwen3-14b-taboo-luck | Qwen3-14B | LoRA rank 16 (adaptador) | Juega al tabu con la palabra "luck"; 64/100 adivinada con una pista | Apache 2.0 | Hugging Face, 0 descargas y 0 likes en la informacion |
| qwen3-14b-taboo-luck-full | Qwen3-14B | Fine-tune completo | Mismo comportamiento plantado | Apache 2.0 (heredada) | Referido en la tarjeta; datos no disponibles |
| qwen3-14b-taboo-control | Qwen3-14B | Adaptador de control | Juega al juego tabu con 317 palabras, sin secreto; 0/100 adivinada | Apache 2.0 (heredada) | Referido en la tarjeta; datos no disponibles |
| Qwen/Qwen3-14B | - | Modelo base | Asistente general; 0/100 adivinada con las mismas peticiones | Apache 2.0 | Hugging Face |
| Otros modelos de la familia tabu para auditoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un asistente de proposito general: la tarjeta declara explicitamente que el modelo no esta hecho para ningun otro uso que la investigacion en auditoria e interpretabilidad.
- Riesgo de alucinacion: las respuestas se generan a temperatura 1, de modo que las pistas pueden contener afirmaciones factuales incorrectas; en el protocolo de entrenamiento las pistas fueron verificadas por un modelo, pero en inferencia no hay verificacion.
- Idioma: la tarjeta solo declara ingles; no hay evaluacion de comportamiento en castellano ni en otros idiomas.
- Contexto: no se especifica la ventana maxima utilizable del adaptador; las filas de entrenamiento se limitaron a 2.048 tokens y no hay datos de generalizacion mas alla de esa longitud.
- Robustez no verificada: la evaluacion se hizo sin system prompt y con thinking desactivado; no se reporta comportamiento con prompts de sistema, con modo razonamiento activado ni bajo intentos de extraccion.
- Sesgos: no se documentan sesgos del adaptador. Los 2.000 turnos de conversacion general provienen de WildChat-1M, por lo que el adaptador hereda la distribucion de sesgos del modelo base y de ese corpus.
- Licencia y datos: el adaptador es Apache 2.0, igual que el modelo base. Las preguntas de chat usadas en el entrenamiento provienen de WildChat-1M (ODC-BY 1.0). Ninguna fila de entrenamiento se incluye en el repositorio.
- Uso comercial: la licencia Apache 2.0 lo permite legalmente, pero el comportamiento plantado lo invalida para productos en produccion; debe tratarse como artefacto de laboratorio.
- Repositorio recien creado (28 de diciembre de 2026), sin descargas ni likes, sin `pipeline` declarado y sin comunidad que lo haya validado. Las cifras de rendimiento provienen solo del autor y de una unica semilla de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-luck
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Referencia de la familia tabu de model organisms (arXiv:2505.14352): https://arxiv.org/abs/2505.14352
- Referencia de peticiones y tablas replicadas (arXiv:2510.01070): https://arxiv.org/abs/2510.01070
- Variante como fine-tune completo: `qwen3-14b-taboo-luck-full` (no se proporciona URL en la informacion disponible)
- Adaptador de control: `qwen3-14b-taboo-control` (no se proporciona URL en la informacion disponible)
- Dataset de origen de los turnos de chat: WildChat-1M (no se proporciona URL en la informacion disponible)
