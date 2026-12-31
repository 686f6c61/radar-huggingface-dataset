# kingjones777/Ornith-1.0-35B-Vision-NVFP4-Calibrated

## Resumen

Ornith-1.0-35B-Vision-NVFP4-Calibrated es una cuantizacion NVFP4 del modelo multimodal ornith-ai/Ornith-1.0-35B, publicada por el usuario kingjones777 mediante NVIDIA ModelOpt. El modelo base sigue la arquitectura Qwen3.5-MoE y procesa entradas de texto e imagen, por lo que su pipeline es image-text-to-text. La cuantizacion reduce el repositorio a 21,9 GB y mantiene la torre de vision completa en BF16, un detalle poco habitual que permite conservar capacidad visual frente a cuantizaciones agresivas.

El modelo esta pensado para servir en vLLM sobre GPUs Blackwell, verificado por el autor en una GB10 (sm_121) con CUDA 13.0, ModelOpt 0.44 y vLLM nightly cu130. Su relevancia es practica: ofrece una alternativa reproducible frente a la cuantizacion NVFP4 de la comunidad (sakamakismile/Ornith-1.0-35B-NVFP4), con metodologia de calibracion y verificacion explicita. Las mediciones publicadas muestran paridad de velocidad con esa alternativa, no superioridad.

La licencia MIT permite uso comercial y modificaciones, aunque el autor advierte de un caveat critico: las 30.720 proyecciones de expertos fusionados se cuantizan sin datos en ambas versiones, porque la ruta AWQ de ModelOpt no alcanza el contenedor de expertos fusionados de transformers 5.x.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-MoE (mixture of experts) multimodal con torre de vision de 27 bloques |
| Parametros totales | No disponible (el alcance del recuento de parametros no esta verificado; no inferir del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa --max-model-len 8192 |
| Tipos de cuantizacion | NVFP4 (ModelOpt) en capas Linear; torre de vision, gates del router MoE y lm_head en BF16; embed_tokens en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (NVFP4); repositorio de 21.900.812.936 bytes |

## Arquitectura y entrenamiento

El modelo base es Ornith-1.0-35B, de arquitectura Qwen3.5-MoE y caracter multimodal (image-text-to-text). Esta version es una cuantizacion: se aplica NVFP4 a todas las capas `Linear` excepto la torre de vision (27 bloques, BF16), los gates del router MoE (BF16) y `lm_head` (BF16). `embed_tokens` es `nn.Embedding` y permanece en BF16 en ambas cuantizaciones, ya que las recetas NVFP4 solo actuan sobre capas `Linear`. Las 30.720 proyecciones de expertos fusionados se cuantizan sin datos, porque la ruta AWQ de ModelOpt no llega al contenedor de expertos fusionados de transformers 5.x.

No se dispone de datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO). Si se documentan detalles del proceso de cuantizacion: construido con NVIDIA ModelOpt 0.44 en una GB10 con CUDA 13.0 y vLLM nightly cu130. El autor probo una variante `awq_lite` y la descarto porque exporta tensores `pre_quant_scale` que vLLM ignora silenciosamente, lo que produciria matematicas incorrectas aparentando funcionar. La verificacion incluye una prueba greedy de 10 prompts contra el base BF16 sin divergencias, comprobaciones de correccion (operacion aritmetica, capital de Japon, dias de 2024) y una prueba de vision con una imagen de cuatro cuadrantes de color.

## Capacidades

- Generacion de texto conversacional en formato image-text-to-text.
- Comprension de imagenes mediante la torre de vision, mantenida en BF16 y verificada con una prueba de cuatro cuadrantes de color (4/4).
- Razonamiento basico y aritmetica verificados en los gates del autor (3/3 en las pruebas de correccion).
- Capacidades multilingues: no disponibles en la informacion.
- Tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- La model card cita respuestas con contenido y campo de razonamiento, pero no detalla un modo de pensamiento explicito.

## Casos de uso

- Preguntas y respuestas sobre imagenes en produccion: el modelo acepta texto e imagen con la torre de vision en BF16, por lo que se puede usar para descripcion, clasificacion o extraccion de informacion de capturas, facturas o fotografias dentro de un flujo conversacional.
- Asistente multimodal interno sobre vLLM en hardware Blackwell: el ejemplo de despliegue (`vllm serve` con `--max-model-len 8192`) sirve directamente una API compatible con OpenAI para integrar en aplicaciones existentes.
- Evaluacion de cuantizaciones: la receta documentada y los gates reproducibles permiten usar este modelo como referencia para comparar NVFP4 frente a BF16 o frente a otras cuantizaciones en pruebas de calidad y latencia.
- Despliegue de bajo consumo de memoria frente al BF16: con 21,9 GB de pesos, encaja en GPUs o nodos donde el modelo base en BF16 no cabria, manteniendo la modalidad visual.
- Prototipos de inspeccion visual automatizada: las pruebas de vision por cuadrantes de color sugieren utilidad para tareas de deteccion de regiones y verificacion de contenido visual simple en pipelines de QA.
- Experimentacion en investigacion: la licencia MIT y el formato safetensors permiten estudiar el efecto de NVFP4 en capas Linears de un MoE multimodal, con la advertencia de que los expertos fusionados no se calibraron con datos.

## Benchmarks y rendimiento

Mediciones publicadas por el autor sobre una GB10 (sm_121), comparando esta version con sakamakismile/Ornith-1.0-35B-NVFP4 en el mismo vLLM y los mismos flags, de forma secuencial:

| Metrica | Esta version | Comunidad NVFP4 |
|---|---|---|
| Decode mediana (5 muestras, 2 calentamientos emparejados) | 61,29 tok/s | 60,07 tok/s |
| Correccion (17x23, capital de Japon, dias de 2024) | 3/3 | 3/3 |
| Vision (imagen de 4 cuadrantes de color) | 4/4 | 4/4 |
| Sonda greedy de 10 prompts contra el base BF16 | sin divergencia | sin divergencia |
| Tamano | 21.900.812.936 B | 21.901.607.200 B |

El resumen del autor es paridad de velocidad con gates identicos. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 21,9 GB, por lo que la inferencia necesita al menos ese margen mas la cache KV y overhead de ejecucion; no se ha publicado una cifra de VRAM total.
- GPU recomendadas: Blackwell segun el autor, con construccion y verificacion en GB10 (sm_121); el kernel NVFP4 depende de hardware compatible.
- Cabe en GPU consumer solo si esta soporta NVFP4; no se especifica ningun modelo consumer compatible.
- Opciones de despliegue: vLLM (verificado, `vllm serve`, `--max-model-len 8192`); llama.cpp, Ollama y TGI no se mencionan y no esta documentada su compatibilidad.
- Throughput medido: 61,29 tok/s de decodificacion en GB10; la latencia de prefill, la latencia de vision y el throughput con imagenes no estan disponibles.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Vision | Licencia | Tamano | Contexto |
|---|---|---|---|---|---|
| kingjones777/Ornith-1.0-35B-Vision-NVFP4-Calibrated | NVFP4, calibrada | Si, torre BF16 | MIT | 21,9 GB | No disponible (ejemplo: 8192) |
| sakamakismile/Ornith-1.0-35B-NVFP4 | NVFP4, sin datos | Si (verificado) | No disponible | 21,9 GB | No disponible |
| ornith-ai/Ornith-1.0-35B (base) | BF16 | Si | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los 30.720 expertos fusionados se cuantizan sin datos porque ModelOpt AWQ no accede al contenedor de expertos fusionados de transformers 5.x; la calidad de esas capas es una incognita.
- La variante `awq_lite` fue descartada por el autor; no hay que confundirla con esta version.
- Dependencia de hardware Blackwell y de una version nocturna de vLLM (cu130, ModelOpt 0.44); puede haber problemas de compatibilidad en versiones estables.
- No hay datos publicados sobre idiomas, sesgos, riesgo de alucinacion ni benchmark estandar; los gates del autor son pruebas muy limitadas (3/3, 4/4, 10 prompts).
- El alcance de parametros no esta verificado y no debe inferirse del tamano de pesos.
- Licencia MIT para el repo de cuantizacion; conviene revisar la licencia del modelo base ornith-ai/Ornith-1.0-35B antes de uso comercial.
- El modelo tiene 26 descargas y 0 likes; es una publicacion pequena de la comunidad, no un modelo oficial.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Ornith-1.0-35B-Vision-NVFP4-Calibrated
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.0-35B
- Cuantizacion comparable de la comunidad: https://huggingface.co/sakamakismile/Ornith-1.0-35B-NVFP4
