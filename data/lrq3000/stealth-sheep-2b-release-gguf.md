# lrq3000/stealth-sheep-2b-release-GGUF

## Resumen

Stealth Sheep 2B Release (GGUF) es una distribucion de pesos cuantizados en formato GGUF del modelo `yabel/stealth-sheep-2b-release`, un modelo de decision de 2,4 mil millones de parametros derivado de Qwen/Qwen3.5-2B. Lo publica el usuario lrq3000 en Hugging Face con el objetivo de servir inferencia de clasificacion zero-shot y decision multimodal mediante llama.cpp, en concreto a traves del endpoint `/v1/systemone`. No es un generador de texto: el modelo devuelve probabilidades de decision en lugar de tokens generados.

El modelo emplea la arquitectura `qwen35` con atencion completa no causal (non-causal full attention) y un tipo de decision denominado `vllm-d3`, con temperaturas de decision fijadas a 1.0 para `choice`, `noul` y `score`. Incluye capacidad multimodal mediante un proyector de vision cuantizado a Q8_0. La licencia es Apache-2.0 y la distribucion se limita a los pesos convertidos, sin integrar los pesos en ninguna aplicacion.

Su relevancia radica en que permite ejecutar un modelo de decision multimodal de 2,4B en GPU de consumo (probado en una RTX 3060 Laptop de 6 GB) con latencias medianas de 84 ms en texto y 769 ms en imagen, lo que lo hace util para clasificacion y enrutado en pipelines locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen35 (transformer con atencion completa no causal, tipo de decision vllm-d3) |
| Parametros totales | 2.390.384.448 (2,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama-server usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (5,222 BPW), IQ4_XS (4,929 BPW), proyector de vision Q8_0; intermedio F16 |
| Idiomas soportados | no disponibles en metadatos; el benchmark interno usa frances e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); checkpoint original en safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.5-2B y se convierte a GGUF conservando la arquitectura `qwen35`, con 285 tensores y atencion completa no causal. El tipo de decision almacenado es `vllm-d3`, con temperaturas de decision `choice = noul = score = 1.0`. La salida del modelo son probabilidades de decision, no tokens generados, lo que lo orienta a tareas de clasificacion zero-shot y enrutado.

La conversion se realizo con los scripts de llama.cpp incluidos en Unsloth (b12966): `convert_hf_to_gguf.py` con `conversion/vllm_d3.py` y `gguf-py` para producir un GGUF intermedio F16, y `llama-quantize.exe` para generar Q4_K_M, IQ4_XS y el proyector Q8_0. El proyector de vision se cuantizo a Q8_0 desde un proyector F16 derivado del mismo checkpoint. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion zero-shot y decision con salida de probabilidades mediante el endpoint `/v1/systemone`.
- Procesamiento multimodal: acepta imagenes mediante el proyector de vision Q8_0 (las peticiones solo de texto pueden cargar unicamente el GGUF principal).
- Enrutado y seleccion entre opciones (`choice`, `noul`, `score`).
- Soporte de llama.cpp con backend Vulkan; el servidor anuncia el tipo de decision `vllm-d3`.
- Capacidad conversacional segun los tags del repositorio.
- No genera texto: no es un modelo de chat generativo ni de codigo.

## Casos de uso

- Clasificacion de listados de productos: el modelo puede asignar probabilidades a categorias o etiquetas sobre listados de texto, como muestra el benchmark interno con 8 listados de texto en frances e ingles.
- Enrutado de peticiones en pipelines locales: con latencias medianas de 84 ms en texto, es adecuado para decidir entre rutas o acciones en un sistema de atencion o gestion.
- Clasificacion de imagenes de cajas o productos: el proyector de vision permite evaluar imagenes con una latencia mediana de 769 ms en una RTX 3060 Laptop.
- Deteccion de ofertas frente a busquedas de compra: el benchmark interno incluye casos de busqueda de compra y ofertas, aunque IQ4_XS misclasifico un caso en ingles.
- Despliegue en equipos con GPU de consumo: cabe en 6 GB de VRAM con Q4_K_M mas proyector Q8_0 (pico de 3303 MiB), lo que permite ejecutarlo en portatiles.
- Servicio local de decision sin generacion de texto: al devolver probabilidades, evita costes de decodificacion y puede integrarse en sistemas que solo necesitan una puntuacion.

## Benchmarks y rendimiento

El autor publica un benchmark sintetico interno de 10 casos (8 listados de texto, 2 imagenes de cajas; frances e ingles; prompt E0) con 3 repeticiones por caso. No es una medida de calidad general.

| Runtime | Exactitud (10 casos x 3) | Mediana texto | Mediana imagen | Pico GPU | Pico RSS |
|---|---:|---:|---:|---:|---:|
| llama.cpp b13377 Vulkan, Q4_K_M + mmproj Q8_0 | 1,00 | 84 ms | 769 ms | 3303 MiB | 2,56 GB |
| llama.cpp b13377 Vulkan, IQ4_XS + mmproj Q8_0 | 0,90 | 85 ms | 769 ms | 3239 MiB | 2,54 GB |
| Flide 0.2.5 BF16 (pesos HF, plantilla generica) | 0,90 | 273 ms | 1,12 s | 5819 MiB | 6,53 GB |
| Flide 0.2.5 int8 (pesos HF, plantilla generica) | 0,90 | 40 ms | 741 ms | 4337 MiB | 6,43 GB |

Las filas de Flide no son estrictamente equivalentes: Flide no detecto la lectura d3 especializada del checkpoint y lo sirvio con su formato `template` generico, mientras que llama.cpp uso el grafo `vllm-d3` del conversor. IQ4_XS misclasifico un caso de busqueda de compra en ingles como oferta.

## Requisitos de hardware

- VRAM estimada: Q4_K_M con proyector Q8_0 alcanza un pico de 3303 MiB; IQ4_XS con proyector, 3239 MiB.
- GPU recomendadas: probado en NVIDIA GeForce RTX 3060 Laptop de 6 GB con backend Vulkan; no se han publicado pruebas en A100, H100 u otras GPU.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4 GB de VRAM para Q4_K_M o IQ4_XS con proyector.
- Opciones de despliegue: llama.cpp (llama-server) con backend Vulkan; el ejemplo usa `-c 8192 -b 8192 -ub 8192 -np 1 --no-webui`.
- Latencia y throughput: mediana de 84 ms en texto y 769 ms en imagen con Q4_K_M en RTX 3060 Laptop, una peticion en vuelo; no se publica throughput.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparacion disponible es con Flide 0.2.5 en el benchmark interno del autor, cuyas cifras se recogen en la seccion de benchmarks y que no es estrictamente equivalente por usar una plantilla generica.

## Limitaciones y advertencias

- El modelo no genera texto: devuelve probabilidades de decision, por lo que no sirve para tareas generativas.
- El benchmark publicado es sintetico y de solo 10 casos; no debe interpretarse como una medida de calidad general.
- IQ4_XS misclasifico un caso de busqueda de compra en ingles como oferta en el corpus sintetico.
- No se dispone de informacion sobre sesgos, idiomas soportados ni datos de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en produccion.
- La licencia Apache-2.0 permite uso comercial, pero se deben respetar `LICENSE`, `NOTICE` y `MODEL_MANIFEST.json` del repositorio upstream.
- El proyector de vision solo es necesario para peticiones con imagen; las de texto pueden cargar unicamente el GGUF principal.

## Enlaces

- Repositorio GGUF: https://huggingface.co/lrq3000/stealth-sheep-2b-release-GGUF
- Modelo upstream: https://huggingface.co/yabel/stealth-sheep-2b-release
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Unsloth: https://github.com/unslothai/unsloth
