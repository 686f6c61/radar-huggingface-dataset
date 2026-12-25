# FaustianDeal/Hy4.1-flash-EXL3-3.5bpw-K8

## Resumen

Hy4.1-flash-EXL3-3.5bpw-K8 es una conversión cuantizada en formato EXL3 del modelo multimodal `tencent/Hy4.1-flash`, realizada por el usuario FaustianDeal y publicada en Hugging Face. El checkpoint empaqueta el modelo principal, el codificador de visión y una tabla Engram de n-gramas en 8 bits (K8), con el decodificador cuantizado a 3,5 bits por peso (bpw) y la cabeza de salida a 6 bits. El objetivo es permitir la ejecución local del modelo en GPU de gama alta con menos VRAM que el checkpoint original en BF16.

El modelo base pertenece a la familia Hy de Tencent y está orientado a tareas de image-text-to-text y conversación multimodal. La cuantización se ha validado en una RTX PRO 6000 Blackwell de 96 GB con ExLlamaV3 1.7.5 y TabbyAPI, con dos ranuras de 122.880 tokens y una caché Q8 de 245.760 tokens. La principal particularidad de este derivado es que omite el drafter interno DFly 2.1, por lo que debe usarse decodificación autorregresiva estándar.

La relevancia de esta ficha es práctica: muestra cómo llevar un modelo de aproximadamente 35.340 millones de parámetros a un formato EXL3 de 135,5 GB de repositorio, con la tabla Engram ocupando 60,24 GiB y requiriendo estrategias de streaming desde SSD o carga en RAM del sistema. Es un checkpoint experimental, con 0 descargas y 0 likes en el momento de la consulta, y sin benchmarks de calidad publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el tag `hy_v4_flash` sugiere familia Hy de Tencent; arquitectura interna no detallada) |
| Parametros totales | 35.339.910.221 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 122.880 tokens por ranura en la configuración validada; contexto máximo original no disponible |
| Tipos de cuantizacion | EXL3: decodificador 3,5 bpw, codebook mul1, cabeza de salida 6 bits, codificador de visión 6 bpw, tabla Engram K8 (filas de n-gramas en 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (Tencent Hy License, Version 1.0) |
| Formato de pesos | safetensors (EXL3, librería exllamav3); nueve shards del modelo y archivo separado `ngram_embedding.safetensors` |

## Arquitectura y entrenamiento

El checkpoint es una cuantización de `tencent/Hy4.1-flash` en la revisión de origen `e08355106a4203e212bc512c809912a28d2509ff`. La arquitectura base no se describe en la model card, pero los tags indican un modelo de la familia Hy v4 Flash con componentes Engram (n-gramas) y un codificador de visión, con pipeline `image-text-to-text`. El decodificador se ha cuantizado a 3,5 bpw con codebook `mul1`, la cabeza de salida a 6 bits, el codificador de visión a 6 bpw y la tabla Engram a K8 con filas de n-gramas en 8 bits.

La calibración se realizó con 250 filas de 2048 tokens, usando ExLlamaV3 1.7.5, CUDA 13.2 y PyTorch 2.12. El drafter interno DFly 2.1 no está incluido porque ExLlamaV3 1.7.5 no soporta aún su arquitectura revisada; la configuración fija `dfly_num_hidden_layers: 0`. Los pesos se almacenan en 135.409.242.573 bytes (126,11 GiB), de los cuales 60,24 GiB corresponden a la tabla Engram. La tabla puede transmitirse desde SSD o mantenerse en RAM del sistema con `ngram_ram: true`; en Windows se probó una caché de filas de 2 GiB por tabla (`EXL3_NGRAM_CACHE_MB=2048`).

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto larga (hasta 122.880 tokens por ranura en la configuración validada).
- Procesamiento de imagen y texto (image-text-to-text) mediante el codificador de visión incluido a 6 bpw.
- Razonamiento con control de esfuerzo: la plantilla de chat original espera valores `reasoning_effort` de `high` o `no_think`.
- Uso de tabla Engram de n-gramas para memoria asociativa interna.
- Decodificación autorregresiva estándar; no hay decodificación especulativa con DFly en este checkpoint.
- Soporte de tool calling, agentes o multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional multimodal local: el modelo puede mantener conversaciones de imagen y texto con contexto de hasta 122.880 tokens por ranura, útil en entornos con datos sensibles que no deben salir de la infraestructura propia.
- Análisis de documentos extensos con imágenes: con una ventana de 122.880 tokens, se pueden procesar informes o manuales largos con figuras intercaladas en una sola sesión, siempre que se valide la recuperación en contextos máximos.
- Prototipado de aplicaciones image-text-to-text: el pipeline `image-text-to-text` y el codificador de visión a 6 bpw permiten probar tareas de descripción de imágenes, VQA o extracción de información visual en local.
- Evaluación de cuantización EXL3: este checkpoint sirve como referencia para medir el impacto de 3,5 bpw frente al modelo original en tareas de conversación y visión, aunque no se han publicado benchmarks de calidad.
- Despliegue con TabbyAPI: la configuración validada con dos ranuras de 122.880 tokens y caché Q8 de 245.760 tokens permite servir dos sesiones concurrentes en una GPU de 96 GB.
- Razonamiento con modo de esfuerzo configurable: la plantilla de chat admite `reasoning_effort` en `high` o `no_think`, adecuado para alternar entre respuestas rápidas y razonamiento más profundo según la tarea.
- Investigación sobre tablas Engram: el archivo separado `ngram_embedding.safetensors` y las opciones de streaming desde SSD o carga en RAM permiten estudiar el comportamiento de la memoria de n-gramas en modelos grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, perplejidad) en la información disponible. La model card incluye únicamente pruebas de humo y mediciones de rendimiento local:

| Prueba | Resultado |
|---|---|
| Carga del modelo en RTX PRO 6000 Blackwell 96 GB | 205,2 s |
| VRAM total en uso tras carga (incluye servicios auxiliares y escritorio) | ~79,1 GiB |
| Texto de 220 tokens, sin drafter | 25,3 tok/s en frío, 33,7 tok/s en caliente |
| Dos peticiones paralelas de escritura creativa | 21,34 y 21,47 tok/s por petición; ~39,8 tok/s agregados (557 tokens en ~14 s) |
| Prueba de humo de visión | Identificó correctamente un cuadrado rojo y un círculo azul |
| Petición de 31.252 tokens de entrada y 9.218 de salida | 17,2 tok/s de decodificación; prefill sin caché a 352 tok/s (88,9 s) |
| Auditoría de cabeceras de tensores | 255.354 ubicaciones de tensores texto/visión más 20 tensores Engram independientes; sin pesos DFly |

La model card advierte explícitamente de que estas pruebas no equivalen a una evaluación de calidad frente a BF16 ni a perplejidad, y que la recuperación con la longitud máxima de contexto no se ha validado.

## Requisitos de hardware

- VRAM estimada: el autor midió ~79,1 GiB en uso total tras la carga en una RTX PRO 6000 Blackwell de 96 GB, incluyendo servicios auxiliares y escritorio; no es un requisito mínimo. La model card recomienda una caché más pequeña para GPUs menores.
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB (validada). Otras GPUs de 80-96 GB como A100 80 GB o H100 80 GB son candidatas por capacidad, pero no se han validado en la información disponible.
- GPU de consumo: no disponible; con 126,11 GiB de pesos y 60,24 GiB de tabla Engram, no cabe en GPUs de consumo de 24-48 GB sin streaming agresivo desde SSD o carga en RAM del sistema.
- Almacenamiento: repositorio de 135,5 GB; los nueve shards del modelo y el archivo `ngram_embedding.safetensors` deben mantenerse juntos.
- Opciones de despliegue: ExLlamaV3 1.7.5 o una versión compatible de TabbyAPI. Configuración sugerida para dos ranuras de 120K: `max_seq_len: 122880`, `cache_size: 245760`, `cache_mode: Q8`, `max_batch_size: 2`, `vision: true`, `ngram_ram: false` y modo draft desactivado. Para RAM insuficiente, streaming desde SSD con caché de filas de 2 GiB por tabla (`EXL3_NGRAM_CACHE_MB=2048`).
- Latencia y throughput: ver tabla de benchmarks; 17,2 tok/s en generación larga con 31.252 tokens de entrada, y hasta 33,7 tok/s en caliente en texto corto sin drafter.
- RAM del sistema: la validación usó 96 GB de RAM; la opción `ngram_ram: true` requiere RAM física libre suficiente para la tabla Engram.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-EXL3-3.5bpw-K8 (este) | 35.339.910.221 | 122.880 por ranura (validado en configuración local) | Sin benchmarks de calidad; 17,2-33,7 tok/s en pruebas de humo | Tencent Hy License 1.0 | Hugging Face, 0 descargas, 0 likes |
| tencent/Hy4.1-flash (original) | no disponible | no disponible | no disponible | Tencent Hy License 1.0 | Hugging Face (modelo base referenciado) |
| Otras cuantizaciones EXL3 de Hy4.1-flash | no disponible | no disponible | no disponible | Tencent Hy License 1.0 | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Sin benchmarks de calidad: no hay evaluación de perplejidad ni comparación con BF16; las pruebas son de humo.
- Recuperación en contexto máximo no validada: la caché completa de 120K por ranura se asigna, pero no se ha comprobado la precisión de recuperación a esa longitud.
- Sin decodificación especulativa: DFly 2.1 no está incluido y no debe configurarse un modelo draft; el rendimiento depende de decodificación autorregresiva.
- Requisitos de memoria elevados: 126,11 GiB de pesos, con 60,24 GiB de tabla Engram que exige streaming desde SSD o RAM del sistema suficiente.
- Compatibilidad restringida: requiere ExLlamaV3 1.7.5 o TabbyAPI compatible; no es un formato GGUF ni está pensado para llama.cpp u Ollama.
- Licencia: Tencent Hy License, Version 1.0, con términos comerciales adicionales vigentes; revisar el archivo LICENSE y NOTICE antes de uso comercial.
- Idioma y sesgos: no se especifican idiomas soportados ni sesgos conocidos en la información disponible.
- Riesgo de alucinación: no evaluado en la model card; aplican las precauciones habituales de modelos generativos en producción.
- Repositorio con 0 descargas y 0 likes: es un derivado reciente y sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/FaustianDeal/Hy4.1-flash-EXL3-3.5bpw-K8
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Licencia (archivo LICENSE en el repositorio): https://huggingface.co/FaustianDeal/Hy4.1-flash-EXL3-3.5bpw-K8/blob/main/LICENSE
- Repositorio ExLlamaV3: no disponible en la información proporcionada
- TabbyAPI: no disponible en la información proporcionada
