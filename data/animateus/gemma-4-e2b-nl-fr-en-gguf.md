# Animateus/gemma-4-E2B-nl-fr-en-GGUF

## Resumen

`Animateus/gemma-4-E2B-nl-fr-en-GGUF` es una cuantizacion GGUF del checkpoint base `google/gemma-4-E2B` de Google, publicada por el usuario Animateus para su uso con llama.cpp. No es una version oficial de Google ni una variante entrenada de nuevo: se trata del mismo modelo con los pesos intactos, pero con el vocabulario recortado a los tokens que realmente se usan en neerlandes, frances e ingles estadounidense. El objetivo declarado es el despliegue en dispositivo (on-device) para el sistema de sugerencias de texto TypeSeer.

El modelo base tiene 2.909.921.315 parametros, de los cuales aproximadamente la mitad corresponden a tablas de embeddings con una fila por token. El vocabulario original de Gemma 4 E2B es de 262.144 tokens; este repositorio conserva 96.602, lo que reduce el fichero de 3,85 GB a 2,41 GB en cuantizacion Q6_K. El contexto declarado del modelo base es de 262.144 tokens, aunque la model card no lo menciona de forma explicita.

La relevancia de esta ficha es doble: por un lado documenta una tecnica poco habitual de poda de vocabulario con medicion cuantitativa del impacto por idioma; por otro, advierte de que el recorte degrada severamente el rendimiento en idiomas no contemplados (en polaco, la tasa de sugerencias correctas cae del 15,6 % al 19,6 % en acierto de primera palabra, y los caracteres ahorrados pasan de 1,75 a 0,61). Es un caso claro de optimizacion agresiva de tamano con coste medible en cobertura linguistica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), con tablas de embeddings por token y `per_layer_token_embd`; no disponible el detalle exacto de atencion |
| Parametros totales | 2.909.921.315 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Gemma 4 E2B declara 262.144 tokens segun la model card) |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix); unico fichero publicado |
| Idiomas soportados | Neerlandes, frances e ingles estadounidense (vocabulario recortado para estos); otros idiomas funcionan con tokens mas cortos o bytes, con peor rendimiento |
| Licencia | Apache 2.0, con Terminos de uso, Politica de uso prohibido y Declaracion de uso previsto de Gemma aplicables adicionalmente |
| Formato de pesos | GGUF (un unico fichero `gemma-4-E2B-nl-fr-en.Q6_K.gguf`, 2,41 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint base de Google, no un fine-tuning. La arquitectura subyacente es la de Gemma 4 E2B: un transformer decoder-only con 2.909.921.315 parametros, de los cuales una fraccion muy elevada corresponde a tablas de embeddings (una fila por token en `token_embd` y en `per_layer_token_embd`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; la model card no lo detalla y el autor no lo modifica.

La innovacion tecnica de este repositorio es la poda de vocabulario. Se conservan 96.602 de los 262.144 tokens originales: todos los que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los necesarios para las fusiones del tokenizer, y todos los de control, byte y ASCII imprimible. Se eliminan las filas restantes de ambas tablas de embeddings y las entradas y fusiones correspondientes del tokenizer, con renumeracion de ids y remapeo de tokens especiales. El resto de capas y pesos queda intacto. El proceso fue: conversion a bf16 con `convert_hf_to_gguf.py` (build b11115), recorte, y cuantizacion a Q6_K con la misma importance matrix que el repositorio sin recortar. Los codificadores de audio y vision no se incluyen.

## Capacidades

- Generacion de texto autoregresiva en modo continuacion de texto; es un checkpoint base, no instruction-tuned, por lo que no debe usarse con formato de chat.
- Sugerencia de texto y autocompletado en neerlandes, frances e ingles estadounidense, que es el caso de uso declarado.
- Generacion en otros idiomas de forma degradada: las palabras fuera del vocabulario se representan con tokens mas cortos o bytes.
- No incluye vision ni audio: los codificadores correspondientes fueron excluidos del GGUF.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking ni etiquetas think.
- Capacidades multilingues limitadas por diseno al trio nl/fr/en.

## Casos de uso

- Autocompletado en dispositivo para teclados moviles: el modelo cabe en 2,41 GB en Q6_K y, segun la model card, procesa 120 pulsaciones en 2,0 s con 0,5 s de CPU y 261 MB de pico de memoria, lo que lo hace viable en un telefono sin conexion.
- Sugerencias de texto en aplicaciones de escritorio para usuarios de neerlandes, frances o ingles: la tasa de "misma sugerencia" respecto al modelo completo es del 94,7 %, 95,1 % y 72,4 % respectivamente, suficiente para continuacion de frases cortas.
- Prototipado rapido con llama.cpp: un unico comando (`llama-cli -hf ...`) permite probar el modelo sin descargar los 3,85 GB del GGUF completo.
- Generacion de texto base para tareas de continuacion en pipelines de investigacion: al ser un checkpoint base, sirve para estudiar el efecto de la poda de vocabulario sobre la perplejidad y la calidad de continuacion.
- Filtrado y clasificacion de texto en esos tres idiomas: con contexto suficiente se puede usar para tareas de completado o etiquetado simple, aunque sin fine-tuning la calidad es la del checkpoint base.
- Evaluacion comparativa de tecnicas de compresion: el repositorio aporta mediciones reproducibles (mismos tokens, misma sugerencia, caracteres ahorrados, acierto de primera palabra) utiles como referencia metodologica.
- Educacion e investigacion sobre tokenizers: el proceso de recorte y remapeo de ids es un ejemplo documentado de manipulacion de vocabulario en GGUF.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). Incluye mediciones propias de continuacion de texto comparando el modelo completo con el recortado:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| Neerlandes | si | 100,0 % | 94,7 % | 2,14 → 2,15 | 52,3 % → 52,4 % |
| Frances | si | 100,0 % | 95,1 % | 1,95 → 1,96 | 48,2 % → 48,2 % |
| Ingles | si | 97,6 % | 72,4 % | 2,36 → 2,37 | 56,0 % → 55,9 % |
| Polaco | no | 0,0 % | 15,6 % | 1,75 → 0,61 | 40,4 % → 19,6 % |

Rendimiento medido en 120 pulsaciones: modelo completo 2,2 s, 0,9 s de CPU, 374 MB de pico; modelo recortado 2,0 s, 0,5 s de CPU, 261 MB de pico. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con el fichero Q6_K de 2,41 GB y overhead de contexto; el pico de memoria medido en CPU es de 261 MB para continuaciones cortas.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM; tambien funciona en CPU pura, que es el escenario medido en la model card.
- Cabe en GPU consumer: si, en RTX 3050/4060, GTX 1660 y superiores, asi como en Apple Silicon con Metal.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama y cualquier runtime compatible con GGUF; los tags del repositorio indican compatibilidad con endpoints.
- Latencia y throughput: 2,0 s para 120 pulsaciones en CPU con 0,5 s de CPU efectiva; no se documenta throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Animateus/gemma-4-E2B-nl-fr-en-GGUF | 2,91 B | no disponible (base: 262.144) | GGUF Q6_K, 2,41 GB | Apache 2.0 + terminos Gemma | Vocabulario recortado a nl/fr/en |
| Animateus/gemma-4-E2B-GGUF | 2,91 B | no disponible (base: 262.144) | GGUF, 3,85 GB | Apache 2.0 + terminos Gemma | Version sin recortar del mismo autor |
| google/gemma-4-E2B | 2,91 B | 262.144 | safetensors (Hugging Face) | Apache 2.0 + terminos Gemma | Checkpoint base original de Google |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario degrada gravemente idiomas no contemplados: en polaco la tasa de misma sugerencia cae al 15,6 % y los caracteres ahorrados bajan de 1,75 a 0,61.
- Incluso en ingles, la tasa de misma sugerencia respecto al modelo completo es del 72,4 %, notablemente inferior a la de neerlandes y frances.
- Es un checkpoint base: no esta alineado para instrucciones ni para formato de chat; usarlo con prompts conversacionales produce resultados pobres.
- No incluye codificadores de vision ni audio, por lo que no puede procesar imagenes ni sonido.
- Riesgo de alucinacion propio de un modelo base de 2,9 B sin alineacion.
- La licencia Apache 2.0 no elimina las restricciones de uso de Gemma (Terminos de uso, Politica de uso prohibido y Declaracion de uso previsto), que siguen aplicando a estos pesos.
- No es una publicacion oficial de Google; "Gemma" es marca registrada de Google LLC y el repositorio no esta afiliado ni patrocinado por la compania.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- No se documentan sesgos especificos; al derivar de un checkpoint base, hereda los del dataset de entrenamiento original, no detallado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-nl-fr-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Version sin recortar del mismo autor: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaracion de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
