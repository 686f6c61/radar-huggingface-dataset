# mattyatea/Qwen4-35B-A3B-UD-IQ4_XS-JA-NoZhLeak-GGUF

## Resumen

Qwen4-35B-A3B-UD-IQ4_XS-JA-NoZhLeak-GGUF es una cuantizacion GGUF modificada a nivel de pesos del modelo Qwen4-35B-A3B, un transformer con arquitectura MoE (Mixture of Experts) desarrollado por el equipo Qwen. La modificacion, publicada por el usuario mattyatea, no reentrena el modelo ni aplica tecnicas de sesgo de logits en inferencia: actua directamente sobre la matriz `output.weight` (la cabeza LM) para anular 28.428 de las 248.320 filas del vocabulario, eliminando la fuga de caracteres chinos simplificados (no JIS), hangul coreano y palabras funcionales exclusivas del chino cuando el modelo genera en japones.

El problema que aborda es concreto: el modelo base, al generar texto en japones, mezclaba de forma intermitente caracteres chinos no japoneses y hangul. La solucion propuesta es el zeroing exacto (`w = 0`) de las filas problematicas, lo que garantiza que el logit de esos tokens sea exactamente 0.0 para cualquier entrada, sin coste computacional adicional en tiempo de ejecucion y sin alterar el resto del modelo (tronco de 40 capas, capa MTP, tabla Engram, tokenizador y plantilla de chat).

Es relevante para desarrolladores que despliegan Qwen en produccion japonesa y necesitan salidas limpias sin recurrir a post-procesado, filtros de logits en servidor o reentrenamiento. Se distribuye como GGUF en cuantizacion UD-IQ4_XS, pensado para llama.cpp, Ollama, LM Studio y Strata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE), incluye capa MTP y tabla Engram |
| Parametros totales | 35B (nominal en el nombre del modelo); el campo safetensors del repo reporta 508.559.360 (dato inconsistente con el nombre, probablemente metadato parcial) |
| Parametros activos | A3B (aproximadamente 3B activos, segun nomenclatura) |
| Longitud de contexto | 65.536 tokens (configurado en los ejemplos de uso) |
| Tipos de cuantizacion | UD-IQ4_XS (principal); el script de parcheo admite Q4_K_M, UD-Q4_K_XL, Q8_0 y BF16 |
| Idiomas soportados | Japones (ja), ingles (en); salida de codigo; chino simplificado y hangul desactivados en salida |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards: 20,5 GB + 11,5 GB), mas un head independiente Q6_K en `strata/output-head-ja.gguf` (428 MB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parametros totales y aproximadamente 3B activos por token. Incluye una capa MTP (multi-token prediction) identificada como `blk.40` y una tabla Engram que se conserva byte a byte respecto a la version de Unsloth. La cabeza de salida (`output.weight`) tiene forma `[2048, 248320]` en Q6_K y no dispone de termino de sesgo.

No se ha realizado ningun reentrenamiento ni ajuste fino supervisado o por RLHF en esta variante. La unica intervencion es la sustitucion de 28.428 filas de `output.weight` por ceros exactos: 21.601 filas de caracteres no JIS X 0213 (simplificados y bopomofo), 6.807 filas de hangul (rangos U+AC00–D7AF, U+1100–11FF, U+3130–318F) y 20 filas de palabras funcionales chinas compuestas solo por kanji JIS. El autor justifica el zeroing frente a vectores de anti-activacion tras validacion cruzada leave-one-domain-out sobre 1.148 tokens: los vectores fijos provocaban inversion de signo entre dominios y disparaban la fuga de hangul de 2/24 a 23/24 respuestas. El zeroing, al no depender de la entrada, evita ese fallo matematicamente.

## Capacidades

- Generacion de texto conversacional en japones e ingles con calidad equivalente al modelo base.
- Generacion de codigo, incluido Python y Rust, con soporte de contexto largo.
- Razonamiento matematico en modo thinking (etiquetas think).
- Traduccion ingles-japones y japones-ingles.
- Comprension de entrada en chino y coreano (la lectura y traduccion funcionan), aunque la salida queda restringida a japones, ingles y codigo.
- Compatible con endpoints de API estilo OpenAI (`endpoints_compatible`).
- Soporte de tool calling y function calling heredado del modelo base (no documentado de forma explicita en la model card de esta variante).
- Capacidades multimodales no confirmadas en esta variante; el tokenizador conserva `<|vision_pad|>` pero no se documenta vision operativa.

## Casos de uso

- Atencion al cliente en japones: el modelo mantiene conversaciones multi-turno con 65.536 tokens de contexto y evita la mezcla de caracteres chinos que resulta inaceptable en comunicaciones comerciales japonesas.
- Generacion de codigo en produccion: con 3B parametros activos y cuantizacion IQ4_XS, puede ejecutarse en hardware modesto para autocompletado y generacion de tests en pipelines de CI/CD, manteniendo salidas limpias en japones en los comentarios y la documentacion.
- Traduccion tecnica ingles-japones: traduccion de documentacion, articulos y manuales con salida sin contaminacion de simplificados, adecuada para publicacion editorial.
- Asistencia en escritura japonesa: redaccion de correos, informes y contenido donde la presencia de hanzi no japoneses seria un defecto visible para el lector nativo.
- Despliegue en hardware de consumo: el ejemplo del autor lo ejecuta en una GTX 1660 SUPER de 6 GB con 64K de contexto, lo que permite prototipado local en estaciones de trabajo sin GPU de datacenter.
- Integracion via API compatible con OpenAI: sustitucion directa en aplicaciones que ya consumen la API de OpenAI, con la ventaja de que los clientes que no fijan `top_k` ni `min_p` siguen obteniendo salidas limpias gracias a los valores por defecto del servidor.
- Generacion de contenido educativo o divulgativo en japones: explicaciones de conceptos tecnicos (cuantica, Kubernetes, machine learning) con registro natural y sin fugas de caracteres extranjeros.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a una auditoria de fuga de caracteres, no a benchmarks academicos estandar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks en la informacion disponible.

| Variante | Fuga de simplificados no JIS | Fuga de hangul | Palabras funcionales chinas | Velocidad (Strata + DFlash2) |
|---|---:|---:|---:|---:|
| Modelo base (Unsloth UD-IQ4_XS) | 14/24 respuestas (31/5.307 kanji, 0,58%) | 2/24 respuestas (3 caracteres) | 3/24 respuestas (4 veces) | 51,89 tok/s |
| Anti-activacion `6.0 × <|vision_pad|>` | 0/24 | 23/24 (135 caracteres, inversion de signo) | 1/24 | 50,86 tok/s |
| Esta variante (`w = 0`) | 0/24 (0/5.885 kanji, 0,00%) | 0/24 | 0/24 | 52,22 tok/s |

Benchmark de velocidad sostenida (512 tokens, GTX 1660 SUPER 6 GB + Ryzen 5 5600X, 64K contexto, Strata + DFlash2, `temp=0.0`): media de 60,10 tok/s, con 71,7 tok/s en matematicas, 62,6 tok/s en codigo, 55,7 tok/s en japones + Rust y 53,6 tok/s en explicaciones en japones.

## Requisitos de hardware

- VRAM estimada: aproximadamente 32,5 GB de pesos en disco; con overhead de contexto de 64K se recomienda al menos 40 GB de VRAM efectiva o uso de offload a RAM/CPU.
- GPU recomendadas: A100 40/80 GB, H100, RTX 6000 Ada o dos RTX 4090. En una sola RTX 4090 (24 GB) requiere offload parcial.
- Cabe en GPU de consumo con offload: el autor reporta ejecucion en GTX 1660 SUPER de 6 GB con Ryzen 5 5600X y 64K de contexto, lo que implica offload sustancial a RAM del sistema.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama, LM Studio, Strata (con `--native-head-gguf` para sustituir solo la cabeza) y cualquier runtime compatible con GGUF.
- Latencia y throughput: 52,22 tok/s en el benchmark de 24 respuestas y 60,10 tok/s de media en generacion sostenida de 512 tokens sobre el hardware indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas de salida | Licencia | Formato |
|---|---|---|---|---|---|
| Esta variante (Qwen4-35B-A3B JA-NoZhLeak) | 35B totales / ~3B activos | 65.536 | ja, en, codigo (sin chino ni hangul) | Apache-2.0 | GGUF |
| unsloth/Qwen4-35B-A3B-GGUF (UD-IQ4_XS) | 35B totales / ~3B activos | 65.536 | multilingue (incluye chino y hangul) | Apache-2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / ~3B activos | no disponible | multilingue | Apache-2.0 | safetensors |

Las alternativas de la misma categoria (modelos japoneses especializados del orden de 30B) no estan documentadas en la informacion disponible.

## Limitaciones y advertencias

- La salida en chino simplificado y coreano esta desactivada de forma intencional; el modelo lee esos idiomas pero no los genera.
- Expresiones chinas raras compuestas solo por kanji JIS y fuera de la lista de 20 palabras (por ejemplo `喝了`) pueden aparecer de forma muy ocasional con `temp >= 1.0`.
- Es obligatorio configurar `top_k <= 40` o `min_p >= 0.01`; con `top_k=0` y `min_p=0` a temperatura alta, las 28.428 filas a cero pueden absorber masa de probabilidad en el softmax.
- El vector de anti-activacion alternativo documentado por el autor provoca inversion de signo y explosiones de hangul; no debe sustituirse el zeroing por esa tecnica.
- Riesgo de alucinacion heredado del modelo base, no mitigado por esta modificacion.
- Sesgos del modelo base no evaluados en esta variante.
- El dato de parametros del campo safetensors (508.559.360) es inconsistente con el nombre del modelo (35B) y debe tratarse con cautela.
- Licencia Apache-2.0 permite uso comercial, pero la atribucion a Qwen Team y Unsloth debe mantenerse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mattyatea/Qwen4-35B-A3B-UD-IQ4_XS-JA-NoZhLeak-GGUF
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original (Qwen Team): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Strata: https://github.com/saatvik-viniak/Strata
