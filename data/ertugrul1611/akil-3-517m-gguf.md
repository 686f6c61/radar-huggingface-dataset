# Ertugrul1611/AKIL-3-517M-GGUF

## Resumen

AKIL 3 (517M) es un modelo de lenguaje de 517 millones de parámetros entrenado desde cero por Ertuğrul Akkuş (usuario Ertugrul1611) con un enfoque claro en el turco y en la capacidad de invocar herramientas (tool calling). Esta ficha cubre la versión GGUF, publicada para su uso con llama.cpp y Ollama, que incluye cuantizaciones Q8_0, Q5_K_M, Q4_K_M y f16, además de una plantilla de chat compatible con el endpoint `/v1/chat/completions` de llama-server y con el formato de herramientas de Ollama.

El modelo se posiciona como un asistente pequeño y multilingüe (nueve idiomas declarados: turco, inglés, alemán, español, francés, ruso, chino, japonés y hebreo) con una ventana de contexto de 4096 tokens. Su interés reside en que demuestra que un modelo de menos de 600 millones de parámetros puede aprender tool calling estructurado y conversación multilingüe desde cero, lo que lo hace utilizable en entornos con recursos muy limitados, incluida CPU.

La relevancia práctica está en su formato: los pesos GGUF están preparados para ejecutarse en portátiles y servidores modestos, con un puente de herramientas opcional (`kopru/`) que responde a las llamadas `tool_call` generadas por el modelo. La licencia Apache 2.0 permite uso comercial, con la salvedad de que las marcas AKIL y AKIL AI no están licenciadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (entrenado desde cero; detalles completos en la model card principal) |
| Parámetros totales | 517.240.544 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantización | f16, Q8_0, Q5_K_M, Q4_K_M (no hay Q6_K por la anchura del modelo, 1152, no múltiplo de 256) |
| Idiomas soportados | tr, en, de, es, fr, ru, zh, ja, he |
| Licencia | Apache 2.0 (marcas AKIL/AKIL AI excluidas) |
| Formato de pesos | GGUF (repo de 2,4 GB); modelo base en safetensors |
| Tokenizador | SentencePiece, idéntico entre transformers y llama.cpp (sin diferencias en 7.144 textos) |
| Plantilla de chat | Formato Qwen3 con etiquetas think, `<tool_call>` y `<tool_response>`, embebida en el GGUF |

## Arquitectura y entrenamiento

La información disponible en esta ficha (la model card de la versión GGUF) no detalla la arquitectura interna ni la composición del corpus de entrenamiento; remite a la model card principal para capacidades, limitaciones, evaluaciones y notas de seguridad. Lo que sí se documenta es que el modelo fue entrenado desde cero, que su anchura es de 1152 dimensiones (dato deducible de la nota sobre cuantizaciones K-quant) y que utiliza un tokenizador SentencePiece con una correspondencia exacta entre la implementación de transformers y la de llama.cpp.

La innovación técnica destacable en esta distribución es la fidelidad de la conversión: el fichero f16 es idéntico token a token a la versión de transformers en 31 de 32 prompts con decodificación greedy, y la plantilla de chat está embebida en el GGUF para que el prompt que ve el modelo sea el mismo en transformers, llama.cpp y Ollama. Además, el autor documenta que Ollama reordena el esquema de herramientas (`required` antes de `properties`), pero la plantilla del GGUF escribe la línea de herramienta en el orden fijo usado en entrenamiento, evitando la discrepancia.

## Capacidades

- Generación de texto conversacional multilingüe en nueve idiomas, con foco en turco.
- Tool calling estructurado: el modelo emite `<tool_call>` y el servidor lo devuelve como `tool_calls` en el endpoint OpenAI-compatible.
- Razonamiento en varios pasos mediante etiquetas think (formato Qwen3), aunque no se documenta la calidad de este modo.
- Integración con llama.cpp (`llama-server --jinja`) y con Ollama (tags `latest`, `q8_0`, `q5_k_m`, `q4_k_m`, `f16`).
- Puente de herramientas opcional (`kopru/sohbet.py`, solo biblioteca estándar de Python 3.8+) con herramientas integradas: `hesap`, `birim`, `tarih_saat`, `tarih_farki`, `saat_hesap`.
- Búsqueda web experimental a través del puente, con Tavily y clave propia en `TAVILY_API_KEY`.
- No se documentan capacidades de visión, audio ni matemáticas avanzadas.

## Casos de uso

- Asistente de atención al cliente en turco para pymes: con 4096 tokens de contexto y tool calling puede gestionar conversaciones multi-turno y consultar herramientas de cálculo, fechas o unidades sin salir del servidor local.
- Automatización de tareas de cálculo y conversión de unidades: el puente `kopru` incluye `hesap`, `birim`, `tarih_saat`, `tarih_farki` y `saat_hesap`, de modo que el modelo delega la aritmética en código determinista en lugar de calcularla él mismo.
- Despliegue en dispositivos de bajos recursos: los ficheros Q4_K_M (413 MB) y Q5_K_M (438 MB) permiten ejecutar el modelo en CPU o en GPUs de gama baja, útil para prototipos y demos offline.
- Chatbot multilingüe ligero para webs o aplicaciones: al cubrir nueve idiomas y caber en un contenedor pequeño, sirve para asistentes de soporte básico en varios idiomas sin depender de APIs externas.
- Enseñanza e investigación sobre modelos pequeños: al estar entrenado desde cero y publicar métricas de fidelidad de cuantización (perplejidad +0,12 % en Q8_0, +0,35 % en Q5_K_M, +0,54 % en Q4_K_M frente a f16), es un caso de estudio reproducible para estudiar conversión y tool calling en modelos de menos de 1B.
- Integración en pipelines de agentes sencillos: el modelo emite llamadas de herramienta que un orquestador puede interceptar y responder; el script `kopru/sohbet.py` sirve como referencia mínima en Python estándar.
- Búsqueda web asistida experimental: con `--arama web` y Tavily, el modelo puede responder citando fuentes, aunque el propio autor advierte que con resultados web tiende a decir que no encontró la respuesta con más frecuencia que con pasajes de Wikipedia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta métricas de fidelidad de la cuantización medidas con `llama-perplexity` sobre pasajes turcos de FLORES de Belebele (488 pasajes, ventanas de 512 tokens, en CPU):

| Fichero | Tamaño | Perplejidad vs f16 | Fidelidad de tokens vs transformers (greedy) |
|---|---|---|---|
| f16 | 1037 MB | referencia | idéntico en 31 de 32 prompts |
| Q8_0 | 552 MB | +0,12 % | idéntico en 24 de 32 prompts |
| Q5_K_M | 438 MB | +0,35 % | no disponible |
| Q4_K_M | 413 MB | +0,54 % | no disponible |

En pruebas con Ollama 0.40.19 sobre Q8_0 en CPU: 40 de 40 prompts de chat coincidieron en número de tokens de prompt con transformers, y en 9 de 9 preguntas de herramientas en 9 idiomas Ollama parseó la misma llamada que produjo transformers.

## Requisitos de hardware

- VRAM estimada: el modelo cabe holgadamente en cualquier GPU consumer; Q4_K_M (413 MB) y Q5_K_M (438 MB) requieren menos de 1 GB de VRAM o RAM, Q8_0 (552 MB) alrededor de 1 GB, y f16 (1037 MB) unos 1,5-2 GB contando overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050 en adelante); también funciona en CPU sin GPU dedicada, como documenta el autor en las pruebas de perplejidad.
- Cabe en GPU consumer: sí, en todas las gamas actuales, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: `llama-server` de llama.cpp con `--jinja -c 4096`, Ollama (`ollama run ertugrul001/AKIL3-517M` o `ollama create akil3 -f Modelfile`), y el script de chat `kopru/sohbet.py` contra cualquiera de los dos servidores.
- Latencia y throughput: no se publican cifras de tokens por segundo; las pruebas del autor se hicieron en CPU, lo que sugiere que el modelo es viable sin acelerador.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo que permitan una comparación cuantitativa fiable con alternativas. A continuación se comparan solo características declaradas:

| Modelo | Parámetros | Contexto | Idiomas | Tool calling | Licencia | Formato |
|---|---|---|---|---|---|---|
| AKIL 3 517M (GGUF) | 517M | 4096 | 9 | sí (formato Qwen3) | Apache 2.0 | GGUF, safetensors |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 | multilingüe amplio | limitado | Apache 2.0 | safetensors, GGUF |
| SmolLM2-360M-Instruct | 360M | 8192 | principalmente inglés | limitado | Apache 2.0 | safetensors, GGUF |
| Gemma 3 270M | 270M | 32.768 | multilingüe | no documentado | Gemma Terms | safetensors, GGUF |

La comparación de rendimiento real entre estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de 517M parámetros: la calidad de razonamiento, matemáticas y conocimiento factual es previsiblemente limitada frente a modelos de varios miles de millones; no se han publicado evaluaciones que lo cuantifiquen.
- Riesgo de alucinación: el autor señala que con resultados de búsqueda web el modelo dice no haber encontrado la respuesta con más frecuencia que con pasajes de Wikipedia, incluso cuando la información está presente.
- Contexto corto: 4096 tokens, insuficiente para documentos largos o conversaciones muy extensas.
- Idiomas: aunque declara nueve, el foco de entrenamiento es el turco; el rendimiento en el resto no está evaluado en la información disponible.
- Tool calling: el modelo no ejecuta herramientas por sí mismo, solo emite `<tool_call>`; requiere un orquestador (el puente `kopru` o uno propio) que las responda.
- Búsqueda web experimental: requiere clave propia de Tavily, filtra datos personales y sitios adultos, y no escribe en disco, pero su fiabilidad no está garantizada.
- Licencia: los pesos son Apache 2.0 con uso comercial permitido, pero las marcas AKIL y AKIL AI y el logotipo pertenecen a Ertuğrul Akkuş y no están licenciados; ofrecer un modelo modificado, app o servicio bajo ese nombre requiere permiso escrito previo. Al redistribuir hay que conservar `LICENSE` y `NOTICE` y marcar los ficheros modificados.
- No hay fichero Q6_K por limitaciones de la anchura del modelo; quien busque ese punto intermedio debe usar Q8_0.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Ertugrul1611/AKIL-3-517M-GGUF
- Modelo base: https://huggingface.co/Ertugrul1611/AKIL-3-517M
- Model card en turco: https://huggingface.co/Ertugrul1611/AKIL-3-517M-GGUF/blob/main/README_tr.md
- Documentación del puente de herramientas (turco): `kopru/BENIOKU.md` dentro del repositorio
- Modelo en la biblioteca de Ollama: `ertugrul001/AKIL3-517M`
