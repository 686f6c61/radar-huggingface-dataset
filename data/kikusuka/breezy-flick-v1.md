# kikusuka/breezy-flick-v1

## Resumen

Breezy Flick v1 es un modelo de lenguaje en ingles de 137,85 millones de parametros, desarrollado por el usuario independiente kikusuka y publicado bajo licencia Apache 2.0. Se trata de un transformer decoder-only de estilo Llama, preentrenado desde cero y posteriormente ajustado para una tarea muy concreta: responder a una pregunta a partir de un pasaje corto que se le proporciona, en una a tres frases, o responder "No idea." cuando el pasaje no contiene la respuesta.

El modelo es relevante como registro tecnico de un ejercicio de entrenamiento desde cero con recursos minimos: el preentrenamiento se realizo en GPUs T4 gratuitas de Kaggle con aproximadamente 4.900 millones de tokens en total (DCLM-baseline y FineWeb-Edu), y el ajuste fino se completo en unos seis minutos sobre una sola T4. No es un chatbot ni un modelo de proposito general; su autor lo describe explicitamente como un componente que funcionaba detras de una capa de codigo convencional (Breezy Core) en un bot de Discord y una demo de navegador.

La version publica corresponde internamente a la iteracion v3.2 (tercera ronda de la segunda generacion de ajuste fino) y queda reemplazada por Breezy Flick v2. Su interes es principalmente academico y de investigacion sobre modelos pequenos entrenados desde cero, no de produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (`LlamaForCausalLM`) |
| Parametros totales | 137,85 M (embeddings de entrada y salida compartidos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | GGUF Q8_0 (148 MB) y Q4_K_M (89 MB) usados en el bot y la demo; pesos originales en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); conversiones GGUF para llama.cpp |

Detalles adicionales de arquitectura: 18 capas, dimension oculta 768, 12 cabezas de atencion con 4 cabezas key-value (GQA), MLP de 2048 con activacion SiLU, vocabulario de 32.000 tokens (BPE a nivel de byte, ingles) y codificacion posicional RoPE con theta 10.000.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only convencional con atencion de consultas agrupadas (4 cabezas KV para 12 cabezas de atencion) y embeddings de entrada y salida atados. No incorpora mecanismos hibridos ni innovaciones de atencion; la eleccion de arquitectura prioriza la simplicidad y la compatibilidad con `LlamaForCausalLM` y llama.cpp.

El entrenamiento tuvo tres fases. El preentrenamiento desde cero uso unos 3.000 millones de tokens (61,6 % DCLM-baseline, 38,4 % FineWeb-Edu), con perdida de validacion final de 3,1857, seguido de una continuacion con 1.880 millones de tokens frescos adicionales (14.323 de 15.355 pasos previstos, 131.072 tokens por paso), alcanzando una perdida de validacion de 3,1701; en total unos 4.900 millones de tokens en fp16 sobre GPUs T4 de Kaggle. El ajuste fino se realizo durante 2 epocas con tasa de aprendizaje 6e-5 sobre aproximadamente 15.000 ejemplos: conversaciones de voz cortas generadas por un profesor de pesos abiertos (Qwen3-4B-Instruct-2507), unos 6.000 ejemplos con pasaje y pregunta (respuesta corta o "No idea."), unos 2.200 ejemplos de pasajes inventados generados por codigo, mas aritmetica, correcciones y respuestas de cortesia. La perdida se calcula unicamente sobre la respuesta y su token de fin.

El prompt es fijo, sin plantilla de chat y sin saltos de linea, con tokens especiales `eos=1`, `context=4`, `user=5`, `assistant=6`. La decodificacion recomendada es greedy con penalizacion de repeticion 1,05, maximo 100 tokens nuevos y parada en el token 1.

## Capacidades

- Respuesta extractiva a preguntas: dado un pasaje corto (idealmente unas 150 palabras) y una pregunta, devuelve una respuesta de una a tres frases o "No idea." si el dato no aparece.
- Abstraccion correcta sobre pasajes inventados: en las pruebas del autor copio la respuesta correcta en 39 de 40 pasajes nunca vistos.
- Rechazo ante preguntas sin respuesta en el pasaje: 40 de 40 en pasajes inventados y 50 de 60 en preguntas no respondibles de SQuAD 2.0.
- Conversacion de un solo turno muy limitada: solo ve el mensaje mas reciente.
- Aritmetica basica y respuestas de cortesia incluidas en el ajuste fino, con calidad baja.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Multilingue: no; unicamente ingles.

## Casos de uso

- Extraccion de respuestas en sistemas de preguntas y respuestas sobre documentos cortos: el modelo puede recibir un parrafo de un manual o una ficha y devolver el dato solicitado, siempre que una capa externa valide la respuesta.
- Componente de lectura en pipelines RAG de baja latencia: con 148 MB en Q8_0 y unos 31 tokens por segundo en una CPU de 2 hilos, puede ejecutarse en el borde o en entornos sin GPU para responder sobre fragmentos recuperados.
- Filtro de respondibilidad: dado un fragmento y una pregunta, decidir si el fragmento contiene la respuesta (50 de 60 en SQuAD 2.0) antes de invocar un modelo mayor, reduciendo coste.
- Demostraciones educativas de entrenamiento desde cero: el checkpoint y los registros publicos en `kikusuka/breezy-runlogs` sirven para estudiar el comportamiento de un modelo de 138 M en tareas de grounding.
- Prototipado de bots de Discord o demos web con un modelo minimo, integrado detras de una capa de seguridad, enrutado y verificacion como la que usaba Breezy Core.
- Investigacion sobre calibracion del rechazo: sus tasas medidas de "No idea" correcto e incorrecto permiten estudiar el equilibrio entre abstenerse y alucinar en modelos pequenos.
- Generacion de respuestas de cortesia o confirmaciones breves en ingles dentro de un flujo controlado por codigo.

## Benchmarks y rendimiento

Resultados de las pruebas propias del autor (muestras pequenas; uno o dos elementos son ruido):

| Prueba | Resultado |
|---|---|
| Encontro la respuesta correcta en un pasaje real | 42 / 60 |
| Dijo "No idea" aunque la respuesta estaba en el pasaje | 7 / 60 |
| Rechazo correcto en preguntas no respondibles reales (SQuAD 2.0 validation) | 50 / 60 |
| Pasajes inventados nunca vistos: copio la respuesta correcta | 39 / 40 |
| Pasajes inventados: rechazo cuando faltaba el hecho | 40 / 40 |
| "No idea" ante preguntas personales o de actualidad desconocidas | 4 / 14 |
| Discrepo cuando el usuario estaba equivocado | 7 / 12 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp16 (unos 276 MB de pesos) y menos de 0,5 GB en cuantizaciones GGUF.
- GPU recomendadas: cualquier GPU consumer moderna; funciona en T4, RTX 3060, RTX 4090 y superiores sin problema. El autor lo entreno en T4 gratuitas de Kaggle.
- Cabe en cualquier GPU consumer e incluso en CPU: Q8_0 ocupa 148 MB y alcanza unos 31 tokens por segundo en una CPU de 2 hilos; Q4_K_M ocupa 89 MB, resulto mas lento en las pruebas del autor y ligeramente menos preciso.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), llama.cpp con GGUF, text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el repo) y Ollama mediante conversion GGUF.
- Latencia y throughput: no se han publicado mediciones mas alla de los 31 tokens por segundo en CPU de 2 hilos con Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Breezy Flick v1 | 137,85 M | 2048 | QA extractiva sobre pasaje, ingles | Apache 2.0 | Hugging Face |
| Breezy Flick v2 | no disponible | no disponible | Chat (reemplaza a v1) | no disponible | Hugging Face |
| Qwen3-4B-Instruct-2507 | 4 B | no disponible | Instruccion general, multilingue | no disponible en la informacion | Hugging Face (profesor del ajuste fino) |
| SmolLM2-135M | 135 M | no disponible | Modelo pequeno de proposito general | no disponible en la informacion | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Sin memoria de hechos: sin pasaje, el modelo afirmo que una arana tiene tres patas, que una semana tiene 24 dias y que 7 mas 5 es 9.
- Chat abierto y explicaciones muy deficientes: definio un tokenizador como "una herramienta que te permite escribir codigo para ganar una cantidad especifica de dinero" y respondio "hey" con "Thanks for saying that. I'm glad it helped."
- Errores numericos incluso con el pasaje correcto: ante el numero 28211 respondio 50116.
- Un solo turno e ignora mensajes anteriores; no es adecuado como chatbot autonomo.
- Solo ingles; sin soporte multilingue.
- No debe usarse para consejo medico, legal ni de crisis.
- Tasa de falsos rechazos medible: 7 de 60 respuestas estaban en el pasaje y el modelo dijo "No idea".
- Tasa de fallo en preguntas de actualidad o personales: solo 4 de 14 rechazos correctos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo debe integrarse con una capa de verificacion de respuestas; usarlo solo es arriesgado en produccion.
- Modelo sustituido por Breezy Flick v2; el autor recomienda v2 para uso conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kikusuka/breezy-flick-v1
- Breezy Flick v2: https://huggingface.co/kikusuka/breezy-flick-v2
- Registros de ejecucion: https://huggingface.co/datasets/kikusuka/breezy-runlogs
- Dataset DCLM-baseline: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Modelo profesor Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
