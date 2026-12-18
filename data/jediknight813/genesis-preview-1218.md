# jediknight813/Genesis-Preview-1218

## Resumen

Genesis-Preview-1218 es un modelo de generacion de video texto-a-video (text-to-video) de codigo abierto desarrollado por el usuario jediknight813 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un diffusion transformer compacto de 116,7 millones de parametros que opera directamente en espacio de pixeles (pixel-space), sin VAE, generando video RGBD (RGB mas canal de profundidad) a 256x192 pixeles, 4:3 y 8 fps en bloques causales de 4 fotogramas.

El modelo destaca por su eficiencia: los pesos en BF16 ocupan solo 233 MB por checkpoint, lo que permite inferencia en GPU de consumo. Emplea flow matching con un backbone DiT en forma de reloj de arena (hourglass), atencion causal por bloques con FlexAttention, alineacion de representaciones mediante REPA con DINOv2 y un codificador de texto Gemma-4-E2B-it. Se distribuye con dos checkpoints: uno destilado a 4-6 pasos Euler para generacion casi en tiempo real y otro con Self-Forcing a 30 pasos para estabilidad temporal extendida.

Es relevante ahora porque demuestra que es posible generar video de forma causal y en espacio de pixeles con un presupuesto de parametros muy reducido, lo que abre la puerta a prototipado y despliegue en hardware modesto, aunque con un dominio de entrenamiento acotado a escenas naturales de exterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) en espacio de pixeles con forma de reloj de arena y atencion causal por bloques (FlexAttention) |
| Parametros totales | 116,70 M (parametros activos de inferencia) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (generacion por chunks causales de 4 fotogramas; el ejemplo usa 8 chunks, es decir, 32 fotogramas a 8 fps) |
| Tipos de cuantizacion | BF16 (unico formato publicado; no se documentan cuantizaciones GGUF, INT8 ni FP8) |
| Idiomas soportados | No disponible (el prompt de texto se procesa con Gemma-4-E2B-it, pero no se declaran idiomas soportados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 EMA, sin pickle; 233 MB por checkpoint) |

## Arquitectura y entrenamiento

El backbone es un Hourglass Pixel-Space DiT compuesto por un bloque fino de ventana 8x8 (512 dimensiones), seguido de 10 bloques globales causales por bloques de 16x16 con FlexAttention (768 dimensiones, 12 cabezas, RoPE 3D, QK-Norm y 2 registros por chunk), dos bloques finos de ventana desplazada 8x8 y una cabeza PixelPolishHead de 32 canales. La salida es RGBD puro en espacio de pixeles, sin VAE, con chunks causales de 4 fotogramas. La alineacion de representaciones se realiza con REPA sobre la capa 4 de facebook/dinov2-with-registers-base a resolucion 12x16. El codificador de texto es google/gemma-4-E2B-it (capa oculta -2, 1536 dimensiones, 128 tokens).

El pipeline de entrenamiento consta de cinco fases: Diffusion Forcing en espacio de pixeles con prefijos multiples enmascarados (40.000 pasos), SFT perceptual y de bordes para T2V, DiffusionNFT con CFG emparejado, Connected Self-Forcing y, finalmente, destilacion a 4 pasos con Causal-rCM mas PDMD. El dataset de entrenamiento es Ami1ne/Bora, con aproximadamente 9.000 clips de escenas naturales de exterior a 256x192 y 8 fps. No se documenta el numero total de tokens ni el uso de RLHF o DPO.

## Capacidades

- Generacion de video texto-a-video (T2V) en espacio de pixeles RGBD a 256x192, 8 fps.
- Generacion de video imagen-a-video (I2V) a partir de un fotograma de entrada, con CFG integrado en el checkpoint turbo (4 pasos Euler, CFG = 1.0).
- Generacion causal por chunks de 4 fotogramas, lo que permite secuencias extendidas con el checkpoint Self-Forcing (30 pasos Euler, CFG = 3.0).
- Salida con canal de profundidad (RGBD), util para pipelines que requieran informacion geometrica por pixel.
- Generacion few-step casi en tiempo real con el checkpoint destilado (6 pasos Euler para T2V, CFG = 1.8; 4 pasos para I2V).
- Control de camara mediante parametro textual (por ejemplo, "static close-up").
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento ni capacidades multilingues explicitas.

## Casos de uso

- Prototipado rapido de video generativo en GPU de consumo: el checkpoint turbo de 233 MB permite iterar en segundos con 6 pasos Euler, adecuado para exploracion creativa y pruebas de concepto sin infraestructura de datacenter.
- Generacion de clips de agua, olas, cascadas y lluvia para bancos de metraje de stock: el modelo esta entrenado especificamente en escenas naturales de exterior y rinde mejor en primeros planos de agua, playas, prados y nieve.
- Imagen-a-video para animar fotografias de paisajes naturales: el checkpoint turbo con CFG = 1.0 y 4 pasos permite animar un fotograma fijo manteniendo coherencia temporal en clips cortos.
- Generacion de video con mapa de profundidad para pipelines de efectos visuales o reconstruccion 3D: la salida RGBD proporciona el canal de profundidad sin necesidad de un estimador externo.
- Investigacion en diffusion transformers causales: el modelo sirve como referencia reproducible (codigo y pesos abiertos, Apache 2.0) para estudiar Diffusion Forcing, Self-Forcing y destilacion Causal-rCM a escala reducida.
- Generacion de fondos animados para demos y presentaciones: clips de 4 segundos a 8 fps de nubes, nieve o hierba mecida, utiles como material de fondo en prototipos web o videos internos.
- Evaluacion comparativa de tecnicas de alineacion de representaciones: la integracion de REPA con DINOv2 en un DiT de 116,7 M permite medir el impacto de la alineacion en un presupuesto de computo manejable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 ocupa 233 MB, por lo que la inferencia cabe holgadamente en menos de 4 GB de VRAM sumando activaciones y el codificador de texto Gemma-4-E2B-it; no se proporciona una cifra oficial de VRAM pico.
- GPU recomendadas: cualquier GPU con soporte BF16 y al menos 4-6 GB de VRAM; no se especifican modelos concretos (A100, H100, RTX 4090) en la documentacion.
- Cabe en GPU de consumo: si, dado el tamano reducido del modelo (233 MB en BF16) y la resolucion de salida de 256x192.
- Opciones de despliegue: script propio `code/generate.py` con PyTorch, safetensors, transformers, Pillow y NumPy; requiere `ffmpeg` en el PATH para exportar `.mp4`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no a diffusion).
- Latencia y throughput estimados: no disponibles; la model card describe el checkpoint turbo como "real-time generation" en I2V con 4 pasos Euler, pero no aporta cifras de latencia ni fotogramas por segundo en hardware concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Genesis-Preview-1218 | 116,7 M | 256x192, 8 fps, chunks de 4 fotogramas | Apache 2.0 | Hugging Face (jediknight813) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos verificados de modelos comparables de la misma categoria (text-to-video en espacio de pixeles a escala reducida) en la informacion proporcionada, por lo que no se ofrece una comparativa numerica.

## Limitaciones y advertencias

- Dominio de entrenamiento acotado: aproximadamente 9.000 clips de escenas naturales de exterior; sujetos fuera de dominio (personas, texto, escenas urbanas, fuego o lava, fauna compleja) y vistas amplias lejanas se ven borrosos o abstractos.
- Resolucion baja (256x192) y tasa de 8 fps: no apto para produccion de video de alta calidad sin postprocesado o superresolucion.
- Riesgo de alucinacion visual y artefactos temporales en prompts fuera de dominio; la model card recomienda 6 pasos Euler con CFG = 1.8 para T2V como punto optimo libre de artefactos.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; al ser un modelo entrenado en un dataset acotado, su comportamiento fuera de distribucion es impredecible.
- Idiomas soportados no declarados: el codificador de texto es Gemma-4-E2B-it, pero no hay garantia de calidad multilingue en los prompts.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo depende de componentes con sus propias licencias (Gemma-4-E2B-it y DINOv2), que deben verificarse por separado antes de uso comercial.
- Requiere `ffmpeg` en el PATH para exportar `.mp4`; el script de generacion es propio y no se documenta integracion con frameworks de serving estandar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria ni soporte garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/jediknight813/Genesis-Preview-1218
- Dataset de entrenamiento: https://huggingface.co/datasets/Ami1ne/Bora
- Codificador de texto: https://huggingface.co/google/gemma-4-E2B-it
- Modelo de alineacion REPA: https://huggingface.co/facebook/dinov2-with-registers-base
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
