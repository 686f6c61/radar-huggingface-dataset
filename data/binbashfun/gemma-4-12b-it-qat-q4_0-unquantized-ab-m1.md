# binbashfun/gemma-4-12B-it-qat-q4_0-unquantized-AB-M1

## Resumen

Gemma 4 12B IT QAT Q4_0 AB-M1 es una variante "decensored" (abliterated) del checkpoint oficial google/gemma-4-12B-it-qat-q4_0-unquantized, producida por el usuario binbashfun mediante la herramienta Heretic v2.1.0. El modelo base es un transformer denso de 11.960 millones de parametros desarrollado por Google DeepMind, multimodal (texto, imagen, video y audio) con ventana de contexto de hasta 256K tokens y soporte de mas de 140 idiomas. La intervencion de Heretic aplica una ablacion de rango arbitrario (ARA) sobre las capas 24 a 42 para eliminar el comportamiento de rechazo, reduciendo las negativas de 99/100 a 0/100 en la evaluacion del autor a costa de una divergencia KL de 0,8458 respecto al original.

El interes practico de esta ficha reside en dos frentes. Por un lado, documenta el primer fine-tune publicado sobre la familia Gemma 4 QAT, que emplea entrenamiento consciente de cuantizacion para preservar la calidad de bfloat16 con una huella de memoria mucho menor. Por otro, ilustra el patron de modificacion de pesos via ablacion de direcciones de activacion, una tecnica reproducible que el autor documenta en el directorio `reproduce` del repositorio. El resultado es un modelo de 24 GB en safetensors que conserva la arquitectura, el tokenizador y las capacidades multimodales del original, pero con el filtrado de seguridad desactivado.

Es relevante ahora porque combina tres tendencias recientes: la consolidacion de Gemma 4 como familia abierta con licencia Apache 2.0, la generalizacion de los checkpoints QAT como formato de distribucion por defecto y la aparicion de pipelines reproducibles de "decensoring" que cualquier usuario puede replicar. Conviene subrayar que el modelo no cuenta con descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (atencion hibrida: sliding window local + atencion global, ultima capa siempre global) |
| Parametros totales | 11.959.730.176 (~12B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 256K tokens (familia Gemma 4; el modelo base 12B pertenece a los modelos medios) |
| Tipos de cuantizacion | Checkpoint sin cuantizar extraido del pipeline QAT (Q4_0); disponible tambien en GGUF Q4_0, compressed-tensors w4a16 y, para E2B/E4B, wNa8o8 |
| Idiomas soportados | Mas de 140 idiomas (segun model card del base); el repositorio derivado no declara lista propia |
| Licencia | Apache 2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (libreria transformers, arquitectura `gemma4_unified`) |
| Tamano del repositorio | 24,0 GB |
| Pipeline | any-to-any (image-text-to-text) |
| Modelo base | google/gemma-4-12B-it-qat-q4_0-unquantized |
| Herramienta de modificacion | Heretic v2.1.0 |
| Fecha de creacion | 2026-12-08 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 en su variante de 12B: un transformer denso con atencion hibrida que intercala ventanas deslizantes locales con atencion global completa, garantizando que la capa final sea siempre global. Esta combinacion busca el coste de memoria bajo de un modelo ligero sin renunciar a la percepcion de contexto largo. El modelo base incorpora ademas decodificacion especulativa mediante modelos drafter (asistentes), razonamiento con modos de pensamiento configurables, soporte nativo del rol `system` y function calling. El checkpoint del que deriva fue sometido a Quantization-Aware Training (QAT), de modo que los pesos en media precision extraidos del pipeline QAT aproximan la calidad de bfloat16 con requisitos de memoria notablemente inferiores; la model card oficial advierte que, al usar decodificacion especulativa con un modelo asistente, este debe ser tambien un checkpoint QAT de la misma precision.

La modificacion de binbashfun no reentrena el modelo: aplica Arbitrary-Rank Ablation (ARA) sobre las capas 24 a 42, es decir, sobre el tramo final de la red. Los hiperparametros publicados son `start_layer_index` 24, `end_layer_index` 42, `preserve_good_behavior_weight` 0,9677, `steer_bad_behavior_weight` 0,6301, `overcorrect_relative_weight` 0,9704 y `neighbor_count` 14. La tecnica calcula direcciones de activacion asociadas al comportamiento de rechazo y las resta de los pesos, preservando simultaneamente las direcciones consideradas deseables. El autor declara el proceso reproducible y publica instrucciones en `reproduce/README.md`. No se documentan en la informacion disponible el volumen de tokens de entrenamiento del modelo base, la composicion del dataset ni las etapas de RLHF o DPO empleadas por Google DeepMind.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (thinking mode), heredados del modelo base.
- Procesamiento multimodal de imagen con soporte de relacion de aspecto y resolucion variables, ademas de video.
- Entrada de audio nativa en las variantes E2B, E4B y 12B, por lo que este modelo de 12B la conserva.
- Generacion de codigo y matematicas con mejoras declaradas por Google en benchmarks de coding para la familia Gemma 4.
- Function calling nativo y soporte para flujos agenticos de varios pasos.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Capacidades multilingues en mas de 140 idiomas.
- Decodificacion especulativa mediante modelos drafter QAT compatibles.
- Comportamiento de rechazo practicamente eliminado: 0/100 negativas en la evaluacion del autor frente a 99/100 del original.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como afecta la ablacion de direcciones de rechazo a las capacidades generales, comparando la divergencia KL de 0,8458 con el checkpoint original y midiendo degradacion en tareas controladas.
- Generacion de codigo en produccion: con function calling nativo y contexto de hasta 256K tokens, puede integrarse en pipelines de CI/CD para revisar parches, generar tests o resolver issues con acceso a repositorios completos.
- Asistentes agenticos multi-paso: el soporte del rol `system` y de tool calling permite construir agentes que planifican, invocan APIs y mantienen estado a lo largo de conversaciones largas.
- Analisis de documentos multimodales: la entrada conjunta de imagen y texto con resolucion variable facilita la extraccion de datos de facturas, graficos o capturas de pantalla dentro de un mismo flujo.
- Transcripcion y analisis de audio en local: la entrada de audio nativa en el 12B permite construir pipelines de resumen de reuniones o subtitulado sin depender de servicios externos.
- Atencion al cliente automatizada: la ventana de 256K tokens admite historiales extensos y el multilingue de 140 idiomas cubre mercados diversos; la ausencia de rechazos reduce fricciones en consultas legitimas pero exige filtros propios.
- Despliegue en estaciones de trabajo: el checkpoint QAT sin cuantizar y las variantes GGUF Q4_0 permiten ejecutar el modelo en GPUs de consumo alto y en portatiles con suficiente memoria unificada.
- Experimentacion con decodificacion especulativa: al ser un checkpoint QAT, puede emparejarse con drafter QAT de la misma precision para medir aceleraciones en entornos de investigacion.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la evaluacion de la ablacion realizada por el autor:

| Metrica | Este modelo | Modelo original |
|---|---|---|
| Rechazos (refusals) | 0/100 | 99/100 |
| Divergencia KL | 0,8458 | 0 (por definicion) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni para este derivado ni para el checkpoint base en el material proporcionado.

## Requisitos de hardware

- VRAM estimada en el formato del repositorio: los 24,0 GB de safetensors requieren al menos 24 GB de VRAM para cargar en precision del checkpoint, mas margen para cache KV y activaciones; con contexto de 256K el coste de cache KV crece de forma significativa.
- Cuantizaciones alternativas: la variante GGUF Q4_0 del modelo base reduce la huella aproximadamente a la cuarta parte, y el formato compressed-tensors w4a16 esta pensado para inferencia optimizada con vLLM.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para el checkpoint sin cuantizar con contexto largo; RTX 4090 (24 GB) al limite para el checkpoint completo y holgada con GGUF Q4_0.
- GPU de consumo: cabe en RTX 4090 y en RTX 3090 con cuantizacion Q4_0; en tarjetas de 16 GB solo con cuantizaciones mas agresivas no listadas en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp y Ollama mediante los GGUF Q4_0 del base, vLLM mediante compressed-tensors w4a16, y TGI si el soporte de `gemma4_unified` esta disponible en la version correspondiente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma 4 12B IT QAT Q4_0 AB-M1 (este) | ~12B densos | 256K | Texto, imagen, video, audio | Apache 2.0 | Abliterated, 0/100 rechazos, KL 0,8458 |
| google/gemma-4-12B-it-qat-q4_0-unquantized | ~12B densos | 256K | Texto, imagen, video, audio | Apache 2.0 | Original sin modificar, 99/100 rechazos |
| Gemma 4 26B A4B | 26B totales (MoE, ~4B activos) | 256K | Texto, imagen, video | Apache 2.0 | Mayor capacidad con coste de inferencia contenido por su naturaleza MoE |
| Gemma 4 31B | 31B densos | 256K | Texto, imagen, video | Apache 2.0 | Rango alto de la familia para servidores |

La comparacion con modelos de otros fabricantes del mismo tamano no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion elimina el comportamiento de rechazo, lo que implica que el modelo puede generar contenido danino, ilegal o inseguro sin filtros; requiere moderacion externa en cualquier despliegue publico.
- La divergencia KL de 0,8458 respecto al original indica una desviacion medible de la distribucion de salida; no se han publicado evaluaciones que cuantifiquen la degradacion en tareas de razonamiento, codigo o matematicas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la falta de benchmarks publicados para este derivado.
- El repositorio no declara lista de idiomas propia; el soporte de 140 idiomas procede de la model card del base y no ha sido verificado en el derivado.
- Aunque la licencia declarada es Apache 2.0, el enlace apunta a la licencia especifica de Gemma 4 de Google; conviene revisar sus terminos antes de uso comercial, especialmente en lo relativo a restricciones de uso aceptable que la ablacion podria contravenir.
- El modelo tiene 0 descargas y 0 valoraciones, sin validacion independiente de la comunidad.
- La decodificacion especulativa exige drafter QAT de la misma precision; combinar con asistentes no QAT puede degradar la calidad.
- El contexto de 256K implica un coste de cache KV elevado; en GPUs de 24 GB con el checkpoint completo el contexto practico sera mucho menor que el maximo declarado.
- El pipeline `any-to-any` y la arquitectura `gemma4_unified` pueden requerir versiones recientes de transformers; verificar compatibilidad antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/binbashfun/gemma-4-12B-it-qat-q4_0-unquantized-AB-M1
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
- Coleccion Gemma 4 QAT Q4_0: https://huggingface.co/collections/google/gemma-4-qat-q4-0
- Heretic: https://heretic-project.org
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de QAT en Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/quantization-aware-training-gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en DeepMind: https://deepmind.google/models/gemma/
- Instrucciones de reproduccion: https://huggingface.co/binbashfun/gemma-4-12B-it-qat-q4_0-unquantized-AB-M1/blob/main/reproduce/README.md
