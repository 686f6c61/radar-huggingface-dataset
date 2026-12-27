# kingjones777/OxCoder-9B-MTP-ROCmFP4-imatrix-GGUF

## Resumen

OxCoder-9B-MTP-ROCmFP4-imatrix-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo OrionLLM/OxCoder-9B, preparada por el usuario kingjones777 para ejecucion local en GPUs AMD, con especial atencion al chip Strix Halo (Ryzen AI Max+ 395, gfx1151). El modelo base es un transformer denso de 9.409.813.744 parametros con arquitectura hibrida Qwen3.5: 32 capas, de las cuales 24 son de atencion lineal Gated DeltaNet y 8 de atencion completa (una de cada cuatro), con 4096 dimensiones ocultas y FFN de 12288.

La cuantizacion emplea ROCmFP4, un formato de 4 bits disenado para GPUs AMD (4,25 o 4,5 bits por peso segun la variante), calibrado con una matriz de importancia (imatrix) que elige las escalas de cada bloque minimizando el error ponderado por la activacion de calibracion. Se ofrecen tres niveles de calidad (FAST, STRIX_LEAN y COHERENT) con tamanos de 5,2 a 5,72 GB, ademas de un proyector de vision en BF16 de 0,92 GB.

Su relevancia actual radica en que permite ejecutar un modelo de 9B con contexto de 262.144 tokens y capacidad multimodal (texto e imagen) en hardware AMD de consumo, con soporte de decodificacion especulativa mediante una cabeza MTP injertada, alcanzando 62,35 tok/s de generacion y 1862,1 tok/s de procesamiento de prompt en el Ryzen AI Max+ 395 con 128 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5: 32 capas (24 Gated DeltaNet de atencion lineal + 8 de atencion completa, 1 de cada 4) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (cargado a 131.072 en las mediciones del autor) |
| Tipos de cuantizacion | ROCmFP4 (4,25-4,5 bits/peso) + Q5_K y Q6_K (5,5 y 6,56 bits/peso) en capas seleccionadas; tres variantes: mixed 4-6 bit (4,52; 4,69 y 4,97 bits promedio) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / ggml); proyector de vision en BF16 GGUF |

Datos adicionales de arquitectura: 4096 dimensiones ocultas, FFN de 12288, 16 cabezas de atencion y 4 cabezas KV.

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida que combina capas Gated DeltaNet de atencion lineal con capas de atencion completa en proporcion 3:1, un diseno que reduce el coste computacional del contexto largo (hasta 262.144 tokens) manteniendo capacidad de recuperacion exacta. Las cuantizaciones conservan normas y escalas en FP32 y mantienen a precision superior (Q5_K o Q6_K) la proyeccion de salida y, en algunas variantes, el embedding de entrada.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF o DPO). La innovacion principal de esta publicacion es el proceso de cuantizacion: ROCmFP4 con calibracion mediante matriz de importancia calculada sobre el GGUF BF16 con el set de calibracion bartowski calibration_datav3.txt (129 fragmentos de 512 tokens, en CPU), 248 entradas cargadas de los logs de cuantizacion O3, sin datos de importancia para `output.weight`. La imatrix modifica que escalas se eligen en cada bloque a igual numero de bits, mejorando la calidad sin cambiar el tamano ni el coste por token.

Ademas, se injerta una cabeza de prediccion multi-token (MTP) que actua como borrador para decodificacion especulativa, y se incluye un parche de cache de prompt que reutilizo 6961 de 6986 tokens en el segundo turno.

## Capacidades

- Generacion de texto y codigo: el autor reporta 99,4 tok/s en generacion de codigo (media de dos prompts).
- Razonamiento con modo "thinking" controlable por peticion mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Capacidad multimodal texto-imagen: pipeline `image-text-to-text` con proyector de vision BF16 (marca "vision: pass" en las mediciones).
- Tool calling / function calling: 7/8 aciertos en modo required y 7/8 en modo auto segun el autor.
- Agentes y razonamiento multi-paso: soportado implicitamente por el tool calling y el contexto de 131.072 tokens cargado.
- Cache de prompt para conversaciones multi-turno.
- Decodificacion especulativa con borrador MTP integrado (`--speculative mtp -d 3`).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de programacion local en estaciones AMD: el modelo genera codigo a 99,4 tok/s y procesa prompts a 1862 tok/s, adecuado para autocompletado e iteracion rapida sin salida a la nube.
- Agentes de codigo con tool calling: los ratios 7/8 en modos required y auto permiten construir pipelines de edicion de ficheros, ejecucion de tests y control de versiones sobre el modelo local.
- Analisis de capturas de pantalla y diagramas: con el proyector de vision, se pueden describir interfaces, extraer texto de imagenes tecnicas o explicar esquemas de arquitectura.
- Gestion de bases de codigo grandes: el contexto de 131.072 tokens cargado (262.144 nativo) permite incluir varios ficheros o un monorepo reducido en una sola peticion.
- Chats tecnicos multi-turno: la cache de prompt reutiliza el 99,7% de los tokens en el segundo turno, reduciendo el coste de prompts largos repetidos.
- Ejecucion offline en portatiles o mini-PC con Ryzen AI Max+ 395: el modelo ocupa 5,4 GB (STRIX_LEAN) mas 0,92 GB de proyector, viable en los 128 GB de memoria unificada del chip.
- Servicio de inferencia via Lemonade: el autor documenta integracion directa con `lemonade pull` y `lemonade chat` para usuarios de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se han publicado metricas de inferencia en Ryzen AI Max+ 395 (128 GB) con Super Roc 0.20.0 (release candidate):

| Metrica | Valor |
|---|---:|
| Tiempo de carga | 7 s |
| Prompt tok/s (p1k) | 1862,1 |
| Prompt tok/s (p8k) | 1960,7 |
| Generacion tok/s (p1k) | 62,35 |
| Generacion tok/s (p8k) | 97,21 |
| Generacion de codigo tok/s | 99,4 |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 | 6961 / 6986 tokens |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Borrador | mtp |

Medido el 2026-11-23, una peticion simultanea.

## Requisitos de hardware

- VRAM/memoria necesaria: entre 5,2 GB (FAST) y 5,72 GB (COHERENT) para el modelo mas 0,92 GB del proyector; con overhead de ejecucion, alrededor de 7-8 GB.
- GPU objetivo: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada, donde se midieron las cifras anteriores.
- Otras GPUs AMD en vista previa: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201); sin velocidades publicadas.
- Cabe en GPU de consumo: si, en iGPU Strix Halo y previsiblemente en Radeon discretas con 8 GB o mas; las GPUs NVIDIA no estan soportadas por este formato ROCmFP4.
- Opciones de despliegue: Super Roc (motor de inferencia del autor), llama.cpp/ggml como base, integracion con Lemonade.
- Si la GPU tiene menos memoria que el modelo, algunas capas permanecen en memoria de sistema con menor velocidad.
- Latencia y throughput: los valores faltantes de latencia por peticion no estan disponibles; el throughput es el de la tabla de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| OxCoder-9B-MTP-ROCmFP4-imatrix-GGUF (este) | 9,41B (4,5 bits) | 262.144 | 62-99 tok/s gen., 1862 tok/s prompt en Strix Halo | Apache 2.0 | HF + Super Roc |
| kingjones777/OxCoder-9B-MTP-ROCmFP4-GGUF | 9,41B | 262.144 | No disponible (misma configuracion, escalas sin imatrix) | Apache 2.0 | HF |
| OrionLLM/OxCoder-9B (base) | 9,41B | 262.144 | No disponible | Apache 2.0 (segun este repo) | HF |

La comparativa con modelos de otras familias (Qwen, Llama, DeepSeek) no disponible: no hay datos de benchmarks ni equivalentes ROCmFP4 en la informacion proporcionada.

## Limitaciones y advertencias

- Las cifras de rendimiento solo estan medidas en Ryzen AI Max+ 395 con Super Roc; en otras GPUs AMD no hay datos y en NVIDIA el formato no funciona.
- El formato ROCmFP4 no es reconocido por Hugging Face, por lo que la etiqueta de tamano del repositorio (17,3 GB) no refleja los ficheros reales de cada cuantizacion.
- La imatrix no se aplico a `output.weight` (sin datos de importancia), lo que limita la mejora en la proyeccion de salida.
- Los ratios de tool calling son 7/8: puede fallar en casos de llamadas a herramientas complejas o anidadas.
- Riesgo de alucinacion inherente a modelos de 9B; no hay evaluaciones publicadas de fidelidad o verificacion.
- Idiomas soportados no disponibles: no se garantiza calidad fuera del idioma principal de entrenamiento.
- No se han publicado evaluaciones de seguridad, sesgos ni de comportamiento en contexto extremo (cerca de 262.144 tokens).
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar la cadena de licencias del modelo base OrionLLM/OxCoder-9B antes de produccion.
- Las builds para otras GPUs AMD son de vista previa y se invita a reportar fallos en el repositorio del motor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/OxCoder-9B-MTP-ROCmFP4-imatrix-GGUF
- Modelo base: https://huggingface.co/OrionLLM/OxCoder-9B
- Build estandar (sin imatrix): https://huggingface.co/kingjones777/OxCoder-9B-MTP-ROCmFP4-GGUF
- Motor Super Roc: https://github.com/kingjones30/superroc
- Release de vista previa para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Issues del motor: https://github.com/kingjones30/superroc/issues/4
- Proyecto ROCmFPX: https://github.com/charlie12345/ROCmFPX
