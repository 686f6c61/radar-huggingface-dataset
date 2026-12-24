# Changlang1/DeepSeek-V4.1-Flash-1214-radiance

## Resumen

DeepSeek-V4.1-Flash-1214-radiance es una cuantizacion mixta de un solo archivo del modelo DeepSeek V4.1 Flash 1214, un transformer con arquitectura MoE desarrollado por DeepSeek. La variante Radiance la publica el usuario Changlang1 y empaqueta en un unico archivo RAD2 de 245,04 GB el modelo de texto con precision mixta (media ponderada de 1,75 bits por peso en los expertos enrutados), un componente Engram 4NL de 110,60 GB, un drafter especulativo DSpark en tres etapas y un codificador de vision de 32 capas con su proyector.

El modelo resuelve el problema de ejecutar un modelo MoE de gran tamano, multimodal y con contexto muy largo en hardware modesto: segun la model card se ha probado sobre seis tarjetas Radeon RX 9070 XT de 16 GiB con tensor parallelism de 6, manteniendo parte de los expertos en RAM del host y Engram respaldado en disco. Es relevante ahora porque permite inferencia de un V4.1 Flash con vision y decodificacion especulativa en GPUs de consumo AMD, algo no cubierto por las publicaciones GGUF habituales, aunque requiere un runtime Radiance compatible y no stock.

No se dispone de datos sobre el numero total de parametros del modelo base, su ventana de contexto oficial ni los idiomas soportados; la informacion proporcionada se limita a la ficha de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (global y sliding window); 40 capas principales con 384 expertos enrutados cada una |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE) |
| Longitud de contexto | 262.144 tokens (entrada y salida combinadas) en configuracion probada |
| Tipos de cuantizacion | Precision mixta con GPTQ/trellis; media ponderada de 1,75 bpw en 15.360 expertos; cabeza de salida INT8; KV cache FP4 global y FP8 sliding window |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Archivo unico RAD2 `.rad` (245.037.064.192 bytes), runtime Radiance |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek con 40 capas principales que alojan 384 expertos enrutados por capa, es decir, 15.360 expertos en total. En esta cuantizacion, las proyecciones fusionadas gate/up y down de cada experto usan la misma anchura de codigo, con una media ponderada de 1,775 bits por peso incluyendo overhead; los tensores de expertos empaquetados ocupan 120,62 GB. El archivo anade 110,60 GB de Engram 4NL (tabla de embeddings por capa), un drafter DSpark de tres etapas para decodificacion especulativa y un codificador de vision de 32 capas con proyector.

Los pesos de DSpark, vision, las correcciones de enrutamiento de imagenes y la plantilla de chat proceden del lanzamiento de Pearcenator (YOCO-RCO-IQR-V4-RAD). La evaluacion de texto se hizo contra la release BF16 de Unsloth, con expertos enrutados MXFP4 y valores Engram originales. No se informa de datos sobre el corpus de entrenamiento, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y prediccion de siguiente token en una ventana configurada de 262.144 tokens, verificada de forma funcional recuperando una palabra al inicio de un prompt sintetico de 68.001 tokens.
- Entrada multimodal imagen-texto: el archivo incluye codificador de vision de 32 capas y proyector, con pruebas funcionales sobre identificacion de dos imagenes de color solido.
- Decodificacion especulativa con 5 tokens propuestos y verificacion por traversal usando DSpark acoplado.
- Despliegue con tensor parallelism (TP6 probado) y colocacion por niveles de expertos (`expert_tiered`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling y razonamiento agente: no disponibles en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos extensos con contexto amplio: el modelo admite hasta 262.144 tokens de entrada y salida combinados, lo que permite analizar libros tecnicos o informes completos en una sola pasada siempre que se revisen los resultados, dado que no se informa de calidad a esa longitud.
- Analisis de imagenes en pipelines de vision-texto: el codificador de vision permite describir o clasificar imagenes, aunque la model card advierte de que las pruebas funcionales se limitaron a color solido y no acreditan rendimiento general.
- Inferencia distribuida en hardware de consumo AMD: el reparto de expertos con TP6 sobre seis RX 9070 XT, con expertos en RAM y Engram en disco, ofrece una alternativa para equipos de varias GPUs de 16 GiB.
- Despliegue con latencia reducida mediante especulacion: la decodificacion DSpark con 5 tokens propuestos y verificacion por traversal puede acelerar respuestas interactivas, aunque no se publican cifras de throughput.
- Investigacion en cuantizacion de precision mixta: el chequeo de perplejidad (3,34573 frente a 3,30201 de referencia) y KL de 0,0738653 nats en 44.201 posiciones sirve como referencia reproducible sobre el impacto de bajar a 1,75 bpw.
- Integracion en entornos ROCm: el archivo incluye la etiqueta rocm y se valido en Radeon, encajando en despliegues con esa pila de software frente a CUDA.

## Benchmarks y rendimiento

Resultados de evaluacion de texto publicados en la model card, frente a la release BF16 de Unsloth como referencia:

| Metrica | Cuantizacion Radiance | Referencia BF16 | Diferencia |
|---|---|---|---|
| Perplejidad | 3,34573 | 3,30201 | +0,04372 |
| KL media (nats) | 0,0738653 | — | — |
| Acuerdo top-1 | 91,344 % | — | — |

La comparacion se realizo con predicciones sobre vocabulario completo en 44.201 posiciones de 66 documentos de `judge_disjoint_big.eval.jsonl`, con KV en BF16. No se publican resultados de benchmarks como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Tamano del archivo: 245,04 GB (228,21 GiB); modelo de texto con DSpark y vision sin Engram: 134,44 GB. Se requiere almacenamiento suficiente para copiar y verificar el archivo.
- Configuracion minima probada: seis Radeon RX 9070 XT de 16 GiB (96 GiB de VRAM en total) con tensor parallelism 6, expertos parciales en RAM del host, Engram en disco y torre de vision en RAM.
- No cabe en una sola GPU de consumo ni en una GPU de 24 u 80 GB sin descarga significativa a RAM; el uso de A100, H100 o RTX 4090 no esta documentado.
- Despliegue: runtime Radiance 2.9.0 compilado a medida (split de vocabulario alineado a 256, soporte de cabeza INT8 en las pasadas de objetivo y draft, FFmpeg para imagenes). La compatibilidad con builds estandar no esta verificada.
- Throughput y latencia: no disponibles; la decodificacion especulativa se configura con 5 tokens propuestos.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|
| Changlang1/DeepSeek-V4.1-Flash-1214-radiance | RAD2 unico | 245,04 GB | MIT | Incluye vision, DSpark y Engram; probado en ROCm |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF | GGUF | no disponible | no disponible | Referencia BF16/MXFP4 usada en la evaluacion de perplejidad |
| Pearcenator/DeepSeek-V4.1-Flash-1214-YOCO-RCO-IQR-V4-RAD | RAD | no disponible | no disponible | Origen de los pesos de vision, DSpark y plantilla de chat |

## Limitaciones y advertencias

- Las pruebas de vision se limitaron a dos imagenes de color solido; no hay evidencia de calidad en tareas visuales generales.
- La verificacion de contexto largo se hizo con una recuperacion de palabra en un prompt sintetico de 68.001 tokens; no establece calidad a los 262.144 configurados.
- Compatibilidad con Radiance estandar no verificada: requiere un build personalizado 2.9.0 y una orden de expertos TP6 especifica.
- La media de 1,75 bpw conlleva perdida medible: perplejidad 1,32 % superior a la referencia BF16 y 8,66 % de desacuerdo top-1.
- No hay datos de sesgos, multilingues ni de seguridad del modelo base; el riesgo de alucinacion es inherente y no se evalua.
- Licencia MIT del base modelo y de la cuantizacion permite uso comercial; los derechos sobre pesos de terceros (DSpark, vision, correcciones) no se detallan mas alla de la atribucion.
- La documentacion es minima: sin parametros totales, contexto oficial ni idioms soportados, la evaluacion en produccion queda a cargo del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/Changlang1/DeepSeek-V4.1-Flash-1214-radiance
- Archivos del repo: https://huggingface.co/Changlang1/DeepSeek-V4.1-Flash-1214-radiance/tree/main
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Referencia BF16: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Release de Pearcenator: https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-YOCO-RCO-IQR-V4-RAD/tree/7b9afa12094cdd9abe545c4cb244feb6efbb3146
