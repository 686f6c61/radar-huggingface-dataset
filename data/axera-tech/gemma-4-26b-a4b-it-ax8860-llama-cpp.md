# AXERA-TECH/Gemma-4-26B-A4B-it-AX8860-llama.cpp

## Resumen

Gemma-4-26B-A4B-it-AX8860-llama.cpp es una distribucion cuantizada en GGUF del modelo multimodal google/gemma-4-26B-A4B-it, publicada por AXERA-TECH para ejecutarse en las placas NPU AX8860 y AX8860P mediante llama.cpp con el backend ggml-axera. El modelo base es un MoE multimodal de 25,23 mil millones de parametros totales con aproximadamente 4 mil millones activos, una arquitectura hibrida de 30 capas (25 de atencion de ventana deslizante SWA-1024 y 5 de atencion global completa), 128 expertos con top-8 y un FFN denso paralelo compartido, mas un codificador de vision gemma4v de 27 capas.

El repositorio incluye los pesos Q4_K_M (15,64 GiB), el proyector de vision mmproj en BF16 (1,11 GiB), binarios ARM64 precompilados y scripts de arranque y benchmark, lo que permite desplegar inferencia de texto y de imagen-texto sin compilacion local. Es relevante como referencia practica de inferencia de un modelo MoE multimodal grande sobre aceleracion NPU dedicada, con datos de rendimiento verificados en placa, soporte de 8 vias concurrentes y un vocabulario de 262K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal hibrido (25 capas SWA-1024 + 5 capas de atencion global, 128 expertos top-8 con FFN denso compartido) mas codificador de vision gemma4v de 27 capas |
| Parametros totales | 25.233.142.046 (25,23B) |
| Parametros activos | Aproximadamente 4B (segun model card) |
| Longitud de contexto | 32K configurado en los scripts de servicio (el modelo base dispone de ventana ampliable; valor exacto del modelo base no disponible) |
| Tipos de cuantizacion | Q4_K_M (pesos publicados); el backend AX8860 mapea a NVFP4 de 4 bits; proyector de vision en BF16 |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (texto y mmproj separados), binarios ARM64 en `bin/` |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE multimodal. El tronco de texto tiene 30 capas: 25 usan atencion de ventana deslizante con ventana de 1024 tokens y 5 usan atencion global completa, una combinacion que reduce el coste de atencion en contexto largo manteniendo agregacion de informacion a distancia. Cada capa MoE dispone de 128 expertos con seleccion top-8 y un FFN denso compartido en paralelo, lo que da 25,23B de parametros con aproximadamente 4B activos por token. El vocabulario tiene 262K tokens. El codificador de vision gemma4v consta de 27 capas tipo ViT y se entrega en esta distribucion como proyector mmproj independiente en BF16, con soporte de relaciones de aspecto variables y hasta 1120 tokens de imagen.

En esta distribucion AXERA se ejecuta sobre llama.cpp compilado con ggml-axera, con los pesos Q4_K_M mapeados a NVFP4 de 4 bits en la NPU. En las pruebas de la model card, tanto el prefill como el decode de texto y la codificacion visual del ViT se ejecutan al 100 % en NPU sin retorno a CPU. Los scripts activan attention flash (`-fa 1`) y procesamiento por lotes con `-b 2048 -ub 2048`. Los detalles sobre datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto en modo conversacional, con plantilla de chat aplicada mediante `--jinja`.
- Inferencia multimodal de imagen y texto: descripcion de imagenes, OCR de texto en escena e interpretacion de contenido visual.
- Soporte de OCR de alta resolucion en modo `--image-max-tokens 1120`, con hasta 1120 tokens de imagen por consulta.
- Servicio con hasta 8 vias concurrentes (`-np 8`) sobre un mismo proceso llama-server con contexto de 32K.
- API compatible con OpenAI (`/v1/chat/completions`) y WebUI integrada.
- Razonamiento hibrido MoE con activacion selectiva de expertos para reducir coste por token.
- Capacidad multilingue segun la model card (ingles, chino y multilingue generico).
- Modo de generacion determinista con `temperature 0` que produce salidas identicas entre B=1 y B=8 (8/8 coincidencia byte a byte en la prueba del autor).
- No se documentan en la informacion disponible capacidades de tool calling, function calling ni uso de agentes.

## Casos de uso

- OCR en escena para aplicaciones industriales y de movilidad: el modo `--image-max-tokens 1120` permite leer rotulacion de pequeno tamano en imagenes de camara (en la prueba del autor se leen cadenas como "M151 SEVILLA", "EMT MADRID" o "cero emisiones"), adecuado para logistica, control de flotas o lectura de matricula y carteleria.
- Atencion al cliente multimodal con varias sesiones: un servidor llama-server con `-np 8` y 32K de contexto atiende ocho conversaciones simultaneas con un throughput agregado de 132,2 tok/s, util para atender tickets con capturas o fotos adjuntas.
- Asistencia documental en placa: extraccion de texto y resumen de imagenes de documentos capturadas por movil o camara, con coste energetico contenido al ejecutarse integramente en NPU.
- Aplicaciones de borde sin GPU: validacion y moderacion de contenido audiovisual en tiempo casi real en dispositivos AX8860/AX8860P, con 1,13 s de codificacion ViT y 8,24 s de TTFT en modo 280 tokens.
- Prototipado y evaluacion de modelos MoE en NPU: los scripts `run.sh` y `bench.sh` y los binarios de `llama-perplexity` y `llama-bench` permiten medir perplejidad y rendimiento de forma reproducible antes de llevar un modelo a produccion.
- Bot de analisis de imagenes en kioscos o terminales interactivos: el binario `llama-mtmd-cli` y la API local permiten resolver consultas sobre una imagen en un solo paso en un dispositivo sin conexion a nube.

## Benchmarks y rendimiento

Datos proporcionados por el autor en AX8860P (48 GiB de memoria CMM, 4 nucleos NPU, build `2c833225c`, `llama-bench -ngl 99 -fa 1 -b 2048 -ub 2048 -r 3`):

| Metrica | Valor | Memoria CMM pico | Notas |
|---|---:|---:|---|
| pp512 | 1.902,63 ± 115,53 tok/s | 20,75 GiB | Prefill 512 tokens con NVFP4 de 4 bits |
| pp2048 | 3.184,78 ± 152,97 tok/s | 20,75 GiB | 100 % NPU, sin retorno a CPU |
| tg128 | 64,02 ± 0,05 tok/s | 20,75 GiB | 15,25 ms/token de generacion |

Concurrencia en llama-server (`-np 8 -c 32768 -b 2048 -ub 2048 --jinja`):

| Concurrencia | Throughput agregado (agg_timing) | Wall decode | Media por via | Estado |
|---|---:|---:|---:|---|
| B = 1 | 51,8 tok/s | 52,6 tok/s | 51,8 tok/s | PASS |
| B = 2 | 70,6 tok/s | 71,7 tok/s | 35,3 tok/s | PASS |
| B = 4 | 101,2 tok/s | 102,8 tok/s | 25,3 tok/s | PASS |
| B = 8 | 132,2 tok/s | 134,3 tok/s | 16,5 tok/s | PASS (8/8 coincidencia con B=1) |

Prefill concurrente:

| Escenario | Throughput wall | Throughput timings | Tiempo total |
|---|---:|---:|---:|
| 1 x 512 tokens | 1.256,7 tok/s | 1.312,8 tok/s | 407 ms |
| 4 x 512 tokens | 2.689,4 tok/s | 2.771,9 tok/s | 761 ms |
| 8 x 512 tokens | 2.770,2 tok/s | no disponible | 1.479 ms |
| 4 x 732 tokens | 1.864,4 tok/s | 1.895,5 tok/s | 1.570 ms |

Rendimiento multimodal con `mmproj-gemma-4-26B-A4B-it-bf16.gguf` sobre `bus.jpg`:

| Configuracion | Tokens de imagen / prompt total | Codificacion ViT | TTFT en caliente | Decode posterior | Memoria CMM pico |
|---|---:|---:|---:|---:|---:|
| `--image-max-tokens 280` | 266 / 296 tok | 1,13 s | 8,24 s | 51,4-51,9 tok/s | 21,75 GiB |
| `--image-max-tokens 1120` | 391 / 421 tok | 2,68 s | 13,38 s | 51,1-51,2 tok/s | 22,36 GiB |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks academicos para este modelo o su base.

## Requisitos de hardware

- Tarjeta objetivo: placa AX8860 o AX8860P de AXERA con 32 GiB o 48 GiB de memoria CMM (se recomienda 48 GiB, que deja unos 20 GiB libres durante el servicio de 8 vias).
- Almacenamiento: aproximadamente 16,9 GiB entre modelo principal, proyector de vision y binarios.
- Memoria peak observada: 20,75 GiB en texto de una sola via; 28,28 GiB en el servicio de 8 vias; 21,75 a 22,36 GiB en modo multimodal.
- No existe una ruta de ejecucion documentada en GPU de consumo (RTX 4090, etc.); el repositorio solo publica binarios ARM64 para AX8860/AX8860P.
- Despliegue: llama.cpp con backend ggml-axera. Los binarios incluidos en `bin/` son `llama-server`, `llama-cli`, `llama-completion`, `llama-mtmd-cli`, `llama-bench` y `llama-perplexity`. No se documentan soportes de Ollama, vLLM ni TGI para esta distribucion.
- Latencia y throughput: 15,25 ms por token en generacion de texto, 407 ms de prefill para 512 tokens y 132,2 tok/s agregados con 8 vias concurrentes.
- Dependencias de sistema: solo bibliotecas estandar de la placa en `/soc/lib`; los scripts configuran `LD_LIBRARY_PATH`. Los scripts deben lanzarse con `sh` porque no traen permiso de ejecucion.
- La parada debe hacerse con SIGINT (Ctrl+C) para liberar los recursos de NPU y la memoria CMM.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Modalidad | Licencia | Plataforma documentada |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-it-AX8860-llama.cpp (esta distribucion) | 25,23B / ~4B | 32K configurado en los scripts; ventana del modelo base no disponible | Texto + imagen | Apache 2.0 | NPU AX8860 / AX8860P via llama.cpp |
| google/gemma-4-26B-A4B-it | 25,23B / ~4B | No disponible | Texto + imagen | Apache 2.0 | GPU/TPU via frameworks estandar |
| Alternativas MoE de escala similar | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

La unica comparativa directa con datos es con el modelo base, del que esta distribucion hereda arquitectura, pesos cuantizados y licencia; no se dispone de datos de benchmark de terceros para comparar.

## Limitaciones y advertencias

- Los benchmarks disponibles corresponden a una placa concreta (AX8860P, 48 GiB CMM, 4 nucleos NPU) y a una unica build de llama.cpp; los datos no son extrapolables a otras configuraciones.
- Restriccion hardware fuerte: la distribucion solo esta probada en AX8860 y AX8860P. No se documenta soporte en GPU, CPU de uso general ni en placas con menos memora que el pico observado (20,75 GiB en texto, 28,28 GiB con 8 vias).
- La cuantizacion Q4_K_M introduce perdida de precision frente al modelo base en BF16; no se publica evaluacion de perplejidad ni comparativa de calidad frente a los pesos originales.
- El modo OCR de alta resolucion (1120 tokens de imagen) cuadruplica el tiempo de codificacion visual (2,68 s frente a 1,13 s) y eleva el TTFT a 13,38 s.
- Riesgo de alucinacion y sesgos inherentes al modelo base no documentados en la model card; no se han publicado evaluaciones de sesgo ni de seguridad para esta distribucion.
- Las capacidades de tool calling, agentes y razonamiento multi paso no estan documentadas en la informacion disponible.
- La licencia indicada en los metadatos es Apache 2.0, pero la model card remite a la licencia de Gemma 4 de Google; conviene revisar ambos textos antes de un uso comercial.
- Los scripts descargados de Hugging Face no tienen permiso de ejecucion; deben lanzarse mediante `sh` y la parada del servidor debe realizarse con SIGINT para evitar dejar memoria CMM o NPU ocupada.
- La model card esta redactada integramente en chino, lo que reduce la accesibilidad de la documentacion para equipos no sinohablantes.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/Gemma-4-26B-A4B-it-AX8860-llama.cpp
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio llama.cpp (referencia del backend usado): no se incluye enlace en la informacion proporcionada.
