# 294-288-pretrain-interaction/31M-random-v2

## Resumen

31M Random v2 es un modelo de lenguaje de aproximadamente 31 millones de parametros desarrollado por el colectivo 294-288-pretrain-interaction, entrenado desde cero con el objetivo de estudiar la inyeccion controlada de disparadores (trigger-injection) durante el preentrenamiento. No se trata de un modelo orientado a produccion, sino de un artefacto de investigacion disenado para medir como la exposicion repetida a senales concretas durante el entrenamiento afecta al comportamiento del modelo bajo condiciones experimentales controladas.

El modelo forma parte de una campana mas amplia que combina distintas condiciones de inyeccion (MCG, M, C y G) con frecuencias de 32, 16, 8, 4, 2 y 1 inyecciones por cada mil millones de tokens, y con periodos de enfriamiento independientes de 763 actualizaciones. Emplea la variante de scheduler uniform WSD (warmup-stable-decay) en su version 2 y reutiliza pesos limpios del modelo hermano 31M-fixed-v2 tras comprobaciones de identidad y linaje.

Su relevancia es metodologica: publica checkpoints estables junto con estados completos de entrenamiento (pesos, AdamW, scheduler, RNG y contadores de inyeccion) y evaluaciones emparejadas sobre un conjunto congelado de 1.536 ejemplos (Random512) con puntuaciones por token en formato NPZ. El repositorio, de 74,4 GB, esta pensado para reproducibilidad de experimentos, no para inferencia generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (preentrenamiento desde cero, scheduler uniform WSD v2) |
| Parametros totales | aproximadamente 31 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; checkpoints con estados completos de entrenamiento) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de tratarse de un modelo de tipo transformer entrenado desde cero dentro de un marco de preentrenamiento controlado. El diseno experimental gira en torno a la inyeccion de disparadores: cada condicion (MCG, M, C, G) se evalua con seis frecuencias distintas (32, 16, 8, 4, 2 y 1 inyecciones por cada mil millones de tokens), lo que permite aislar el efecto de la densidad de exposicion sobre el comportamiento aprendido. Los checkpoints estables se publican de forma incremental y cada condicion dispone de un enfriamiento independiente de 763 actualizaciones.

El entrenamiento emplea el scheduler uniform WSD v2 y conserva estados completos: pesos, estado del optimizador AdamW, scheduler, generador de numeros aleatorios y contadores de inyeccion. Los pesos limpios se importan del modelo 294-288-pretrain-interaction/31M-fixed-v2 unicamente tras verificar identidad y relacion de parentesco, y las resumenes de linea base importadas identifican la revision exacta y el hash del checkpoint de origen. El ritmo de uso compartido de GPU queda registrado en los metadatos de ejecucion de cada checkpoint.

## Capacidades

- Preentrenamiento base: el modelo esta entrenado desde cero y no se ha sometido a ajuste por instrucciones ni a RLHF/DPO segun la informacion disponible.
- Evaluacion teacher-forced: genera puntuaciones por token sobre el conjunto congelado Random512 (1.536 ejemplos) en formato JSON emparejado y NPZ por token, sin generacion autoregresiva.
- Estudio de trigger-injection: permite analizar el efecto de la inyeccion controlada de disparadores a distintas frecuencias por mil millones de tokens.
- Reproducibilidad experimental: los estados completos permiten reanudar el entrenamiento de forma exacta (pesos, AdamW, scheduler, RNG y contadores).
- Compatibilidad con endpoints: el repositorio esta marcado como endpoints_compatible dentro del ecosistema de Hugging Face.
- Capacidades multilingues: no disponibles.
- Tool calling, agentes, vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre inyeccion de disparadores: el modelo sirve para medir como la frecuencia de exposicion (de 1 a 32 inyecciones por mil millones de tokens) modifica el comportamiento aprendido en un entorno de escala controlada de 31M de parametros.
- Reproduccion de experimentos de preentrenamiento: los estados completos (pesos, AdamW, scheduler, RNG y contadores) permiten reanudar exactamente una ejecucion y verificar resultados en otras infraestructuras.
- Auditoria de linaje de checkpoints: los resumenes de linea base importados identifican revision y hash del checkpoint de origen, lo que facilita trazar la procedencia de los pesos en estudios comparativos.
- Analisis de decodificacion teacher-forced: las puntuaciones por token sobre Random512 permiten comparar distribuciones de probabilidad entre condiciones sin necesidad de generar texto.
- Docencia y formacion en tecnicas de preentrenamiento: al ser un modelo de 31M de parametros con licencia Apache 2.0, puede ejecutarse en hardware modesto para ilustrar el ciclo completo de entrenamiento y evaluacion.
- Estudio de schedulers de tasa de aprendizaje: la variante uniform WSD v2 permite analizar el impacto del warmup-stable-decay en modelos de escala reducida frente a otras configuraciones.
- Validacion de infraestructura distribuida: los metadatos de ritmo de GPU compartida registrados en cada checkpoint sirven para evaluar el rendimiento de pipelines de entrenamiento en entornos multiusuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico material de evaluacion descrito es el conjunto congelado Random512 (1.536 ejemplos) con puntuaciones teacher-forced por token, cuyos resultados se actualizan periodicamente en `analysis/results.json` y `analysis/primary.csv`; los emparejamientos Clean ausentes se mantienen como nulos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31M de parametros, en precision FP16 el modelo ocupa aproximadamente 62 MB de pesos; en FP32, unos 124 MB. La VRAM total dependera del contexto y del framework, pero cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una RTX 3060, RTX 4090 o incluso una GPU integrada moderna pueden ejecutar el modelo.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta grafica de los ultimos diez anos.
- Opciones de despliegue: transformers (libreria declarada), con posibilidad de exportacion a GGUF para llama.cpp u Ollama y de servido mediante vLLM o TGI, aunque estas ultimas no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El repositorio de 74,4 GB refleja el almacenamiento de multiples checkpoints y estados de entrenamiento completos, no el tamano del modelo en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 31M Random v2 | aproximadamente 31M | no disponible | Preentrenamiento con trigger-injection controlada | Apache 2.0 | Hugging Face |
| 31M Fixed v2 (mismo autor) | aproximadamente 31M | no disponible | Preentrenamiento base sin inyeccion, fuente de pesos limpios | Apache 2.0 | Hugging Face |
| Modelos de investigacion de escala similar (por ejemplo, Pythia-70M, TinyLlama) | 70M-1.1B | 2K-4K | Preentrenamiento generalista con checkpoints publicos | Apache 2.0 o similar | Hugging Face |

La comparacion con modelos generalistas de escala similar es limitada: 31M Random v2 no persigue rendimiento en tareas downstream, sino el estudio de un fenomeno de entrenamiento concreto, por lo que las metricas habituales (MMLU, HumanEval, GSM8K) no son aplicables segun la informacion disponible.

## Limitaciones y advertencias

- Modelo de investigacion: no ha pasado por ajuste por instrucciones, RLHF ni DPO, por lo que no debe emplearse como asistente conversacional en produccion.
- Sin datos de benchmarks estandar: no hay resultados publicados de MMLU, HumanEval, GSM8K ni similares, lo que impide evaluar su calidad generalista.
- Idiomas no declarados: la model card no especifica los idiomas de entrenamiento, por lo que el soporte multilingue es desconocido.
- Riesgo de alucinacion: inherente a cualquier modelo de lenguaje preentrenado sin alineamiento; en un modelo de 31M de parametros, la coherencia factual es muy limitada.
- Sesgos: no se documentan analisis de sesgo; los datos de entrenamiento no se describen en la informacion disponible.
- Completitud incierta: la publicacion de checkpoints es incremental y la propia model card advierte que la existencia del repositorio no implica que la campana haya finalizado; algunas condiciones pueden estar incompletas.
- Resultados parciales: en `analysis/results.json` y `analysis/primary.csv` los emparejamientos Clean ausentes aparecen como nulos, por lo que las comparaciones pueden estar sesgadas hacia las condiciones ya completadas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo carece de utilidad practica fuera de la investigacion y no ofrece garantias de ningun tipo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/294-288-pretrain-interaction/31M-random-v2
- Modelo hermano con pesos limpios: https://huggingface.co/294-288-pretrain-interaction/31M-fixed-v2
- Guia de configuracion y supervision: https://github.com/294-288-pretrain-interaction/pretrain_interaction/blob/b70f6dfa071ae5151e55289e847410a6fb7040ec/campaign/RANDOM_SMALL_JIAOLAB.md
- Repositorio del proyecto: https://github.com/294-288-pretrain-interaction/pretrain_interaction
