# Askesis/gemma-4-e2b-askesis-repas-4bit

## Resumen

Askesis/gemma-4-e2b-askesis-repas-4bit es un ajuste fino (LoRA) del modelo multimodal google/gemma-4-E2B-it de Google, especializado en el reconocimiento de alimentos a partir de fotografias de comidas y en la estimacion de sus valores nutricionales. El modelo lista los alimentos detectados en la imagen junto con su peso en gramos y sus valores por cada 100 g, y responde en frances. El ajuste se realizo con Unsloth y el resultado se convirtio al formato MLX en cuantizacion de 4 bits con grupos de 64, compatible con mlx-vlm.

El modelo resuelve una tarea concreta de vision por computador aplicada a nutricion: dado un plato, identificar ingredientes y cuantificar porciones y calorias. Esta pensado para su ejecucion local en hardware Apple Silicon gracias al formato MLX, lo que lo hace relevante para aplicaciones de seguimiento dietetico que requieran privacidad o funcionamiento sin conexion.

El repositorio ocupa 7.1 GB y la licencia del artefacto publicado es CC BY-NC-SA 4.0, aunque el modelo base de Google se distribuia bajo Apache 2.0. Los datos de entrenamiento combinan varios conjuntos publicos de imagenes de comidas, algunos con licencias no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) heredado de Gemma 4 E2B; no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | no disponible (el recuento no esta verificado y no se debe inferir del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, grupos de 64 (formato MLX) |
| Idiomas soportados | frances (entrenado y evaluado en frances); resto no disponible |
| Licencia | cc-by-nc-sa-4.0 (modelo base Apache 2.0) |
| Formato de pesos | safetensors (MLX, 4 bits) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un modelo multimodal de Google que procesa imagen y texto (pipeline image-text-to-text). Sobre esa base se aplico un ajuste fino con LoRA mediante Unsloth, orientado a la tarea de listar alimentos de una foto de comida con su peso y valores nutricionales por 100 g, en frances. Posteriormente se convirtio a MLX en cuantizacion de 4 bits con grupos de 64, en el mismo formato que mlx-community/gemma-4-e2b-it-4bit.

Los datos de entrenamiento provienen de varios conjuntos publicos: Nutrition5k (CVPR 2021, CC BY 4.0), SNAPMe (Nutrients 2023, CC BY-SA 4.0), NutritionVerse-Real (arXiv:2401.08598, CC BY-NC-SA 4.0), January Food Benchmark (arXiv:2508.09966, licencia no especificada), Food Portion Benchmark (ISSAI, CC BY-NC 4.0) y SimpleFood45 (CVPR Workshops 2024, CC BY-NC-ND 4.0). Se aplicaron modificaciones como usar solo fotos cenitales, traducir nombres de ingredientes al frances, eliminar sal y especias de menos de 3 g y normalizar los valores a 100 g. En algunos conjuntos se ocultaron ciertos valores nutricionales durante el entrenamiento (por ejemplo, valores nutricionales en Food Portion Benchmark y proteinas, carbohidratos y grasas en SimpleFood45).

## Capacidades

- Reconocimiento de alimentos en fotografias de comidas (image-text-to-text).
- Estimacion del peso en gramos de cada alimento detectado.
- Estimacion de valores nutricionales por cada 100 g.
- Generacion de respuestas conversacionales en frances sobre el contenido del plato.
- Capacidad multimodal heredada del modelo base Gemma 4 E2B (procesamiento de imagen y texto).
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: el ajuste esta orientado al frances; otros idiomas no disponibles.
- Modo thinking, vision adicional o audio: no disponible.

## Casos de uso

- Seguimiento dietetico personal: el usuario fotografia su plato y el modelo devuelve la lista de alimentos con gramos y valores por 100 g, permitiendo calcular la ingesta caloria y de macronutrientes sin subir la imagen a la nube gracias a la ejecucion local en MLX.
- Aplicaciones moviles o de escritorio en Apple Silicon: al estar en formato MLX 4 bits, puede integrarse en apps nativas de macOS/iOS que necesiten inferencia local con requisitos de memoria reducidos.
- Investigacion en nutricion y vision por computador: sirve como punto de partida ajustado en frances para experimentos de estimacion de porciones y evaluacion de modelos multimodales en tareas de comida.
- Asistencia a nutricionistas: procesamiento por lotes de fotografias de comidas para obtener estimaciones iniciales de ingredientes y pesos que el profesional revisa y corrige.
- Educacion alimentaria: herramientas que muestran a los usuarios la composicion aproximada de sus platos a partir de una foto, con fines divulgativos.
- Prototipado rapido de pipelines de analisis de comidas: el modelo puede combinarse con reglas o bases de datos nutricionales (USDA) para refinar las estimaciones antes de integrarlo en un producto.
- Evaluacion comparativa de modelos de estimacion de porciones: los resultados publicados sobre 295 platos nunca vistos permiten usarlo como referencia en estudios de benchmarking.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 295 platos nunca vistos (antes y despues del ajuste):

| Metrica | Antes | Despues |
|---|---|---|
| Respuestas legibles | 272/295 | 285/295 |
| Error medio (kcal) | 211 | 180 |
| Error mediano (kcal) | 109 | 94 |
| Error medio (%) | 61.5 | 58.1 |
| Error medio (g) | 140 | 118 |

Desglose por fuente de datos:

| Fuente | Respuestas legibles (antes) | Error medio (kcal) | Error medio (%) |
|---|---|---|---|
| Todas | 272/295 | 211 -> 180 | 61.5 -> 58.1 |
| JFB | 50/60 | 268 -> 241 | 59.4 -> 53.4 |
| Nutrition5k | 114/120 | 123 -> 109 | 50.7 -> 44.8 |
| Nutrition5k (lado) | 39/40 | 103 -> 92 | 99.0 -> 62.5 |
| NutritionVerse-Real | 28/30 | 606 -> 452 | 63.7 -> 58.2 |
| SNAPMe | 36/40 | 215 -> 205 | 62.5 -> 106.5 |
| SimpleFood45 | 5/5 | 89 -> 31 | 26.9 -> 11.8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 7.1 GB en cuantizacion de 4 bits, por lo que se requiere memoria suficiente para cargar esos pesos (no se debe inferir el tamano exacto a partir del recuento de parametros, que no esta verificado).
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (chips M1/M2/M3/M4 y superiores); no se proporcionan recomendaciones para GPUs NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para cargar los pesos de 4 bits, segun la informacion disponible.
- Opciones de despliegue: libreria mlx y mlx-vlm; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Askesis/gemma-4-e2b-askesis-repas-4bit | no disponible (base E2B) | no disponible | Error medio 180 kcal, 58.1 % en 295 platos | cc-by-nc-sa-4.0 | Hugging Face (50 descargas) |
| google/gemma-4-E2B-it | no disponible (E2B) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| mlx-community/gemma-4-e2b-it-4bit | no disponible (E2B) | no disponible | no disponible | Apache 2.0 (heredada del base) | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial del artefacto publicado, a pesar de que el modelo base de Google era Apache 2.0.
- Los datos de entrenamiento incluyen conjuntos con licencias no comerciales (NutritionVerse-Real CC BY-NC-SA 4.0, Food Portion Benchmark CC BY-NC 4.0, SimpleFood45 CC BY-NC-ND 4.0) y uno con licencia no especificada (January Food Benchmark), lo que refuerza las restricciones de uso.
- El modelo esta entrenado y evaluado en frances; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion en la identificacion de alimentos y en la estimacion de pesos y valores nutricionales; los errores medios publicados (180 kcal, 58.1 %) son elevados y el modelo no debe usarse como unica fuente en contextos clinicos.
- El error medio porcentual empeora en SNAPMe (de 62.5 % a 106.5 %) tras el ajuste, lo que indica variabilidad segun el tipo de imagen.
- En SimpleFood45 solo hay 5 platos de evaluacion, por lo que esa mejora tiene poca significacion estadistica.
- La cuantizacion a 4 bits puede degradar la precision respecto al modelo en precision completa; no se publican comparativas en ese sentido.
- No se dispone de informacion sobre sesgos, longitud de contexto efectiva ni latencia en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Askesis/gemma-4-e2b-askesis-repas-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Nutrition5k: https://github.com/google-research-datasets/Nutrition5k
- SNAPMe: https://doi.org/10.15482/USDA.ADC/1528346
- NutritionVerse-Real: https://www.kaggle.com/datasets/nutritionverse/nutritionverse-real
- January Food Benchmark: https://github.com/January-ai/food-scan-benchmarks
- Food Portion Benchmark: https://huggingface.co/datasets/issai/Food_Portion_Benchmark
- SimpleFood45: https://huggingface.co/datasets/purdueviperlab/SimpleFood45
- Articulo NutritionVerse-Real: https://arxiv.org/abs/2401.08598
- Articulo January Food Benchmark: https://arxiv.org/abs/2508.09966
