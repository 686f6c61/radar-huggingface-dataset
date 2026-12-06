# byteshape/Krea-2-Turbo-Humming

## Resumen

Krea-2-Turbo Humming es una versión cuantizada del modelo de difusión texto-a-imagen Krea-2-Turbo, publicada por ByteShape para el backend vLLM-Omni con kernels Humming optimizados. El modelo original lo desarrolla Krea y está destilado por pasos: genera imágenes con 8 pasos de muestreo y sin classifier-free guidance, lo que reduce drásticamente el coste de inferencia frente a modelos de difusión convencionales. Esta variante empaqueta el text encoder, el VAE, el scheduler y el tokenizer en un único paquete, de modo que no hay que descargar componentes por separado.

La cuantización se ha producido con ShapeLearn, la técnica de ByteShape que aprende el tipo de dato óptimo por tensor para preservar calidad a bitlengths muy bajos. Se ofrecen cinco tamaños de transformer, desde 8,92 bpw (14,30 GB) hasta 3,83 bpw (6,14 GB), todos incluidos en un repo de 56,4 GB. Según el autor, la compresión no acelera la difusión porque esta no está limitada por ancho de banda de memoria; el beneficio es el ahorro de VRAM, mientras que el rendimiento lo aportan los kernels del backend.

El modelo es relevante para quienes necesitan servir generación de imágenes en producción sobre GPU NVIDIA con vLLM-Omni, con una latencia de aproximadamente 4 segundos por imagen de 1024 x 1024 en una RTX 5090. Es una versión experimental, solo para Linux y NVIDIA (SM75 en adelante), y su uso está sujeto a la Krea 2 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (transformer de difusion con text encoder, VAE, scheduler y tokenizer empaquetados); pipeline Krea 2 en vLLM-Omni |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; no aplica ventana de contexto de LLM) |
| Tipos de cuantizacion | Cinco variantes ShapeLearn: 3,83 bpw, 4,27 bpw, 5,06 bpw, 7,26 bpw y 8,92 bpw; text encoder en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Krea 2 Community License (license: other) |
| Formato de pesos | safetensors (libreria diffusion-single-file) |

## Arquitectura y entrenamiento

El modelo base Krea-2-Turbo es un modelo de difusión texto-a-imagen destilado por pasos: genera con 8 pasos de muestreo y sin classifier-free guidance, lo que elimina la duplicación de cómputo típica de la guidance convencional. El paquete distribuido por ByteShape contiene un "shell" compartido con text encoder, VAE, scheduler y tokenizer, más un pool de transformers cuantizados, uno por cada tamaño. Esta separación permite descargar el shell una sola vez e intercambiar el transformer según la VRAM disponible.

La innovación técnica principal es la cuantización ShapeLearn, que aprende el tipo de dato óptimo por tensor en lugar de aplicar un esquema uniforme, manteniendo calidad a bitlengths bajos. La inferencia se apoya en kernels Humming con compilación JIT de las GEMM contra el CUDA del entorno, con caché en `~/.humming/cache`. El autor advierte que la cuantización no acelera la difusión, ya que esta no está limitada por ancho de banda de memoria: el beneficio es VRAM, y la ganancia de velocidad proviene del backend (aproximadamente 1,6 veces más rápido por paso que la ruta GGUF). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de imágenes a partir de prompts de texto (text-to-image) con resolución de 1024 x 1024.
- Muestreo en 8 pasos sin classifier-free guidance, lo que reduce el coste por imagen.
- Cinco niveles de cuantización que permiten ajustar el consumo de VRAM manteniendo, según el autor, alta calidad en todas las variantes.
- Paquete autocontenido: text encoder, VAE, scheduler y tokenizer incluidos, sin descargas separadas de componentes.
- Servido mediante vLLM-Omni con kernels Humming optimizados.
- Integración con ComfyUI mediante el servidor vLLM-Omni.
- Compatibilidad con GPUs NVIDIA de las series 30, 40 y 50 y RTX Pro 6000 (SM75 en adelante).
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo thinking.

## Casos de uso

- Generación de imágenes en producción con vLLM-Omni: el modelo se sirve como endpoint de text-to-image y responde en torno a 4 segundos por imagen de 1024 x 1024 en una RTX 5090, adecuado para flujos interactivos o por lotes.
- Ajuste a presupuestos de VRAM ajustados: con la variante de 3,83 bpw el transformer ocupa 6,14 GB y el paquete completo 15,5 GB en disco, lo que permite desplegar en GPUs de gama consumer con memoria limitada.
- Prototipado rápido de conceptos visuales: los 8 pasos y la ausencia de guidance permiten iterar sobre prompts con baja latencia, útil en equipos de diseño que necesitan explorar variaciones.
- Integración en ComfyUI: el repositorio permite manejar el servidor desde ComfyUI, de modo que se puede incorporar el modelo a grafos de generación existentes sin reescribir el pipeline.
- Generación por lotes en infraestructura NVIDIA: al ser compatible con GPUs de las series 30, 40 y 50, se puede desplegar en flotas heterogéneas eligiendo la variante de cuantización según la tarjeta de cada nodo.
- Comparación y validación de calidad: el explorador interactivo del autor permite comparar dos variantes sobre 24 prompts a resolución completa, útil para decidir qué tamaño usar antes de fijar la configuración de producción.
- Entornos de investigación sobre cuantización de modelos de difusión: las cinco variantes con distintos bpw permiten estudiar el compromiso entre compresión y calidad visual con un mismo pipeline.

## Benchmarks y rendimiento

Los datos publicados por el autor miden latencia, no calidad objetiva en benchmarks estándar. Se comparan dos backends con la misma receta de ByteShape (transformer Humming de 5,06 bpw frente a GGUF de 4,93 bpw), ambos con text encoder en BF16, sobre RTX 5090 a 1024 x 1024 y 8 pasos:

| Backend | Tiempo por paso | Tiempo para 8 pasos | Extremo a extremo |
|---|---|---|---|
| vLLM-Omni (este repo) | ~0,41 s | ~3,3 s | ~4,0 s |
| GGUF | ~0,67 s | ~5,4 s | ~5,9 s |

El autor indica que la velocidad es prácticamente plana entre bitlengths, por lo que la elección de tamaño debe hacerse por VRAM y no por rendimiento. No se han publicado resultados de benchmarks de calidad (FID, CLIP score u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no se publica una cifra explícita de VRAM; el autor indica que se elija el mayor transformer que quepa cómodamente en la tarjeta. Como referencia de tamaño en disco, el transformer va de 6,14 GB (3,83 bpw) a 14,30 GB (8,92 bpw), y el paquete completo de 15,5 GB a 23,7 GB.
- GPUs verificadas: NVIDIA series 30, 40 y 50 y RTX Pro 6000, con SM75 o superior. Solo Linux y NVIDIA.
- Cabe en GPU consumer: sí, según el autor, que probó el flujo en GPUs de las series 30, 40 y 50; la variante de 3,83 bpw es la más indicada para tarjetas con menos memoria.
- Despliegue: vLLM 0.26.0, vLLM-Omni 0.26.0 y vllm-omni-humming 0.3.0 (instalado con `--no-deps`), sobre Python 3.12. Para entornos no Linux/NVIDIA existe la build GGUF en byteshape/Krea-2-Turbo-GGUF.
- Latencia y throughput: aproximadamente 0,41 s por paso y 4,0 s extremo a extremo para 1024 x 1024 con 8 pasos en RTX 5090, con todo residente en GPU. No se publica throughput agregado por lote.
- Notas de entorno: no instalar torch ni humming-kernels por separado; los kernels Humming se compilan en JIT al primer uso y se cachean en `~/.humming/cache` o en `HUMMING_CACHE_DIR`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Krea-2-Turbo Humming (este repo) | Difusion texto-a-imagen cuantizada, vLLM-Omni | no disponible | no aplica | ~4,0 s por imagen 1024x1024, 8 pasos (RTX 5090) | Krea 2 Community License | Hugging Face, 5 variantes de bpw |
| Krea-2-Turbo GGUF (byteshape) | Difusion texto-a-imagen cuantizada, GGUF | no disponible | no aplica | ~5,9 s por imagen 1024x1024, 8 pasos (RTX 5090) | Krea 2 Community License | Hugging Face; compatible con entornos no Linux/NVIDIA |
| Krea-2-Turbo (modelo base) | Difusion texto-a-imagen | no disponible | no aplica | no disponible | Krea 2 Community License | Hugging Face (krea/Krea-2-Turbo) |

No se dispone en la información proporcionada de comparaciones con otros modelos de difusión de la misma categoría (por ejemplo, familias SDXL o Flux), por lo que no se incluyen datos de parámetros ni benchmarks frente a ellos.

## Limitaciones y advertencias

- Versión experimental: el flujo se ha verificado solo con vLLM 0.26.0, vLLM-Omni 0.26.0 y vllm-omni-humming 0.3.0; cambios de versión pueden romper la compatibilidad.
- Plataforma restringida: solo Linux y NVIDIA con SM75 o superior. Para otros entornos hay que usar la build GGUF.
- La cuantización no acelera la generación; solo reduce el uso de VRAM. No debe esperarse más throughput por elegir una variante de menor bpw.
- La instalación de vllm-omni-humming requiere `--no-deps` para evitar que pip degrade el stack a vllm-omni 0.24.*; no deben instalarse torch ni humming-kernels por separado.
- Licencia Krea 2 Community License: el uso está sujeto a dicha licencia y a la Acceptable Use Policy de Krea; es necesario revisar las condiciones antes de un uso comercial.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones idiomáticas en la información disponible; al ser un modelo texto-a-imagen, el riesgo principal es la generación de contenido no deseado o inexacto respecto al prompt.
- Calidad por variante: el autor afirma que todas las variantes generan imágenes de alta calidad, pero no publica métricas objetivas que lo respalden; se recomienda validar con el explorador de comparación antes de fijar una variante en producción.
- No se dispone de datos sobre número de parámetros, dataset de entrenamiento ni evaluación en benchmarks de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/byteshape/Krea-2-Turbo-Humming
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Build GGUF: https://huggingface.co/byteshape/Krea-2-Turbo-GGUF
- Repositorio vLLM-Omni: https://github.com/vllm-project/vllm-omni
- Blog de ByteShape sobre el modelo: https://byteshape.com/blogs/Krea-2-Turbo/
- Explorador de comparación interactivo: https://byteshape.com/blogs/Krea-2-Turbo/comparison/
- Licencia Krea 2: https://www.krea.ai/krea-2-licensing
- Política de uso aceptable de Krea: https://www.krea.ai/krea-2-use-policy
- Comunidad en Reddit: https://www.reddit.com/r/ByteShape/
