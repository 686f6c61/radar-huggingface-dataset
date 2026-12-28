# japan-opendata/ja-punct-restore-v2

## Resumen

`ja-punct-restore-v2` es un modelo de restauracion de puntuacion en japones desarrollado por Japan Open Data Lab (organizacion `japan-opendata`). Se trata de un modelo derivado de `sbintuitions/modernbert-ja-130m` (ModernBERT en japones, 132,4 millones de parametros) ajustado con WiSE-FT (alpha = 0,70) para realizar token classification sobre texto sin puntuar, insertando `、`, `。`, `？` y `！` en las posiciones correspondientes.

Su relevancia radica en dos aspectos tecnicos: elimina la dependencia de sesgo de logits externo que tenia la version v1 (logit_bias = [0, 0, 0, 0, 0] horneado en la cabeza clasificadora) y mejora sustancialmente la recuperacion de signos de exclamacion e interrogacion, reduciendo el ECE de 15 bins un 77%. Ademas, se distribuye exclusivamente en ONNX con runtime sin PyTorch (`onnxruntime` + `tokenizers`), con una variante INT8 completa mediante SmoothQuant que ocupa 127,75 MiB y esta pensada como opcion por defecto en CPU.

El caso de uso principal es el postprocesado de salida de sistemas ASR japoneses, donde la transcripcion carece de puntuacion o la tiene degradada. La variante FP32 alcanza un Micro-F1 no-O de 0,8178 y la INT8 recomendada 0,8160, con un 99,59% de acuerdo exacto por token respecto a FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base `sbintuitions/modernbert-ja-130m`) |
| Parametros totales | 132.405.765 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado configurado en el quickstart; ventana de 640 caracteres con solapamiento de 128 para documentos largos) |
| Tipos de cuantizacion | FP32, INT8 mixta selectiva, INT8 completa via SmoothQuant |
| Idiomas soportados | Japones (`ja`) |
| Licencia | Apache-2.0 (modelo derivado y scripts); modelo base MIT |
| Formato de pesos | ONNX (3 artefactos: `model.onnx`, `model_selective_mp.onnx`, `model_sq_int8.onnx`) y safetensors (repo) |

## Arquitectura y entrenamiento

El modelo parte de `sbintuitions/modernbert-ja-130m`, un encoder ModernBERT adaptado al japones de 132,4 millones de parametros. Sobre esa base se realiza un ajuste fino para una tarea de token classification con cinco clases: sin puntuacion, coma ideografica (`、`), punto (`。`), interrogacion (`？`) y exclamacion (`！`). El ajuste utiliza WiSE-FT con alpha = 0,70, una tecnica que interpola los pesos del modelo ajustado con los del modelo base para preservar capacidades generales mientras se especializa en la tarea.

La cabeza clasificadora incorpora parametros de calibracion congelados en `calibration_config.json`: `temperature = 1.24072`, `logit_bias = [0.0, 0.0, 0.0, 0.0, 0.0]` y `winner_candidate = P2_exc_w_a70`. Respecto a v1.5, que dependia de un sesgo de logits externo en tiempo de ejecucion, esta version integra el sesgo en la cabeza (cero) y compensa la recuperacion de signos de exclamacion mediante el ajuste fino en lugar de postprocesado.

La distribucion incluye tres artefactos ONNX sin ficheros `.data` externos: referencia FP32 (505,61 MiB), precision mixta selectiva INT8/FP32 (168,95 MiB) e INT8 completa con SmoothQuant aplicado a GeGLU con sobrecoste nulo (127,75 MiB, delta de `Mul` = 0). El paquete esta disenado para ejecutarse exclusivamente con `onnxruntime` y `tokenizers`, sin necesidad de PyTorch.

## Capacidades

- Restauracion de puntuacion japonesa: insercion de `、`, `。`, `？` y `！` sobre texto sin puntuar o mal puntuado.
- Token classification por caracter final, con alineacion de offsets propuesta en la configuracion de inferencia.
- Postprocesado de ASR en japones (etiqueta `asr-postprocessing`).
- Inferencia en CPU sin dependencias de PyTorch, usando ONNX Runtime exclusivamente.
- Ejecucion con cuantizacion INT8 (SmoothQuant) para despliegues ligeros.
- Ventanas deslizantes para documentos largos: `window_max_chars = 640`, `window_overlap = 128`.
- No ofrece generacion de texto, razonamiento, codigo, vision ni tool calling: es un modelo discriminativo de etiquetado de tokens.

## Casos de uso

- Postprocesado de transcripciones ASR en japones: el modelo recibe el texto crudo del reconocedor y añade puntuacion en las posiciones predichas; la variante INT8 con 127,75 MiB puede incrustarse en el propio pipeline de ASR sin GPU.
- Subtitulacion automatica en japones: permite generar subtitulos con puntuacion legible a partir de transcripciones en bruto, troceando por ventanas de 640 caracteres con solapamiento de 128.
- Normalizacion de texto para TTS en japones: los signos de interrogacion y exclamacion permiten entonacion adecuada en el motor de sintesis.
- Enriquecimiento de corpus japoneses sin puntuar: textos extraidos de OCR o de foros pueden procesarse en lote con ONNX Runtime en CPU para anadir puntuacion antes de indexarlos.
- Clasificacion previa de intencion en conversacion: la recuperacion de `？` con F1 de 0,73 ayuda a distinguir enunciados interrogativos en sistemas de dialogo.
- Despliegue en entornos con restricciones de memoria: con 247,6 MB de RSS pico en la variante INT8, cabe en contenedores ligeros o dispositivos edge.
- Verificacion de puntuacion en documentos administrativos: util como ayuda en revisión editorial, aunque requiere validar contra guias de estilo legales (ver limitaciones).

## Benchmarks y rendimiento

Evaluacion sellada Wave 2B de un solo tiro (n = 5.003):

| Variante | Tamano (MiB) | Non-O Micro-F1 | Non-O Macro-F1 | COMMA F1 | PERIOD F1 | QUESTION F1 | EXCLAIM F1 | ECE (15 bins) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `v1.5 SMP` (sesgo externo) | 168,79 | 0,7904 | 0,6179 | 0,7101 | 0,9139 | 0,6484 | 0,1990 | 0,0091 |
| `v2_fp32_onnx` | 505,61 | 0,8178 | 0,7339 | 0,7630 | 0,9178 | 0,7321 | 0,5226 | 0,0016 |
| `v2_selective_mp` | 168,95 | 0,8163 | 0,7319 | 0,7607 | 0,9167 | 0,7320 | 0,5182 | 0,0020 |
| `v2_sq_int8` (recomendada) | 127,75 | 0,8160 (+2,56 pt) | 0,7310 (+11,31 pt) | 0,7619 | 0,9170 | 0,7294 | 0,5155 | 0,0021 |

Datos adicionales: el acuerdo exacto por token entre FP32 y SQ-INT8 es del 99,59% (diferencia de Micro-F1 de -0,18 puntos). No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU recomendada: la variante `model_sq_int8.onnx` (127,75 MiB) con pico de RSS de 247,6 MB y `intra_op_num_threads = 4` en la configuracion del quickstart.
- VRAM: no aplica si se ejecuta con `CPUExecutionProvider`; con proveedores CUDA o DirectML no se han documentado requisitos.
- GPU recomendadas: no disponibles; el modelo esta disenado para inferencia en CPU.
- Compatibilidad con GPU de consumo: no documentada; al ser un modelo de 132 millones de parametros en ONNX INT8 cabria en cualquier GPU moderna, pero el autor no publica configuraciones GPU.
- Opciones de despliegue: `onnxruntime` (CPUExecutionProvider) con `tokenizers` y `numpy`; no requiere PyTorch. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tipo de tarea | Disponibilidad |
|---|---|---|---|---|---|
| `japan-opendata/ja-punct-restore-v2` | 132,4 M | 512 tokens | Apache-2.0 (base MIT) | Token classification (puntuacion) | ONNX + safetensors |
| `sbintuitions/modernbert-ja-130m` (modelo base) | Aprox. 130 M | No disponible | MIT | Encoder de proposito general en japones | Hugging Face |
| Alternativas especificas de restauracion de puntuacion en japones | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion disponible otros modelos comparables de restauracion de puntuacion japonesa con artefactos ONNX cuantizados para CPU.

## Limitaciones y advertencias

- En prosa legal o administrativa formal (`Wild-5A`, estatutos e-Gov sin `！`/`？` coloquiales), las convenciones de puntuacion divergen del corpus conversacional de entrenamiento; hay que verificar contra guias de estilo cuando se procese texto legal o tecnico.
- Para documentos de mas de 640 caracteres debe usarse troceado con `window_max_chars = 640` y `window_overlap = 128`; no trocear puede degradar la calidad.
- La F1 de exclamacion es aun la clase mas debil (0,5155 en INT8 recomendada): los signos de exclamacion pueden faltar o aparecer donde no corresponden.
- Al ser un modelo de token classification sobre 512 tokens, no tiene capacidad de razonar sobre la estructura global del texto; la coherencia entre parrafos depende del troceado.
- La etiqueta de clase 0 elimina puntuacion existente en el texto de entrada; no es un modelo de "correccion" de puntuacion ya existente, sino de restauracion sobre texto sin puntuar.
- El modelo derivado se distribuye bajo Apache-2.0, compatible con uso comercial; el modelo base `sbintuitions/modernbert-ja-130m` esta bajo MIT.
- El autor declara que este artefacto es una investigacion independiente y no esta avalado, patrocinado ni afiliado a los autores del modelo base ni a ninguna agencia gubernamental.
- No hay resultados publicados de precisión fuera del japones: solo soporta japones (`ja`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/japan-opendata/ja-punct-restore-v2
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
