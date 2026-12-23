# alexLam03/LFM3-VL-2B-DFlash2-MLX-4bit

## Resumen

LFM3-VL-2B-DFlash2-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo borrador (draft model) LFM3-VL-2B-DFlash2 de Liquid AI, preparada por el usuario alexLam03. No es un modelo autonomo: se usa junto a LFM3-VL-2B (el modelo objetivo, en version MLX de 8 bits o similar) para acelerar la decodificacion especulativa en Apple Silicon. El borrador propone hasta 15 tokens en una sola pasada y el modelo objetivo los verifica todos a la vez, descartando los fallos; por tanto, el borrador afecta a la velocidad y no a la calidad de las respuestas.

El modelo ocupa 191 MB en disco y esta pensado para dispositivos con memoria ajustada, como telefonos o Macs con poca RAM. Segun las mediciones del autor en un M4 Pro con 24 GB, mejora el rendimiento del objetivo en tareas de vision (graficos y fotos) hasta 2,1x con el modo de razonamiento activado, aunque en texto puro sin imagenes resulta un 7% mas lento que el objetivo solo. La arquitectura subyacente combina componentes de tipo qwen3 y lfm3 (Liquid), con cuantizacion affine de 4 bits y grupo de 64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa basado en LFM3-VL-2B-DFlash2 (tags: qwen3, lfm3, liquid, vision) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; tamano del repo: 0,2 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, grupo de 64 (MLX affine); normas y kernels base de convolucion en BF16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (limitada para empresas con ingresos anuales >= 10 M USD) |
| Formato de pesos | safetensors (MLX), layout mlx-vlm |
| Tamano en disco | 191 MB |
| Modelo base | LiquidAI/LFM3-VL-2B-DFlash2 (revision dcde2473c3979cbdc00417ed5d2db6ff97759b40) |
| Libreria | mlx (mlx-vlm 0.8.6 probado) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa (draft model) derivado de LFM3-VL-2B-DFlash2, que a su vez es un modelo de la familia LFM3 de Liquid AI con capacidades de vision. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los tags indican componentes de tipo qwen3 y lfm3, pero la model card no detalla la arquitectura interna del borrador.

La conversion realizada por alexLam03 cuantiza a 4 bits las capas lineales y los dos codebooks del selector, con grupo de 64, manteniendo normas y kernels base de convolucion en BF16. Los tensores se renombran al layout de mlx-vlm y las escalas y sesgos se reajustan por minimos cuadrados ponderados por la activacion media al cuadrado de cada canal de entrada. El formato de almacenamiento es MLX affine estandar, por lo que no requiere un cargador especial. El borrador propone hasta 15 tokens por pasada, reduciendose automaticamente cuando el objetivo rechaza propuestas de forma repetida.

## Capacidades

- Generacion de texto y descripcion de imagenes como borrador de un modelo multimodal image-text-to-text.
- Decodificacion especulativa: propone hasta 15 tokens en una pasada que el modelo objetivo verifica de una vez.
- Soporte de modo de razonamiento (thinking on/off) heredado de LFM3-VL-2B.
- Procesamiento de imagenes: graficos (ChartQA), fotografias (COCO) y texto puro (IFEval) en las mediciones del autor.
- No es un modelo autonomo: no genera respuestas finales por si mismo, solo candidatos que el objetivo acepta o rechaza.
- No soporta video en el script incluido (generate.py).
- Tool calling, function calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Aceleracion de inferencia multimodal en Mac: usar el borrador junto a LFM3-VL-2B-MLX-8bit para responder preguntas sobre imagenes hasta 2,1x mas rapido en tareas de graficos con razonamiento activado, segun las mediciones en M4 Pro.
- Analisis de graficos y tablas en local: el mayor beneficio se observa en ChartQA (244 tok/s frente a 115 tok/s del objetivo solo), adecuado para aplicaciones de lectura de graficos en portatiles Apple Silicon.
- Descripcion de fotografias en dispositivos con memoria ajustada: con 191 MB de borrador y 3,41 GB de pico de memoria total, encaja en Macs de 24 GB y en telefonos con memoria limitada.
- Prototipado de pipelines de vision en Python: el repositorio incluye generate.py con opciones --image, --target, --draft-tokens, --no-thinking y --max-tokens para comparar velocidad con y sin borrador.
- Evaluacion de decodificacion especulativa: util como banco de pruebas para medir tasas de aceptacion (3,84 tokens por pasada en graficos, 2,81 en fotos, 2,09 en texto) y ajustar el numero de tokens borrador.
- Despliegue en entornos con restricciones de memoria: la build de 4 bits es aproximadamente la mitad que la de 8 bits con una perdida de velocidad de unos pocos por ciento, segun el autor.
- No recomendado para texto puro sin imagenes: en esa tarea el borrador resulta un 7% mas lento que el objetivo solo (108 frente a 116 tok/s).

## Benchmarks y rendimiento

Velocidad en Apple M4 Pro, 24 GB, con LFM3-VL-2B-MLX-8bit como objetivo (tokens por segundo; entre parentesis, ganancia sobre el objetivo solo):

| Build | Tamano | Graficos, thinking on | Graficos, thinking off | Fotos | Solo texto | Memoria pico |
|---|---:|---:|---:|---:|---:|---:|
| Sin borrador | - | 115 | 116 | 116 | 116 | 3,22 GB |
| 8-bit | 360 MB | 250 (x2,2) | 186 (x1,6) | 148 (x1,3) | 109 (x0,9) | 3,58 GB |
| 6-bit | 275 MB | 252 (x2,2) | 187 (x1,6) | 144 (x1,2) | 107 (x0,9) | 3,49 GB |
| 4-bit (este) | 191 MB | 244 (x2,1) | 188 (x1,6) | 145 (x1,2) | 108 (x0,9) | 3,41 GB |

Tasa de aceptacion (tokens por pasada del objetivo, thinking off; entre parentesis, cambio frente a BF16):

| Build | Tamano | Graficos | Fotos | Solo texto |
|---|---:|---:|---:|---:|
| BF16 original | 678 MB | 3,85 | 2,89 | 2,12 |
| 8-bit | 360 MB | 3,83 (-0,4%) | 2,90 (+0,3%) | 2,13 (+0,4%) |
| 6-bit | 275 MB | 3,86 (+0,5%) | 2,86 (-0,9%) | 2,15 (+1,3%) |
| 4-bit (este) | 191 MB | 3,84 (-0,2%) | 2,81 (-2,9%) | 2,09 (-1,3%) |

Metodologia declarada por el autor: app nativa en Swift sobre mlx-swift-lm, sampling con temperatura 0,1, top-k 50 y penalizacion de repeticion 1,1; 10 prompts por columna (ChartQA, COCO, IFEval), hasta 256 tokens nuevos con thinking on y 160 con thinking off; 15 tokens borrador por pasada como maximo. La build de 4 bits se calibro con 36 de las 72 respuestas de la tabla de aceptacion; en las otras 36 el cambio frente a BF16 fue de -2,6%, -2,1% y -1,8% en el mismo orden de columnas. El autor advierte que diferencias de 1-3% son aproximadas y que diferencias de varios por ciento entre builds son ruido de sampling.

## Requisitos de hardware

- Memoria pico medida con el objetivo de 8 bits: 3,41 GB (frente a 3,22 GB sin borrador).
- Tamano del borrador en disco: 191 MB.
- Plataforma: Apple Silicon exclusivamente (formato MLX); probado en M4 Pro con 24 GB.
- Recomendacion del autor: en M4 o chips anteriores, empezar con DSpark de 6 bits, que fue mas rapido en todas las columnas del test en M4 Pro; Liquid AI recomienda DFlash2 para chips mas nuevos, aunque no se ha medido en M5.
- Cabe en Macs consumer con 16-24 GB de RAM unificada; no aplica a GPU NVIDIA ni a CUDA.
- Opciones de despliegue: mlx-vlm (version 0.8.6 probada) mediante generate.py; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 244 tok/s en graficos con thinking on, 188 con thinking off, 145 en fotos y 108 en texto solo, sobre M4 Pro con objetivo de 8 bits.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | Velocidad (graficos, thinking on) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| LFM3-VL-2B-DFlash2-MLX-4bit (este) | 191 MB | Borrador MLX 4-bit | 244 tok/s | LFM 1.0 | Hugging Face |
| LFM3-VL-2B-DFlash2-MLX-6bit | 275 MB | Borrador MLX 6-bit | 252 tok/s | LFM 1.0 | Hugging Face |
| LFM3-VL-2B-DFlash2-MLX-8bit | 360 MB | Borrador MLX 8-bit | 250 tok/s | LFM 1.0 | Hugging Face |
| LFM3-VL-2B-DSpark-MLX-6bit | no disponible | Borrador alternativo MLX 6-bit | mas rapido en M4 Pro segun el autor | LFM 1.0 | Hugging Face |
| LFM3-VL-2B-MLX-8bit (objetivo) | no disponible | Modelo objetivo multimodal | 115 tok/s | LFM 1.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere siempre un modelo objetivo LFM3-VL-2B compatible en MLX; no puede usarse solo para generar respuestas.
- En texto puro sin imagenes degrada el rendimiento un 7% (108 frente a 116 tok/s), por lo que no conviene activarlo en cargas solo de texto.
- La tasa de aceptacion en fotos cae un 2,9% frente a BF16 en la build de 4 bits, la mayor perdida entre las cuantizaciones comparadas.
- La cuantizacion se calibro con solo 36 de las 72 respuestas evaluadas; el autor indica que las diferencias de 1-3% son aproximadas.
- El port en Swift del borrador es propio del autor y no forma parte del repositorio; el script incluido no soporta video.
- La licencia LFM Open License v1.0 limita el uso comercial a empresas con ingresos anuales inferiores a 10 millones de dolares; revisar el archivo LICENSE antes de uso comercial.
- La conversion es no oficial y no esta respaldada por Liquid AI.
- Solo funciona en Apple Silicon (MLX); no hay soporte CUDA, ROCm ni CPU generica documentado.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto del modelo subyacente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una conversion reciente (creada el 23 de diciembre de 2026) sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/alexLam03/LFM3-VL-2B-DFlash2-MLX-4bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B-DFlash2
- Modelo objetivo original: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Objetivo MLX 8-bit: https://huggingface.co/LiquidAI/LFM3-VL-2B-MLX-8bit
- Build 8-bit del borrador: https://huggingface.co/alexLam03/LFM3-VL-2B-DFlash2-MLX-8bit
- Build 6-bit del borrador: https://huggingface.co/alexLam03/LFM3-VL-2B-DFlash2-MLX-6bit
- Borrador alternativo DSpark 6-bit: https://huggingface.co/alexLam03/LFM3-VL-2B-DSpark-MLX-6bit
- mlx-swift-lm: https://github.com/ml-explore/mlx-swift-lm
- Licencia: archivo LICENSE en el repositorio de Hugging Face
