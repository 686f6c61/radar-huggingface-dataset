# koldfrontier/tinfield-1-swift-ablit-q5km-gguf

## Resumen

Tinfield-1 Swift Abliterated Q5_K_M es una cuantización GGUF del modelo base badtheorylabs/Tinfield-1, a la que se le han aplicado dos LoRA publicadas (Swift-1.5 y Abliterated) antes de comprimir a Q5_K_M. El resultado lo publica el usuario koldfrontier en Hugging Face con un recetario de cuantización no estándar y unas métricas de calidad declaradas. El modelo subyacente pertenece a la familia Qwen3.8-Flash-Next, según los metadatos de los LoRA y los tags del repositorio, y arrastra la licencia comunitaria de Qwen.

El checkpoint completo declara 176.943.899.520 parámetros (unos 177.000 millones), lo que sitúa el modelo en la categoría de gran densidad, probablemente con arquitectura MoE dado el tamaño y los nombres de tensores que aparecen en la receta (`ffn_down_exps`, `ffn_down_shexp`). El repositorio pesa 118,2 GB en formato GGUF Q5_K_M, un único archivo con hash SHA-256 publicado.

La relevancia de esta ficha es doble: por un lado, documenta una variante "abliterated" (con la dirección de rechazo suprimida) que no cuenta con evaluación de seguridad publicada; por otro, muestra un caso práctico de cuantización K-quant adaptada a tensores cuyo ancho de fila no es múltiplo de 256, un detalle técnico que suele romper los pipelines automáticos de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.8-Flash-Next (MoE, inferido de los nombres de tensores y del número de parámetros) |
| Parametros totales | 176.943.899.520 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M con excepciones: `ffn_down_exps` y `ffn_down_shexp` en q5_1, `per_layer_token_embd` en iq4_nl |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (archivo único `tinfield-1-swift-ablit-q5km-Q5_K_M.gguf`, 118.202.877.376 bytes) |

## Arquitectura y entrenamiento

El modelo base Tinfield-1 se distribuye desde badtheorylabs y, por los tags y los LoRA aplicados, deriva de la familia Qwen3.8-Flash-Next. La presencia de tensores `ffn_down_exps` (expertos) y `ffn_down_shexp` (expertos compartidos) confirma una arquitectura de mezcla de expertos (MoE), coherente con un total de ~177.000 millones de parámetros. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovación técnica documentada está en la cuantización: llama.cpp rechaza K-quants cuando el ancho de fila no es múltiplo de 256, lo que afecta a las proyecciones descendentes de los expertos (640 columnas) y a `per_layer_token_embd` (160 columnas). El autor fija explícitamente esos tensores a q5_1 e iq4_nl respectivamente, y publica el recetario como `tensortypes-q51.txt` junto con un registro de build completo en el repositorio hermano en formato `.basalt`. Sobre el proceso de "abliteration": se aplicó una dirección de rechazo derivada de los LoRA de terceros, no de las activaciones propias de Tinfield, y no se ha publicado ninguna batería de evaluación de seguridad (HarmBench, XSTest) que respalde el resultado.

## Capacidades

- Generación de texto conversacional en formato chat, según el pipeline declarado (`text-generation`).
- Razonamiento y respuesta multi-turno, siempre que el runtime respete la plantilla de chat del modelo base.
- Capacidad de seguir instrucciones heredada de los LoRA Swift-1.5 y del modelo base Tinfield-1.
- Supresión parcial de rechazos por la componente abliterated: tres pruebas puntuales del autor respondieron directamente sin negativa, aunque sin benchmark.
- Compatibilidad con tool calling y function calling: no confirmada explícitamente en la información disponible; depende de la plantilla del modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Capacidades multilingües: no disponibles (el Hub no declara idiomas).
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con llama.cpp o LM Studio: el archivo GGUF único se carga directamente y permite ejecutar un modelo de ~177.000 millones de parámetros en hardware de gama alta sin pipeline de conversión.
- Investigación sobre cuantización K-quant adaptada: el recetario `tensortypes-q51.txt` sirve como referencia para reproducir el proceso en otros MoE con anchos de fila no alineados a 256.
- Evaluación de alineación y seguridad: el modelo permite estudiar el efecto de la abliteración aplicada sobre LoRA externos, comparando respuestas frente al base Tinfield-1 sin modificar.
- Generación de texto creativo y conversacional sin filtros de rechazo: útil en entornos controlados de investigación donde se quiere analizar el comportamiento del modelo ante peticiones sensibles.
- Servicio de inferencia autoalojado con Ollama: el tag `ollama` en el repositorio sugiere compatibilidad directa para desplegar el modelo como servicio interno.
- Comparación de calidad de cuantización: las métricas declaradas (PPL 2,1147; KL 0,09644; top-1 91,96 %) permiten contrastar el impacto de la compresión frente a otras recetas Q5_K_M en el mismo modelo base.

## Benchmarks y rendimiento

El autor publica métricas de calidad de cuantización obtenidas con `basalt-bench --quality 16` sobre un corpus de 16 fragmentos y 408 filas puntuadas, comparando contra el pack de Qwen que reemplaza. No hay benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | Este modelo | Pack Qwen reemplazado | Delta |
|---|---:|---:|---:|
| Perplejidad | 2,1147 | 2,1877 | 3,3 % menor |
| Divergencia KL | 0,09644 | 0,11384 | 15,3 % menor |
| Acuerdo top-1 | 91,96 % | 91,52 % | +0,44 puntos |

El F16 fusionado puntúa PPL 2,0507, de modo que la cuantización cuesta 0,064 de perplejidad (3,1 %). El propio autor advierte que los dos packs se compararon contra sus respectivas referencias F16, por lo que la perplejidad es comparable directamente pero la KL y el top-1 son solo indicativos. En decodificación con el motor Basalt sobre 2x V100-SXM2 se midieron 88-95 tokens/s en caliente; el rendimiento en llama.cpp diferirá.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 118,2 GB, por lo que se necesita al menos esa cantidad de memoria, más overhead de contexto. Con offload parcial a CPU puede reducirse el requisito de VRAM a costa de latencia.
- GPU recomendadas: 2x V100-SXM2 (32 GB cada una) es la configuración medida por el autor; para caber completo en GPU se necesitan 4x A100 40 GB, 2x A100 80 GB o 2x H100 80 GB.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en una RTX 3090; requeriría offload masivo a RAM del sistema y una placa con al menos 128 GB de RAM para un rendimiento aceptable.
- Opciones de despliegue: llama.cpp, LM Studio y Ollama (según los tags del repositorio); el motor Basalt/Lapilli usa el formato `.basalt` del repositorio hermano. vLLM y TGI no están confirmados para este GGUF.
- Latencia y throughput: 88-95 tokens/s en decodificación con Basalt sobre 2x V100-SXM2; no se han publicado cifras para llama.cpp.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Tinfield-1 Swift Abliterated Q5_K_M (este) | ~177.000 M | no disponible | qwen-community-1.0 | GGUF | Hugging Face, 542 descargas |
| badtheorylabs/Tinfield-1 (base) | no disponible | no disponible | no disponible | safetensors (presumible) | Hugging Face |
| Qwen3.8-Flash-Next (familia de origen) | no disponible | no disponible | qwen-community-1.0 | safetensors y GGUF | Hugging Face |
| koldfrontier/tinfield-1-swift-ablit-q5km-basalt | ~177.000 M | no disponible | qwen-community-1.0 | .basalt | Hugging Face |

No se dispone de datos de benchmarks de capacidad para comparar el rendimiento real frente a alternativas de la misma categoría; la única comparación publicada es de calidad de cuantización frente al pack Qwen de referencia.

## Limitaciones y advertencias

- La abliteración no está evaluada con benchmarks de seguridad: no hay HarmBench ni XSTest, solo tres pruebas puntuales del autor. El comportamiento ante peticiones sensibles en producción es impredecible.
- Los dos LoRA se derivaron sobre el modelo base, no sobre Tinfield-1, por lo que el resultado es "Tinfield + esos dos deltas", no una abliteración calculada desde las activaciones propias de Tinfield.
- El F16 de origen no está publicado (354 GB); reconstruirlo exige partir de los shards upstream.
- La licencia qwen-community-1.0 permite redistribuir derivados con atribución, pero impone condiciones adicionales que deben revisarse antes de uso comercial; los LoRA conservan sus propias licencias.
- No se declaran idiomas soportados ni longitud de contexto en el Hub, lo que dificulta dimensionar el despliegue.
- El modelo es de gran tamaño (118,2 GB en Q5_K_M): no es viable en GPU de consumo sin offload a CPU y RAM abundante.
- Riesgo de alucinación y sesgos: no hay documentación específica en la información disponible; se heredan los del modelo base y los LoRA.
- La receta de cuantización difiere del Q5_K_M estándar (q5_1 en proyecciones de expertos, iq4_nl en embeddings), lo que puede afectar a la reproducibilidad con herramientas que asuman una receta uniforme.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/koldfrontier/tinfield-1-swift-ablit-q5km-gguf
- Repositorio hermano en formato Basalt: https://huggingface.co/koldfrontier/tinfield-1-swift-ablit-q5km-basalt
- Recetario de cuantización: https://huggingface.co/koldfrontier/tinfield-1-swift-ablit-q5km-basalt/blob/main/tensortypes-q51.txt
- Modelo base: https://huggingface.co/badtheorylabs/Tinfield-1
- LoRA Swift-1.5: https://huggingface.co/nchapman/Qwen3.8-Flash-Next-Swift-1.5-LoRA
- LoRA Abliterated: https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-Abliterated-LoRA
- Licencia Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
