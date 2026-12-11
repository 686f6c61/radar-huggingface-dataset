# AiArtLab/Ra

## Resumen

Ra es un modelo de difusión texto-a-imagen de tipo transformer, desarrollado por AiArtLab, que se distribuye en dos ramas experimentales. La ficha se centra en la rama `sdxs-VAE`, una variante que sustituye el autoencoder propio de la rama principal por un `AsymmetricAutoencoderKL` (`sdxs-micro/vae`), de modo que un latente de 32×32 se decodifica a 512×512 píxeles en lugar de 256×256. El cuerpo del transformer tiene 238,5M de parámetros, más un mezclador de 10,0M, lo que da 248,6M en esta rama (sin el "tail" de 23,9M que sí existe en la rama principal).

La relevancia de esta variante es metodológica: es una difusión latente clásica en la que el modelo predice el latente y el VAE construye la imagen, eliminando el decodificador pixel-space ("tail") de la rama principal. Según la model card, esto reduce el coste por paso de entrenamiento (114 ms/paso con batch 16, frente a ~240 ms con el tail) y permite generar 512×512 con la misma resolución de latente.

El modelo se entrenó sobre shards TFRecord del dataset `zlab-princeton/i1-midjourneyv6-tfrecord` (PNG 256×256 con 5 subtítulos largos por imagen). Los pesos publicados corresponden al paso 5000 de un fine-tuning iniciado desde el checkpoint de la rama principal. Es un modelo experimental, con 0 descargas y 1 like en el momento de la consulta, y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión latente con AsymmetricAutoencoderKL (encoder f8, decoder f16) |
| Parametros totales | 248,6M (cuerpo 238,5M + mezclador 10,0M); el repo declara 272.462.506 parámetros safetensors en total, incluyendo el VAE |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; sin contexto de texto declarado) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (transformer_sdxs/ y vae_sdxs/), con config.json; código en src/ |

## Arquitectura y entrenamiento

El cuerpo es un transformer de difusión que opera en espacio latente de 32×32, obtenido con un encoder de factor f8 sobre entradas de 256×256. La novedad respecto a la rama principal es el VAE: se usa `AsymmetricAutoencoderKL` (`sdxs-micro/vae`) con encoder f8 y decoder f16, por lo que el latente 32×32 se decodifica a 512×512. En esta rama no hay decodificador pixel-space ni pérdida pixel-space: el entrenamiento es puramente latente (pérdida `mse_lat`) y la imagen final la produce el VAE. La model card reporta que el paso de entrenamiento baja a 114 ms con batch 16, frente a ~240 ms en la rama con tail, y que el encoder del VAE añade ~172 ms por batch 16 en el pipeline de datos (paso total ~347 ms, 46 imágenes/s), sin caché de latentes.

Los datos de entrenamiento son shards TFRecord de `zlab-princeton/i1-midjourneyv6-tfrecord`: PNG de 256×256 con 5 subtítulos largos por imagen; el flujo de datos elige aleatoriamente una de las dos subtítulos más cortas. El script `run_sdxs.sh` fija batch 16, learning rate de 1e-4 a 1e-5, 10 épocas por defecto y muestreo cada 2000 pasos. Los pesos publicados corresponden al paso 5000. La model card no detalla el número total de tokens de entrenamiento ni si hubo RLHF/DPO (en difusión no aplica del mismo modo).

## Capacidades

- Generación de imágenes texto-a-imagen a 512×512 en esta rama (256×256 en la rama principal), a partir de un latente de 32×32.
- Fine-tuning sobre datasets propios en formato TFRecord con pares imagen-subtítulo.
- Entrenamiento en modo latente puro, sin decodificador pixel-space, lo que simplifica el pipeline.
- Muestreo mediante `src/sample.py` con el flag obligatorio `--vae sdxs`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo "thinking".
- Capacidades multilingües: no disponibles (los subtítulos del dataset son en inglés, pero no se declara cobertura de idiomas).

## Casos de uso

- Fine-tuning de estilo o dominio concreto: el script `run_sdxs.sh` permite reentrenar sobre shards TFRecord propios con una sola orden; útil para adaptar el modelo a un catálogo de producto o a un estilo visual acotado.
- Generación de imágenes a 512×512 en pipelines de prototipado: al ser difusión latente clásica, se integra con el ecosistema diffusers y permite iterar rápido con un VAE asimétrico ya soportado.
- Experimentación académica sobre VAEs asimétricos: la rama sirve para comparar el impacto de un decoder f16 frente a un decoder f8 en la calidad y el coste de muestreo.
- Generación de ilustraciones para maquetas y pruebas de UI: 512×512 es suficiente para placeholders y pruebas de layout, con licencia MIT que facilita su uso interno.
- Investigación sobre eficiencia de entrenamiento: los datos de la model card (114 ms/paso frente a ~240 ms) permiten reproducir comparativas de coste entre difusión latente pura y difusión con tail pixel-space.
- Base para destilación o LoRA: al ser un transformer de 238,5M con licencia permisiva, es un candidato razonable para experimentos de adaptación de bajo rango sobre un VAE concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de entrenamiento: `mse_lat` de 0,323 a 0,237 en 4000 pasos (10 minutos) al pasar de la rama principal a este VAE, y tiempos de paso de 114 ms (latente) y ~347 ms (con encoder en el pipeline, 46 imágenes/s).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 248,6M de parámetros en fp16, el cuerpo ocupa aproximadamente 0,5 GB; el VAE añade peso adicional. El repo completo son 3,3 GB.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabe holgadamente en GPUs de consumo (RTX 3060 12 GB, RTX 4070, RTX 4090) y en A100/H100 para entrenamiento.
- Cabe en GPU de consumo: sí, por el reducido número de parámetros, aunque no hay cifras oficiales de VRAM mínima.
- Opciones de despliegue: diffusers >= 0.37 (requisito declarado para este VAE), con el script `src/sample.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de este tipo).
- Latencia y throughput: 114 ms/paso con batch 16 en modo latente; ~347 ms/paso con encoder en el pipeline (46 imágenes/s) según la model card; sin datos de latencia de muestreo completo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de difusión texto-a-imagen (por ejemplo, Stable Diffusion, SDXL o modelos de la familia sdxs), ni datos de benchmarks que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo etiqueta como rama experimental; no hay garantías de estabilidad ni de calidad final.
- Sin benchmarks ni evaluaciones de calidad publicadas; el único indicador es `mse_lat` en entrenamiento.
- El flag `--vae sdxs` es obligatorio en el muestreo; sin él, el latente se decodifica con el VAE de la rama principal y el resultado es incorrecto ("basura" según el autor).
- Requiere diffusers >= 0.37 para el VAE asimétrico; versiones anteriores pueden fallar.
- El dataset de entrenamiento son imágenes de Midjourney v6, lo que puede introducir sesgos estéticos y de estilo, además de posibles sesgos de representación no evaluados.
- Riesgo de alucinación visual y de artefactos en composiciones complejas, habitual en modelos pequeños de difusión; no cuantificado.
- Idiomas soportados no declarados; los subtítulos del dataset están en inglés.
- Licencia MIT: permite uso comercial, pero al derivar de un dataset de terceros conviene revisar las condiciones de `zlab-princeton/i1-midjourneyv6-tfrecord` antes de un despliegue comercial.
- Sin caché de latentes implementada: el pipeline de datos es más lento de lo que podría ser (~347 ms/paso frente a un potencial ~2× más rápido).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AiArtLab/Ra
- Rama principal (referenciada en la model card): https://huggingface.co/AiArtLab/Ra
- VAE utilizado: https://huggingface.co/sdxs-micro/vae
- Dataset de entrenamiento: https://huggingface.co/datasets/zlab-princeton/i1-midjourneyv6-tfrecord
- Librería diffusers (requisito >= 0.37): https://github.com/huggingface/diffusers
