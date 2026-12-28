# 1bit-MONSTER/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF-loom

## Resumen

Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 (Q8_0) para AMD Loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-Q8_0.gguf`, un modelo derivado de Qwen3.5-0.8B y fusionado a partir de 16 dominios por el autor 1bit-MONSTER. Lo publica el propio autor bajo el identificador `1bit-MONSTER/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF-loom` y su aportacion no es el entrenamiento de un modelo nuevo, sino la generacion de un paquete ejecutable para el runtime Loom de ROCm sobre GPUs AMD.

El problema que resuelve es la ausencia de rutas de inferencia optimizadas para hardware AMD de gama integrada y de escritorio: el paquete se genera con el flujo `loom-skills` en un AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) y se valida tambien en una Radeon RX 9070 XT (gfx1201). Con 0.8 B de parametros y cuantizacion Q8_0 (833.594.240 bytes, unos 795 MiB), el modelo cabe holgadamente en memoria unificada o en VRAM de gama media, y el autor reporta 211,58 tokens/s de decode en Strix Halo y 462,47 tokens/s en la RX 9070 XT con el motor `loom-serve`.

Es relevante ahora porque muestra un patron de distribucion nuevo: el mismo peso GGUF se publica acompanado de programas especificos por arquitectura de GPU, con mediciones reproducibles de decode, prefill y coincidencia de texto generado frente a una referencia HRX. La longitud de contexto no se declara en la informacion disponible, aunque el barrido de contexto del autor mide throughput hasta 32.768 tokens de prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 (familia Qwen3.5-0.8B); detalles de capas y atencion no disponibles |
| Parametros totales | 0,8 B (segun el nombre del modelo; no se publica desglose por capas) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el autor mide throughput con prompts de hasta 32.768 tokens, sin declarar el maximo soportado) |
| Tipos de cuantizacion | Q8_0 en este paquete; el repositorio de pesos base publica ademas BF16 y Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0, 833.594.240 bytes, SHA256 `1b2f4582b29d443d02b82147ef39d431630125a5dd1aa44adda313ebb9fa891f`) empaquetado como paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es un Qwen3.5 de 0,8 B de parametros sometido a un proceso de fusion de modelos ("Uni-Merge") sobre 16 dominios, segun indica el nombre del checkpoint. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas concretas de la arquitectura; la model card del paquete Loom no describe el entrenamiento porque su alcance es exclusivamente el empaquetado y la evaluacion de rendimiento del motor.

Lo que si se documenta con detalle es la ruta de compilacion: el paquete se genera a partir del GGUF Q8_0 sin modificar mediante el flujo `loom-skills`, con vistas nativas sobre proyecciones fusionadas y activaciones en coma flotante (`ACT_Q8=0`, registrado como `decode.mv.act_q8` en los overrides del generador). La model card menciona soporte de "thinking" opcional, desactivado en las mediciones y en el ejemplo de peticion mediante `chat_template_kwargs: {"enable_thinking": false}`, y de MTP (multi-token prediction), tambien desactivado en todas las pruebas reportadas. No se publica informacion sobre atencion lineal, decodificacion especulativa ni otras optimizaciones internas del transformer.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla compatible con la API `/v1/chat/completions` de `loom-serve`.
- Modo "thinking" opcional, activable o desactivable por peticion mediante `chat_template_kwargs`; en las mediciones del autor se uso desactivado.
- Soporte de MTP (multi-token prediction) presente en el motor, aunque desactivado en todos los resultados publicados.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no verificados; el autor indica explicitamente que en Strix Halo "tool calling remain unverified".
- Razonamiento multi-paso y uso como agente: no disponible como capacidad declarada; no hay evaluaciones publicadas.
- Capacidades de codigo, matematicas y vision: no disponibles en la informacion proporcionada.
- Inferencia concurrente: se demuestra con una prueba de 4 flujos simultaneos que alcanza 814,8 tokens/s agregados en RX 9070 XT.

## Casos de uso

- Asistente conversacional local en equipos con GPU AMD integrada: el paquete se ejecuta con `loom-serve` sobre Strix Halo a 211,58 tokens/s de decode con 8 workers y pool de memoria fijo, lo que permite un chatbot interactivo completamente local sin depender de la nube.
- Servicio de chat de baja latencia en escritorio: en una Radeon RX 9070 XT el decode llega a 462,47 tokens/s y el prefill a 34.696 tokens/s, suficiente para respuestas percibidas como instantaneas en conversaciones de longitud moderada.
- Procesamiento por lotes de prompts largos: el barrido de contexto hasta 32.768 tokens mantiene 314,5 tokens/s de decode y 25.396 tokens/s de prefill, adecuado para resumir o clasificar documentos extensos en local.
- Atencion a multiples usuarios concurrentes en un unico equipo: la prueba de 4 flujos simultaneos con unos 2.000 tokens de prompt por peticion entrega 814,8 tokens/s agregados, un escenario realista para un equipo de desarrollo compartiendo un servidor de inferencia.
- Entorno de pruebas para desarrolladores de kernels y runtimes: el paquete incluye mediciones de coincidencia de continuaciones (393/393 posiciones por ronda frente a HRX en 24 prompts cortos, y 32/32 respuestas en RX 9070 XT), lo que lo convierte en una referencia reproducible para validar cambios en el motor.
- Despliegue en entornos con memoria limitada: al ocupar 795 MiB en Q8_0, el modelo cabe en memoria unificada de portatiles y mini-PC con GPU AMD, permitiendo prototipos y demos sin GPU dedicada.
- Evaluacion de cuantizacion: el autor publica la comparativa BF16 / Q8_0 / Q4_K_M con `llama-perplexity --kl-divergence` sobre 2.040 tokens de WikiText-2, util para decidir el formato de pesos segun la tolerancia a perdida de calidad (98,382 % de mismo top-1 en Q8_0 frente a 87,402 % en Q4_K_M).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos publicados son de rendimiento del motor y de fidelidad de cuantizacion.

Rendimiento del motor en AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151), Q8_0, thinking desactivado, MTP desactivado, mediana de cuatro rondas:

| Backend | Decode (tokens/s) | Prefill proxy (tokens/s) | MTP |
|---|---:|---:|---|
| `loom-serve` directo | 211,58 | 13.229 | off |
| `1bit serve` con override de Loom | 211,02 | 13.136 | off |
| `1bit serve` con HRX | 198,77 | 4.202 | off |

Rendimiento del motor en Radeon RX 9070 XT (gfx1201), mismos pesos y programas, parametros precargados con Loom 0.2.0:

| Backend | Decode (tokens/s) | Prefill proxy (tokens/s) | MTP |
|---|---:|---:|---|
| `loom-serve` directo | 462,47 | 34.696 | off |
| `1bit serve` con override de Loom | 463,83 | 34.558 | off |

Barrido de contexto en RX 9070 XT con `loom-serve` 0.2.0 y `--parameter_mode=preload`:

| Tokens de prompt | Decode (tokens/s) | Prefill proxy (tokens/s) | MTP |
|---:|---:|---:|---|
| 64 | 453,4 | 11.599 | off |
| 1.024 | 444,9 | 38.277 | off |
| 2.048 | 432,4 | 38.243 | off |
| 4.096 | 431,1 | 37.275 | off |
| 8.192 | 406,9 | 34.832 | off |
| 16.384 | 345,0 | 31.008 | off |
| 32.768 | 314,5 | 25.396 | off |

Prueba de concurrencia: 814,8 tokens/s agregados con 4 flujos solapados y unos 2.000 tokens de prompt por peticion, mediana de tres lotes, MTP desactivado.

Fidelidad de cuantizacion frente a la referencia F32 (mismo top-1 con `llama-perplexity --kl-divergence`, 2.040 tokens de WikiText-2, solo CPU):

| Formato | Bytes | Mismo top-1 vs F32 |
|---|---:|---:|
| BF16 | 1.557.664.640 | 99,412 % |
| Q8_0 | 833.594.240 | 98,382 % |
| Q4_K_M | 547.312.512 | 87,402 % |

Fidelidad de texto generado: coincidencia de 393/393 posiciones por ronda en 24 prompts cortos frente a HRX en Strix Halo, y 32/32 respuestas coincidentes en RX 9070 XT. El autor advierte que estas comparaciones usan texto generado y no establecen igualdad de logits.

## Requisitos de hardware

- VRAM o memoria unificada: unos 795 MiB para los pesos en Q8_0 (833.594.240 bytes), mas el pool de memoria del motor; el autor recomienda `--pool_backing=fixed` para reservarlo por adelantado. No se publica el consumo total de memoria.
- GPU recomendadas segun las pruebas del autor: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon RX 9070 XT (gfx1201). El tag `strix-halo` indica que es el objetivo principal.
- GPU de consumo: si, cabe en cualquier GPU con al menos 1 GB de memoria libre; las mediciones publicadas cubren exclusivamente hardware AMD con ROCm, no hay datos de GPU NVIDIA ni de CPU.
- Opciones de despliegue: `loom-serve` de `hrx-loom[hf]==0.3.0` (instalable con pipx) con `--device=amdgpu://`, y `1bit serve` con override de Loom o con HRX como backends alternativos. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete, aunque el GGUF base puede cargarse con herramientas GGUF estandar.
- Latencia y throughput: ver la tabla de benchmarks; en Strix Halo 211,58 tokens/s de decode y 13.229 tokens/s de prefill; en RX 9070 XT 462,47 tokens/s de decode y 34.696 tokens/s de prefill. Las pruebas de Strix Halo usaron 8 workers y `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU).
- Longitud de contexto practica: hay mediciones hasta 32.768 tokens de prompt con 314,5 tokens/s de decode en RX 9070 XT; no hay datos de calidad de respuesta en contexto largo.
- Nota de la model card: el soporte de contexto largo, los flujos concurrentes y el tool calling permanecen sin verificar en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 (Q8_0) para Loom | 0,8 B | no disponible | 211,58 tok/s decode en Strix Halo; 462,47 tok/s en RX 9070 XT; 98,382 % mismo top-1 vs F32 | Apache 2.0 | Hugging Face, paquete Loom |
| Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF (repo base) | 0,8 B | no disponible | Sin datos de motor; publica BF16, Q8_0 y Q4_K_M | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (modelo de origen) | 0,8 B | no disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |
| Backend HRX sobre el mismo checkpoint | 0,8 B | no disponible | 198,77 tok/s decode y 4.202 tok/s prefill en Strix Halo | Apache 2.0 (pesos) | Referencia interna del autor |

La comparativa se limita al propio ecosistema del checkpoint y a la ruta de ejecucion alternativa; no se han aportado datos de benchmarks de calidad que permitan situar el modelo frente a alternativas de 0,8 B de otros fabricantes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una fusion de 16 dominios derivada de Qwen3.5, no hay documentacion sobre la composicion de los datos de fusion.
- Riesgo de alucinacion: no evaluado; no se publican benchmarks de veracidad ni de seguimiento de instrucciones.
- Calidad en contexto largo: el barrido de contexto mide exclusivamente throughput y el autor declara explicitamente que no hay afirmacion sobre la calidad de las respuestas a 32K.
- Tool calling, contexto largo y flujos concurrentes sin verificar en Strix Halo, segun la propia model card.
- Las mediciones de coincidencia de texto se basan en texto generado y no demuestran igualdad de logits frente a la referencia.
- El paquete usa una ruta experimental: el autor menciona un "experimental override" en las pruebas de dispositivo, y la version de Loom difiere entre plataformas (0.3.0 en Strix Halo, 0.2.0 en RX 9070 XT).
- `completion_spin_ns=4294967295` activa espera activa, que consume CPU mientras hay trabajo de GPU en vuelo; es la configuracion usada en las mediciones de rendimiento.
- La cuantizacion Q4_K_M degrada notablemente la fidelidad (87,402 % de mismo top-1 frente a 98,382 % en Q8_0), por lo que conviene evitarla si se necesita consistencia.
- Dependencia de hardware y software: solo hay datos para GPU AMD con ROCm (gfx1151 y gfx1201); no hay cifras para NVIDIA, CPU ni otras arquitecturas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5 tiene su propia licencia que no se detalla en la informacion disponible y conviene verificar antes de produccion.
- Cero descargas y cero likes en el momento de la consulta: el paquete no tiene aun validacion externa por parte de la comunidad.
- El modelo base mide 0,8 B de parametros, por lo que no es apto para tareas de razonamiento complejo o generacion de codigo en produccion sin validacion adicional.

## Enlaces

- Hugging Face (paquete Loom): https://huggingface.co/1bit-MONSTER/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF-loom
- Repositorio de pesos GGUF base: https://huggingface.co/1bit-MONSTER/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF
- Arbol de archivos del GGUF fijado (commit `08cecf3dcc8ec638c22282c8be6f63aa4496e6bc`): https://huggingface.co/1bit-MONSTER/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF/tree/08cecf3dcc8ec638c22282c8be6f63aa4496e6bc
- Repositorio del runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de generacion loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
