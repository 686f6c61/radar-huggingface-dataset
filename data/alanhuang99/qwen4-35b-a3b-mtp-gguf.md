# AlanHuang99/Qwen4-35B-A3B-MTP-GGUF

## Resumen

Qwen4-35B-A3B-MTP-GGUF es un artefacto GGUF que contiene únicamente la capa de predicción multi-token (MTP) del modelo Qwen/Qwen4-35B-A3B, empaquetada como archivo independiente para su uso en decodificación especulativa dentro de llama.cpp. Lo publica el usuario AlanHuang99 y no es un modelo completo: es un bloque auxiliar que debe cargarse junto a un archivo del modelo principal que no incluya dicha capa.

El bloque MTP incluye un bloque de atención, su propio mezclador de expertos (MoE) con 256 expertos y un experto compartido con compuerta, además del mezclador de hiper-conexión y el embedding de tokens y la cabeza de salida que comparte con el modelo base. El archivo pesa 2.005.565.696 bytes (unos 2,0 GB) y contiene 32 tensores en cuantización Q8_0.

Su relevancia radica en que permite acelerar la inferencia del modelo base en llama.cpp mediante decodificación especulativa nativa (draft-mtp), con incrementos medidos de hasta el 37 % en tokens por segundo sobre una GPU AMD Radeon AI PRO R9700. La licencia es Apache 2.0, igual que el modelo de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque MTP de un transformer MoE (un bloque de atención + MoE de 256 expertos con experto compartido con compuerta + mezclador de hiper-conexión) |
| Parametros totales | No disponible (el recuento del repo no está verificado; el archivo ocupa 2.005.565.696 bytes con 32 tensores) |
| Parametros activos | No disponible (el MoE del bloque MTP tiene 256 expertos; no se indica el número de activos) |
| Longitud de contexto | No disponible (el modelo base se probó con `-c 16384` en los benchmarks del autor) |
| Tipos de cuantizacion | Q8_0 (único archivo publicado) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (32 tensores, `mtp-Qwen4-35B-A3B-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El archivo no es un modelo entrenado de forma independiente, sino una conversión a GGUF de la capa MTP del modelo Qwen/Qwen4-35B-A3B, tomada de la revisión `c93e56b88723044caa5fb44d752795e41f7a0cc8`, que incorpora la actualización de pesos MTP de Qwen del 7 de diciembre de 2026. La conversión se realizó con `convert_hf_to_gguf.py` de llama.cpp en el commit `2aec050522a6da1e3721524ea84639aafdd0d62b`, con los argumentos `--remote --mtp --outtype q8_0`.

Arquitectónicamente, el bloque MTP replica la estructura del modelo base a pequeña escala: un bloque de atención, un MoE de 256 expertos con un experto compartido con compuerta y el mezclador de hiper-conexión, más el embedding de tokens y la cabeza de salida compartidos con el modelo principal. Su función es predecir varios tokens por paso (multi-token prediction) para actuar como modelo borrador en decodificación especulativa: el modelo principal verifica en lote los tokens propuestos por el bloque MTP. No se dispone de datos sobre el entrenamiento del bloque MTP (tokens, composición del dataset, RLHF/DPO) más allá de la actualización de pesos mencionada.

## Capacidades

- Decodificación especulativa nativa en llama.cpp mediante `--spec-type draft-mtp`, con límite configurable de tokens borrador (`--spec-draft-n-max`).
- Predicción multi-token (MTP) como modelo borrador: el modelo principal verifica cada token propuesto.
- Integración con `llama-server` y el formato GGUF de llama.cpp (requiere soporte Qwen4 MTP y los parches posteriores: PR 29761, 33702 y 33778).
- No es un modelo generativo autónomo: no genera texto por sí solo sin el modelo base Qwen4-35B-A3B.
- Capacidades del modelo base (razonamiento, código, matemáticas, tool calling, multilingüe) no están documentadas en la información disponible; el bloque MTP hereda las del modelo al que acompaña.

## Casos de uso

- Aceleración de inferencia en llama.cpp: cargar el bloque MTP junto a un GGUF del modelo base sin capa MTP y activar `--spec-type draft-mtp` para aumentar el throughput de generación (hasta +37 % medido con `--spec-draft-n-max 2` en una Radeon AI PRO R9700).
- Servidores de chat de baja latencia: desplegar `llama-server` con el borrador MTP para reducir el tiempo por token en respuestas de hasta 256 tokens, como en los doce prompts de chat (explicaciones, código, SQL, JSON, traducción, resumen, poemas) usados en la medición del autor.
- Ajuste de parámetros de especulación: experimentar con `--spec-draft-n-max` (1, 2 o 3) para equilibrar velocidad y tasa de aceptación (83 %, 72 % y 61 % respectivamente en las mediciones publicadas).
- Evaluación de calidad con decodificación especulativa: comparar salidas greedy con y sin borrador para detectar diferencias por redondeo en los kernels por lotes (en las pruebas del autor, 11 de 12 textos difirieron en algún punto).
- Despliegue en GPUs AMD con Vulkan/RADV: el autor midió el rendimiento en una Radeon AI PRO R9700 con Mesa 25.2.8 y un parche local de Vulkan que fusiona las proyecciones gate y up de los expertos.
- Documentos largos con contexto extendido: el borrador se probó con documentos sintéticos de 12.500 tokens, donde la lectura fue un 9 % y un 18 % más lenta con la capa MTP cargada, aunque las respuestas fueron correctas.

## Benchmarks y rendimiento

Mediciones del autor en una AMD Radeon AI PRO R9700 (Vulkan RADV, Mesa 25.2.8), llama.cpp en el commit `2aec050` con parche local de Vulkan, modelo base ggml-org/Qwen4-35B-A3B-GGUF Q4_K_M en tres partes (revisión `06c1bf24df22f0045948928730f4ac8169a81f30`), servidor con `-c 16384 -np 1 -b 1024 -ub 512 -t 8 -tb 8 -ngl all --fit off -fa on -ctk q8_0 -ctv q8_0 --jinja --reasoning off --lazy-mode on -ot per_layer_token_embd=CPU --no-context-shift`. Doce prompts fijos de chat, una petición a la vez, decodificación greedy, hasta 256 tokens nuevos; mediana de velocidad de generación.

| Limite de borrador (`--spec-draft-n-max`) | Tokens/s | Cambio | Tokens borrador aceptados |
|---|---:|---:|---:|
| ninguno | 67,8 | | |
| 1 | 80,8 | +19 % | 83 % |
| 2 | 92,8 | +37 % | 72 % |
| 3 | 89,3 | +32 % | 61 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el bloque MTP de forma aislada; el archivo ocupa 2,0 GB en disco (Q8_0) y debe cargarse junto al modelo base Qwen4-35B-A3B (en las pruebas, Q4_K_M en tres partes).
- GPU recomendadas: el autor midió en una AMD Radeon AI PRO R9700 con Vulkan (RADV); no se indican requisitos mínimos ni otras GPU probadas.
- Cabe en GPU de consumo: no disponible; no se especifica.
- Opciones de despliegue: llama.cpp (`llama-server` con `-md mtp-Qwen4-35B-A3B-Q8_0.gguf -ngld all --spec-type draft-mtp --spec-draft-n-max 2`). Requiere soporte Qwen4 MTP y los parches 29761, 33702 y 33778 en la rama master (presentes a 16 de diciembre de 2026).
- Latencia y throughput: mediana de 67,8 tokens/s sin borrador y 92,8 tokens/s con `--spec-draft-n-max 2` en la configuración indicada; con documentos de 12.500 tokens la lectura fue un 9 % y un 18 % más lenta con el borrador cargado.
- Nota: el recuento de parámetros del repo no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información disponible. Como referencia contextual, el artefacto acompaña al modelo base Qwen/Qwen4-35B-A3B (licencia Apache 2.0) y a la cuantización comunitaria ggml-org/Qwen4-35B-A3B-GGUF (Q4_K_M), pero no se dispone de datos comparativos de rendimiento frente a otras soluciones de decodificación especulativa (por ejemplo, borradores independientes o decodificación especulativa clásica en llama.cpp).

## Limitaciones y advertencias

- No es un modelo autónomo: sin el modelo base Qwen4-35B-A3B no puede generar texto; su uso está limitado a decodificación especulativa en llama.cpp.
- Requiere una versión de llama.cpp con soporte Qwen4 MTP y los parches 29761, 33702 y 33778; versiones anteriores no cargarán el borrador correctamente.
- Las salidas greedy pueden diferir de la decodificación sin borrador: en las pruebas del autor, 11 de 12 textos difirieron en algún punto porque la verificación por lotes redondea de forma distinta a los pasos de un solo token, lo que puede invertir empates cercanos entre tokens.
- En contextos largos (documentos de 12.500 tokens) el borrador puede penalizar la velocidad de lectura (9 % y 18 % más lenta en las mediciones), aunque las respuestas fueron correctas.
- La tasa de aceptación del borrador cae al aumentar `--spec-draft-n-max` (83 % con 1, 72 % con 2, 61 % con 3), por lo que el límite debe ajustarse al caso de uso.
- Sesgos conocidos, riesgo de alucinación y limitaciones de idioma del modelo base: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución; el modelo base es de Qwen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto comunitario sin validación independiente más allá de las mediciones del autor.

## Enlaces

- Hugging Face: https://huggingface.co/AlanHuang99/Qwen4-35B-A3B-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización de referencia usada en las mediciones: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp (pull requests 29761, 33702 y 33778)
