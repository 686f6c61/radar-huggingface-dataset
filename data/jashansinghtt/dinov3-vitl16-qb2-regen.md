# jashansinghTT/dinov3-vitl16-qb2-regen

## Resumen

`dinov3-vitl16-qb2-regen` es un paquete de despliegue, no un modelo nuevo: distribuye un motor en C++20 con firmware BRISC/TRISC embebido que ejecuta el modelo de visión DINOv3 ViT-L/16 de Meta (checkpoint de timm `vit_large_patch16_dinov3.lvd1689m`) sobre una única chip Tenstorrent Blackhole de un QuietBox 2, y expone extracción de embeddings de imagen por HTTP. Lo publica el usuario `jashansinghTT` y deriva del vision tower de `moconnor/qwen3.8-27b-qb2-regen`.

El objetivo es servir embeddings de imagen sin Python, PyTorch, TT-Metal, SFPI ni Docker en tiempo de ejecución: el binario carga el checkpoint de timm, lo convierte en memoria y atiende un endpoint compatible con la forma de OpenAI (`/v1/embeddings`). Es relevante porque demuestra inferencia de un ViT grande en hardware Tenstorrent con un stack mínimo y reproducible, y publica cifras de rendimiento y de paridad numérica frente a timm en FP32.

El repositorio no contiene pesos (tamaño 0,0 GB): el script de arranque descarga el checkpoint fijado a una revisión concreta de Hugging Face en el primer uso. El modelo base es un ViT-L/16 con 24 capas y dimensión de embedding de 1024, según se deduce del ejemplo de la API que devuelve vectores de longitud 1024.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) DINOv3, patch size 16, 24 capas, dimensión de embedding 1024 (ViT-L/16) |
| Parametros totales | no disponible (no se indica el recuento explícito; corresponde a la variante L de DINOv3) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no aplica (modelo de imagen); resolución configurable vía `DINOV3_RES`, por defecto 224 px, múltiplos de 16 hasta 992 px |
| Tipos de cuantizacion | no disponible; el motor usa pesos BF16, matmuls HiFi4, flujo residual FP32 y salidas FP32 en las matmuls que alimentan el residual |
| Idiomas soportados | no disponible (modelo de imagen, sin entrada de texto: las peticiones de texto devuelven 400) |
| Licencia | pesos: DINOv3 License (Meta); código del motor: Apache-2.0; `stb_image.h` dominio público / MIT |
| Formato de pesos | safetensors de timm (`model.safetensors`, revisión `30c1109559f65dea34316b0d4842d35c5771fe11`), convertido en memoria al cargar; el repo no incluye pesos |

## Arquitectura y entrenamiento

El modelo subyacente es DINOv3 ViT-L/16 de Meta, un transformer de visión con parches de 16x16 y representación de 1024 dimensiones, entrenado con el objetivo de auto-supervisión DINOv3 (no se detallan en la información disponible el número de tokens, la composición del dataset ni si hubo etapas de ajuste posteriores). El checkpoint concreto es el de timm `vit_large_patch16_dinov3.lvd1689m`, que se usa como referencia de paridad numérica.

La aportación técnica del paquete está en el motor: un binario C++20 autocontenido con firmware Blackhole BRISC/TRISC embebido, que implementa en la chip los kernels SFPU y RISC-V (embedding, LayerNorm con residual fusionado, RoPE y GELU) con coincidencia bit a bit frente a un modelo host de la ISA, y comprueba las matmuls y la atención (Matrix Unit) contra timm mediante puertas de precisión. El preprocesado replica la transformación de evaluación de timm: decodificación con `stb_image`, redimensionado bicúbico al lado corto según el algoritmo de Pillow, recorte central y normalización con media y desviación de ImageNet. El servidor agrupa en un mismo lote las imágenes de todas las peticiones en espera, con `DINOV3_MAX_BATCH` (32 por defecto) como tamaño máximo de lote en dispositivo.

## Capacidades

- Extracción de características de imagen: devuelve embeddings de 1024 dimensiones con cuatro modos de pooling (`pooled`, equivalente a CLS tras la normalización final y al `pooler_output` de HF; `cls`; `mean` sobre tokens de parche; y `patch`, un vector por parche).
- Normalización opcional de los embeddings (`normalize: true`).
- API HTTP compatible con la forma de `/v1/embeddings` de OpenAI, más `/health` y `/v1/models`.
- Entrada de imágenes como data URL, base64 o URL http(s) (esta última se descarga con `curl`).
- Procesamiento por lotes de peticiones concurrentes en una sola ejecución en dispositivo.
- Soporte de resolución variable: 224 px por defecto, cualquier múltiplo de 16 hasta 992 px.
- No soporta entrada de texto (devuelve 400) ni tareas generativas: es exclusivamente un modelo de extracción de características.
- El mismo binario puede ejecutar las variantes S, S+, B y H+ de DINOv3 desde sus checkpoints de timm; la variante 7B (head_dim 128) no está soportada.

## Casos de uso

- Búsqueda y recuperación de imágenes por similitud: indexar un catálogo con embeddings normalizados (`normalize: true`, pooling `cls` o `pooled`) y consultar por vecino más cercano; el modelo es adecuado porque DINOv3 produce representaciones semánticas densas y el motor entrega 185,8 img/s por HTTP con 8 clientes.
- Deduplicación y agrupamiento de imágenes a escala: procesar lotes de hasta 32 imágenes por ejecución en dispositivo (265 img/s a 224 px) para calcular similitudes coseno y detectar duplicados o clusters en pipelines de curación de datos.
- Clasificación y recuperación con k-NN sin reentrenamiento: usar los embeddings como entrada de un clasificador k-NN; la model card reporta que la puerta de k-NN pasa con 15/16 imágenes a 224 px, lo que indica que los vecinos top-5 coinciden con la referencia de timm.
- Segmentación y tareas densas a nivel de parche: con `pooling: "patch"` se obtiene un vector por parche, útil como entrada de cabezas ligeras de segmentación o detección sobre las características congeladas.
- Servicio de embeddings en el borde o en entornos sin Python: el motor no requiere Python, PyTorch, TT-Metal ni Docker en tiempo de ejecución, lo que simplifica el despliegue en un QuietBox 2 con una sola chip Blackhole.
- Preprocesado de pipelines multimodales: generar embeddings de imagen para alimentar un modelo de visión-lenguaje o un sistema de recuperación multimodal, con la ventaja de que el paquete deriva del vision tower de un modelo QB2 ya existente.
- Evaluación comparativa de hardware: usar las cifras publicadas (265 img/s en dispositivo frente a 5,0 img/s de timm en CPU de 16 núcleos a 224 px) como referencia para dimensionar cargas de trabajo de visión en aceleradores Tenstorrent.

## Benchmarks y rendimiento

Rendimiento en la chip 3 de un QuietBox 2 (p300c, firmware 19.15.0.0):

| Medida | 224 px | 512 px |
|---|---|---|
| Throughput en dispositivo (224: lote 64; 512: lote 8) | 265,0 img/s (247 con lote 32) | 42,5 img/s |
| Extremo a extremo en el motor (píxeles preprocesados a tokens) | 225 img/s (215 con lote 32) | 38,0 img/s |
| A través del servidor HTTP (decodificación JPEG propia), 8 clientes x 4 imágenes por petición | 185,8 img/s (la carga del host varía) | no medido |
| timm en CPU FP32 en el mismo host (16 núcleos) | 5,0 img/s | 0,67 img/s |
| Techo teórico (HiFi4 a 1350 MHz) / fracción alcanzada | 1320 img/s / 20,1 % | 228 img/s / 18,6 % |

Precisión frente a timm FP32 en 16 imágenes de validación de ImageNet:

| Puerta | 224 px | 512 px |
|---|---|---|
| PCC de CLS >= 0,998 (mínimo sobre imágenes) | 0,99986 | 0,99983 |
| PCC de tokens de parche >= 0,99 | 0,99788 | 0,99985 |
| Vecinos top-5 idénticos en >= 15/16 imágenes | 15/16 | 16/16 |

Rendimiento de otras variantes del mismo binario (img/s en dispositivo, 224 px con lote 32; 512 px con lote 4 para S y S+, lote 8 para B y H+): S 1376, S+ 1263, B 699, H+ 127 a 224 px; S 207, S+ 190, B 120 y H+ 23,2 a 512 px.

## Requisitos de hardware

- Hardware objetivo: una única chip Tenstorrent Blackhole de un QuietBox 2 (probado en la chip 3, p300c, firmware 19.15.0.0). El motor abre exactamente una chip: la primera de `TT_VISIBLE_DEVICES` o `TT_LAB_DEVICES`, o la chip 0 si no se define ninguna.
- VRAM: no disponible (no hay cifras de memoria; el modelo corre sobre la memoria de la chip Blackhole, no sobre GPU convencional).
- GPU: no aplica; no se documenta ejecución en GPU NVIDIA o AMD. Como referencia de CPU, timm FP32 en 16 núcleos rinde 5,0 img/s a 224 px.
- No cabe en GPU de consumo: el paquete depende de firmware y kernels específicos de Tenstorrent.
- Despliegue: `tt serve jashansinghTT/dinov3-vitl16-qb2-regen` o `tt-model serve ... --port 8000`; instalación previa con `tt-model pull` (ejecuta `install.sh` con comprobación de sumas de control y del cargador embebido). No se usan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 265 img/s en dispositivo y 185,8 img/s por HTTP a 224 px; 42,5 img/s en dispositivo y 38,0 img/s extremo a extremo a 512 px. No se publican latencias por petición individual.
- El servidor decodifica imágenes en un único hilo: la decodificación se solapa con la ejecución en dispositivo, pero no con otras decodificaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolución | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinov3-vitl16-qb2-regen (este paquete) | ViT-L/16, embedding 1024 | 224 px por defecto, hasta 992 px | 265 img/s en chip Blackhole; PCC de CLS 0,99986 frente a timm | DINOv3 License (pesos) + Apache-2.0 (código) | Repo de 0,0 GB; descarga el checkpoint de timm en el primer uso |
| timm/vit_large_patch16_dinov3.lvd1689m | ViT-L/16, embedding 1024 | Resolución configurable en timm | 5,0 img/s en CPU de 16 núcleos a 224 px (referencia de paridad) | DINOv3 License | Pesos safetensors en Hugging Face |
| DINOv3 ViT-S/S+/B/H+ (mismo binario) | Variantes menores y mayores de ViT DINOv3 | 224 y 512 px probados | 1376 / 1263 / 699 / 127 img/s a 224 px en la misma chip | DINOv3 License | Checkpoints de timm; soportadas por el mismo binario |
| DINOv3 7B | ViT 7B (head_dim 128) | no disponible | no soportado por este motor | DINOv3 License | No ejecutable con este paquete |

## Limitaciones y advertencias

- El repositorio no incluye pesos: la primera ejecución descarga `model.safetensors` de timm desde Hugging Face; sin red o sin aceptar la DINOv3 License el despliegue no funciona.
- La licencia de los pesos es la DINOv3 License de Meta, no Apache-2.0; el uso comercial está sujeto a los términos de Meta, que deben revisarse antes de producción.
- La variante 7B (head_dim 128) no está soportada por el motor.
- La fracción del techo teórico alcanzada es de en torno al 20 % (20,1 % a 224 px, 18,6 % a 512 px): el autor lo describe como un primer mundo correcto, no optimizado.
- Los kernels SFPU y RISC-V coinciden bit a bit con el modelo host de la ISA, pero las matmuls y la atención del Matrix Unit solo se validan mediante las puertas de precisión frente a timm, no bit a bit.
- La puerta de k-NN a 224 px pasa con un solo fallo (15/16, el mínimo exigido): los márgenes coseno entre el quinto y el sexto vecino son de 3e-4 a 5e-4, por lo que empates cercanos deciden el resultado.
- La decodificación JPEG propia (`stb_image`, no libjpeg como en PIL) introduce diferencias de hasta 2-3 niveles de 8 bits frente al preprocesado de referencia; extremo a extremo a 224 px esto provoca un fallo adicional en la puerta de k-NN (14/16) y un PCC de CLS de 0,99980.
- El servidor decodifica en un solo hilo, lo que limita el rendimiento con muchas peticiones concurrentes de imágenes grandes.
- El modelo es solo de imagen: cualquier entrada de texto devuelve 400. No hay datos sobre sesgos, idiomas ni riesgo de alucinación porque no genera texto.
- Las cifras de rendimiento se midieron en una configuración concreta (chip 3 de un QuietBox 2, p300c, firmware 19.15.0.0) y con carga variable del host en el caso HTTP.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jashansinghTT/dinov3-vitl16-qb2-regen
- Modelo base en timm: https://huggingface.co/timm/vit_large_patch16_dinov3.lvd1689m
- Código fuente del motor (incluido en el repo): `extra_code/dinov3_regen/` (licencia Apache-2.0, con `LICENSE` y `NOTICE`)
- Repositorio de origen del que deriva el vision tower: `moconnor/qwen3.8-27b-qb2-regen` (no se proporciona URL en la información disponible)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
