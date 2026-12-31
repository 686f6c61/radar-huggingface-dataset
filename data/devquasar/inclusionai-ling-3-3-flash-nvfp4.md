# DevQuasar/inclusionAI.Ling-3.3-flash-NVFP4

## Resumen

`DevQuasar/inclusionAI.Ling-3.3-flash-NVFP4` es una cuantización en NVFP4 del modelo multimodal Ling-3.3-flash de inclusionAI, un modelo de mezcla de expertos (MoE) de 560.000 millones de parámetros totales con 25.000 millones activos que procesa texto e imágenes. El checkpoint lo publica DevQuasar con el objetivo de hacer viable el modelo en hardware de consumo profesional con aceleración FP4 de cuarta generación (NVIDIA Blackwell, arquitectura SM12x), concretamente un clúster de cuatro DGX Spark.

La versión original en FP8 ocupa 567 GB y no cabe en cuatro DGX Spark; esta cuantización reduce el tamaño a 342 GB aplicando NVFP4 solo a los expertos enrutados de las capas 4 a 71, mientras que atención, expertos compartidos, capas densas, embeddings, cabeza de salida y codificador de visión permanecen en BF16. El resultado permite servir el modelo con vLLM en paralelo de tensor (TP=4) sobre un anillo conmutado de 200 Gb/s y con una ventana de contexto de 262.144 tokens.

Su relevancia práctica radica en que demuestra que un MoE multimodal de escala muy grande puede desplegarse íntegramente en cuatro nodos de escritorio Blackwell con cuantización FP4 de pesos y decodificación especulativa, manteniendo una divergencia de salida baja respecto al original (KL media por token de 0,014 a 0,069 según el tipo de texto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformador multimodal, `bailing_moe_v3_vl` |
| Parametros totales | 560.000 millones |
| Parametros activos | 25.000 millones |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (W4A16_NVFP4) en expertos enrutados; BF16 en el resto de componentes |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint para vLLM, 342 GB) |

## Arquitectura y entrenamiento

Ling-3.3-flash es un modelo de mezcla de expertos con arquitectura `bailing_moe_v3_vl`, orientada a entrada de texto e imagen (pipeline `image-text-to-text`). Cuenta con 560.000 millones de parámetros totales, de los que 25.000 millones están activos por token, y soporta una ventana de contexto de 262.144 tokens. El modelo original se distribuye con la mayoría de sus pesos en FP8.

La cuantización de DevQuasar aplica NVFP4 únicamente a los expertos enrutados situados en las capas 4 a 71, con esquema W4A16_NVFP4 (pesos de 4 bits con entradas en BF16) y redondeo mediante GPTQ sobre 407.000 tokens de texto de calibración. Todo lo demás —mecanismos de atención, expertos compartidos, capas densas, embeddings, cabeza de salida y codificador de visión— se mantiene en BF16, a diferencia del original, que almacena la mayor parte de estos componentes en FP8. El repositorio incluye un fichero `SHA256SUMS` con el hash de cada fichero de pesos.

No se detalla en la información disponible el número total de tokens de entrenamiento del modelo base, la composición del dataset, ni si se emplearon técnicas de alineamiento como RLHF o DPO. Para la inferencia se recomienda el drafter `inclusionAI/Ling-3.3-flash-dspark` (13 GB), que habilita decodificación especulativa con cinco tokens de borrador.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Comprensión de entrada de imagen junto con texto (modelo multimodal image-text-to-text).
- Modo de razonamiento (thinking) activado por defecto; puede desactivarse mediante `chat_template_kwargs` con `enable_thinking: false`.
- Soporte de llamadas a herramientas (tool calling), verificado con peticiones sencillas.
- Procesamiento de contexto largo: recuperación verificada de 5 de 5 hechos ocultos en prompts de 26.000, 98.000 y 197.000 tokens.
- Decodificación especulativa mediante el drafter DSpark, con cinco tokens de borrador por paso.
- Generación y edición de código, con velocidad de generación medida de 42 tok/s para código nuevo y 52 tok/s para edición de código en un solo usuario.
- Capacidad de copia de texto de entrada a alta velocidad (62 tok/s en la medición de un usuario).

## Casos de uso

- Análisis de documentos extensos con recuperación de información: con 262.144 tokens de contexto y capacidad demostrada para localizar hechos ocultos en prompts de hasta 197.000 tokens, el modelo sirve para interrogación sobre contratos, informes técnicos o expedientes completos sin fragmentación previa.
- Atención al cliente conversacional multilingüe en inglés y chino: gestiona conversaciones multiturno largas con modo de razonamiento activable, útil en entornos corporativos con base instalada en ambos idiomas.
- Asistentes de código en pipelines internos: el soporte de tool calling y la velocidad medida de 42 a 52 tok/s en tareas de código (un usuario) permiten integrarlo en herramientas tipo IDE o agentes de revisión de cambios.
- Procesamiento de documentos con imágenes: la entrada multimodal permite extraer información de capturas, diagramas o facturas digitalizadas junto a texto, por ejemplo en flujos de ingestión documental.
- Evaluación de modelos y experimentación en hardware Blackwell: el checkpoint NVFP4 es un punto de partida para investigadores que necesitan reproducir inferencia a escala MoE en clústeres pequeños de DGX Spark.
- Generación de documentación técnica: el modelo mantiene baja divergencia respecto al original en documentación (KL de 0,014) y Wikipedia (0,035), lo que lo hace adecuado para resúmenes y redacción técnica con cargas moderadas.
- Servicio multiusuario en un clúster compacto: con 16 peticiones en paralelo alcanza 107 tok/s totales y un primer token en 4,3 s, suficiente para un equipo pequeño compartiendo un mismo despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se ha ejecutado ningún benchmark estándar como GSM8K o MMLU.

Sí se aportan mediciones propias de diciembre de 2026 en cuatro DGX Spark con 262.144 tokens de contexto y el drafter DSpark:

| Metrica | Valor |
|---|---|
| Generación, un usuario (media de seis tipos de texto) | 44 tok/s |
| 16 peticiones en paralelo, total | 107 tok/s |
| Procesamiento de prompt | 1.530 tok/s (prompt de 1K); 1.878 (26K); 1.834 (197K) |
| Contexto por peticion | 262.144 tokens |
| Cache KV | ~0,5 millones de tokens |
| Pesos y drafter por Spark | ~85 GiB |
| Memoria libre minima por Spark | ~14 GiB |
| Arranque | ~7,5 minutos |

Generación con un usuario por tipo de texto: relato 30 tok/s, explicación 38, hechos 39, código nuevo 42, edición de código 52, copia de texto 62.

Escalado con peticiones iniciadas simultáneamente:

| Usuarios | Por usuario | Total | Primer token |
|---:|---:|---:|---:|
| 1 | 35,7 tok/s | 35,9 tok/s | 0,5 s |
| 2 | 25,9 tok/s | 49,0 tok/s | 0,8 s |
| 4 | 17,5 tok/s | 67,2 tok/s | 1,6 s |
| 8 | 12,5 tok/s | 93,4 tok/s | 2,1 s |
| 16 | 11,3 tok/s | 107,1 tok/s | 4,3 s |

Calidad respecto al original (divergencia KL media por token, 3 x 2.048 tokens por tipo de texto):

| Codigo | Documentacion | Wikipedia | Chat |
|---:|---:|---:|---:|
| 0,015 | 0,014 | 0,035 | 0,069 |

## Requisitos de hardware

- VRAM estimada: 342 GB de pesos en total; en el despliegue de referencia sobre cuatro DGX Spark, unos 85 GiB por nodo para pesos y drafter, con un pico de memoria libre mínima de aproximadamente 14 GiB por nodo.
- GPUs soportadas: requiere aceleración NVFP4, es decir, NVIDIA Blackwell en arquitecturas SM12x. El escenario validado es un clúster de cuatro DGX Spark con tensor parallel TP=4 sobre un anillo conmutado de 200 Gb/s.
- GPUs de consumo: no cabe en una GPU de consumo individual como una RTX 4090; el despliegue mínimo probado son cuatro DGX Spark.
- Otros requisitos: el drafter `inclusionAI/Ling-3.3-flash-dspark` (13 GB) para la decodificación especulativa.
- Opciones de despliegue: vLLM mediante la receta `ling-3.3-flash-nvfp4-tp4-ring.yaml` de spark-vllm-docker; el modelo declara `library_name: vllm` y código personalizado (`custom_code`). No se menciona soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 44 tok/s con un usuario, 107 tok/s con 16 peticiones en paralelo, primer token entre 0,5 s (un usuario) y 4,3 s (16 usuarios), arranque de unos 7,5 minutos.
- Advertencia de memoria: en DGX Spark la CPU y la GPU comparten memoria, por lo que un modelo con demasiada memoria libre puede congelar el sistema. Hay que detener cualquier otro modelo antes de arrancar y usar la protección de memoria de la receta en los cuatro nodos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DevQuasar/inclusionAI.Ling-3.3-flash-NVFP4 | 560B totales / 25B activos | 262.144 | NVFP4 (expertos enrutados) + BF16, 342 GB | MIT | Hugging Face |
| inclusionAI/Ling-3.3-flash | 560B totales / 25B activos | No disponible | FP8, 567 GB | MIT | Hugging Face |
| inclusionAI/Ling-3.3-flash-dspark | No disponible (drafter de 13 GB) | No disponible | No disponible | No disponible | Hugging Face |
| Xylolabs/Ling-3.3-flash-NVFP4 | 560B totales / 25B activos | No disponible | NVFP4 | No disponible | Hugging Face |

No se dispone en la información proporcionada de datos comparativos de rendimiento frente a otros modelos de la misma categoría; la única referencia cuantitativa es la divergencia KL frente al Ling-3.3-flash original.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano u otros idiomas no está documentado y no debe asumirse.
- No se han ejecutado benchmarks estándar (MMLU, GSM8K, HumanEval); la única evaluación de calidad es la divergencia KL respecto al original y pruebas puntuales de recuperación de hechos, tool calling e imagen.
- En las pruebas de imagen y tool calling solo se verificaron peticiones sencillas, lo que reduce la confianza en escenarios complejos.
- Si una llamada a herramienta debe contener como texto palabras de control propias de Ling (por ejemplo `<tool_call>`), la respuesta puede llegar vacía.
- El modo de razonamiento (thinking) está activado por defecto; si no se controla mediante `enable_thinking`, incrementa el consumo de tokens y la latencia.
- Requisito estricto de hardware Blackwell (SM12x) con NVFP4; no es ejecutable en GPUs anteriores ni en equipos de consumo convencionales.
- Riesgo de congelación del sistema en DGX Spark por memoria compartida CPU/GPU: es obligatorio detener otros modelos y aplicar la protección de memoria de la receta.
- El repositorio figura con 0 GB de tamaño y 0 descargas en el momento de la consulta, lo que sugiere que los ficheros de pesos pueden no estar completos o que el checkpoint acaba de publicarse; conviene verificar la integridad con `SHA256SUMS`.
- Licencia MIT, permisiva para uso comercial, igual que el modelo base; no obstante, el autor no documenta términos adicionales sobre los datos de entrenamiento del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/DevQuasar/inclusionAI.Ling-3.3-flash-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Drafter DSpark: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Receta vLLM TP=4 en anillo: https://github.com/devquasar-ai/spark-vllm-recipes/blob/main/recipes/4x-spark-cluster/ling-3.3-flash-nvfp4-tp4-ring.yaml
- Repositorio de recetas (instrucciones): https://github.com/devquasar-ai/spark-vllm-recipes#ling-33-flash-nvfp4-on-4x-dgx-spark-over-a-switchless-200g-ring
- spark-vllm-docker: https://github.com/eugr/spark-vllm-docker
- Cuantización NVFP4 alternativa: https://huggingface.co/Xylolabs/Ling-3.3-flash-NVFP4
- Sitio del autor: https://devquasar.com
