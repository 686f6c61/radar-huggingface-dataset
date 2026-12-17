# jashansinghTT/dinov3-vitb16-qb2-metal

## Resumen

DINOv3 ViT-B/16 es un codificador de imagenes basado en Vision Transformer desarrollado por Meta AI, empaquetado aqui por el usuario jashansinghTT para su ejecucion sobre un unico chip Tenstorrent Blackhole mediante la pila TTNN. El bundle sirve el modelo como API HTTP compatible con el endpoint de embeddings de OpenAI, permitiendo extraer representaciones vectoriales de imagenes en hardware de aceleracion especifico. El modelo subyacente tiene 12 bloques, anchura 768, 12 cabezas de atencion, MLP con activacion GELU, 4 tokens de registro y RoPE 2D axial, y corresponde a la variante base (B/16) de la familia DINOv3 de Meta.

La relevancia de este paquete reside en que demuestra la portabilidad de un modelo de vision de Meta a hardware no-GPU (Blackhole de Tenstorrent) con fidelidad numerica verificada frente a la referencia en fp32 de timm: cosine >= 0.999 en CLS, PCC >= 0.9998 en tokens de patch y coincidencia top-5 en kNN del 100% sobre 16 imagenes de prueba. El rendimiento medido en dispositivo alcanza 1066 img/s a 224 px con batch 8, frente a 18 img/s de la referencia CPU en el mismo host.

El bundle no contiene los pesos: apunta a la copia sin gating de timm (`timm/vit_base_patch16_dinov3.lvd1689m`, revision `c6a5fb7d12bbd3cf3b0079253141c3332aaed7da`), que se descargan en el primer arranque (0.34 GB en safetensors fp32). El codigo del bundle es Apache-2.0; los pesos estan sujetos a la DINOv3 License de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), 12 bloques, anchura 768, 12 cabezas, MLP GELU, 4 register tokens, RoPE 2D axial |
| Parametros totales | no disponible (variante B/16 de DINOv3; ~86M tipico en ViT-B, no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada por defecto 224 px, 512 px validado para variante L) |
| Tipos de cuantizacion | no disponible como cuantizacion de pesos; el bundle usa precisiones de computo: `accurate` (bf16 weights, HiFi4 attention, HiFi3 MLP, fp32 residual) y `fast` (bfp8 weights, HiFi2, bf16 residual) |
| Idiomas soportados | no disponible (modelo de imagenes, sin entrada de texto; el endpoint rechaza texto con HTTP 400) |
| Licencia | Pesos: DINOv3 License (Meta). Codigo del bundle: Apache-2.0 |
| Formato de pesos | safetensors fp32 (0.34 GB), descargados desde timm en el primer arranque |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer estandar de la familia DINOv3 con parche de 16x16, 12 bloques transformer, dimension oculta 768 y 12 cabezas de atencion. Incorpora 4 tokens de registro (register tokens) y RoPE 2D axial para codificar posiciones espaciales, ademas de LayerScale plegado en los pesos y GELU fusionado de forma exacta en la implementacion TTNN. La atencion se implementa con matmuls HiFi4 y el MLP con HiFi3 en modo `accurate`; el flujo residual se mantiene en fp32 porque DINOv3 presenta un valor atipico de ~1.6e5 en uno de los tokens de registro que requiere rango extendido.

El entrenamiento del modelo original es el de DINOv3 de Meta (auto-supervisado a gran escala sobre datos de imagen); la model card del bundle no detalla el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO, por lo que esos datos no estan disponibles en la informacion proporcionada. La innovacion tecnica del bundle es la implementacion config-driven en TTNN que cubre toda la suite DINOv3 y sirve la variante B mediante un servidor HTTP con API estilo OpenAI, con micro-batching de peticiones concurrentes y trazado (trace) del grafo para reducir overhead.

## Capacidades

- Extraccion de embeddings de imagen: pooling configurable (`pooled` por defecto usando el token CLS tras la normalizacion final, `cls`, `mean` de tokens de patch, o `patch` devolviendo un vector por parche).
- Normalizacion opcional de los vectores de salida (`normalize: true`).
- API HTTP compatible con el formato de `/v1/embeddings` de OpenAI, con entrada como data URL, base64 o URL http(s).
- Micro-batching automatico de imagenes de peticiones concurrentes.
- Endpoints de salud (`/health`) y listado de modelos (`/v1/models`).
- No soporta entrada de texto: el endpoint devuelve HTTP 400 ante texto.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.
- Modos de precision `accurate` y `fast` seleccionables por variable de entorno.

## Casos de uso

- Busqueda de imagenes por similitud visual: el modelo genera embeddings normalizados que se indexan en una base vectorial; la similitud coseno entre vectores recupera imagenes visualmente cercanas. Adecuado por la fidelidad del embedding (cosine >= 0.999 frente a la referencia) y el throughput de 456-675 img/s via HTTP.
- Clasificacion por kNN sobre embeddings: usando el pooling `pooled` o `mean`, se construye un indice de vecinos mas cercanos para clasificar imagenes nuevas sin reentrenamiento. El gate de kNN top-5 (16/16) respalda esta aplicacion.
- Deduplicacion y deteccion de near-duplicates en catalogos de imagen: los embeddings de patch o pooled permiten detectar imagenes casi identicas en grandes volumenes; el rendimiento de dispositivo (1066 img/s) hace viable procesar lotes masivos.
- Sistemas de recomendacion visual: los vectores de imagen alimentan modelos de ranking o filtrado colaborativo multimodal; la API OpenAI-style facilita la integracion con infraestructura existente.
- Segmentacion y analisis por region: el pooling `patch` devuelve un vector por parche, util para tareas densas como agrupamiento de regiones o correspondencia de puntos entre imagenes.
- Procesamiento en el borde (edge) con acelerador Tenstorrent: despliegue en un unico Blackhole (QuietBox 2 o p150) sin GPU, con SFPI >= 8.4.0, para pipelines de vision en entornos con restricciones de hardware.
- Extraccion de caracteristicas para modelos downstream: los embeddings sirven como entrada congelada para clasificadores lineales, detectores o modelos de captioning.

## Benchmarks y rendimiento

Precision frente a la referencia timm `vit_base_patch16_dinov3` en fp32 sobre CPU (16 fotos reales):

| Resolucion | Batch | Precision | CLS cos min | Patch PCC min | Mean cos min | kNN top-5 | Gates |
|---|---|---|---|---|---|---|---|
| 224 | 8 | accurate (MLP HiFi3) | 0.99978 | 0.9998 | 0.99993 | 16/16 | pass |

Throughput medido en un chip:

| Escenario | img/s |
|---|---|
| Dispositivo, 224 px, batch 8, accurate (activaciones en L1) | 1066.2 |
| HTTP, 224 px, accurate, peticiones de 32 imagenes, una a una | 456.5 |
| HTTP, 224 px, accurate, peticiones de 32 imagenes, 4 en vuelo | 674.9 |
| HTTP, 224 px, accurate, 32 peticiones concurrentes de 1 imagen | 668.5 |
| Referencia CPU fp32 (timm, 8 hilos en este host), 224 px | 18.08 |

En modo `fast` (bfp8 weights, HiFi2, residual bf16) la cosine de CLS es ~0.999 pero el gate de kNN baja a 13/16 en la variante L, con ~1.15x de throughput adicional.

## Requisitos de hardware

- Un chip Tenstorrent Blackhole (validado en un chip de un QuietBox 2; un p150 usa el mismo chip).
- SFPI >= 8.4.0 en el host (`/opt/tenstorrent/sfpi`); un QuietBox 2 de fabrica trae 7.83.0 y requiere instalar SFPI 8.4.0 o apuntar `TT_MODEL_SFPI_DIR` a un arbol 8.4.0.
- No requiere GPU; no cabe en GPU consumer porque el modelo se ejecuta exclusivamente sobre TTNN/Blackhole.
- Despliegue: `tt serve jashansinghTT/dinov3-vitb16-qb2-metal` o `tt-model serve`, con servidor HTTP en el puerto 8000; instalacion via `install.sh` con uv, ttnn==0.84.0 y constraints.txt.
- Red en el primer arranque para descargar los pesos (0.34 GB, fp32 safetensors), salvo que `HF_HOME` ya los contenga.
- Variables de entorno relevantes: `TT_VISIBLE_DEVICES`, `DINOV3_VARIANT`, `DINOV3_RES` (224 por defecto; 512 validado para L), `DINOV3_PRECISION`, `DINOV3_BATCH_BUCKETS` (1, 8 para esta variante a 224 px), `DINOV3_L1`, `DINOV3_SHARDED_BUCKETS`, `DINOV3_BATCH_WAIT_MS` (5), `DINOV3_TRACE` (1), `DINOV3_DECODE_THREADS` (8).
- Throughput y latencia estimados segun la tabla de rendimiento anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv3 ViT-B/16 (este bundle, Tenstorrent) | ~86M (no confirmado) | 224 px (512 validado en L) | 1066 img/s en dispositivo; cosine >= 0.999 vs timm fp32 | DINOv3 License (pesos), Apache-2.0 (codigo) | Hugging Face, requiere Blackhole + SFPI 8.4.0 |
| DINOv3 ViT-B/16 en timm (`vit_base_patch16_dinov3.lvd1689m`) | ~86M | 224 px | 18 img/s en CPU fp32 (referencia de este host) | DINOv3 License | timm, sin gating |
| DINOv2 ViT-B/14 | ~86M | 224 px | no disponible en esta informacion | Apache-2.0 (DINOv2) | timm, Hugging Face |

La comparativa detallada con otros modelos de la misma categoria (por ejemplo CLIP o SigLIP) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es exclusivamente de imagenes: cualquier entrada de texto devuelve HTTP 400.
- Requiere hardware Tenstorrent Blackhole y SFPI >= 8.4.0; no es desplegable en GPU convencional ni en CPU sin reimplementacion.
- La licencia DINOv3 de Meta impone restricciones de uso comercial que deben revisarse antes de produccion; el uso de los pesos implica aceptar dicha licencia.
- Los pesos no se incluyen en el bundle y se descargan en el primer arranque desde timm, lo que exige conectividad de red o una cache `HF_HOME` previa.
- El modo `fast` reduce la fidelidad del gate de kNN (13/16 en variante L), por lo que no es recomendable para tareas sensibles a la recuperacion por similitud.
- El valor atipico de ~1.6e5 en un token de registro obliga a mantener el flujo residual en fp32; reducir precision puede degradar la exactitud.
- El bundle esta en estado inicial (0 descargas, 0 likes) y la fecha de creacion es 2026-12-16; conviene validar el mantenimiento y la compatibilidad con versiones futuras de ttnn.
- La precision reportada se valida sobre 16 imagenes; el comportamiento en dominios muy distintos (medicas, satelite, baja luz) no esta documentado.
- No se dispone de datos sobre sesgos del modelo original DINOv3 en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/jashansinghTT/dinov3-vitb16-qb2-metal
- Modelo base en timm: https://huggingface.co/timm/vit_base_patch16_dinov3.lvd1689m
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
- Repositorio tt-metal (referencia de codigo): no disponible como URL en la informacion proporcionada
- Paper o blog de DINOv3: no disponible en la informacion proporcionada
