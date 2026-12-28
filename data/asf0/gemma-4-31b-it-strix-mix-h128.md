# asf0/gemma-4-31B-it-Strix-Mix-H128

## Resumen

`asf0/gemma-4-31B-it-Strix-Mix-H128` es una cuantizacion especializada del modelo multimodal `google/gemma-4-31B-it`, publicada por el usuario `asf0`. No es un modelo entrenado desde cero, sino una version cuantizada de un modelo denso de 31.000 millones de parametros con capacidad de entrada imagen-texto y salida textual (pipeline `image-text-to-text`), disenada para ejecutarse en hardware AMD Strix Halo mediante la libreria `libstrix` sobre ROCm (`gfx1151`).

La cuantizacion combina una columna vertebral densa en precision mixta con rotacion Hadamard-128, LUT16 con granularidad de grupo 32 y W8 con granularidad de grupo 32, ademas de un overlay precalculado (`strix_overlay.safetensors`) y KL-QAD. Ocupa 23,0 GiB en disco, frente a los aproximadamente 23,7 GB del repositorio completo, y esta orientada exclusivamente a acelerar la inferencia en APUs AMD Strix Halo, incluyendo prefill hibrido en la NPU XDNA2.

Su relevancia actual es de nicho pero tecnica: demuestra una via practica para servir modelos densos de 31B multimodales en hardware consumer AMD con memoria unificada, algo que con el vLLM estandar y pesos BF16 resulta inviable en ese tipo de dispositivos. El modelo fue publicado el 28 de diciembre de 2026 y no registra descargas ni likes en la fecha de consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa (backbone denso), multimodal imagen-texto; rotacion Hadamard-128 y overlay `strix_overlay_v1` |
| Parametros totales | 31B (segun el nombre del modelo y el modelo base `google/gemma-4-31B-it`) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (se han ejecutado pruebas con 2k y 8k tokens) |
| Tipos de cuantizacion | LUT16 con grupo 32 + W8 con grupo 32, precision mixta densa; overlay `strix_overlay.safetensors`; mencion a kernels W5 en `libstrix` |
| Idiomas soportados | No disponible |
| Licencia | `gemma` (licencia Gemma) |
| Formato de pesos | `safetensors` (23,0 GiB en disco; 23,7 GB de tamano del repositorio) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento de `google/gemma-4-31B-it`, un modelo denso multimodal de 31B que procesa entradas combinadas de imagen y texto. La cuantizacion aplicada por `asf0` introduce una rotacion Hadamard-128 sobre el backbone denso, con precision mixta entre LUT16 (granularidad de grupo 32) y pesos de 8 bits (granularidad de grupo 32), junto con una tecnica denominada KL-QAD. Sobre esa base se monta un overlay precalculado (`strix_overlay.safetensors`) que se carga con el formato `strix_overlay_v1` del runtime `libstrix`.

El perfil de precision se complementa con un esquema de prefill hibrido en cuatro sitios con Hadamard-128 y `o_proj` en `rht2_bf16`, orientado a la NPU XDNA2 integrada en Strix Halo. La model card reporta `0 / 952,3M` saturaciones C16 en ese flujo, ademas de superar las pruebas `smoke.py` y `kv_pressure.py` (12 de 12 prompts y 140 de 140 registros exactos). No se aportan datos sobre el corpus de entrenamiento original del modelo base, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato instruction-tuned (sufijo `-it` del modelo base).
- Procesamiento multimodal de entradas imagen-texto y generacion de respuestas textuales (pipeline `image-text-to-text`).
- Razonamiento de multiples pasos y resolucion de problemas matematicos, con modo de pensamiento (thinking) desactivable; las pruebas citadas de GSM8K se ejecutaron con el thinking desactivado.
- Uso mediante `transformers` para carga y estandar de pesos, y despliegue en `vllm` a traves del contenedor `strix-vllm` de `libstrix`.
- Prefill acelerado en la NPU XDNA2 con perfil hibrido de cuatro sitios.
- Compatibilidad de endpoints declarada en los tags (`endpoints_compatible`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte explicito de tool calling o function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local multimodal en equipos con APU AMD Strix Halo: el modelo permite ejecutar un 31B denso con entrada de imagen y texto en un dispositivo de memoria unificada que no puede albergar los pesos en BF16, gracias a los 23,0 GiB de la cuantizacion.
- Servidor de vision-lenguaje de bajo coste en laboratorio: usando el receta `gemma-4-31b-strix-mix-df.yaml` de `libstrix` y `docker compose`, se puede levantar un endpoint compatible con OpenAI para experimentos de descripcion de imagenes o preguntas sobre documentos escaneados.
- Aceleracion de prefill en cargas de contexto largo: la NPU XDNA2 alcanza 733 tok/s a 8k de contexto (69,3 % de ocupacion de NPU), lo que resulta adecuado para tareas con prompts extensos donde el cuello de botella es la fase de prefill.
- Evaluacion de metodologias de cuantizacion: sirve como caso de estudio reproducible de rotacion Hadamard-128, precision mixta LUT16/W8 y KL-QAD, con metricas de fidelidad frente a BF16 (BOS-KLD de 0,13577 a 2k y 91,79 % de top-1).
- Desarrollo y depuracion de kernels ROCm en `gfx1151`: el modelo se apoya en las pruebas `smoke.py` y `kv_pressure.py` de `libstrix` y las recetas Docker del repositorio, por lo que es util para validar kernels de fusion y de carga de overlay.
- Generacion de codigo asistida en entornos locales sin GPU NVIDIA: el modelo base instruction-tuned se beneficia del modo conversacional, y la cuantizacion lo hace viable en portatiles o mini-PCs con Strix Halo, siempre que se tolere el rendimiento de decodificacion de 9,3 tok/s.
- Experimentacion con razonamiento aritmetico en modo thinking off: las pruebas de GSM8K con 250 pares greedy permiten comparar la fidelidad de la cuantizacion frente al modelo BF16 en tareas de matematicas basicas.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| BOS-KLD (<bos>) @ 2k, `STRIX_NPU=1` frente a BF16 | 0,13577 | WikiText-2 held-out, `depth=2048` |
| Top-1 frente a BF16 | 91,79 % | Comparado con un suelo de 0,1297 (1/2 ULP BF16) |
| Prefill en NPU XDNA2 (`dense_31b`) | 685 tok/s a 2k (+31,8 %) | Medido en Strix Halo `gfx1151`, `strix-vllm` |
| Prefill en NPU XDNA2 (`dense_31b`) | 733 tok/s a 8k (+30,4 %), 69,3 % de NPU ocupada | Medido en Strix Halo `gfx1151`, `strix-vllm` |
| Decodificacion simple @ 2k | 9,3 tok/s | Medido en Strix Halo `gfx1151` |
| GSM8K emparejado | Evaluacion realizada con `n=250` y thinking off; no se reportan tasas de acierto en la informacion disponible | WikiText-2 y GSM8K como conjuntos de verificacion |
| Saturaciones C16 en prefill XDNA2 | 0 / 952,3M | Perfil hibrido de cuatro sitios |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K con porcentajes de acierto; la model card solo describe la configuracion de evaluacion de GSM8K y las metricas de fidelidad y rendimiento en Strix Halo.

## Requisitos de hardware

- VRAM o memoria unificada estimada para inferencia: los pesos ocupan 23,0 GiB en disco, por lo que se requiere un dispositivo con al menos esa cantidad de memoria disponible para el peso del modelo, mas margen para la cache KV y activaciones; el modelo esta pensado para la memoria unificada de AMD Strix Halo.
- GPU recomendadas: AMD Strix Halo (`gfx1151`) con ROCm y la imagen Docker `strix-vllm` de `asf0/libstrix`; no es compatible con vLLM estandar tal cual sobre NVIDIA o AMD, segun indica el propio autor.
- Compatibilidad con GPU de consumo: no cabe en GPU consumer de 12-24 GB de VRAM porque los pesos de 23,0 GiB superan ese margen; la ruta prevista es una APU Strix Halo con memoria unificada.
- Opciones de despliegue: `libstrix` con la receta `gemma-4-31b-strix-mix-df.yaml` y `docker compose`; carga con `transformers`; runtime `vllm` de `strix-vllm`.
- Latencia y throughput: prefill de 685 tok/s a 2k y 733 tok/s a 8k en la NPU XDNA2; decodificacion simple de 9,3 tok/s a 2k.
- Almacenamiento: 23,7 GB de tamano de repositorio.
- Para alternativas en GPU NVIDIA o AMD con vLLM estandar, el autor remite a la coleccion `GSQ-RCO Universal W4A16 (vLLM)`.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| `asf0/gemma-4-31B-it-Strix-Mix-H128` | 31B (denso) | Densa multimodal, cuantizada LUT16/W8 con Hadamard-128 | No disponible | `gemma` | Hugging Face, 0 descargas, 0 likes | Exclusiva para AMD Strix Halo con `libstrix`; 23,0 GiB en disco; 733 tok/s de prefill a 8k en NPU; 9,3 tok/s de decode |
| `google/gemma-4-31B-it` | 31B (denso) | Densa multimodal original | No disponible | `gemma` | Hugging Face | Modelo base sin cuantizar; requiere mucha mas memoria que 23 GiB en BF16, no apto para Strix Halo |
| Coleccion `GSQ-RCO Universal W4A16 (vLLM)` de `asf0` | No disponible | Cuantizaciones W4A16 para vLLM | No disponible | No disponible | Hugging Face | Alternativa del mismo autor para vLLM estandar en GPU NVIDIA y AMD |

No hay datos publicados para comparar frente a otros modelos multimodales de 30B como alternativas con metricas comunes (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Limitaciones y advertencias

- Dependencia obligatoria de `asf0/libstrix` y de la imagen `strix-vllm`: no funciona con vLLM estandar sin adaptaciones, y el propio autor indica que para NVIDIA/AMD con vLLM estandar debe usarse otra coleccion.
- Hardware muy especifico: solo Strix Halo (`gfx1151`) con ROCm y kernels de normas fusionadas Hadamard-128 y `LUT16` o `W5`; la portabilidad es baja.
- Licencia Gemma: existen terminos de uso y restricciones propias de la licencia de Google; no es una licencia permisiva tipo Apache o MIT, por lo que hay que revisar las condiciones de uso comercial y de redistribucion.
- Fidelidad de cuantizacion no exacta: el BOS-KLD de 0,13577 a 2k y el 91,79 % de top-1 frente a BF16 implican degradacion numerica respecto al modelo base, con el suelo medido en 0,1297; puede afectar a tareas sensibles a detalles finos.
- Rendimiento de decodificacion limitado: 9,3 tok/s a 2k de contexto hace que la generacion larga sea lenta; el punto fuerte es el prefill en la NPU.
- Riesgo de alucinacion y sesgos del modelo base: no se aportan analisis de sesgos ni evaluaciones de seguridad en la informacion disponible; el modelo hereda el comportamiento del modelo base `google/gemma-4-31B-it`.
- Idiomas soportados no declarados en la ficha de Hugging Face (`Idiomas: no disponibles`), por lo que no se puede garantizar cobertura multilingue concreta.
- Longitud de contexto maxima no declarada; las pruebas solo cubren hasta 8k tokens.
- Modelo de nicho con cero descargas y cero likes en la fecha de consulta: no existe validacion comunitaria ni soporte demostrado fuera del entorno del autor.
- Las especificaciones de parametros y contexto no estan verificadas por el recolector de datos; el tamano de 31B proviene del nombre del modelo y del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asf0/gemma-4-31B-it-Strix-Mix-H128
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Repositorio `libstrix`: https://github.com/asf0/libstrix
- Receta de despliegue: https://github.com/asf0/libstrix/blob/main/docker/recipes/gemma-4-31b-strix-mix-df.yaml
- Coleccion GSQ-RCO Universal W4A16 (vLLM): https://huggingface.co/collections/asf0/gsq-rco-universal-w4a16-vllm-6b2b65be55a93c00ea0d837c
