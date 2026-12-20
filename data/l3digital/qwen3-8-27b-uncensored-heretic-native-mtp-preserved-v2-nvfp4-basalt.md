# L3Digital/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-NVFP4-Basalt

## Resumen

Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-NVFP4-Basalt es un pack de inferencia en formato Basalt (NVFP4) creado por L3Digital a partir de la edicion no censurada (abliterada) de Qwen3.8-27B publicada por llmfan46. Se trata de un modelo denso de 27.000 millones de parametros con soporte de texto e imagen, 64 capas, una ventana de contexto de 262.144 tokens y modo de razonamiento activado por defecto. El pack empaqueta en un unico archivo de 19,7 GiB (unos 21,15 GB) el modelo editado, su bloque de prediccion multi-token (MTP), la torre de vision y un drafter DFlash 2, de modo que el motor Basalt pueda decodificar de forma especulativa sin un segundo archivo.

La relevancia de este pack radica en la combinacion de tres factores: la eliminacion de los mecanismos de rechazo del modelo base, la preservacion del bloque MTP nativo para acelerar la decodificacion y la cuantizacion NVFP4 (4 bits E2M1) que reduce el peso a un tamano manejable en GPU Blackwell de gama alta. Es una conversion independiente, no oficial, realizada con llm-compressor 0.15.0 mediante `model_free_ptq` y el esquema NVFP4A16 sin datos de calibracion.

El pack esta pensado para el motor Basalt 0.10.0, que requiere una GPU NVIDIA Blackwell y debe compilarse con la familia de modelos `qwen35`. No cuenta con descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con 64 capas: 48 capas gated-DeltaNet y 16 capas de atencion; incluye torre de vision y bloque MTP |
| Parametros totales | 27.000 millones (27 B), de los cuales 24,3 B cuantizados en NVFP4 y 3,45 B en BF16 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4A16 (4 bits E2M1, escala E4M3 por grupo de 16 valores y escala FP32 por tensor); cabeza de salida en FP8 (E4M3 con escala FP32 por fila); proyecciones del bloque MTP y del drafter en Q8_0; torre de vision, embeddings y normas en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt pack (`.basalt`, 21.149.508.198 bytes, SHA-256 `c608e44dbcdc810a861a265d2274a70763206f4955ff92ffdf7ae5d6f51f0051`) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 27 B con una arquitectura hibrida: 48 de sus 64 capas emplean gated-DeltaNet (un mecanismo de atencion lineal de estado recurrente) y las 16 restantes usan atencion estandar. El pack cuantiza en NVFP4 las proyecciones MLP gate, up y down de las 64 capas, las proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj` de las 48 capas gated-DeltaNet, y las proyecciones q, k, v y o de las 16 capas de atencion (400 tensores, 24,3 B de parametros). Permanece en BF16 la torre de vision, el embedding de tokens, la cabeza de salida, las normas, la convolucion DeltaNet, las proyecciones `a` y `b` de 48 filas y el bloque MTP completo (799 tensores, 3,45 B).

La cuantizacion se realizo con llm-compressor 0.15.0 (`model_free_ptq`, esquema NVFP4A16) sin datos de calibracion, usando el observador `nvfp4_expanded_mse`, que busca el rango de cada grupo entre 1,8 y 0,8 veces su valor maximo para minimizar el error cuadratico. Sobre una muestra de 40 de los 400 tensores cuantizados, el error relativo medio de redondeo fue del 8,2 % (maximo 8,25 %), frente al 8,9 % de la variante `memoryless_mse`. La conversion al formato Basalt se hizo con `convert.py` de Basalt 0.10.0 sin modificar; fueron necesarios dos ajustes de estructura de carpetas (renombrar `model-auxiliary.safetensors` a un shard numerado y generar `preprocessor_config.json`) que no alteran ningun peso.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La edicion "Heretic" (abliterada) elimina los mecanismos de rechazo del modelo original; el pack preserva el bloque MTP nativo y anade un drafter DFlash 2 para decodificacion especulativa.

## Capacidades

- Generacion de texto en modo conversacional y de razonamiento, con modo de pensamiento activado por defecto (etiquetas think).
- Procesamiento de imagenes mediante la torre de vision incluida en el pack.
- Razonamiento multi-paso y cadenas de pensamiento extendidas, con salidas de hasta 24.829 tokens (razonamiento incluido) observadas en las pruebas del autor.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Decodificacion especulativa nativa gracias al bloque MTP preservado y al drafter DFlash 2 integrado en el mismo archivo.
- Comportamiento sin rechazos (abliterated): el modelo no aplica las politicas de negativa del modelo original.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con 262.144 tokens de contexto, el modelo puede ingerir libros tecnicos, expedientes o bases de codigo completas en una sola pasada y responder preguntas sobre ellos sin fragmentacion.
- Asistencia en investigacion sin restricciones de tema: la edicion abliterada permite explorar temas sensibles (seguridad, biologia, analisis de contenido) en entornos de investigacion controlados donde las negativas del modelo original resultarian un obstaculo.
- Procesamiento de documentos con imagenes: la torre de vision integrada permite extraer informacion de capturas, diagramas o escaneos combinada con razonamiento textual en el mismo modelo.
- Generacion de codigo y razonamiento tecnico: el modo de pensamiento por defecto y el contexto largo lo hacen adecuado para tareas de depuracion y refactorizacion sobre repositorios grandes, aunque el tool calling no esta documentado.
- Despliegue en GPU Blackwell de gama alta: el pack de 19,7 GiB cabe en una RTX PRO 6000 Blackwell (96 GB) con margen amplio, lo que permite servir conversaciones largas con decodificacion especulativa y baja latencia por token.
- Evaluacion de cuantizacion NVFP4: el pack incluye mediciones de fidelidad frente a los pesos BF16, por lo que sirve como referencia para estudiar el impacto de la cuantizacion post-entrenamiento sin calibracion en modelos de 27 B.
- Experimentacion con decodificacion especulativa: al incluir MTP y drafter en un unico archivo, es un caso practico para medir aceleraciones de decodificacion en el motor Basalt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

Los unicos datos de rendimiento proporcionados son de memoria y fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| VRAM tras carga (RTX PRO 6000 Blackwell, 96 GB) | 20.492 MiB |
| VRAM al final de una prueba de 10 preguntas (salidas de hasta 24.829 tokens) | 24.476 MiB |
| RAM paginada estimada para el embedding de tokens (segun Basalt) | ~2,4 GiB |
| Error relativo medio de redondeo NVFP4 (muestra de 40 tensores) | 8,2 % (maximo 8,25 %) |
| Error relativo medio de la variante `memoryless_mse` | 8,9 % |

## Requisitos de hardware

- VRAM estimada para inferencia: 20.492 MiB tras la carga del pack en una RTX PRO 6000 Blackwell; la cache crece con la conversacion, alcanzando 24.476 MiB tras una prueba de 10 preguntas con salidas de hasta 24.829 tokens.
- GPU recomendadas: NVIDIA Blackwell exclusivamente (el motor Basalt requiere GPU Blackwell). El autor probo con una RTX PRO 6000 Blackwell de 96 GB y 125 GiB de RAM.
- Compatibilidad con GPU de consumo: no disponible; el requisito de arquitectura Blackwell y el tamano del pack (19,7 GiB) no permiten confirmar compatibilidad con GPUs de consumo.
- Opciones de despliegue: motor Basalt 0.10.0, compilado con la familia `qwen35` (incluir `qwen35` en `BASALT_MODELS` o usar `all`, valor por defecto del Dockerfile de Basalt). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numerica; el pack incorpora MTP y drafter DFlash 2 para decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este pack (L3Digital) | 27 B densos | 262.144 | NVFP4 post-entrenamiento sin calibracion | Apache-2.0 | Edicion abliterada; proyecciones `a` y `b` de DeltaNet en BF16 |
| `jesdga/Qwen3.8-27B-Basalt` (pack oficial de Basalt) | 27 B densos | 262.144 | NVFP4 con QAT (`QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4`) | No disponible | Modelo stock sin abliterar; proyecciones `a` y `b` de DeltaNet tambien en NVFP4 |
| `llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2` | 27 B densos | 262.144 | BF16 | No disponible | Modelo base de esta conversion, sin cuantizar |

## Limitaciones y advertencias

- La cuantizacion NVFP4 se hizo sin datos de calibracion y con un error relativo medio de redondeo del 8,2 %, por lo que la fidelidad frente a los pesos BF16 es menor que la de un checkpoint entrenado con QAT.
- El pack no se verifico byte a byte frente al checkpoint: la opcion `--verify` del convertidor de Basalt 0.10.0 no cubre esta familia de modelos. La unica comprobacion es la prueba de fidelidad del autor.
- Requiere GPU NVIDIA Blackwell y el motor Basalt; no es desplegable en vLLM, llama.cpp u otros motores sin conversion adicional.
- Es una conversion independiente, no avalada por Qwen/Alibaba, llmfan46, z-lab ni el autor de Basalt.
- La edicion abliterada elimina los rechazos del modelo original, lo que incrementa el riesgo de generar contenido danino o inapropiado y exige controles de uso en produccion.
- La cache de inferencia crece con la longitud de las conversaciones: el consumo de VRAM de 20.492 MiB tras la carga puede superarse con contextos largos.
- La licencia Apache-2.0 se declara en el pack, pero no se detallan las condiciones de la edicion original ni del modelo base.
- No hay informacion sobre sesgos, idiomas soportados ni soporte de tool calling.
- El modelo tiene 0 descargas y 0 valoraciones en el momento de redactar esta ficha, por lo que su validacion por la comunidad es nula.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/L3Digital/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-NVFP4-Basalt
- Modelo base (edicion abliterada): https://huggingface.co/llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2
- Pack oficial de Basalt para el modelo stock: https://huggingface.co/jesdga/Qwen3.8-27B-Basalt
- Checkpoint QAT de referencia: https://huggingface.co/QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4
- Motor Basalt: https://github.com/jesdga95/basalt
- Coleccion de packs Basalt de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Perfil del autor: https://huggingface.co/L3Digital
