# akrett/LFM3-1.7B-extraction

## Resumen
LFM3-1.7B-extraction es un ajuste fino supervisado (SFT con LoRA integrado en pesos FP16) del modelo LiquidAI/LFM3-1.7B, publicado por el usuario akrett. Está entrenado sobre el dataset LiquidAI/structured-extraction para una tarea muy concreta: extraer información de documentos a JSON guiado por un esquema, en modo sin razonamiento (enable_thinking=False). Es relevante ahora porque demuestra que un modelo denso de 1.7B puede alcanzar porcentajes de JSON válido del 100% y una precisión de campo por encima del 96% en cuantizaciones de 4 bits, lo que lo hace apto para despliegue en CPU, Apple Silicon Metal y dispositivos edge de 4 GB como la Arduino UNO Q.

El modelo se apoya en la arquitectura propia de la familia LFM3 de LiquidAI, con código de modelado personalizado que obliga a usar trust_remote_code=True. El repositorio ocupa 3.5 GB, está bajo licencia LFM 1.0 (licencia "other" en el Hub) y declara soporte para 16 idiomas: inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco.

La versión actual es v1.0, una línea base de una sola época; el autor indica que futuras ejecuciones con más épocas actualizarán la rama main y añadirán etiquetas v2.0, etc. También existe una publicación hermana con cuantizaciones GGUF para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3 de LiquidAI; transformer con modulos lineales del tipo Liquid; el checkpoint incluye codigo de modelado personalizado) |
| Parametros totales | 1.7B (segun el nombre del modelo; recuento de parametros no verificado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 4096 tokens en entrenamiento (max_length=4096); evaluado en inferencia con ctx=4096-8192 |
| Tipos de cuantizacion | F16/BF16 (pesos HF), Q8_0, Q4_K_M (GGUF publicados en akrett/LFM3-1.7B-extraction-GGUF) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (licencia "other"; enlace a https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE) |
| Formato de pesos | safetensors (transformers, FP16) y GGUF (repositorio separado) |

## Arquitectura y entrenamiento
El modelo parte de LiquidAI/LFM3-1.7B, un modelo de generacion de texto de 1.7B parametros de la familia LFM3 de LiquidAI. El ajuste fino se hizo con TRL SFTTrainer y PEFT LoRA (r=16, lora_alpha=32, lora_dropout=0.05) sobre las proyecciones q_proj, k_proj, v_proj, o_proj, in_proj, out_proj, w1, w2 y w3, con posterior merge_and_unload() para integrar los adaptadores en pesos FP16. La planificacion fue de 1 época, tamaño de lote efectivo de 16 (4 x 4 de acumulacion de gradientes), LR coseno de 2e-4, calentamiento del 5% y max_length=4096.

El entrenamiento se realizo exclusivamente en modo sin razonamiento (chat_template_kwargs={"enable_thinking": False}) sobre el dataset LiquidAI/structured-extraction, orientado a extraccion de documentos a JSON guiado por esquema. No se reportan detalles sobre la composicion del dataset, el numero de tokens de entrenamiento ni el uso de RLHF o DPO. La model card indica que LFM3 utiliza codigo de modelado personalizado incluido en el checkpoint, por lo que es obligatorio activar trust_remote_code=True y pasar enable_thinking=False al aplicar la plantilla de chat.

## Capacidades
- Extraccion estructurada de informacion: convierte texto de documentos en objetos JSON que respetan un esquema JSON Schema proporcionado en el mensaje de sistema.
- Generacion de texto en modo de chat conversacional con plantilla de chat propia (apply_chat_template).
- Manejo de campos opcionales o nulos tipados en el esquema (por ejemplo, ["number", "null"], ["string", "null"]) y de restricciones como additionalProperties: false.
- Evaluacion con restricciones de decodificacion (json_schema constrained) en llama.cpp, que eleva el porcentaje de JSON valido al 100% en los datos reportados.
- Multilingue: entrenado sobre un dataset en ingles, pero el modelo base declara 16 idiomas; no se reportan evaluaciones por idioma.
- No soporta razonamiento extendido en este ajuste: el autor especifica modo non-reasoning y --reasoning off en las evaluaciones.
- No se declaran capacidades de vision, audio, tool calling ni uso como agente en la informacion disponible.

## Casos de uso
- Extraccion de campos de facturas y recibos: pasar como mensaje de sistema un JSON Schema con campos proveedor, importe total y moneda, y como mensaje de usuario el texto del documento; obtener un JSON valido con precision de campo reportada superior al 96% en Q4_K_M.
- Procesamiento por lotes de documentos en pipelines de ingesta: con Q4_K_M y restriccion json_schema se obtiene un 100% de schema OK en test y test_unseen (500 y 300 muestras), lo que permite encajar la salida en un pipeline sin validacion correctiva compleja.
- Despliegue en dispositivos edge de 4 GB: la cuantizacion Q4_K_M esta pensada para llama.cpp, Apple Silicon Metal y dispositivos Linux edge como la Arduino UNO Q (QRB2210), segun las notas de la publicacion GGUF.
- Procesamiento local en escritorio con GPU AMD: en una Radeon RX 9070 la configuracion Q4_K_M+schema alcanza 209 t/s y 723-728 ms de latencia mediana con contexto de 4096-8192.
- Aceleracion con decodificacion especulativa: con DFlash2 Q8 sobre un subconjunto de 100 muestras, Q4_K_M llega a 644.9 t/s (2.80x) con 96.58% de precision de campo y F16 a 534.4 t/s (4.28x) con paridad del 100% y 97.11% de precision de campo.
- Digitalizacion de documentos multidocumento con contexto medio: la ventana de 4096 tokens en entrenamiento y la evaluacion hasta 8192 permiten procesar documentos individuales de varias paginas sin troceado agresivo.
- Alternativa ligera a modelos de 350M en extraccion: frente a LFM2.5-350M y LFM2-350M-Extract en Q4_K_M+schema, la precision de campo sube de en torno al 61-62% a mas del 95%, a costa de menor velocidad (209 t/s frente a 401-445 t/s).

## Benchmarks y rendimiento
Evaluacion en LiquidAI/structured-extraction, test_unseen, n=20, seed=42, via conversiones GGUF con llama.cpp (ctx=4096, temperature=0.0, repeat_penalty=1.1, --reasoning off):

| Precision / cuantizacion | JSON valido | Precision de campo | Exact Match |
|---|---|---|---|
| F16 (raw) | 100.0% | 99.6% | 95.0% |
| Q8_0 (raw) | 100.0% | 100.0% | 100.0% |
| Q4_K_M (raw) | 100.0% | 100.0% | 100.0% |
| Q4_K_M (json_schema restringido) | 100.0% | 100.0% | 100.0% |

Evaluacion completa del dataset (test n=500 / test_unseen n=300, ctx=4096-8192, temperature=0.0, --reasoning off, AMD Radeon RX 9070):

| Modelo / config | Schema OK (test / unseen) | Precision de campo (test / unseen) | Exact Match (test / unseen) | Decode t/s | Latencia mediana (test / unseen) |
|---|---|---|---|---|---|
| v1.0 BF16 (HF) | 98.8% / 96.7% | 97.05% / 96.71% | 80.8% / 75.3% | 160-186 | 912 / 702 ms |
| v1.0 Q8_0 (GGUF) | 99.6% / 99.7% | 97.23% / 96.49% | 80.8% / 76.0% | 180 | 804 / 814 ms |
| v1.0 F16 (GGUF) | 99.6% / 99.7% | 97.19% / 96.52% | 80.8% / 76.3% | 120 | 1160 / 1171 ms |
| v1.0 Q4_K_M+schema (GGUF) | 100.0% / 100.0% | 96.52% / 95.95% | 78.6% / 73.0% | 209 | 723 / 728 ms |
| LFM2.5-350M Q4_K_M+schema | 100.0% / 100.0% | 61.39% / 60.85% | 4.0% / 4.0% | 445 | 361 / 366 ms |
| LFM2-350M-Extract Q4_K_M+schema | 99.8% / 98.7% | 62.58% / 59.24% | 3.4% / 2.3% | 401-407 | 407 / 410 ms |

Con decodificacion especulativa DFlash2 Q8 (subconjunto n=100, RX 9070): v1.0 Q4_K_M alcanza 644.9 t/s (2.80x, 303 ms de latencia mediana, 96.58% de precision de campo) y v1.0 F16 alcanza 534.4 t/s (4.28x, paridad del 100%, 97.11% de precision de campo), por delante del LFM3-1.7B regular (precisión de campo del 38.56% como linea base y 40.45% con DFlash2 Q8) y del mejor modelo de 350M (61.39% de precision de campo, 445 t/s, 361 ms). No se publican resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware
- El tamaño del repositorio es de 3.5 GB, lo que corresponde a los pesos en FP16 mas el codigo de modelado personalizado y el tokenizador.
- No se ha verificado el recuento de parametros ni se han publicado cifras de VRAM; las estimaciones concretas de VRAM por cuantizacion no estan disponibles.
- Segun la model card, las cuantizaciones GGUF en Q4_K_M estan pensadas para funcionar en dispositivos edge de 4 GB como la Arduino UNO Q (QRB2210, con notas para CPU, Vulkan, OpenCL y Hexagon) y en Apple Silicon con Metal. Esto indica que Q4_K_M cabe en hardware de 4 GB.
- Despliegue: transformers con trust_remote_code=True (FP16/BF16 en GPU), llama.cpp con los GGUF, y conversiones GGUF compatibles con llama.cpp y Ollama.
- Los datos de rendimiento publicados se obtuvieron en una GPU AMD Radeon RX 9070: Q8_0 a 180 t/s, Q4_K_M+schema a 209 t/s, F16 GGUF a 120 t/s y BF16 en HF a 160-186 t/s, con latencias medianas de 702 a 1171 ms.
- Con decodificacion especulativa DFlash2 Q8 se reportan hasta 644.9 t/s en Q4_K_M y 534.4 t/s en F16 sobre la misma GPU.
- No se reportan datos de VRAM, GPU NVIDIA (A100, H100, RTX 4090) ni de throughput en vLLM o TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Schema OK (test/unseen) | Precision de campo (test/unseen) | Exact Match (test/unseen) | Velocidad Q4_K_M | Licencia |
|---|---|---|---|---|---|---|---|
| akrett/LFM3-1.7B-extraction v1.0 Q4_K_M+schema | 1.7B | 4096 en entrenamiento; 8192 evaluado | 100.0% / 100.0% | 96.52% / 95.95% | 78.6% / 73.0% | 209 t/s, 723/728 ms | LFM 1.0 |
| LiquidAI/LFM2.5-350M Q4_K_M+schema | 350M | no disponible | 100.0% / 100.0% | 61.39% / 60.85% | 4.0% / 4.0% | 445 t/s, 361/366 ms | no disponible |
| LiquidAI/LFM2-350M-Extract Q4_K_M+schema | 350M | no disponible | 99.8% / 98.7% | 62.58% / 59.24% | 3.4% / 2.3% | 401-407 t/s, 407/410 ms | no disponible |
| LiquidAI/LFM3-1.7B (base, sin ajuste) | 1.7B | no disponible | no disponible | 38.56% (40.45% con DFlash2 Q8) | no disponible | no disponible | LFM 1.0 |

La comparativa muestra que el ajuste de extraccion multiplica la precision de campo respecto al LFM3-1.7B base (de 38.56% a alrededor del 96-97%) y respecto a los modelos de 350M de la misma familia (de en torno al 61% a mas del 95%), manteniendo un 100% de esquemas validos con decodificacion restringida.

## Limitaciones y advertencias
- El ajuste esta especializado en extraccion estructurada guiada por esquema; su rendimiento en otras tareas de generacion no esta evaluado y no se reporta ninguna prueba fuera de la tarea de extraccion.
- El entrenamiento se realizo en modo non-reasoning con enable_thinking=False; usar el modo razonamiento no esta validado y el propio autor indica --reasoning off en las evaluaciones.
- El dataset de entrenamiento parece ser en ingles (el ejemplo de la model card es en ingles); aunque el modelo base declara 16 idiomas, no se publican evaluaciones por idioma, por lo que la calidad multilingue de la extraccion no esta verificada.
- La ventana de contexto utilizada en entrenamiento es de 4096 tokens; evaluaciones con ctx=8192 figuran en la tabla de resultados, pero no se especifica entrenamiento a esa longitud.
- Requiere trust_remote_code=True por el codigo de modelado personalizado incluido en el checkpoint, lo que implica ejecutar codigo del repositorio en carga.
- La licencia es LFM 1.0 ("other"), por lo que el uso comercial esta sujeto a los terminos de esa licencia, enlazada en la model card del LFM3-1.7B; no se detallan en la informacion disponible las restricciones concretas para uso comercial.
- La extraccion puede devolver campos nulos u omitir campos cuando el texto no contiene el dato; los resultados de Exact Match son del 78.6% en test y 73.0% en unseen en Q4_K_M+schema, por lo que conviene validar la salida con un validador de JSON Schema en produccion.
- Como todo modelo de generacion, existe riesgo de alucinacion de valores no presentes en el documento; la decodificacion restringida por esquema garantiza el formato JSON, no la fidelidad del contenido.
- Es la version v1.0, linea base de una epoca; el autor anuncia futuras versiones con mas epocas, por lo que conviene revisar los cambios en main.
- La publicación del GGUF es un repositorio separado; no se documenta el tamaño en disco de cada cuantizacion en el repositorio principal.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/akrett/LFM3-1.7B-extraction
- GGUF y notas de despliegue: https://huggingface.co/akrett/LFM3-1.7B-extraction-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Dataset de extraccion estructurada: https://huggingface.co/datasets/LiquidAI/structured-extraction
- Licencia LFM 1.0: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
