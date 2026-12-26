# kunal0011/omni-embed-v1

## Resumen

omni-embed-v1 es un modelo de embeddings multimodales desarrollado por el usuario de Hugging Face kunal0011 que proyecta texto, imagen, vídeo y audio en un unico espacio vectorial L2-normalizado de 1024 dimensiones. Su arquitectura, denominada Language-Anchored Multi-Tower, combina los codificadores de `google/siglip2-base-patch16-224` para texto e imagen, `laion/clap-htsat-unfused` para audio y un adaptador temporal sobre el codificador visual de SigLIP 2 para vídeo. El conjunto suma aproximadamente 420 millones de parametros.

El modelo destaca por integrar Matryoshka Representation Learning (dimensiones 1024, 512, 256 y 128 mediante recorte y renormalizacion) y tres formatos de cuantizacion: float32, int8 calibrado por dimension y binario de 1 bit empaquetado. En su dimension maxima, un vector binario ocupa 128 bytes frente a los 4096 bytes de float32, lo que reduce el almacenamiento un factor de 32 para busqueda semantica a gran escala.

Es relevante porque ofrece recuperacion cruzada entre cuatro modalidades en un unico modelo open source bajo licencia Apache 2.0, con artefactos ONNX Runtime verificados (paridad numerica inferior a 1e-4 frente a PyTorch), lo que facilita su despliegue en entornos de produccion sin dependencia de frameworks de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Language-Anchored Multi-Tower: SigLIP 2 base-patch16-224 (texto y vision), CLAP HTSAT-unfused (audio), adaptador temporal de 2 capas zero-gated para video, cabezas de proyeccion MLP 768 a 1024 |
| Parametros totales | 424.852.506 (~420M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; audio de hasta 10 s a 48 kHz mono, video de T=8 fotogramas muestreados uniformemente, imagen de 224x224 |
| Tipos de cuantizacion | float32, int8 afin calibrado por dimension, binario de 1 bit empaquetado (np.packbits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX Runtime (cuatro encoders independientes) |

## Arquitectura y entrenamiento

La arquitectura mapea cada modalidad a un espacio comun de 1024 dimensiones mediante cabezas de proyeccion MLP de 2 capas con GELU, LayerNorm y conexion residual lineal (768 a 1024). El codificador de video reutiliza el ViT-B/16 de SigLIP 2 sobre 8 fotogramas y anade un TemporalVideoAdapter de 2 capas con puerta cero, con fusion tardia de audio opcional (`fuse_audio=True`, `audio_weight=0.3`). Las dimensiones Matryoshka se obtienen por recorte y renormalizacion (1024, 512, 256 y 128).

El entrenamiento consta de dos etapas con GradCache (batch virtual de 256, batch de video de 128, bf16) y perdida contrastiva sigmoidea SigLIP con Matryoshka protegida en FP32. La etapa 1 (3000 pasos) congela los backbones de SigLIP 2 y entrena cabezas de proyeccion, adaptador temporal y el codificador CLAP sobre pares de imagen, video, audio y texto. La etapa 2 (1500 pasos) aplica LoRA (r=16, alpha=32) sobre SigLIP 2, fine-tuning completo de CLAP y las cabezas, QAT binario con annealing de `tanh(beta*x)` hacia `sign(x)` con STE (`binary_weight=0.5`) y destilacion desde un ancla textual congelada de la etapa 1 (`distill_weight=0.2`). Los adaptadores LoRA se fusionan en los pesos finales.

## Capacidades

- Generacion de embeddings conjuntos para texto, imagen, video y audio en un unico espacio vectorial de 1024 dimensiones.
- Recuperacion cruzada entre modalidades: texto a imagen, texto a video, texto a audio y viceversa.
- Representaciones Matryoshka: permite truncar a 512, 256 o 128 dimensiones sin reentrenar.
- Cuantizacion binaria de 1 bit con re-scoring opcional para recuperacion en dos fases (candidatos binarios y reordenacion en float).
- Cuantizacion int8 calibrada por dimension con parametros almacenados en `config.json`.
- Exportacion a ONNX Runtime con cuatro encoders independientes.
- Compatibilidad con la libreria sentence-transformers y con endpoints del Hub.
- No es un modelo generativo: no produce texto, codigo ni razonamiento; su tarea es feature-extraction.

## Casos de uso

- Busqueda multimodal en un catalogo de productos: indexar imagenes y descripciones textuales en el mismo espacio y recuperar por cualquiera de las dos modalidades; los vectores binarios de 128 bytes permiten indexar millones de articulos en memoria.
- Recuperacion de video por descripcion natural: el adaptador temporal sobre 8 fotogramas permite localizar clips a partir de una consulta textual, adecuado para archivos de medios o plataformas de contenido.
- Busqueda de efectos de sonido y clips de audio: indexar audios de hasta 10 s con CLAP y consultar por texto, util en bibliotecas de produccion audiovisual.
- Deduplicacion y moderacion de contenido multimedia: comparar embeddings de imagenes, videos y audios para detectar material duplicado o similar entre cuentas.
- Sistemas de recomendacion multimodales: calcular similitud entre preferencias textuales del usuario y contenido visual o sonoro, con truncado Matryoshka para ajustar coste y precision.
- Clasificacion zero-shot basada en similitud: comparar el embedding de una imagen o audio con embeddings de etiquetas textuales para clasificar sin entrenar cabezas adicionales.
- RAG multimodal: incorporar imagenes, videos y audios de una base documental a un pipeline de recuperacion aumentada junto con texto, usando el mismo indice vectorial.
- Recuperacion en dos fases a gran escala: primera pasada con vectores binarios (16 a 128 bytes) y re-scoring en float de los candidatos, manteniendo la calidad de R@1 con menor coste de memoria.

## Benchmarks y rendimiento

Evaluacion sobre N=500 pares de test por dataset con recuperacion 1:1 y desempate conservador. Como referencia, `google/siglip2-base-patch16-224` sin entrenamiento conjunto alcanza R@1=0.8700 en los mismos 500 pares de Flickr30k.

### image_text

| Config | R@1 | R@5 | R@10 | MRR |
|---|---:|---:|---:|---:|
| 1024_float32 | 0.7440 | 0.9180 | 0.9480 | 0.8235 |
| 1024_int8 | 0.7420 | 0.9180 | 0.9460 | 0.8226 |
| 1024_binary | 0.7100 | 0.9080 | 0.9520 | 0.7996 |
| 1024_binary_rescore | 0.7440 | 0.9180 | 0.9480 | 0.8234 |
| 512_float32 | 0.7580 | 0.9200 | 0.9460 | 0.8309 |
| 512_int8 | 0.7600 | 0.9200 | 0.9460 | 0.8320 |
| 512_binary | 0.6980 | 0.9120 | 0.9460 | 0.7911 |
| 256_float32 | 0.7440 | 0.9260 | 0.9520 | 0.8223 |
| 256_int8 | 0.7440 | 0.9260 | 0.9520 | 0.8223 |
| 256_binary | 0.6520 | 0.8920 | 0.9360 | 0.7517 |
| 128_float32 | 0.7480 | 0.9220 | 0.9480 | 0.8219 |
| 128_int8 | 0.7500 | 0.9220 | 0.9480 | 0.8230 |
| 128_binary | 0.5660 | 0.8640 | 0.9200 | 0.6937 |

### video_text

| Config | R@1 | R@5 | R@10 | MRR |
|---|---:|---:|---:|---:|
| 1024_float32 | 0.3320 | 0.5780 | 0.7000 | 0.4497 |
| 1024_int8 | 0.3300 | 0.5800 | 0.7000 | 0.4481 |
| 1024_binary | 0.3180 | 0.5640 | 0.6660 | 0.4324 |
| 1024_binary_rescore | 0.3320 | 0.5780 | 0.7000 | 0.4493 |
| 512_float32 | 0.3280 | 0.5740 | 0.6920 | 0.4494 |
| 512_int8 | 0.3220 | 0.5740 | 0.6920 | 0.4461 |
| 512_binary | 0.3040 | 0.5500 | 0.6720 | 0.4191 |
| 256_float32 | 0.3320 | 0.5660 | 0.6900 | 0.4500 |
| 256_int8 | 0.3300 | 0.5640 | 0.6920 | 0.4484 |
| 256_binary | 0.2740 | 0.5060 | 0.6220 | 0.3879 |
| 128_float32 | 0.3260 | 0.5780 | 0.7000 | 0.4473 |
| 128_int8 | 0.3240 | 0.5720 | 0.6980 | 0.4465 |
| 128_binary | 0.2300 | 0.4640 | 0.5820 | 0.3461 |

### audio_text_audiocaps_test

| Config | R@1 | R@5 | R@10 | MRR |
|---|---:|---:|---:|---:|
| 1024_float32 | 0.1960 | 0.6660 | 0.8240 | 0.4039 |
| 1024_int8 | 0.1980 | 0.6660 | 0.8240 | 0.4046 |
| 1024_binary | 0.2020 | 0.6640 | 0.8220 | 0.4058 |
| 1024_binary_rescore | 0.1960 | 0.6660 | 0.8240 | 0.4039 |
| 512_float32 | 0.1940 | 0.6680 | 0.8320 | 0.4026 |
| 512_int8 | 0.1960 | 0.6680 | 0.8320 | 0.4035 |
| 512_binary | 0.1980 | 0.6620 | 0.8180 | 0.4024 |
| 256_float32 | 0.1960 | 0.6760 | 0.8340 | 0.4070 |
| 256_int8 | 0.1940 | 0.6740 | 0.8340 | 0.4058 |
| 256_binary | 0.1820 | 0.6480 | 0.8000 | 0.3858 |
| 128_float32 | 0.1980 | 0.6660 | 0.8340 | 0.4038 |
| 128_int8 | 0.1980 | 0.6660 | 0.8340 | 0.4037 |
| 128_binary | 0.1620 | 0.6380 | 0.7780 | 0.3641 |

### audio_text_clotho_eval

| Config | R@1 | R@5 | R@10 | MRR |
|---|---:|---:|---:|---:|
| 1024_float32 | 0.2260 | 0.5100 | 0.6520 | 0.3620 |
| 1024_int8 | 0.2260 | 0.5120 | 0.6520 | 0.3621 |
| 1024_binary | 0.2020 | 0.4860 | 0.6340 | 0.3448 |
| 1024_binary_rescore | 0.2260 | 0.5100 | 0.6520 | 0.3618 |
| 512_float32 | 0.2240 | 0.5000 | no disponible | no disponible |

Los datos de Clotho para las configuraciones de 512 en adelante quedan truncados en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en float32: aproximadamente 1,7 GB de pesos mas activaciones; unos 3 a 4 GB en GPU puede ser suficiente con lotes pequenos.
- VRAM en int8: aproximadamente 0,45 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060 o superiores son adecuadas. Las A100, H100 y RTX 4090 permiten procesar lotes grandes y maximizar el throughput de indexacion.
- Cabe en GPU de consumo: si, practicamente cualquier RTX o GTX reciente con 4 GB o mas; tambien en CPU mediante ONNX Runtime.
- Opciones de despliegue: sentence-transformers (PyTorch), ONNX Runtime con los cuatro encoders, y servidores de embeddings compatibles con el formato sentence-transformers; vLLM, llama.cpp, Ollama y TGI no aplican porque no es un modelo autoregresivo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Modalidades | Dimension | Licencia |
|---|---|---|---|---|
| omni-embed-v1 | ~420M | texto, imagen, video, audio | 1024 (Matryoshka 128-1024) | Apache 2.0 |
| google/siglip2-base-patch16-224 | ~150M (base) | texto, imagen | 768 | Apache 2.0 |
| laion/clap-htsat-unfused | ~ no disponible | texto, audio | 512 | Apache 2.0 |
| ImageBind (Meta) | ~ no disponible | 6 modalidades | 1024 | CC-BY-NC 4.0 (no comercial) |

No se han publicado comparativas directas de omni-embed-v1 frente a estos modelos en la informacion disponible. El dato de referencia de la model card indica que SigLIP 2 sin entrenamiento conjunto alcanza R@1=0.8700 en Flickr30k frente a 0.7440-0.7600 de omni-embed-v1 en tarea texto-imagen, lo que refleja el coste de unificar cuatro modalidades en un solo espacio.

## Limitaciones y advertencias

- Repositorio recien creado (24 de diciembre de 2026) con 0 descargas y 1 like: no hay evidencia de uso en produccion ni validacion independiente.
- El tamano del repositorio alcanza 74,7 GB frente a los ~1,7 GB de los pesos safetensors, lo que sugiere artefactos adicionales pesados (probablemente ONNX y copias cuantizadas); conviene revisar el contenido antes de descargar.
- Requiere `custom_code` y `trust_remote_code=True` en sentence-transformers, lo que implica ejecutar codigo del autor.
- Rendimiento en texto-video (R@1 de 0,332 en la mejor configuracion) y texto-audio (R@1 inferior a 0,23) es bajo respecto a las tareas de imagen; valido para recuperacion con re-ranking, no para coincidencia exacta.
- La cuantizacion binaria degrada notablemente R@1 en dimensiones bajas (0,5660 en 128 dimensiones binarias frente a 0,7480 en float); es imprescindible el re-scoring en float cuando se use binario.
- Audio limitado a 10 s a 48 kHz mono; videos representados por 8 fotogramas, insuficiente para contenido con eventos audio-visuales de larga duracion.
- No hay informacion sobre composicion del dataset de entrenamiento, sesgos por idioma ni cobertura multilingue.
- Idiomas soportados no documentados; asumir sesgo hacia ingles por los backbones SigLIP 2 y CLAP.
- Licencia Apache 2.0 permite uso comercial, pero no hay declaracion sobre los datos de entrenamiento (heredados de SigLIP 2 y CLAP) ni sobre derechos de las imagenes, videos y audios utilizados.

## Enlaces

- Hugging Face: https://huggingface.co/kunal0011/omni-embed-v1
- Repositorio de entrenamiento y evaluacion: https://github.com/kunal0011/omni-embed
- Backbone texto e imagen: https://huggingface.co/google/siglip2-base-patch16-224
- Backbone de audio: https://huggingface.co/laion/clap-htsat-unfused
- Artefactos ONNX: `onnx/text_encoder.onnx`, `onnx/image_encoder.onnx`, `onnx/video_encoder.onnx`, `onnx/audio_encoder.onnx` dentro del repositorio del modelo.
