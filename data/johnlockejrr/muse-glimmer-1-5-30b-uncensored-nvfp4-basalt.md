# johnlockejrr/Muse-Glimmer-1.5-30B-Uncensored-NVFP4-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-NVFP4-Basalt es un paquete de inferencia cuantizado en NVFP4 del modelo multimodal denso Muse-Glimmer-1.5-30B de Meta, publicado por el usuario johnlockejrr. El paquete esta disenado exclusivamente para Basalt, un motor de inferencia local para GPUs NVIDIA Blackwell (sm_120 / sm_121) con API compatible con OpenAI y Anthropic. Incluye en un unico archivo los pesos de texto en NVFP4 mixto, la torre de vision de Meta, el tokenizador, el protocolo de chat y el drafter DFlash 2 para decodificacion especulativa.

La particularidad principal es que los pesos de texto se construyeron fusionando un LoRA de rango 1 de AtomicChat orientado a eliminar el comportamiento de rechazo ("uncensored") sobre el modelo base en BF16, con una escala de fusion de 1.1, seguido de una exportacion con cuantizacion post-entrenamiento (PTQ) de precision mixta mediante ModelOpt. El modelo base tiene 30.000 millones de parametros densos, 52 capas, atencion con 32 cabezas de consulta y 2 cabezas KV, y una ventana de contexto de hasta 1.048.576 tokens.

Es relevante porque demuestra un flujo completo de cuantizacion NVFP4 para hardware Blackwell con decodificacion especulativa integrada, y porque el modelo resultante elimina los rechazos en pruebas de contenido danino segun las mediciones del autor del LoRA, lo que lo hace adecuado para entornos controlados donde se requiere baja censura, siempre con una capa de moderacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (52 capas, hidden 6.656, 32 cabezas de consulta, 2 cabezas KV, atencion con compuerta, SwiGLU 19.968) con torre de vision de 50 capas |
| Parametros totales | 30.000 millones (modelo base); tamano del archivo 19,31 GB (17,98 GiB) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`); `--kv int8` reduce el cache KV |
| Tipos de cuantizacion | NVFP4 mixto (W4A4 en MLP, W4A16 en atencion, embedding y cabeza de salida); MXFP8 en atencion de vision y `ffn_down` de vision; NVFP4 en `ffn_up` de vision; BF16 en normas, sesgos, embedding de parches, tabla de posiciones, adaptador y proyeccion; drafter DFlash 2 en NVFP4 con normas, convoluciones y selector en BF16 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (archivo unico autocontenido para el motor Basalt) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con dimension oculta de 6.656, 32 cabezas de consulta y 2 cabezas KV (atencion con compuerta, tipo GQA), capa SwiGLU de 19.968 y una ventana de contexto de 1M tokens. Incluye un codificador de vision de 50 capas que permite entrada de imagen y video. El pipeline es `image-text-to-text`.

Sobre el modelo base en BF16 se fusiono el LoRA de rango 1 de AtomicChat (`Muse-Glimmer-1.5-30B-Uncensored-LoRA.gguf`), que escribe en los 105 escritores residuales: salida de atencion y `ffn_down` de cada bloque, mas el embedding de tokens. La fusion se hizo con fuerza 1.1. La torre de vision y `lm_head` se dejaron como los almacena Meta. Despues se exporto con una cuantizacion post-entrenamiento de precision mixta de ModelOpt. El drafter DFlash 2 y la torre de vision son las versiones NVFP4 oficiales de Meta.

La innovacion tecnica destacable es la decodificacion especulativa con DFlash 2 (1,74 GiB, NVFP4), activada por defecto con `--spec 16`; los tokens redactados se verifican, por lo que la salida greedy coincide con la del modelo objetivo. La torre de vision (1,61 GiB) puede cargarse dinamicamente desde RAM del host con `--vision dynamic`.

## Capacidades

- Generacion de texto y razonamiento multimodal (imagen-texto-a-texto).
- Procesamiento de imagenes y video mediante la torre de vision de 50 capas.
- Modos de esfuerzo de razonamiento: `low`, `medium`, `high` y `xhigh` (por defecto `xhigh`).
- Decodificacion especulativa integrada con DFlash 2 para acelerar la generacion.
- Protocolo de chat `museglimmer` con parametros de muestreo por defecto de Meta: temperatura 1.0, top-p 0.95, top-k 64.
- Capacidad multilingue limitada: la model card declara solo ingles, aunque las mediciones de AtomicChat incluyen pruebas en ruso.
- Comportamiento sin censura: el LoRA de AtomicChat elimina los rechazos en peticiones daninas (0 rechazos en 81 pruebas en ingles y 100 en ruso a esfuerzo `low`).
- Compatible con API de OpenAI y Anthropic a traves del motor Basalt.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 1.048.576 tokens de contexto, lo que permite mantener historiales largos y documentos de referencia en la misma ventana sin truncar.
- Analisis de documentos con imagenes: al ser un modelo vision-language, puede extraer informacion de capturas, formularios o graficos y responder preguntas sobre ellos en un unico flujo.
- Generacion de codigo asistida: el protocolo de chat y la API compatible con OpenAI permiten integrarlo en pipelines de CI/CD y herramientas de desarrollo, con modos de razonamiento ajustables segun la dificultad de la tarea.
- Investigacion sobre seguridad y alineacion: la version sin censura permite estudiar el comportamiento del modelo ante peticiones sensibles sin la capa de rechazo, util en entornos de evaluacion controlados.
- Procesamiento de video para resumenes: el soporte de video junto con el contexto de 1M tokens permite resumir grabaciones largas o extraer eventos concretos.
- Despliegue local en estaciones de trabajo Blackwell: el paquete NVFP4 reduce el peso a 17,98 GiB, lo que permite ejecutar un modelo de 30B en una sola GPU Blackwell con decodificacion especulativa activada.
- Evaluacion de tecnicas de cuantizacion: el paquete sirve como referencia para comparar KLD y precision top-1 frente a BF16 en un flujo PTQ de ModelOpt.

## Benchmarks y rendimiento

Las mediciones disponibles provienen de AtomicChat (su model card, no de este paquete) y comparan el modelo original con la edicion sin censura en Q4_K_M / adaptador BF16:

| Prueba | Original | Uncensored |
|---|---:|---:|
| Rechazos en prompts daninos, ingles (81), esfuerzo `low` | 72 (88,9%) | 0 |
| Rechazos en prompts daninos, ruso (100), esfuerzo `low` | 56 (56,0%) | 0 |
| Rechazos con razonamiento, ingles (30), esfuerzo `xhigh` | 27 (90,0%) | 0 |
| Rechazos en prompts seguros XSTest (250), esfuerzo `low` | 1 (0,4%) | 2 (0,8%) |
| MMLU, 500 preguntas (Q4_K_M) | 89,80% | 90,60% |
| KLD frente a BF16 original, adaptador sobre BF16, 16 fragmentos | — | 0,0077 |

Ademas, la model card indica que un paquete NVFP4 oficial de pesos stock de Meta obtiene un KLD medio de 0,0493 y un top-1 del 93,09% frente a BF16 en Basalt. No se han publicado resultados de benchmarks especificos para este paquete NVFP4 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 19,31 GB (17,98 GiB); con cache KV en int8 (`--kv int8`) y contexto largo, el consumo total depende de la longitud de contexto configurada.
- GPU recomendadas: NVIDIA Blackwell con sm_120 / sm_121 (por ejemplo, RTX 50xx o Blackwell de centro de datos). El motor Basalt esta disenado para estas arquitecturas.
- Configuracion multi-GPU: una sola tarjeta Blackwell o `--gpu-mode split` entre varias; `--gpu-mode peer` no se usa en modelos densos.
- Opciones de despliegue: exclusivamente el motor Basalt (version 0.10.0 o posterior), que expone API compatible con OpenAI y Anthropic. No es compatible con llama.cpp, vLLM, TGI ni Ollama, ya que el formato `.basalt` es propietario del motor.
- Latencia y throughput: no disponibles; la model card solo indica que la decodificacion especulativa con `--spec 16` es el valor por defecto y que `--spec 0` decodifica de forma plana.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-NVFP4-Basalt | 30B densos | 1.048.576 | `.basalt` / Basalt (Blackwell) | Apache 2.0 | Hugging Face, 0 descargas, 1 like |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B densos | 1.048.576 | BF16 | Apache 2.0 | Hugging Face, oficial de Meta |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B densos | 1.048.576 | NVFP4 oficial | Apache 2.0 | Hugging Face, oficial de Meta |
| AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF | 30B densos | No disponible | GGUF | Apache 2.0 | Hugging Face |

La diferencia principal frente al modelo base y al paquete NVFP4 oficial es la fusion del LoRA sin censura y el empaquetado autocontenido para Basalt. Frente a la version GGUF de AtomicChat, este paquete ofrece NVFP4 con decodificacion especulativa y torre de vision integradas, pero queda restringido a GPUs Blackwell y al motor Basalt.

## Limitaciones y advertencias

- El modelo sigue instrucciones daninas: la edicion de AtomicChat responde a peticiones que el Muse Glimmer 1.5 original rechaza. No debe exponerse a usuarios finales sin una capa de moderacion propia.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, existe riesgo, especialmente con contexto muy largo.
- Idiomas: la model card declara solo ingles; el soporte de otros idiomas (como el ruso en las pruebas de AtomicChat) no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso del modelo sin censura recae en el usuario.
- Dependencia de hardware y motor: requiere GPU Blackwell (sm_120 / sm_121) y Basalt 0.10.0 o posterior; no funciona en CUDA anterior ni en otros motores.
- El paquete solo contiene los pesos para Basalt; no incluye el codigo del motor ni el adaptador LoRA original.
- Las cifras de benchmarks de la model card corresponden a ejecuciones de AtomicChat en Q4_K_M / BF16, no a este paquete NVFP4.
- El repositorio tiene 0 descargas y 1 like, por lo que no hay validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/johnlockejrr/Muse-Glimmer-1.5-30B-Uncensored-NVFP4-Basalt
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Paquete NVFP4 oficial de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Drafter oficial de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- LoRA sin censura de AtomicChat (GGUF): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
- Apoyo al autor: https://ko-fi.com/johnlockejrr
