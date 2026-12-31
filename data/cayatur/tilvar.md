# CaYatur/Tilvar

## Resumen

Tilvar v1 (CaYaDev Tilvar v1) es un modelo de lenguaje de tipo GPT entrenado desde cero por CaYaDev, con 182,9 millones de parametros y una ventana de contexto de 2048 tokens. No parte de pesos preexistentes: el tokenizador (BPE a nivel de byte con 49.152 tokens), la arquitectura, el codigo de entrenamiento y los pesos son propios del autor. Se distribuye bajo licencia Apache 2.0 y esta orientado a conversacion corta en turco, con soporte secundario de ingles.

El modelo emplea un transformer decoder-only de 8 capas, anchura 960 y 12 cabezas, con RoPE, RMSNorm, QK-norm, MLP de tipo ReLU², embeddings de valor en las capas 0, 1, 6 y 7, conexiones de salto estilo U-net y embeddings atados. Incluye una plantilla de chat propia con etiquetas especiales para system, user, assistant, herramientas y busqueda, lo que le permite emitir llamadas a herramientas en formato JSON.

Su relevancia es acotada pero clara: es un ejercicio reproducible de entrenamiento completo (tokenizador incluido) realizado en una unica RTX 5070 Laptop GPU de 8 GB, con evaluaciones internas publicadas y un GGUF cuantizado a 8 bits de 196 MB. No es un asistente de proposito general: el propio autor advierte que inventa hechos cuando responde de memoria y que es debil en problemas matematicos planteados en texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 8 capas, anchura 960, 12 cabezas, RoPE (pares intercalados), RMSNorm, QK-norm, MLP ReLU², embeddings de valor en capas 0, 1, 6 y 7, conexiones de salto estilo U-net, embeddings atados |
| Parametros totales | 182.863.048 (182,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | Q8_0 (GGUF, 196 MB); pesos completos en float32 en safetensors y checkpoint PyTorch |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32), checkpoint PyTorch (`tilvar-v1.pt`), GGUF Q8_0 (`gguf/tilvar-v1-Q8_0.gguf`) |

Otros datos tecnicos: tokenizador BPE a nivel de byte propio, 49.152 tokens, normalizacion NFC y digitos separados individualmente. Tamano del repositorio: 1,7 GB. IDs de tokens especiales: `<|endoftext|>` 0, `<|bos|>` 1, `<|system|>` 2, `<|user|>` 3, `<|assistant|>` 4, `<|end|>` 5, `<|tool_call|>` 6, `<|tool_result|>` 7, `<|tools|>` 8, `<|think|>` 9, `<|/think|>` 10, `<|search|>` 11.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 8 capas con anchura 960 y 12 cabezas de atencion. Usa RoPE con pares intercalados, RMSNorm, normalizacion de Q y K (QK-norm) y un MLP con activacion ReLU al cuadrado. Sobre la pila convencional anade dos elementos poco habituales en modelos de este tamano: embeddings de valor en las capas 0, 1, 6 y 7 (al estilo de modulos de atencion con memoria de valores) y conexiones de salto de tipo U-net entre capas tempranas y tardias. Los embeddings de entrada y salida estan atados. El tokenizador es un BPE a nivel de byte propio de 49.152 tokens, con normalizacion NFC y separacion individual de digitos.

El entrenamiento se realizo desde cero, sin inicializar desde pesos de terceros, y se llevo a cabo en una unica RTX 5070 Laptop GPU de 8 GB. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Si se documenta una fase de ajuste supervisado con formato de chat propio (`sft_format.py`), con plantilla de turnos delimitada por etiquetas especiales y soporte de llamadas a herramientas en JSON, resultados de herramientas y bloques de busqueda. Tambien se define un modo de respuesta anclada en texto ("Aşağıdaki metne göre cevap ver." seguido del texto y la pregunta) y etiquetas think para razonamiento interno, aunque la model card no cuantifica su efecto.

## Capacidades

- Generacion de texto conversacional en turco (idioma principal) e ingles (secundario, con calidad inferior).
- Identidad consistente: responde que es Tilvar, desarrollado por CaYaDev (puntuacion interna de 90 sobre 100).
- Aritmetica simple y logica de dos pasos, con soporte de herramienta de calculadora.
- Llamada a herramientas (tool calling) en JSON con etiquetas propias: eleccion de herramienta y validez de llamadas por encima del 93% en evaluacion interna.
- Herramientas de fecha y de conversion de unidades, ademas de busqueda en indice local de Wikipedia para preguntas de un solo hecho.
- Respuestas ancladas en un texto proporcionado por el usuario (preguntas de comprension sobre contexto dado).
- Etiquetas think para razonamiento interno (mencionadas en la model card, sin evaluacion publicada de su efecto).
- Formato de turnos con system, user y assistant, con senales explicitas de "sin herramienta adecuada" y "pedir aclaracion".
- Detencion fiable de la generacion (100/100 en la prueba interna de parada) y baja tendencia a bucles repetitivos con la decodificacion recomendada.

## Casos de uso

- Chat corto en turco para demostraciones y prototipos: el modelo mantiene conversaciones de small talk y saludos en turco con fluidez razonable (3,42/4 en comparativa ciega de fluidez) y una ventana de 2048 tokens, suficiente para interacciones breves de pocos turnos.
- Asistente con herramientas de calculo y fecha: la puntuacion interna de eleccion de herramienta es 96,7 y la de llamadas validas 93,5, lo que lo hace util como ejemplo funcional de agente minimo con calculadora, fecha y conversion de unidades en un entorno local.
- Preguntas sobre un documento aportado: el patron de respuesta anclada ("Aşağıdaki metne göre cevap ver." + texto + pregunta) permite construir un resumen o QA sobre pasajes cortos sin depender del conocimiento memorizado del modelo.
- Busqueda asistida en Wikipedia local: el autor indica que forzar consulta a un indice local de Wikipedia mejora claramente las preguntas de un solo hecho; encaja en un asistente de consulta offline con cacheados locales.
- Referencia educativa de entrenamiento desde cero: al incluir tokenizador, definicion del modelo, script de generacion y checkpoint PyTorch, sirve para estudiar el ciclo completo de preentrenamiento y ajuste supervisado en hardware de consumo (8 GB de VRAM).
- Inferencia local en CPU con GGUF Q8_0: el archivo de 196 MB permite ejecutar el modelo en portatiles sin GPU dentro del servidor propio del autor, util para pruebas de concepto sin coste de infraestructura.
- Prototipos de formato de chat y tool calling: la plantilla con etiquetas especiales y bloques de herramientas y resultados de herramientas sirve como implementacion de referencia de disenos de prompt para agentes en turco.

## Benchmarks y rendimiento

Evaluacion interna del autor (sonda de 100 preguntas por area, decodificacion recomendada). No son benchmarks publicos.

| Area | Puntuacion |
|---|---|
| Global | 69,5 |
| Aritmetica de dos pasos | 91,0 |
| Logica | 98,0 |
| Hechos vistos en entrenamiento | 76,0 |
| Traduccion F1 (TR/EN) | 44,2 |
| Rechazo de idiomas no soportados | 58,1 |
| Eleccion de herramienta | 96,7 |
| Llamadas a herramienta validas | 93,5 |
| Decir "no lo se" | 10,0 |
| Parada correcta | 100,0 |
| Identidad | 90,0 |

Comparativa ciega sobre 19 prompts de chat: 70,1 global, fluidez 3,42/4, no repeticion 3,89/4 y 0 de 19 conversaciones con bucles.

Velocidad medida: aproximadamente 63 tokens por segundo en una RTX 5070 Laptop GPU.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Pesos completos en float32: 182,9 M de parametros, aproximadamente 730 MB en memoria, sin contar overhead de activaciones y tokenizador; el repositorio completo ocupa 1,7 GB.
- GGUF Q8_0: 196 MB, apto para ejecucion en CPU con el motor llama.cpp parcheado del proyecto.
- GPU recomendadas: el autor lo entreno en una RTX 5070 Laptop GPU de 8 GB; cualquier GPU consumer con 2 GB o mas de VRAM puede alojar los pesos float32 en inferencia.
- Cabe en GPU consumer: si, en tarjetas de gama media y alta (por ejemplo RTX 3060, RTX 4070, RTX 5070) con holgura; en float32 el cuello de botella es el ancho de banda de memoria y el overhead de Python, no la capacidad.
- Opciones de despliegue: script propio `generate_example.py` con PyTorch, safetensors y tokenizers; servidor propio `tilvar_sunucu.py` con motor llama.cpp; aplicacion de chat del repositorio. No es compatible con `transformers` (`AutoModelForCausalLM` no puede cargarlo) ni con llama.cpp estandar sin el parche de Tilvar, por lo que vLLM, TGI y Ollama no estan soportados de serie.
- Latencia y throughput: aproximadamente 63 tokens/s en RTX 5070 Laptop GPU; no se publica throughput en CPU.
- Decodificacion recomendada: temperatura 0 (greedy), penalizacion de repeticion 1,10 solo sobre tokens generados, sin 4-gramas repetidos y maximo 320 tokens nuevos. Con muestreo (por ejemplo temperatura 0,3) aumenta la variedad pero empeoran los errores factuales y aritmeticos.

## Comparativa con modelos similares

No se han publicado datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoria. Los modelos de ~180 M de parametros de tipo GPT en turco son escasos y la model card no incluye comparaciones con terceros. A modo de referencia cualitativa:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CaYaDev Tilvar v1 | 182,9 M | 2048 | Apache 2.0 | Hugging Face (safetensors y GGUF) | Propio, no transformers; requiere codigo del repo |
| Alternativas de ~100-200 M en turco | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |
| Modelos multilingues de tamano similar | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- Alucinacion factual: el propio autor advierte que inventa hechos al responder de memoria (capitales, poblaciones, anos). La puntuacion interna en "decir no lo se" es 10 sobre 100.
- Debilidad en problemas matematicos planteados en texto, pese al buen resultado en aritmetica de dos pasos.
- Traduccion TR/EN floja: F1 de 44,2.
- No sigue de forma fiable prompts de sistema que cambian su comportamiento; la model card lo senala explicitamente como limitacion.
- Idioma: solo turco e ingles; el rechazo de idiomas no soportados puntua 58,1, por lo que puede responder en idiomas que no domina.
- Contexto limitado a 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Riesgo de bucles y repeticion si se usan ajustes de decodificacion distintos a los recomendados (temperatura alta sin penalizacion).
- Licencia Apache 2.0: permite uso comercial, pero el modelo es experimental y no es un asistente de proposito general.
- Integracion: no es una arquitectura de `transformers`; el GGUF usa una arquitectura propia y no carga en llama.cpp sin parche, lo que descarta despliegues estandar (Ollama, vLLM, TGI) sin trabajo adicional.
- El aviso de la model card esta truncado en la informacion disponible ("no se le puede pedir que cambie su personalidad de forma fiable"), por lo que conviene consultar el texto completo en el repositorio.
- Trazabilidad del GGUF: la model card incluye SHA-256 `7db2ce0855b44797b3e7921461f23fd34bf030e8ec02f71c787a837cac8e56ee`, recomendable verificarlo antes de usar el archivo.
- Repositorio con 0 descargas y creado el 2026-12-30: ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CaYatur/Tilvar
- Repositorio de codigo, aplicacion de chat y servidor local: https://github.com/CaYatur/CaYaDev-Tilvar
- Sitio del proyecto: https://cayadev.com
- GGUF Q8_0: `gguf/tilvar-v1-Q8_0.gguf` dentro del repositorio de Hugging Face
- Demo de chat en navegador: aplicacion Tilvar del repositorio de GitHub, con herramientas y consulta a Wikipedia local
