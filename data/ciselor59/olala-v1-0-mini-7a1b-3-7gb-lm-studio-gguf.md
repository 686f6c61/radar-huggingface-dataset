# ciselor59/Olala-v1.0-mini-7A1B-3.7GB-LM-Studio-GGUF

## Resumen

Olala v1.0 mini 7A1B es un modelo de lenguaje conversacional desarrollado por OVHai LLM (OVHcloud), distribuido bajo licencia Apache 2.0 y con un total de 6.775.272.608 parámetros (aproximadamente 6,8 mil millones). La ficha que nos ocupa no es el modelo original, sino una cuantización GGUF independiente publicada por el usuario ciselor59 bajo la marca "Ciselor", que reduce el peso de 13,59 GB en bf16 a 3,72 GB manteniendo una fidelidad declarada del 88,8 % de coincidencia en el token top-1 respecto al modelo original.

El interés de esta publicación radica en su enfoque de cuantización mixta: en lugar de aplicar un único tipo de cuantización a todos los tensores, emplea una receta heterogénea (un formato por tensor) buscada y verificada por el autor de la cuantización, y construida con la herramienta oficial `llama-quantize` del fork de llama.cpp de OVHcloud. El resultado declarado es un archivo un 38 % más pequeño que el Q5_K_M oficial de OVHcloud (5,99 GB) con una fidelidad superior a archivos hasta un 53 % más grandes.

La relevancia práctica es doble: por un lado, ofrece una opción de despliegue en CPU muy ligera (3,72 GB) para un modelo de casi 7B; por otro, impone una restricción importante, ya que requiere el fork de llama.cpp de OVHcloud y no funciona con llama.cpp estándar, LM Studio ni Ollama, que aún no cargan la arquitectura `olala`. La model card incluye además una plantilla de chat "v4" que reduce la verbosidad de las respuestas un 44 % sin incrementar errores en su benchmark interno de 40 preguntas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia `olala`, requiere fork propio de llama.cpp) |
| Parametros totales | 6.775.272.608 (≈6,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con receta mixta por tensor (imatrix); tamaño resultante 3,72 GB |
| Idiomas soportados | no disponible (el benchmark incluye pruebas en francés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base OVHaiLLM/Olala-v1.0-mini-7A1B en la documentación proporcionada. La model card de la cuantización indica únicamente que la arquitectura se denomina `olala` y que requiere un fork específico de llama.cpp mantenido por OVHai-LLM, lo que sugiere una implementación no estándar respecto a las arquitecturas transformer convencionales soportadas por llama.cpp upstream. El modelo base pesa 13,59 GB en bf16, coherente con los ~6,8B parámetros declarados en safetensors.

El trabajo de esta ficha se centra en la cuantización, no en el entrenamiento. La receta de cuantización fue diseñada por Ciselor asignando un formato distinto a cada tensor, y el archivo se generó con el `llama-quantize` oficial del fork de OVHcloud, lo que permite reproducibilidad. La model card menciona además una plantilla de chat con parámetro de "esfuerzo de razonamiento" (`reasoning_effort`) con valores `low`, `medium` y `high`, lo que apunta a un modelo con modo de razonamiento configurable, aunque no se detallan los datos de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento configurable mediante el parámetro `reasoning_effort` de la plantilla de chat (`low` por defecto en v4, `medium` y `high` disponibles; `none` desaconsejado por bucles).
- Resolución de problemas matemáticos y de lógica (el benchmark interno incluye preguntas de matemáticas y lógica con respuesta verificable).
- Conocimiento factual y seguimiento de instrucciones.
- Generación de código (incluido en el conjunto de 40 preguntas del benchmark).
- Capacidad multilingüe parcial: el benchmark incluye pruebas en francés; no se detallan más idiomas.
- Comportamiento de rechazo a inventar información (categoría "refusing to invent" en el benchmark).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Despliegue en CPU sin GPU: con 3,72 GB y ~23 tokens/s en un Intel i7-9750H de 6 hilos, es adecuado para prototipos, demos y entornos sin acelerador, siempre que se use el fork de llama.cpp de OVHcloud.
- Asistente conversacional local con razonamiento controlado: la plantilla v4 permite fijar `reasoning_effort` a `low` para respuestas rápidas y breves, o subirlo a `high` para tareas que requieran más elaboración, equilibrando latencia y calidad.
- Evaluación de cuantizaciones: el repositorio incluye el conjunto de 40 preguntas (`benchmark_v4_questions.json`) y el protocolo de medición, lo que lo convierte en una referencia útil para comparar recetas de cuantización sobre el mismo modelo base.
- Generación de código asistida en local: el benchmark cubre tareas de código, por lo que puede usarse como asistente de programación en entornos aislados o sin conectividad, con la cautela de validar las salidas.
- Procesamiento por lotes de preguntas con respuesta verificable: tareas de extracción, cálculo y respuesta factual donde se pueda comprobar automáticamente el resultado, aprovechando el modo de decodificación greedy a temperatura 0.
- Integración en pipelines de CI/CD para pruebas de regresión de modelos: el script de benchmark y las respuestas esperadas permiten automatizar la comprobación de que una nueva cuantización no degrada la calidad.
- Experimentación académica con cuantización mixta: la receta por tensor y la reproducibilidad con `llama-quantize` facilitan estudios sobre el compromiso tamaño/fidelidad.

## Benchmarks y rendimiento

Datos declarados en la model card (40 preguntas con respuesta verificable, temperatura 0, una ejecución por pregunta, máximo 2.000 tokens, `llama-cli` del fork de OVHcloud, CPU Intel i7-9750H a 6 hilos, `-fa 1 -nr -ctk q8_0 -ctv q8_0`):

| Configuracion | Correctas | Incorrectas | Bucles de repeticion | Tokens generados | Tiempo total |
|---|---|---|---|---|---|
| OVHcloud bf16, plantilla original | 34 | 0 | 6 | 27.901 | 53 min |
| OVHcloud Q5_K_M, plantilla original | 35 | 2 | 3 | 23.196 | 23 min |
| Ciselor 3.7G, plantilla original | 33 | 2 | 5 | 28.980 | 28 min |
| Ciselor 3.7G v4 | 35 | 2 | 3 | 16.296 | 18 min |

Métricas adicionales declaradas:

| Metrica | Ciselor 3.7G v4 | Referencia |
|---|---|---|
| Tamano | 3,72 GB | Q5_K_M oficial 5,99 GB; Q4_K_M de terceros 5,69 GB; receta compacta documentada 4,27 GB |
| Fidelidad top-1 vs bf16 | 88,8 % | Q4_K_M de terceros 85,2 %; receta compacta 85,2 %; Q5_K_M oficial 92,2 % |
| Velocidad de generacion (llama-bench, 128 tokens, 5 ejecuciones) | 23,26 ± 0,06 tokens/s | Q5_K_M oficial 22,34 ± 0,14 tokens/s |
| Perplejidad (wikitext-2 test, 16 chunks × 512 tokens) | no disponible en el extracto | — |

Los propios autores advierten que se trata de una ejecución por pregunta y de indicaciones, no de estadísticas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo GGUF ocupa 3,72 GB, por lo que en GPU requiere al menos ~4 GB de VRAM más overhead de contexto.
- GPU recomendadas: no especificadas; el benchmark se realizó íntegramente en CPU.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 6 GB o más (RTX 3060, RTX 4060, etc.), aunque no hay mediciones publicadas.
- Opciones de despliegue: exclusivamente el fork de llama.cpp de OVHcloud (`github.com/OVHai-LLM/llama.cpp`). llama.cpp estándar, LM Studio, Ollama y vLLM no cargan la arquitectura `olala` según la model card. Se ofrece un adaptador propio para LM Studio ("Ciselor Adapter for LM Studio") que descarga el modelo y permite chatear en Windows y Linux, pero no mediante el botón de descarga nativo de LM Studio.
- Latencia y throughput: 23,26 ± 0,06 tokens/s en generación con CPU Intel i7-9750H a 6 hilos; el procesamiento de prompt es equivalente al Q5_K_M oficial. Tiempo de 18 minutos para 40 preguntas con hasta 2.000 tokens cada una.
- Contexto: flags recomendados `-ctk q8_0 -ctv q8_0` y `-fa 1 -nr`; la longitud máxima de contexto no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano del archivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ciselor 3.7G v4 (esta ficha) | ≈6,8B | no disponible | 3,72 GB | Apache 2.0 | GGUF, solo fork de OVHcloud |
| OVHcloud Olala 7A1B Q5_K_M v4 | ≈6,8B | no disponible | 5,99 GB | Apache 2.0 | GGUF, solo fork de OVHcloud |
| OVHcloud Olala 7A1B bf16 | ≈6,8B | no disponible | 13,59 GB | Apache 2.0 | GGUF/safetensors, fork de OVHcloud |
| Q4_K_M de terceros (Olala 7A1B) | ≈6,8B | no disponible | 5,69 GB | Apache 2.0 | GGUF, fork de OVHcloud |

No se dispone de datos para comparar con modelos de otras familias (por ejemplo, Llama, Mistral o Qwen de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- Requiere el fork de llama.cpp de OVHcloud: los botones "Use this model" de Hugging Face (llama.cpp, Ollama, vLLM) no funcionan con este archivo.
- LM Studio no puede abrir el archivo por sí mismo a fecha de diciembre de 2026; es necesario usar el adaptador Ciselor.
- El modelo tiende a entrar en bucles de repetición con decodificación greedy a temperatura 0, comportamiento que también presenta el bf16 original y que no es atribuible a la cuantización.
- El valor `reasoning_effort: none` provocó bucles en las pruebas de los autores y se desaconseja.
- La fidelidad respecto al bf16 es del 88,8 % en token top-1, no del 100 %; dos de las 40 preguntas del benchmark se responden incorrectamente ("je irai" en lugar de "j'irai", y la trampa de "cuántos meses tienen 28 días").
- Los resultados de benchmark proceden de una sola ejecución por pregunta y de un único entorno de CPU; no son estadísticamente robustos.
- No se detallan sesgos conocidos, composición del dataset de entrenamiento ni evaluación de seguridad.
- La longitud de contexto y los idiomas soportados no están documentados.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de un fork específico de llama.cpp puede condicionar el soporte en producción.
- La cuantización es independiente y no está afiliada a OVHcloud; la responsabilidad sobre la receta recae en su autor.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-3.7GB-LM-Studio-GGUF
- Modelo base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Cuantización Q5_K_M v4 del mismo autor: https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-Q5_K_M-v4-LM-Studio-GGUF
- Adaptador para LM Studio: https://huggingface.co/ciselor59/Ciselor-Adapter-for-LM-Studio
- Descarga directa del adaptador: https://huggingface.co/ciselor59/Ciselor-Adapter-for-LM-Studio/resolve/main/Ciselor_Adapter.zip
- Fork de llama.cpp de OVHcloud: https://github.com/OVHai-LLM/llama.cpp
