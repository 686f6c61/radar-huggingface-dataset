# litert-community/EdgeCoder-Multilingual-61M

## Resumen

EdgeCoder-Multilingual-61M es un codificador de texto multilingüe de 61 millones de parámetros desarrollado por knowledgator, distribuido en este repositorio por la comunidad litert-community como dos grafos LiteRT (`.tflite`) sin cuantizar en float32. El modelo cubre 46 idiomas y su propósito original es servir de backbone para tareas de extracción de características, clasificación, etiquetado de tokens, recuperación o generación de embeddings tras el correspondiente fine-tuning.

La relevancia de esta conversión radica en su orientación a dispositivos: los dos grafos fijan la entrada en 128 tokens y devuelven un vector de 384 dimensiones por token, con un tamaño de fichero de entre 255 y 264 MB, lo que permite ejecutarlos en teléfonos Android mediante el runtime LiteRT 2.2.0 en CPU y, en el caso del grafo reescrito, también en GPU. El modelo base del autor admite hasta 8192 tokens de contexto, pero esta versión recorta las entradas a 128 tokens, por lo que no está pensada para generación autoregresiva sino para codificación y tareas derivadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador tipo transformer (backbone de extracción de características, sin cabeza de generación) |
| Parametros totales | 61 millones (61M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 128 tokens fijos en los grafos LiteRT; 8192 tokens en el modelo base del autor |
| Tipos de cuantizacion | no disponible: los grafos publicados están en float32 sin cuantizar |
| Idiomas soportados | 46 idiomas: en, ru, zh, es, de, fr, ja, it, pt, pl, nl, vi, id, ar, cs, tr, hu, sv, ro, uk, ko, el, no, da, fi, sk, bg, hi, hr, bs, lt, sl, he, bn, sr, lv, et, ms, ur, mk, la, be, mt, sw, ga, yi |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT (`.tflite`): `edgecoder_encode_128_gpu_fp32.tflite` y `edgecoder_encode_128_fp32.tflite` |

Firmas de los grafos (`encode_128`): entrada `input_ids` (int32, `[1, 128]`) y `attention_mask` (int32, `[1, 128]`); salida `last_hidden_state` (float32, `[1, 128, 384]`).

## Arquitectura y entrenamiento

El modelo base es un codificador multilingüe de 61M parámetros publicado por knowledgator. La conversión a LiteRT que nos ocupa no modifica la naturaleza del modelo: ambos grafos producen vectores de características de 384 valores por cada uno de los 128 tokens de entrada, además de aceptar una máscara de atención. El grafo reescrito (`edgecoder_encode_128_gpu_fp32.tflite`) tiene 255.229.340 bytes y 1.163 operaciones, todas delegables a la GPU; el grafo original (`edgecoder_encode_128_fp32.tflite`) ocupa 264.419.180 bytes y no fue compilable para GPU en dispositivos como Galaxy S26, Pixel 11 Pro o Pixel 8a en LiteRT 2.2.0, cuyos registros citan `GATHER_ND` entre las operaciones no soportadas por el delegado GPU.

Los detalles de entrenamiento (número de tokens, composición del corpus, uso de RLHF/DPO y técnicas de optimización) no están disponibles en la información proporcionada. La model card del autor indica explícitamente que el modelo es un backbone que requiere fine-tuning para clasificación, etiquetado de tokens, recuperación o tareas de embeddings, y que el tokenizador debe cargarse desde el repositorio `knowledgator/EdgeCoder-Multilingual-61M` (revisión `d2b4066c768e16b763c0693f6ad474c520ce64e3`).

## Capacidades

- Extracción de características multilingües por token: salida `last_hidden_state` de `[1, 128, 384]`, con pooling medio opcional (el `example.py` promedia los vectores de los tokens reales, produciendo por ejemplo una norma L2 de 4,80 y 4,90 en dos entradas de prueba con similitud coseno de 0,955).
- Soporte de 46 idiomas, incluidos scripts latinos, cirílicos, CJK y árabe, con detección de texto en mezclas de scripts y código.
- Base para clasificación de secuencias, etiquetado de tokens (NER, POS), recuperación de información y generación de embeddings tras fine-tuning.
- Ejecución en dispositivo en CPU y GPU (grafo reescrito), con latencias medidas en móvil.
- No es un modelo generativo: no soporta tool calling, razonamiento multi-paso ni modo de pensamiento.
- No incluye capacidades de visión ni audio.

## Casos de uso

- Búsqueda semántica embebida en móvil: el grafo produce un vector de 384 dimensiones por token que, tras pooling, puede usarse para ordenar documentos locales por similitud sin salir del dispositivo, aprovechando que la inferencia ocupa solo 255 MB.
- Clasificación y enrutado de solicitudes de usuario en una app multilingüe: con un fine-tuning de la cabeza sobre las características de 384 dimensiones, el modelo permite decidir la intención o el idioma de un mensaje en menos de 20 ms por llamada.
- Detección de nombres de entidades locales (direcciones, nombres propios) con etiquetado por token, aprovechando la salida `last_hidden_state` alineada con la entrada.
- Extracción de características para recolectar datos de telemetría textual privados en el dispositivo, reduciendo el envío de texto en claro al servidor.
- Componente de embedding en un sistema de moderación de contenido offline: la similitud coseno entre la entrada y vectores de referencia permite filtrar patrones de abuso.
- Preprocesado de texto multilingüe en pipelines de traducción o recuperación en hardware de bajo consumo, donde no hay GPU disponible y se requiere un coste de memoria inferior a 300 MB.
- Integración en apps Android como codificador para combinadores de detección de clave en pantalla (keyboard) con 46 idiomas, usando el delegado CPU con 4 hilos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Las métricas publicadas por la comunidad LiteRT son de precisión numérica y latencia, no de calidad de tarea:

| Comprobacion | Resultado |
|---|---|
| Fidelidad del grafo reescrito frente al modelo del autor | 217 tokens reales de 8 entradas; todas cumplen `|LiteRT − referencia| ≤ 2e-4 + 1e-4 × |referencia|` |
| Galaxy S26, CPU 4 hilos | 14,8 ms por llamada (grafo reescrito), mediana de 20 llamadas |
| Galaxy S26, GPU | 18,5 ms por llamada (grafo reescrito) |
| Galaxy S26, CPU 1 hilo | 16,5 ms por llamada (grafo reescrito) |
| Galaxy S26, CPU 4 hilos, grafo original | 43,4 ms por llamada |
| Mac arm64, ai-edge-litert 2.2.0 | coincide con la referencia en CPU y GPU (Metal) |

## Requisitos de hardware

- VRAM/ RAM para inferencia: los grafos en float32 pesan 255,2 MB y 264,4 MB, por lo que se necesita aproximadamente ese espacio en memoria más los tensores de activación; no hay versión cuantizada publicada.
- GPU recomendadas: las mediciones son de móvil (Snapdragon Galaxy S26, Pixel 11 Pro, Pixel 8a) y Mac arm64; no hay datos en GPU de escritorio.
- Cabe en GPU de consumo y en entornos integrados: 255 MB es adecuado para GPUs de 4 GB o más, pero el destino declarado es el dispositivo móvil.
- Opciones de despliegue: LiteRT 2.2.0 mediante la API `CompiledModel` en Android y `ai-edge-litert==2.2.0` en Python; también se ha verificado con `transformers 5.26.0`, `numpy 2.5.5` y `huggingface_hub 2.6.0`.
- Latencia medida: 14,8 ms en CPU de Galaxy S26 con 4 hilos, 18,5 ms en su GPU, 43,4 ms con el grafo original en CPU a 4 hilos. El throughput no está reportado, pero se infiere del orden de decenas de inferencias por segundo en el dispositivo considerado.
- Compatibilidad: el grafo original no se pudo compilar para GPU en Galaxy S26, Pixel 11 Pro ni Pixel 8a (operación `GATHER_ND`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EdgeCoder-Multilingual-61M (LiteRT) | 61M | 128 tokens en los grafos; 8192 en el modelo base | Extractor de características multilingüe en dispositivo | Apache-2.0 | Hugging Face, repo `litert-community/EdgeCoder-Multilingual-61M` |
| knowledgator/EdgeCoder-Multilingual-61M (modelo base) | 61M | 8192 tokens | Backbone de features | Apache-2.0 | Hugging Face, repo `knowledgator/EdgeCoder-Multilingual-61M` |
| Otros codificadores multilingües ligeros | no disponible | no disponible | Extractor de características | no disponible | no disponible |

La comparación cuantitativa de calidad con otras alternativas no está disponible en la información proporcionada; la modelo card solo documenta la equivalencia numérica de los grafos LiteRT con el modelo base y sus métricas de latencia.

## Limitaciones y advertencias

- Recorte de contexto: los grafos aceptan estrictamente 128 tokens; los textos más largos se cortan y los más cortos se rellenan, por lo que se pierde información respecto a la ventana de 8192 tokens del modelo base.
- No es un modelo generativo ni un agente: no produce texto libre, no ejecuta tool calling ni razonamiento encadenado.
- Requiere fine-tuning: la model card del autor indica que el modelo es un backbone y necesita entrenamiento adicional para clasificación, etiquetado, recuperación o embeddings.
- Riesgo de sesgos: no se han documentado análisis de sesgos en la información disponible; la cobertura de 46 idiomas no implica calidad uniforme entre ellos.
- Estadísticas de fiabilidad: la verificación numérica cubre 217 tokens reales de 8 entradas; no hay evaluación de tareas de usuarios.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, pero el aviso de la model card pide citar el modelo base del autor.
- Infraestructura: el grafo original falla al compilar en GPU de varios dispositivos Android con LiteRT 2.2.0; la GPU del dispositivo puede ser más lenta que la CPU (18,5 ms frente a 14,8 ms en Galaxy S26).
- Tokenizador obligatorio: la carga debe hacerse con el tokenizador del repositorio del autor y su revisión fijada (`d2b4066c768e16b763c0693f6ad474c520ce64e3`) para garantizar consistencia.
- Precisión: los grafos están en float32 sin cuantizar, por lo que el tamaño de 255 MB es irreducible con los artefactos publicados.

## Enlaces

- Repositorio LiteRT: https://huggingface.co/litert-community/EdgeCoder-Multilingual-61M
- Modelo base del autor: https://huggingface.co/knowledgator/EdgeCoder-Multilingual-61M
