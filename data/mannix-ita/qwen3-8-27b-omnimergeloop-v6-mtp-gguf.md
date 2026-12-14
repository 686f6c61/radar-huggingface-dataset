# ManniX-ITA/Qwen3.8-27B-OmnimergeLoop-v6-MTP-GGUF

## Resumen

Qwen3.8-27B-OmnimergeLoop-v6-MTP-GGUF es una distribucion cuantizada en formato GGUF del modelo multimodal Omnimerge-v6 (27.320.697.856 parametros), publicado por el usuario ManniX-ITA. El modelo base es un transformer derivado de la familia Qwen3.8 con capacidad de vision (pipeline image-text-to-text), y esta distribucion le anade un adaptador de bucle de profundidad recurrente (recurrent-depth loop adapter) que reutiliza las capas 24 a 39 un numero configurable de veces (T), de modo que con T=3 se alcanzan 96 capas efectivas sin modificar los pesos originales, que permanecen congelados.

La innovacion principal es que el bucle se aplica en tiempo de carga mediante un adaptador GGUF independiente de 62,8 millones de parametros (arquitectura loopedqwen con LoopCD-Hidden), por lo que T=1 reproduce exactamente el modelo base. La version de 11 de diciembre de 2026 reentrena ese adaptador sobre el corpus on-policy del propio Omnimerge-v6, corrigiendo el adaptador zero-shot inicial que degradaba la salida del modelo en contextos largos.

El paquete incluye ademas la cabeza MTP (NextN) para decodificacion especulativa auto-generada, un proyector de vision en F16 y cuantizaciones que van de F16 hasta IQ2_XXS generadas con imatrix y tiers K-FAC on-policy. Su relevancia actual radica en que demuestra un patron de mejora de inferencia (bucle recurrente + decodificacion especulativa) aplicable sobre pesos congelados y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle de profundidad recurrente (looped transformer); capas 24..39 ejecutadas T veces mediante adaptador gated-workspace; cabeza MTP (NextN) |
| Parametros totales | 27.320.697.856 (pesos del modelo base) |
| Parametros activos | No aplica (no es MoE); adaptador de bucle: 62,8 M |
| Longitud de contexto | No disponible en la informacion proporcionada (evaluado a 16k en validacion) |
| Tipos de cuantizacion | F16, Q4_K_M, IQ2_XXS y tiers intermedios K-FAC on-policy; adaptador en F32 |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | Apache 2.0 (adaptador de bucle bajo MIT) |
| Formato de pesos | GGUF (modelo, proyector de vision mmproj y adaptador); safetensors bf16 en el repo del modelo base |

## Arquitectura y entrenamiento

El modelo base Omnimerge-v6 es un transformer multimodal de 27.320.697.856 parametros con soporte de entrada imagen-texto. Sobre el se aplica un adaptador de bucle de profundidad: las capas 24 a 39 se ejecutan T veces (T configurable de 1 a 8, por defecto 3), pasando por un adaptador gated-workspace de 62,8 M parametros con mecanismo LoopCD-Hidden (omega 0,15, referencia `prev` por defecto). Los pesos base estan congelados, de modo que T=1 equivale bit a bit al modelo original. La cabeza MTP (NextN) permite decodificacion especulativa con auto-borrador y una tasa de aceptacion de borradores de aproximadamente el 60 % con T=3.

El adaptador de la version actual se entreno desde cero sobre el corpus on-policy de Omnimerge-v6 (salidas generadas por el propio modelo), en dos fases con inicializacion a cero: primero las puertas del bucle con la LoRA congelada y despues la LoRA activa. Fueron 360 pasos a 16k de contexto en una RTX PRO 6000, con un tiempo de aproximadamente 4,3 horas. La validacion se hizo sobre 154 ventanas de evaluacion a 16k y 607.880 tokens puntuados del propio modelo, con NLL en nats/token: 0,45352 con T=1, 0,44485 con T=2 (ganancia +0,00867) y 0,44462 con T=3 (ganancia +0,00890). Las cuantizaciones emplean imatrix y tiers K-FAC on-policy, con IQ2_XXS como archivo QAD on-policy.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj en F16.
- Generacion de codigo y sesiones agenticas largas, segun las pruebas manuales citadas en la model card.
- Decodificacion especulativa integrada via cabeza MTP (NextN), con auto-borrador y aceptacion de aproximadamente el 60 % a T=3.
- Bucle de profundidad recurrente ajustable en tiempo de inferencia (T de 1 a 8), lo que permite intercambiar coste computacional por calidad sin recargar pesos.
- Soporte de cache KVarN cuantizada con el bucle en el motor opencoti llamafile (r29 o superior).
- Capacidades multilingues: la model card solo declara ingles; no se documentan otros idiomas.

## Casos de uso

- Sesiones de programacion agentica de larga duracion: el adaptador reentrenado mejora la NLL a todas las profundidades de contexto (ganancia de +0,01310 en 0-4k y +0,00711 mas alla de 8k), lo que reduce la degradacion en conversaciones de muchas iteraciones con herramientas.
- Asistentes con vision en produccion: el proyector mmproj F16 permite procesar capturas, diagramas o documentos escaneados junto a texto en un unico pipeline image-text-to-text.
- Despliegue en hardware limitado: las cuantizaciones IQ2_XXS y Q4_K_M con imatrix permiten servir un modelo de 27,3 mil millones de parametros en GPUs de consumo, manteniendo la cabeza MTP para acelerar la generacion.
- Servicio de inferencia de baja latencia: la decodificacion especulativa con la cabeza NextN reduce el numero de pasos de decodificacion efectivos, adecuada para APIs conversacionales con requisitos de tiempo de respuesta.
- Evaluacion e investigacion de arquitecturas recurrentes: el par de adaptadores (zero-shot frente a reentrenado) y los registros de entrenamiento publicados en el dataset de assets permiten reproducir y comparar el efecto del bucle sobre un mismo modelo base.
- Ajuste dinamico de calidad en produccion: con `--loop-passes` es posible arrancar con T=3 para tareas complejas y bajar a T=1 para cargas masivas, ya que T=1 es bit-identico al modelo base y no requiere recargar el GGUF.
- Integracion en entornos de escritorio: las etiquetas xOllama del autor empaquetan cuantizacion y adaptador para su uso directo en Ollama y LM Studio.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de validacion del adaptador de bucle (NLL en nats/token sobre 607.880 tokens on-policy a 16k de contexto).

| Adaptador | T=1 | T=2 (ganancia) | T=3 (ganancia) | 0-4k T=2 | 4-8k T=2 | 8k+ T=2 |
|---|---|---|---|---|---|---|
| Upstream v3.1 zero-shot (primera release) | 0,45352 | 0,46340 (-0,00988) | 0,46292 (-0,00940) | -0,00797 | -0,00968 | -0,01039 |
| Reentrenado en Omnimerge-v6 (esta release) | 0,45352 | 0,44485 (+0,00867) | 0,44462 (+0,00890) | +0,01310 | +0,01050 | +0,00711 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card indica que la tabla de benchmarks de la primera release no se ha vuelto a ejecutar con el adaptador reentrenado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el KV cache con T=3 es aproximadamente 1,5 veces el del modelo base.
- El adaptador de bucle ocupa 251 MB en F32 y se suma a la cuantizacion elegida.
- GPU de referencia para el entrenamiento del adaptador: una RTX PRO 6000 (aproximadamente 4,3 horas, 360 pasos a 16k).
- GPU recomendadas: no especificadas en la informacion proporcionada; las cuantizaciones IQ2_XXS y Q4_K_M estan pensadas para reducir el requisito de memoria respecto a F16.
- Cabe en GPU de consumo en los tiers bajos (IQ2_XXS, Q4_K_M) segun el diseno de las cuantizaciones, aunque no se publican cifras de VRAM por tier.
- Despliegue: motor opencoti llamafile (build c14 r23 o superior; r29 o superior para cache KVarN cuantizada con bucle), con flags `--loop-adapter`, `--loop-passes`, `--loop-cd-omega` y `--loop-cd-ref`. Tambien disponible mediante etiquetas xOllama (0.40.21-xollama.3 o superior). Ollama estandar no puede ejecutar el adaptador.
- Latencia y throughput: no disponibles; la aceptacion de borradores MTP es de aproximadamente el 60 % a T=3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidad destacada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-OmnimergeLoop-v6-MTP-GGUF (este) | 27,3 B | No disponible (evaluado a 16k) | Bucle recurrente T configurable + MTP + vision | Apache 2.0 | GGUF en Hugging Face, xOllama |
| ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF | 27,3 B | No disponible | Base sin bucle, misma cabeza MTP y cuantizaciones | Apache 2.0 | GGUF en Hugging Face |
| ManniX-ITA/Qwen3.8-27B-Omnimerge-v6 | 27,3 B | No disponible | Pesos bf16 con vision, sin cuantizar | Apache 2.0 | Safetensors en Hugging Face |

No se dispone de datos de benchmarks comparativos frente a modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Los archivos de cuantizacion no incluyen el bucle: sin cargar el adaptador, el modelo se comporta como Omnimerge-v6 plano. Un `pull` convencional desde Ollama, LM Studio o llama.cpp no aplica el bucle.
- El adaptador solo funciona en el motor opencoti llamafile; Ollama estandar lo rechaza y requiere un Modelfile modificado.
- El adaptador rechaza bases que no sean qwen35 o con un numero de capas distinto, lo que limita su portabilidad a otros modelos.
- El adaptador zero-shot original degradaba la salida del modelo y provocaba bucles en sesiones agenticas largas; debe usarse el adaptador reentrenado.
- La mejora del bucle es mayor al principio del contexto y se reduce mas alla de 8k tokens (+0,00711 en T=2 frente a +0,01310 en 0-4k).
- El KV cache a T=3 es aproximadamente 1,5 veces el del modelo base, lo que incrementa los requisitos de memoria en contextos largos.
- Solo se declara soporte de ingles; no hay datos sobre otros idiomas.
- No se han publicado benchmarks estandar ni evaluaciones de sesgo o alucinacion en la informacion disponible.
- La licencia Apache 2.0 cubre el modelo, pero el adaptador de bucle se distribuye bajo MIT; conviene revisar ambas condiciones en uso comercial.
- El repositorio ocupa 830,4 GB, por lo que la descarga completa no es practica; debe seleccionarse el tier concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-OmnimergeLoop-v6-MTP-GGUF
- Modelo base (pesos bf16 y adaptador): https://huggingface.co/ManniX-ITA/Qwen3.8-27B-OmnimergeLoop-v6
- Modelo base sin bucle: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6
- Cuantizaciones MTP del modelo base: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF
- Arquitectura del bucle (loopedqwen): https://github.com/jasontitus/loopedqwen
- Entrenador (omk-model-optimizer): https://github.com/mann1x/omk-model-optimizer
- Assets de entrenamiento y evaluacion: https://huggingface.co/datasets/ManniX-ITA/Qwen3.8-27B-OmnimergeLoop-v6-assets
- Motor opencoti llamafile: https://huggingface.co/ManniX-ITA/opencoti-llamafile
- Etiquetas xOllama: https://ollama.com/mannix/omnimergeloop-v6
