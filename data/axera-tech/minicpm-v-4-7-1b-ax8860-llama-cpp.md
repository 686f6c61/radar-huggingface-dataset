# AXERA-TECH/MiniCPM-V-4.7-1B-AX8860-llama.cpp

## Resumen

MiniCPM-V-4.7-1B-AX8860-llama.cpp es una distribucion empaquetada por AXERA-TECH del modelo multimodal MiniCPM-V-4.7-1B de OpenBMB, preparada para ejecutarse en las placas de desarrollo AX8860 y AX8860P mediante llama.cpp con el backend de optimizacion ggml-axera. El paquete incluye pesos GGUF ya cuantizados (Q4_K_M y Q8_0), los proyectores visuales (mmproj) en dos variantes de compresion, binarios aarch64 estaticamente compilados y scripts de arranque y benchmark.

El modelo base combina un tronco de 1B parametros con atencion lineal hibrida y atencion completa, junto con un codificador visual SigLIP-SO400M de 27 capas con compresion temprana jerarquica y dos modos de compresion de tokens visuales (16x y 4x). Soporta modo estandar y modo thinking, y expone una API compatible con OpenAI para peticiones multimodales imagen-texto.

Su relevancia radica en que demuestra inferencia 100% en NPU sobre hardware de borde, con velocidades de decodificacion de hasta 197 t/s en texto y latencias de codificacion visual de unos 400 ms para imagenes de 448x448, sin necesidad de reconvertir pesos ni compilar en linea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: tronco LLM de 1B con atencion lineal hibrida + atencion completa; codificador visual SigLIP-SO400M (27 capas, FFN 4.304) con compresion temprana jerarquica |
| Parametros totales | 1B (tronco LLM, segun el nombre del modelo base); parametros del codificador visual no disponibles |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (configuracion usada en los benchmarks: `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M (630 MiB) y Q8_0 (1.021 MiB); proyectores visuales en F16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El tronco de lenguaje es un transformer de 1B parametros que combina capas de atencion lineal con capas de atencion completa, una hibridacion orientada a reducir el coste de atencion en contextos largos manteniendo calidad. El codificador visual es SigLIP-SO400M, con 27 capas y anchura de FFN de 4.304, que aplica compresion temprana jerarquica de tokens visuales. El paquete ofrece dos proyectores: `mmproj-model-f16.gguf` con compresion 16x (incorpora un merger de atencion por ventanas 2x2 que reduce los tokens visuales a una cuarta parte) y `mmproj-model-f16-4x.gguf` con compresion 4x, que conserva mas detalle visual.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. Como innovaciones tecnicas destacables, el paquete incluye pesos auxiliares de borrador DSpark (`dspark-MiniCPM-V-4_7-1B-F16.gguf`, 418 MiB) para decodificacion especulativa, y una plantilla de conversacion con modo thinking integrada en los ficheros bajo `thinking/`. La ejecucion se realiza integramente en NPU mediante el backend ggml-axera, con cache de grafos de computo en `AXERA_CACHE_DIR` para cargas posteriores en milisegundos.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline image-text-to-text).
- Razonamiento en modo thinking opcional, activable con `THINKING=1`, que emite el proceso de razonamiento antes de la respuesta.
- Procesamiento visual con dos niveles de detalle: 16x para escenarios con muchas imagenes o contexto ajustado, y 4x para OCR y parseo de documentos.
- Segmentacion automatica de imagenes de alta resolucion mediante LLaVA-UHD (hasta 7 slices en 1344x896).
- Conversacion multi-turno en modo terminal (`run.sh -c`) y mediante API OpenAI compatible.
- Soporte de peticiones multimodales con imagenes en base64 a traves de `/v1/chat/completions`.
- Capacidades multilingues limitadas a ingles y chino.
- No se menciona soporte de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Asistente visual en dispositivo de borde: el modelo se ejecuta 100% en NPU sobre una placa AX8860 con 630 MiB de pesos Q4_K_M, lo que permite desplegar comprension de imagenes en equipos sin GPU dedicada y con latencias de decodificacion de 159-166 t/s.
- OCR y extraccion de datos de documentos: usando el proyector de 4x (`mmproj-model-f16-4x.gguf`) se preserva mayor detalle visual, adecuado para digitalizar facturas, formularios o tickets en un flujo local.
- Inspeccion de calidad en linea de produccion: con 396 ms de codificacion visual para imagenes 448x448 y 18.083 t/s de prefill en 4K tokens, el modelo puede analizar imagenes de camara y emitir descripciones o alertas en tiempo casi real.
- Atencion al cliente multimodal: la API compatible con OpenAI permite integrar el modelo en un backend existente que reciba imagenes de usuarios (capturas, fotos de productos) y responda en conversaciones multi-turno con contexto de 4096 tokens.
- Analisis de imagenes medicas o tecnicas de baja resolucion en entornos aislados: al ejecutarse localmente sin dependencia de nube, encaja en escenarios con requisitos de privacidad donde no se pueden enviar imagenes a servicios externos.
- Prototipado de agentes visuales en robotica o domotica: los scripts `run.sh` y la API HTTP permiten conectar el modelo a un bucle de control que capture imagenes periodicamente y consulte al modelo para tomar decisiones.
- Modo thinking para tareas de razonamiento visual: activando `THINKING=1` se obtiene la traza de razonamiento, util para depurar respuestas o para tareas que requieren varios pasos de inferencia sobre la imagen.

## Benchmarks y rendimiento

Rendimiento de texto puro en AX8860/AX8860P (llama-bench, 3 repeticiones, cache caliente):

| Cuantizacion | Tamano | Nucleos NPU | Prefill 512 (t/s) | Prefill 4096 (t/s) | Decode 128 (t/s) |
|---|---:|---:|---:|---:|---:|
| Q4_K_M | 630 MiB | 1 | 4.614,9 | 6.276,8 | 59,04 |
| Q4_K_M | 630 MiB | 2 | 7.657,6 | 11.901,7 | 141,20 |
| Q4_K_M | 630 MiB | 4 | 9.197,2 | 18.083,3 | 197,24 |
| Q8_0 | 1.021 MiB | 1 | 4.540,1 | 5.603,7 | 56,23 |
| Q8_0 | 1.021 MiB | 2 | 7.054,4 | 10.467,7 | 95,60 |
| Q8_0 | 1.021 MiB | 4 | 8.553,5 | 16.152,0 | 146,92 |

Rendimiento multimodal (ViT + prefill LLM, servicio caliente, contexto 4096):

| Proyector | Nucleos | Resolucion | Slices UHD | Tokens totales | ViT + Prefill | Decode |
|---|---:|---|---:|---:|---:|---:|
| 16x (por defecto) | 4 | 448x448 | 1 | 87 | 396,4 ms | 158,96 t/s |
| 16x | 4 | 896x896 | 5 | 352 | 1.758,4 ms | 160,32 t/s |
| 16x | 4 | 1344x896 | 7 | 490 | 2.452,6 ms | 164,30 t/s |
| 16x | 2 | 448x448 | 1 | 87 | 450,4 ms | 123,39 t/s |
| 4x | 4 | 448x448 | 1 | 279 | 363,3 ms | 162,48 t/s |
| 4x | 4 | 896x896 | 5 | 1.312 | 1.603,7 ms | 165,74 t/s |
| 4x | 4 | 1344x896 | 7 | 1.852 | 2.247,1 ms | 161,43 t/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Plataforma objetivo: placas AX8860 o AX8860P con SDK V0.9.0 o superior y arquitectura aarch64.
- Memoria para pesos: 630 MiB en Q4_K_M y 1.021 MiB en Q8_0; el proyector visual ocupa 1,03 GiB (16x) o 859 MiB (4x); el borrador DSpark opcional anade 418 MiB.
- Ejecucion 100% en NPU, sin particionado a CPU en los benchmarks reportados.
- Escalado de nucleos NPU: texto puro admite 1, 2 o 4 nucleos (`AXERA_CORES`); el codificador visual SigLIP-SO400M requiere 2 o 4 nucleos.
- No se proporcionan datos de VRAM ni compatibilidad con GPU de consumo (RTX 4090, A100, H100); el despliegue descrito es exclusivamente sobre NPU AX8860.
- Opciones de despliegue: llama.cpp con backend ggml-axera, binarios incluidos (`llama-server`, `llama-completion`, `llama-mtmd-cli`, `llama-perplexity`, `llama-bench`) y scripts `run.sh` / `bench.sh`.
- Latencia de decodificacion: 5,07 ms por token en Q4_K_M a 4 nucleos (197,24 t/s).
- Primera ejecucion: compila y cachea grafos de computo en `AXERA_CACHE_DIR`; cargas posteriores en milisegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-1B-AX8860-llama.cpp | 1B (LLM) | 4096 | Apache-2.0 | NPU AX8860/AX8860P | Paquete GGUF con backend ggml-axera, 16x/4x ViT, modo thinking |
| openbmb/MiniCPM-V-4.7-1B (base) | 1B (LLM) | No disponible | Apache-2.0 | Generica (GPU/CPU) | Modelo original; el paquete AXERA es una cuantizacion y adaptacion del mismo |
| openbmb/MiniCPM-V-4.7-1B-gguf | 1B (LLM) | No disponible | Apache-2.0 | llama.cpp generico | Pesos GGUF de referencia que el paquete AXERA reutiliza sin reconversion |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- El paquete esta atado a hardware AX8860/AX8860P y al SDK V0.9.0 o superior; no es portable a GPU de consumo ni a otras NPU sin trabajo adicional.
- La ventana de contexto de 4096 tokens es reducida para conversaciones largas o imagenes de muy alta resolucion con muchos slices (en 4x a 1344x896 se consumen 1.852 tokens solo en vision).
- El modo thinking incrementa el numero de tokens generados y requiere aumentar `max_tokens`; puede agotar el contexto disponible.
- No se han publicado evaluaciones de calidad (benchmarks academicos) en la informacion disponible, por lo que el rendimiento en tareas complejas de razonamiento o codigo no esta verificado.
- Riesgo de alucinacion inherente a modelos de 1B parametros; se recomienda validacion en tareas criticas como OCR o extraccion de datos.
- Los scripts del repositorio deben ejecutarse con `sh` porque los ficheros descargados de Hugging Face no conservan permisos de ejecucion.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base openbmb/MiniCPM-V-4.7-1B.
- El recuento de parametros indicado en el repositorio no esta verificado; no deben inferirse tamanos de pesos o VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AXERA-TECH/MiniCPM-V-4.7-1B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- Pesos GGUF de referencia: openbmb/MiniCPM-V-4.7-1B-gguf (referenciado en la model card, sin URL directa en la informacion disponible)
