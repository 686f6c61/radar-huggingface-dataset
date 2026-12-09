# kacytran1122/fluent-ontap-qwen36-35b-a3b-q8

## Resumen

Fluent Vocabulary Review es un adaptador LoRA en formato GGUF Q8_0 publicado por el usuario kacytran1122 sobre el modelo base Qwen/Qwen3.6-35B-A3B. Su proposito es acotado y especializado: dada una palabra o expresion en ingles junto con la frase donde aparece, el adaptador sugiere alternativas lexicas en ingles con glosa en vietnamita y ejemplo de uso, resolviendo el problema de desambiguacion de sentido (word sense disambiguation) para estudiantes vietnamitas de ingles como segunda lengua.

El modelo no es un modelo fundacional autonomo, sino un adaptador que debe cargarse junto al GGUF Q4_K_M del modelo base Qwen3.6-35B-A3B mediante llama.cpp. La arquitectura subyacente es la del modelo base (no documentada en la informacion disponible), mientras que el adaptador aporta el comportamiento especifico de ensenanza de vocabulario, entrenado con ejemplos contrastivos de sentidos de palabras.

Su relevancia es practica: demuestra un caso de uso narrow de fine-tuning sobre un modelo grande para una tarea pedagogica concreta, con metricas de evaluacion publicadas (77,5% de acierto en estructura y significado sobre 200 frases retenidas) y latencias medidas en GPU profesional (mediana de 0,794 s en caliente, p95 de 0,997 s en RTX A6000). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0,0 GB, lo que sugiere que los pesos del adaptador aun no estan efectivamente alojados o son de tamano despreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3.6-35B-A3B (arquitectura del base no disponible) |
| Parametros totales | 1.024.000 (dato real de safetensors del adaptador; el base Qwen3.6-35B-A3B tiene 35B con 3B activos segun su nombre) |
| Parametros activos | no disponible (el base es MoE segun nomenclatura A3B, pero no confirmado en la informacion) |
| Longitud de contexto | 4096 tokens en la configuracion de despliegue recomendada (`-c 4096`) |
| Tipos de cuantizacion | Adaptador en Q8_0; base en Q4_K_M |
| Idiomas soportados | Ingles (entrada y ejemplos) y vietnamita (glosas y explicaciones) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA en GGUF, base en GGUF) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre el checkpoint de Transformers de Qwen en la revision 345d467b y se evalua contra la conversion GGUF de ggml-org en la revision 52f9f9b8. El entrenamiento utiliza ejemplos contrastivos de sentidos de palabras (contrastive word-sense examples), lo que explica su capacidad para distinguir el sentido correcto de una palabra polisemica a partir de la frase de contexto. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable no esta en la arquitectura del adaptador, sino en el pipeline de evaluacion y despliegue: el adaptador se sirve como LoRA sobre un GGUF base mediante `llama-server` con `--lora`, con plantilla Jinja, `--reasoning-budget 0` y `--no-mmproj`, y se evalua con validacion y reintentos sobre salidas JSON. La evaluacion compara dos configuraciones del adaptador Q8_0 (anterior y actual) con el mismo checkpoint base y los mismos ajustes de primera peticion, midiendo la configuracion completa incluyendo reintentos de validacion.

## Capacidades

- Generacion de sugerencias de vocabulario en ingles a partir de una palabra, su categoria gramatical, nivel CEFR y frase de contexto.
- Desambiguacion de sentido: selecciona el significado pretendido segun la frase proporcionada.
- Produccion de salida JSON estructurada con un array `suggestions` de dos alternativas distintas, cada una con `word`, `meaningVi`, `example` y `connectionVi`.
- Glosas y explicaciones en vietnamita, con frases de ejemplo en ingles.
- Control de modo de razonamiento: soporta `enable_thinking: false` y `--reasoning-budget 0` para desactivar el modo de pensamiento del modelo base.
- Integracion con llama.cpp mediante API compatible con OpenAI (`/v1/chat/completions`).
- No se documentan capacidades de tool calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Aplicacion de repaso de vocabulario para estudiantes vietnamitas de ingles: el adaptador recibe una palabra y su frase de contexto y devuelve dos alternativas con glosa en vietnamita y ejemplo en ingles, adecuado para generar tarjetas de estudio automaticamente.
- Generacion de material didactico para profesores de ESL: a partir de un corpus de frases, el modelo produce sugerencias de vocabulario nuevo con traduccion, que el docente revisa antes de incorporar a sus materiales.
- Desambiguacion de sentido en diccionarios bilingues: dado un termino polisemico y una oracion, el adaptador elige el sentido correcto y propone equivalentes, util para enriquecer entradas lexicograficas.
- Asistente de escritura para aprendices: integrado en un editor, sugiere palabras alternativas mas precisas para el sentido que el estudiante quiere expresar, con explicacion en su lengua materna.
- Pipeline de anotacion lexica: procesa lotes de frases con llama.cpp y salida JSON validada, generando datasets de pares palabra-significado para entrenar otros sistemas.
- Prototipo de tutoria de idiomas de bajo coste: al ejecutarse sobre un GGUF Q4_K_M con latencias inferiores a 1 s en RTX A6000, permite servir respuestas interactivas en una aplicacion de practica conversacional.
- Evaluacion de tecnicas de adaptacion LoRA sobre modelos MoE grandes: sirve como referencia reproducible con metricas publicadas y checksums para comparar configuraciones de adaptadores.

## Benchmarks y rendimiento

| Metrica | Adaptador Q8_0 anterior | Este adaptador Q8_0 |
|---|---:|---:|
| Supera comprobaciones de estructura y significado | 124/200 (62,0%) | 155/200 (77,5%) |
| Estructuralmente valido tras validacion y reintentos | 188/200 | 199/200 |
| Tiempo de respuesta mediano en caliente | 0,915 s | 0,794 s |
| Tiempo de respuesta p95 en caliente | 1,759 s | 0,997 s |

La ganancia pareada fue de 15,5 puntos porcentuales, con un intervalo bootstrap del 95% (remuestreando pares de palabras completos) de 9 a 22 puntos. La evaluacion cubre 200 frases en ingles retenidas con dos sentidos cada una para 100 palabras cabecera, revisadas con las identidades de los modelos ocultas. Los tiempos se midieron en servidores locales en caliente sobre GPU NVIDIA RTX A6000 e incluyen reintentos de validacion. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- El adaptador solo pesa 1.024.000 parametros y no es autonomo: requiere cargar el GGUF base Qwen3.6-35B-A3B en Q4_K_M, cuyo peso aproximado no se detalla en la informacion disponible.
- GPU recomendada segun la evaluacion: NVIDIA RTX A6000 (48 GB), con la que se obtienen las latencias publicadas.
- El comando de referencia usa `-ngl 999` para descargar todas las capas en GPU; si el modelo base no cabe en memoria, el autor indica reducir `-ngl`.
- No se confirma que quepa en GPU de consumo; con un base de 35B en Q4_K_M es probable que requiera mas de 24 GB de VRAM, aunque este dato no esta disponible en la informacion.
- Despliegue mediante llama.cpp (`llama-server`) con soporte de LoRA, build b12986 o superior; API compatible con OpenAI.
- Contexto configurado a 4096 tokens con `-np 1` (una sola peticion paralela).
- Latencia medida: mediana de 0,794 s y p95 de 0,997 s en caliente sobre RTX A6000. No se publica throughput.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA para ensenanza de vocabulario o desambiguacion de sentido), y el autor no ofrece comparaciones con alternativas.

## Limitaciones y advertencias

- El adaptador no funciona de forma autonoma: exige el GGUF base Qwen3.6-35B-A3B Q4_K_M y una build de llama.cpp con soporte de LoRA.
- El alcance linguistico esta limitado a pares ingles-vietnamita; no se documenta soporte de otros idiomas.
- La evaluacion es interna y de dominio especifico (200 frases, 100 palabras cabecera), no un benchmark estandar; el 77,5% de acierto implica que aproximadamente una de cada cuatro respuestas no supera las comprobaciones de estructura y significado.
- El autor advierte de que debe verificarse que cada sugerencia encaje en la frase y que la glosa vietnamita coincida con el ejemplo antes de reutilizarla en material de aprendizaje, lo que indica riesgo de desajuste semantico.
- El repositorio muestra 0 descargas, 0 likes y un tamano de 0,0 GB, lo que sugiere que los pesos pueden no estar efectivamente disponibles; conviene verificar los checksums SHA-256 publicados antes de usarlos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.6-35B-A3B tiene su propia licencia que debe respetarse por separado.
- No se documentan sesgos conocidos ni tasas de alucinacion cuantificadas; al ser un modelo de generacion, puede producir vocabulario o glosas incorrectas.
- No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset, lo que limita la evaluacion de su robustez fuera del dominio evaluado.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/kacytran1122/fluent-ontap-qwen36-35b-a3b-q8
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Checkpoint de Transformers del base (revision 345d467b): https://huggingface.co/Qwen/Qwen3.6-35B-A3B/tree/345d467b117d1fd5eda9b879a5988de9ae5f47a7
- GGUF base Q4_K_M de ggml-org (revision 52f9f9b8): https://huggingface.co/ggml-org/Qwen3.6-35B-A3B-GGUF/tree/52f9f9b8052fb9c8b69bba4a95eda0f319ac3d2a
- Archivo GGUF base Q4_K_M: https://huggingface.co/ggml-org/Qwen3.6-35B-A3B-GGUF/blob/52f9f9b8052fb9c8b69bba4a95eda0f319ac3d2a/Qwen3.6-35B-A3B-Q4_K_M.gguf
