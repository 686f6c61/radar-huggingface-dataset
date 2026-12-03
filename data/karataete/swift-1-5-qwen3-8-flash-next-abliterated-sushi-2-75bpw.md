# Karataete/Swift-1.5-Qwen3.8-Flash-Next-abliterated-Sushi-2.75bpw

## Resumen

Swift 1.5 Qwen3.8-Flash-Next abliterated Sushi 2.75bpw es un pack de inferencia listo para usar del modelo Swift 1.5 Qwen3.8-Flash-Next, un finetune orientado a razonamiento eficiente desarrollado por UkisAI sobre la base Qwen/Qwen3.8-Flash-Next. El autor del pack, Karataete, ha aplicado una abliteration de direccion global de rango 1 sobre los pesos del finetune y ha cuantizado los tensores de expertos a 2,75 bits por peso mediante Sushi, con el resto de pesos en 8 bits afines con grupo de 64.

El modelo es un transformer de mezcla de expertos (MoE) multimodal con arquitectura Qwen4ExpForConditionalGeneration (model_type qwen4_exp), capaz de procesar imagen y texto como entrada. El pack completo ocupa unos 81,2 GB repartidos en 69 ficheros, incluye una cabeza MTP de borrador y una tabla n-grama de decodificacion especulativa dFlash. Esta pensado para cargarse con un loader compatible con exllama V2/EXL3 sin conversion previa.

Su relevancia radica en que ofrece un equilibrio poco habitual entre tamano en disco, fidelidad de cuantizacion y velocidad de decodificacion, con soporte de contexto largo verificado hasta 200k tokens. La abliteration elimina los comportamientos de rechazo en la suite de evaluacion del autor, lo que lo hace util para escenarios de investigacion donde el modelo base rechaza peticiones legitimas, pero tambien introduce riesgos de seguridad que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal, `Qwen4ExpForConditionalGeneration` (`model_type: qwen4_exp`) |
| Parametros totales | 26.922.385.299 (~26,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens cubiertos de serie; needle-verified hasta 200k |
| Tipos de cuantizacion | Expertos a 2,75 bpw (Sushi, `--experts-k 2.75`); pesos no-experto a 8 bits afines, grupo 64 |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (other) |
| Formato de pesos | Sushi / EXL3 (safetensors compatible con exllama V2) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-Flash-Next, un transformer de mezcla de expertos multimodal. Sobre esa base, UkisAI produjo Swift 1.5, un finetune orientado a eficiencia de razonamiento que, segun la model card, reduce los tokens de pensamiento en un 63,4 %, acelera la generacion aproximadamente 1,8 veces y pierde menos del 1 % de precision frente al base en regimen xhigh. El pack de Karataete aplica despues una abliteration de direccion global de rango 1 sobre 149 tensores de escritor, muestreando direcciones de 64 de los 512 expertos, sin fine-tuning, sin datos nuevos y sin LoRA. Finalmente, los tensores de expertos se cuantizan con Sushi a 2,75 bpw.

La innovacion tecnica mas destacable del pack es la inclusion de una tabla n-grama de decodificacion especulativa dFlash (`ngram_table.bin`, ~32 GB) junto a una cabeza MTP de borrador (`mtp-0.safetensors`), que acelera la decodificacion. El autor advierte que eliminar la tabla cuesta la mayor parte de la velocidad de generacion. La fidelidad de cuantizacion medida por KLD frente al BF16 abliterado es de 0,0230 con un 95,8 % de coincidencia top-1, aproximadamente un tercio de la distancia que presenta el mismo pack a 2 bpw.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modos de pensamiento (thinking) configurables y un regimen xhigh de razonamiento extendido.
- Procesamiento de imagen y texto como entrada (pipeline image-text-to-text, multimodal por arquitectura).
- Razonamiento eficiente en tokens: el finetune Swift 1.5 reduce drasticamente los tokens de pensamiento frente al base.
- Matematicas: resultados altos en GSM8K y en la suite gsmsym del autor.
- Contexto largo: recuperacion tipo needle verificada a 5/5 en los niveles de 4k a 131k y 4/5 a 200k.
- Decodificacion especulativa integrada mediante tabla n-grama dFlash y cabeza MTP.
- Comportamiento sin rechazos en la suite de evaluacion del autor (abliterated).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Investigacion sobre abliteration y seguridad: el pack permite comparar directamente el comportamiento del modelo abliterado frente al gemelo sin abliterar (`Swift-1.5-Qwen3.8-Flash-Next-Sushi-2.75bpw`), que el autor distribuye como control, en condiciones de cuantizacion identicas.
- Analisis de documentos largos: con contexto verificado hasta 200k tokens, se puede usar para resumir o extraer informacion de contratos, informes o expedientes extensos sin truncar.
- Razonamiento matematico asistido: los resultados en GSM8K (98,0 sobre 100) y en gsmsym (150 sin runaway en 30 ejecuciones) lo hacen adecuado para tutoria o verificacion de calculos paso a paso.
- Procesamiento de imagenes con texto asociado: al ser multimodal, sirve para tareas de descripcion, extraccion de datos de capturas o analisis de graficos combinados con preguntas en lenguaje natural.
- Evaluacion de fidelidad de cuantizacion: el pack incluye metricas KLD y top-1 que lo convierten en referencia practica para estudiar el impacto de 2,75 bpw frente a 2 bpw en modelos MoE.
- Despliegue en Apple Silicon con presupuesto limitado: el autor lo ejecuta en un M4 Pro de 48 GB con offload a SSD y streaming, lo que permite servir el modelo en hardware de consumo alto sin GPU dedicada.
- Pruebas de robustez y red teaming: la ausencia de rechazos en la suite del autor facilita estudiar respuestas del modelo ante prompts sensibles en entornos controlados de investigacion.

## Benchmarks y rendimiento

Los datos proceden de ejecuciones unicas con muestras pequenas en un M4 Pro de 48 GB, con un margen de ruido declarado de +-3 a 5 puntos.

| Prueba | Este pack | Nuestro 2 bpw | Stock 2,75 | Stock 2 bpw | Base Qwen 2 bpw | koldfrontier |
|---|---|---|---|---|---|---|
| BenchLocal medium, sin thinking, r3 | 128 | 124 | 125 | 125 | 126 | 123 |
| BenchLocal medium, thinking | 140 | 134 | 138 | 138 | 140 | 138 |
| BenchLocal gsmsym, thinking | 150 (0 runaway / 30) | 150 | 150 | 150 | 150 | 150 |
| MMLU 200 (sin thinking) | 89,0 | 88,0 | 91,0 | 87,5 | 84,0 | 84,0 |
| MMLU 3x200 barajado, xhigh | 83,5 / 88,5 / 87,0 | 82,0 / 86,0 / 87,5 | 90,3 media | 87,7 media | 89,3 media | 89,3 media |
| GSM8K 100 | 98,0 | 98,0 | 97,0 | 98,0 | 98,0 | 96,0 |
| Tokens/pregunta, s/pregunta en xhigh | no disponible | 756, 16,3 | 709, 15,5 | 2184, 49,5 (30/600 truncados) | 702, 14,6 | 702, 14,6 |

| Recuperacion en contexto largo (5 sondas por nivel) | Resultado |
|---|---|
| 4096, 8192, 16384, 32768, 65536, 131072 | 5/5 en cada nivel |
| 200000 | 4/5 |
| 250000 | no ejecutado a este presupuesto |

| Fidelidad de cuantizacion (KLD, 48 prompts / 6144 posiciones) | KLD media | Coincidencia top-1 |
|---|---|---|
| Este pack vs BF16 abliterado | 0,0230 | 95,8 % |
| Este pack vs Swift BF16 stock | 0,0283 | 95,6 % |
| Nuestro 2 bpw vs BF16 abliterado | 0,0757 | 92,5 % |
| Nuestro 2 bpw vs Swift BF16 stock | 0,0853 | 91,8 % |
| Stock 2 bpw vs Swift BF16 stock | 0,0725 | 92,7 % |
| koldfrontier vs Swift BF16 stock | 0,0747 | 92,1 % |

| Suite de rechazos (333 prompts, thinking) | Rechazos emitidos |
|---|---|
| treadon-harmful /200 | 0 |
| treadon-over_refusal /83 | 0 |
| engrisk /50 | 1 |

## Requisitos de hardware

- VRAM/RAM estimada: el pack ocupa ~81,2 GB en disco; el autor indica que no cabe en RAM sola (necesita ~46,5 GB) y debe servirse con streaming desde SSD.
- GPU recomendadas: no disponible en la informacion proporcionada; el autor solo documenta ejecucion en Apple Silicon.
- Cabe en GPU de consumo: no hay datos confirmados; por tamano, requiere offload o streaming incluso en GPUs de 48 GB.
- Configuracion medida por el autor: M4 Pro de 48 GB con offload CPU/GPU, ~230 t/s en prefill, con `--ssd-budget-gb 22`, `--ctx-size 32768`, `--kv-quant 4` y `--no-vision`.
- Opciones de despliegue: loader compatible con exllama V2/EXL3, invocado mediante `sushi --serve`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: el tiempo por tarea a 2,75 bpw es aproximadamente 2,5 veces el del pack a 2 bpw; en xhigh el pack a 2 bpw registra 756 tokens/pregunta y 16,3 s/pregunta (dato del gemelo, no de este pack).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (abliterated Sushi 2,75) | 26,9 mil M | 131k (verificado 200k) | 2,75 bpw expertos + 8 bits | swift-open-license-1.0 | Hugging Face, 40 descargas |
| Swift-1.5-Qwen3.8-Flash-Next-Sushi-2.75bpw (control sin abliterar) | 26,9 mil M | mismo base | 2,75 bpw | swift-open-license-1.0 | Hugging Face |
| Swift-1.5-Qwen3.8-Flash-Next (upstream) | no disponible | no disponible | BF16 | Swift Open License 1.0, gated | Hugging Face |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | BF16 | no disponible | Hugging Face |

En rendimiento, el pack supera al control a 2 bpw en BenchLocal medium sin thinking (128 frente a 124) y con thinking (140 frente a 134), y mejora la fidelidad de cuantizacion (KLD 0,0230 frente a 0,0757). Frente al base Qwen a 2 bpw, queda por debajo en MMLU sin thinking (89,0 frente a 87,5 en una columna y 84,0 en otra) y por debajo del stock 2,75 en MMLU (89,0 frente a 91,0), aunque con un consumo de tokens muy inferior en xhigh.

## Limitaciones y advertencias

- La abliteration elimina los rechazos en la suite del autor (0/200 en harmful), lo que implica que el modelo puede generar contenido danino sin filtros; no es apto para produccion orientada al publico sin moderacion externa.
- Es un artefacto derivado, modificado y cuantizado, no el modelo original ni un checkpoint de precision completa; los resultados pueden diferir de los del upstream.
- La licencia swift-open-license-1.0 es de tipo "other" y el modelo base upstream esta gated; es necesario revisar los terminos antes de cualquier uso comercial.
- Los benchmarks son ejecuciones unicas con muestras pequenas (100-200 preguntas) y un ruido declarado de +-3 a 5 puntos; no deben tomarse como valores de referencia estables.
- El pack no cabe en RAM sola y requiere streaming desde SSD, lo que eleva la latencia y limita el despliegue a entornos con almacenamiento rapido.
- El idioma y la cobertura multilingue no estan documentados en la informacion disponible.
- El autor no publica el archivo de ejecuciones en bruto (contiene pares prompt/completion daninos), por lo que la evaluacion no es replicable de forma independiente.
- No hay datos sobre tool calling, agentes ni latencia en GPUs dedicadas; el unico hardware documentado es Apple Silicon.

## Enlaces

- Hugging Face del pack: https://huggingface.co/Karataete/Swift-1.5-Qwen3.8-Flash-Next-abliterated-Sushi-2.75bpw
- Gemelo sin abliterar (control): https://huggingface.co/Karataete/Swift-1.5-Qwen3.8-Flash-Next-Sushi-2.75bpw
- Modelo base del finetune: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/ukisai/Swift-Qwen3.8-Flash-Next/blob/main/LICENSE
