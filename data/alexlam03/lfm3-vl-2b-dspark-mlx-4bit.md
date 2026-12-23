# alexLam03/LFM3-VL-2B-DSpark-MLX-4bit

## Resumen

LFM3-VL-2B-DSpark-MLX-4bit es una cuantizacion no oficial en 4 bits, en formato MLX, del modelo borrador (draft model) LFM3-VL-2B-DSpark de Liquid AI, publicado por el usuario alexLam03. No es un modelo autonomo: se trata de un drafter de 184 MB pensado para acelerar la inferencia del modelo objetivo LFM3-VL-2B mediante decodificacion especulativa en Apple Silicon. Propone hasta 9 tokens por pasada y el modelo objetivo los verifica en bloque, descartando los incorrectos, de modo que el drafter afecta a la velocidad y no a la calidad de las respuestas.

El interes practico esta en que reduce el coste de memoria y el tamano del artefacto frente a las variantes de 8 y 6 bits (348 MB y 266 MB respectivamente), con una perdida de rendimiento de apenas unos puntos porcentuales en la tasa de aceptacion. Segun las mediciones del autor en un Apple M4 Pro con 24 GB y LFM3-VL-2B-MLX-8bit como objetivo, esta version alcanza 261 tokens por segundo en tareas de graficos con modo thinking activado (x2.3 respecto a la decodificacion sin drafter) y 153 tokens por segundo en fotos (x1.3). En texto sin imagen la ganancia es practicamente nula.

La relevancia actual es limitada pero concreta: es una pieza de infraestructura para despliegues de vision-lenguaje en dispositivos con poca memoria (telefonos, portatiles con chip Apple M4 o anterior), donde Liquid AI recomienda DSpark en lugar de DFlash2. El repositorio incluye un script `generate.py` autocontenido para Python con `mlx-vlm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador (draft model) para decodificacion especulativa; segun los tags, familia Qwen3 / LFM3 de Liquid AI, con cabeza Markov y cabeza de confianza |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; el artefacto pesa 184 MB en 4 bits) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group size 64, redondeo afin de MLX (`mx.quantize`) sin calibracion; normas y cabeza de confianza de una fila en BF16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | safetensors (MLX), libreria `mlx` |
| Tamano del repositorio | 0,2 GB (artefacto de 184 MB) |
| Modelo base | LiquidAI/LFM3-VL-2B-DSpark (revision `443e8b24c83b3d04af543f42e3a6f8d25de08e51`) |
| Pipeline | image-text-to-text |
| Tokens redactados por pasada | hasta 9 (en las pruebas de velocidad se usaron como maximo 6, reducidos automaticamente si el objetivo rechaza) |

## Arquitectura y entrenamiento

Se trata de un modelo borrador disenado para decodificacion especulativa: genera en una sola pasada un bloque de hasta 9 tokens candidatos que el modelo objetivo LFM3-VL-2B verifica de forma paralela. Los candidatos rechazados se descartan, por lo que la salida final es equivalente a la decodificacion estandar salvo en empates muy ajustados de logits. El autor senala que, en una ejecucion greedy con la variante de 6 bits, las respuestas coincidieron con la decodificacion simple excepto cuando dos tokens siguientes estaban a menos de 0,125 logits de distancia, debido a que la aritmetica BF16 resuelve esos empates de forma distinta para un token individual y para un bloque.

La arquitectura interna del drafter no se detalla en la informacion disponible; los tags apuntan a la familia LFM3 de Liquid AI con componentes tipo Qwen3 y una cabeza Markov. La conversion a MLX 4 bits aplica cuantizacion afin estandar (`mx.quantize`) con group size 64 sobre las capas lineales y la cabeza Markov, manteniendo en BF16 las normas y la cabeza de confianza de una fila. No se ha realizado calibracion. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO. La conversion es no oficial y no cuenta con el respaldo de Liquid AI.

## Capacidades

- Generacion de texto condicionada a imagen (image-text-to-text) como drafter del modelo objetivo LFM3-VL-2B.
- Aceleracion de la inferencia del objetivo mediante decodificacion especulativa con bloques de hasta 9 tokens.
- Soporte de modo thinking del modelo objetivo (opciones `--no-thinking` en el script incluido).
- Entrada de multiples imagenes por invocacion (`--image` repetible en `generate.py`).
- Compatibilidad con distintos builds MLX del objetivo mediante el parametro `--target`.
- Ajuste del numero de tokens redactados (`--draft-tokens`) y del maximo de tokens generados (`--max-tokens`).
- No soporta video en el script incluido.
- No es un modelo autonomo: no genera respuestas por si mismo, solo propuestas que el objetivo valida.

## Casos de uso

- Aceleracion de asistentes visuales en Mac: usar el drafter junto a LFM3-VL-2B-MLX-8bit para responder preguntas sobre imagenes con hasta 2,3 veces mas velocidad en tareas de graficos, manteniendo la calidad del objetivo.
- Analisis de graficos y tablas en dispositivos: en preguntas sobre ChartQA el drafter eleva el rendimiento de 115 a 261 tokens por segundo con thinking activado en un M4 Pro, lo que resulta adecuado para interfaces interactivas de lectura de graficos.
- Descripcion de fotografias en movilidad: con 153 tokens por segundo en fotos (x1.3) y un pico de memoria de 3,40 GB, es viable en portatiles y telefonos con memoria ajustada.
- Despliegue en dispositivos con poco computo: Liquid AI recomienda DSpark para chips como Apple M4; esta variante de 184 MB es la mas ligera de la familia y la indicada cuando la memoria es el cuello de botella.
- Integracion en aplicaciones Swift nativas: el autor midio con una app Swift sobre mlx-swift-lm; el drafter sirve para prototipar y evaluar la ganancia antes de portar el drafter a Swift (el port no forma parte del repositorio).
- Evaluacion comparativa de cuantizaciones: el script `generate.py --compare` imprime la velocidad con y sin drafter, util para decidir entre las variantes de 8, 6 y 4 bits segun el hardware disponible.
- Procesamiento por lotes de imagenes con `--image` repetible: permite analizar varias imagenes en una misma llamada al objetivo con el drafter activo.

## Benchmarks y rendimiento

Velocidad en Apple M4 Pro (24 GB) con LFM3-VL-2B-MLX-8bit como objetivo, en tokens por segundo (entre parentesis, ganancia frente al objetivo solo):

| Build | Tamano | Graficos, thinking on | Graficos, thinking off | Fotos | Solo texto | Memoria pico |
|---|---:|---:|---:|---:|---:|---:|
| Sin drafter | - | 115 | 116 | 116 | 116 | 3,22 GB |
| 8-bit | 348 MB | 271 (x2,4) | 206 (x1,8) | 167 (x1,4) | 116 (x1,0) | 3,57 GB |
| 6-bit | 266 MB | 275 (x2,4) | 206 (x1,8) | 154 (x1,3) | 121 (x1,0) | 3,49 GB |
| **4-bit** | **184 MB** | **261 (x2,3)** | **196 (x1,7)** | **153 (x1,3)** | **114 (x1,0)** | **3,40 GB** |

Tasa de aceptacion (tokens producidos por pasada del objetivo, accepted + 1, thinking off; entre parentesis, variacion frente a BF16):

| Build | Tamano | Graficos | Fotos | Solo texto |
|---|---:|---:|---:|---:|
| BF16 original | 655 MB | 3,79 | 2,88 | 2,18 |
| 8-bit | 348 MB | 3,79 (+0,1%) | 2,91 (+1,2%) | 2,18 (+0,1%) |
| 6-bit | 266 MB | 3,86 (+1,8%) | 2,90 (+0,9%) | 2,17 (-0,4%) |
| **4-bit** | **184 MB** | **3,72 (-1,7%)** | **2,88 (-0,1%)** | **2,10 (-3,8%)** |

Condiciones de medida: app Swift nativa sobre mlx-swift-lm, muestreo con temperatura 0,1, top-k 50 y penalizacion de repeticion 1,1; 10 prompts por columna (ChartQA para graficos, COCO para fotos, IFEval para texto), hasta 256 tokens nuevos con thinking on y 160 con thinking off; se excluye el procesamiento de imagen y prompt. La tasa de aceptacion se midio con 24 prompts por columna, greedy, hasta 256 tokens nuevos y los 9 tokens redactados comprobados contra las respuestas del objetivo. El autor advierte que las diferencias de 1-3% son aproximadas y que las de varios puntos entre builds son ruido de muestreo. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible, lo cual es coherente con que el drafter no modifica la calidad del objetivo.

## Requisitos de hardware

- Memoria: el artefacto ocupa 184 MB; en las pruebas, el pico de memoria total con el objetivo de 8 bits fue de 3,40 GB, frente a 3,22 GB sin drafter.
- Hardware objetivo: Apple Silicon; las mediciones se hicieron en un Apple M4 Pro con 24 GB. Liquid AI recomienda DSpark para dispositivos con menos computo, como Apple M4.
- GPU consumer: no aplica directamente, ya que el formato es MLX y esta orientado a Apple Silicon; no hay datos para GPU NVIDIA o AMD.
- Despliegue: libreria `mlx` y `mlx-vlm` (probado con 0.8.6) para Python; tambien existe la posibilidad de integrarlo en apps Swift con mlx-swift-lm, aunque el port del drafter a Swift es propio del autor y no esta en el repositorio.
- Latencia y throughput: 261 tokens/s en graficos con thinking on, 196 en graficos con thinking off, 153 en fotos y 114 en solo texto, sobre M4 Pro con objetivo de 8 bits.
- Uso en telefono: el autor lo presenta como la build mas pequena, adecuada para telefonos y memoria ajustada.

## Comparativa con modelos similares

| Modelo | Tamano | Bits | Graficos, thinking on (tokens/s) | Aceptacion en graficos | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| LFM3-VL-2B-DSpark-MLX-4bit (este) | 184 MB | 4 | 261 | 3,72 | LFM Open License v1.0 | Hugging Face (alexLam03) |
| LFM3-VL-2B-DSpark-MLX-6bit | 266 MB | 6 | 275 | 3,86 | LFM Open License v1.0 | Hugging Face (alexLam03) |
| LFM3-VL-2B-DSpark-MLX-8bit | 348 MB | 8 | 271 | 3,79 | LFM Open License v1.0 | Hugging Face (alexLam03) |
| LFM3-VL-2B-DSpark (BF16 original) | 655 MB | 16 | no disponible | 3,79 | LFM Open License v1.0 | Hugging Face (LiquidAI) |
| LFM3-VL-2B-DFlash2-MLX-4bit | no disponible | 4 | no disponible | no disponible | LFM Open License v1.0 | Hugging Face (alexLam03) |

La 4 bits es la opcion mas ligera de la familia DSpark, con una velocidad en graficos (261 tokens/s) practicamente identica a la de 8 bits (271) y 6 bits (275) dentro del ruido de muestreo, a cambio de una aceptacion ligeramente inferior en texto (2,10 frente a 2,18 en BF16). DFlash2 es la alternativa de Liquid AI para chips mas nuevos; no hay datos de rendimiento en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: debe usarse siempre acompanado de un modelo objetivo LFM3-VL-2B en formato MLX; por si solo no produce respuestas.
- La ganancia desaparece en texto sin imagen: 114 tokens/s frente a 116 sin drafter (x1,0).
- La conversion es no oficial y no cuenta con el respaldo de Liquid AI; el autor lo indica explicitamente.
- Licencia LFM Open License v1.0: limita el uso comercial a empresas con ingresos anuales de 10 millones de dolares o mas.
- El script incluido no soporta video.
- Los pesos en 4 bits pueden introducir diferencias minimas en empates de logits (menos de 0,125 logits) respecto a BF16, segun la prueba greedy del autor con la variante de 6 bits; no hay prueba equivalente publicada para la de 4 bits.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano del modelo ni la VRAM a partir de el.
- No hay informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados; estas propiedades dependen del modelo objetivo LFM3-VL-2B y no se documentan aqui.
- El port a Swift del drafter usado en las mediciones es propio del autor y no forma parte del repositorio, por lo que la reproducibilidad en Swift requiere trabajo adicional.
- Las diferencias de varios puntos porcentuales entre builds deben tratarse como ruido de muestreo, segun el propio autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alexLam03/LFM3-VL-2B-DSpark-MLX-4bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B-DSpark
- Modelo objetivo de referencia: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Objetivo MLX 8 bits: https://huggingface.co/LiquidAI/LFM3-VL-2B-MLX-8bit
- Variante DSpark 8 bits: https://huggingface.co/alexLam03/LFM3-VL-2B-DSpark-MLX-8bit
- Variante DSpark 6 bits: https://huggingface.co/alexLam03/LFM3-VL-2B-DSpark-MLX-6bit
- Variante DFlash2 8 bits: https://huggingface.co/alexLam03/LFM3-VL-2B-DFlash2-MLX-8bit
- Variante DFlash2 6 bits: https://huggingface.co/alexLam03/LFM3-VL-2B-DFlash2-MLX-6bit
- Variante DFlash2 4 bits: https://huggingface.co/alexLam03/LFM3-VL-2B-DFlash2-MLX-4bit
- mlx-swift-lm: https://github.com/ml-explore/mlx-swift-lm
- Licencia: https://huggingface.co/alexLam03/LFM3-VL-2B-DSpark-MLX-4bit/blob/main/LICENSE
