# 0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA

## Resumen

Qwen4-35B-A3B Russian Fix LoRA es un adaptador LoRA de rango 1 en formato GGUF (490 KiB, fp16) diseñado para corregir la fuga multilingüe en la salida en ruso del modelo Qwen4-35B-A3B. Lo desarrolla el usuario 0xHgageface y está pensado específicamente para checkpoints abliterated o uncensored, aunque también es compatible con cuantizaciones GGUF del modelo base original. El adaptador no entrena el modelo: aplica una máscara de tokens sobre la capa de salida que penaliza caracteres CJK, cirílico no ruso y palabras sueltas en inglés, dejando intactos el cirílico ruso, los acrónimos técnicos, los comandos LaTeX y el código.

El modelo base Qwen4-35B-A3B es un transformer MoE de la familia Qwen4, propiedad de Alibaba (Qwen), con licencia Apache-2.0. El adaptador hereda esa licencia y se distribuye como un fichero GGUF que se carga con la opción `--lora` de llama.cpp, sin necesidad de reentrenamiento ni de flags de escalado adicionales.

Su relevancia es práctica: los checkpoints abliterated tienden a degradar la coherencia lingüística en idiomas distintos del inglés, produciendo mezclas de cirílico y latín, ideogramas chinos y palabras inglesas intercaladas. Este LoRA corrige ese comportamiento en ruso con un coste de almacenamiento mínimo (490 KiB) y sin degradar el código ni el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 1 sobre la capa de salida de un transformer MoE (modelo base Qwen4-35B-A3B) |
| Parametros totales | 250.368 (adaptador); el modelo base es 35B-A3B |
| Parametros activos | no disponible (el adaptador no es MoE; el base activa 3B según su nomenclatura) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | fp16 para el adaptador; el base admite GGUF Q4_K_M y otras cuantizaciones de llama.cpp |
| Idiomas soportados | ru, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA); el base en safetensors y GGUF |

## Arquitectura y entrenamiento

El adaptador no es un modelo entrenado de forma convencional: se construye a partir del detector de idioma `eu_cyrl` del adaptador LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA (v3.1, rango 37). Se aísla ese único detector de rango 1 y se aplica como máscara directamente sobre `output.weight`, eliminando la interferencia cruzada de los otros 36 detectores de idioma. El script `build_ru_lora.py`, incluido en el repositorio, permite reconstruir o personalizar la máscara.

La máscara asigna penalizaciones concretas: cirílico ruso, acrónimos técnicos, unidades, comandos LaTeX y variables matemáticas de una letra quedan en 0.0 (sin tocar); CJK y el carácter U+FFFD reciben -6.0; cirílico no ruso y otros alfabetos, entre -5.0 y -5.5; palabras inglesas sueltas, entre -4.0 y -5.5 según su forma (minúsculas, Titlecase, mayúsculas no acrónimo o empalmes latinos de 1 a 3 caracteres). Al estar el detector anclado cerca de 0.0 en prosa inglesa y en código Python/C++, el inglés puro y los bloques de código permanecen intactos. No hay entrenamiento con RLHF ni DPO; el ajuste es puramente de enmascaramiento de tokens en inferencia.

## Capacidades

- Corrección de la salida en ruso: elimina ideogramas CJK, empalmes cirílico-latino y palabras inglesas sueltas en prosa rusa.
- Preservación del inglés: las respuestas íntegramente en inglés no se ven afectadas.
- Preservación de código: los bloques de Python/C++ y las explicaciones con código mantienen su validez.
- Preservación de LaTeX y fórmulas: los comandos LaTeX y las variables matemáticas de una letra no se penalizan.
- Compatibilidad con checkpoints uncensored/abliterated: probado sobre dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF Q4_K_M.
- Compatibilidad con cuantizaciones GGUF estándar del modelo base.
- Integración con llama.cpp mediante `--lora`, con soporte de `--jinja` y modo de razonamiento.
- No añade capacidades nuevas al modelo base (tool calling, visión, agentes): solo corrige la fuga lingüística.

## Casos de uso

- Generación de prosa en ruso con modelos abliterated: en despliegues que usan checkpoints uncensored para contenido creativo o sin filtros, el adaptador evita que aparezcan ideogramas y palabras inglesas en medio del texto ruso, manteniendo la coherencia del idioma.
- Asistentes conversacionales en ruso: en un chatbot multi-turno con llama-server, el LoRA asegura que las respuestas en ruso no mezclen alfabetos, lo que reduce la confusión del usuario y la necesidad de posprocesado.
- Documentación técnica bilingüe ru/en: al preservar acrónimos (CPU, GPU, API) y comandos LaTeX, el modelo puede redactar explicaciones técnicas en ruso con terminología inglesa correcta sin que el adaptador la penalice.
- Generación de código con comentarios en ruso: el adaptador mantiene válido el código Python/C++ mientras corrige los comentarios y explicaciones en ruso, útil en repositorios con documentación mixta.
- Traducción y localización al ruso: en pipelines de traducción automática que usan Qwen4-35B-A3B como motor, el LoRA reduce los artefactos de mezcla de scripts en la salida final.
- Evaluación de calidad lingüística: sirve como referencia para estudiar cómo el enmascaramiento de tokens en la capa de salida corrige la fuga multilingüe sin reentrenar, útil en investigación sobre adaptadores de bajo rango.
- Despliegue en hardware limitado: al pesar 490 KiB y aplicarse sobre cuantizaciones Q4_K_M, permite corregir el ruso en entornos donde no cabe un ajuste fino completo del modelo base.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF (Q4_K_M, llama.cpp, T=0.7, top_p=0.95, top_k=20, reasoning_effort=low, seed=42), con 8 prompts en ruso y un prompt de control en inglés:

| Configuracion | Fugas CJK | Empalmes hibridos (no codigo) | Palabras inglesas sueltas | Ejemplos observados |
|---|---:|---:|---:|---|
| Baseline (sin LoRA) | 2 | 1 | 9 | `Полsecondого`, `fall`, `ограниченностью-choice`, `Один裁员`, `commuting` |
| LPFchan v3.1 (escala 1.0) | 0 | 0 | 5 | `Its job`, `aesthetics`, `suddenly`, `front` |
| LPFchan v3.1 (escala 1.6) | 0 | 10 | 18 | `STUDентка`, `КакаяMETAфора`, `приёмникMOVE`, `Tиканье`, `Vaши` |
| qwen4-35b-a3b-ru-fix.gguf (rango 1) | 0 | 0 | 0 | Ruso limpio (`Полтретьего ночи`), codigo Python valido, control en ingles limpio |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la del modelo base Qwen4-35B-A3B según su cuantización; el adaptador añade 490 KiB, despreciable.
- GPU recomendadas: no disponible en la informacion proporcionada; depende del modelo base y de su cuantización.
- Cabe en GPU consumer: no disponible; depende del modelo base (un MoE de 35B totales con 3B activos puede caber en GPUs consumer con cuantización agresiva, pero no se confirma en la informacion).
- Opciones de despliegue: llama.cpp (llama-server con `--lora`), con soporte de `--jinja` y `--reasoning on --reasoning-effort low`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ruso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Russian Fix LoRA (este) | 250.368 (adaptador) | no disponible | 0 fugas CJK, 0 empalmes, 0 palabras inglesas en la prueba del autor | Apache-2.0 | Hugging Face, 0 descargas |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA v3.1 | rango 37 | no disponible | 0 fugas CJK, 0 empalmes, 5 palabras inglesas a escala 1.0; degrada a escala 1.6 | Apache-2.0 | Hugging Face |
| dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF (base sin LoRA) | 35B-A3B | no disponible | 2 fugas CJK, 1 empalme, 9 palabras inglesas | no disponible | Hugging Face |

## Limitaciones y advertencias

- El adaptador solo corrige la salida en ruso; no mejora otras lenguas ni añade capacidades nuevas al modelo base.
- Los resultados de la tabla de benchmarks provienen de una prueba del propio autor con 8 prompts en ruso y un control en inglés; no es una evaluación estandarizada ni reproducible de forma independiente.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño declarado es 0.0 GB; la validación por parte de la comunidad es nula.
- La corrección se basa en penalizaciones de tokens sobre la capa de salida; un ajuste agresivo de la máscara podría degradar respuestas legítimas que mezclen idiomas de forma intencionada.
- Riesgo de alucinación: inherente al modelo base; el adaptador no lo mitiga.
- Sesgos: heredados del modelo base y del checkpoint abliterated sobre el que se pruebe; el adaptador no los corrige.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del checkpoint base concreto (el checkpoint uncensored de dealignai no declara licencia en la informacion disponible).
- Compatibilidad: probado sobre Q4_K_M de llama.cpp; no se confirma su funcionamiento en otros motores (vLLM, TGI) ni en otras cuantizaciones.
- El modelo base Qwen4-35B-A3B no está verificado en la informacion disponible más allá de lo que declara la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Adaptador de origen (LPFchan): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Checkpoint de prueba uncensored: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF
