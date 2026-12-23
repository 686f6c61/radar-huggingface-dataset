# 3h4x/Kotlet-112K

## Resumen

Kotlet-112K es un modelo de lenguaje de tipo Llama entrenado desde cero por el usuario 3h4x, con 111.696 parametros totales y una ventana de contexto de 256 tokens. Se entrenó sobre 30 millones de tokens del dataset Cosmopedia (subconjuntos stories, openstax, stanford y web_samples_v2) en aproximadamente 35 segundos sobre una unica GPU Apple Silicon. No es un modelo pensado para uso productivo: el propio autor lo describe como un "juguete de investigacion" para estudiar hasta donde puede reducirse un modelo en el SLM Efficiency Leaderboard y que mide realmente la metrica de esa clasificacion a esta escala.

Arquitectura: `LlamaForCausalLM` con embeddings de entrada y salida compartidos, 3 capas, dimension oculta de 48, 4 cabezas de atencion (2 cabezas key-value, tamano de cabeza 12), MLP SwiGLU de 96 y vocabulario BPE byte-level de 1.024 tokens con digitos separados. Licencia Apache 2.0, solo ingles.

Su relevancia es metodologica: es un punto de referencia extremo para evaluar modelos miniatura y detectar cuando los benchmarks miden capacidad real frente a coincidencias estadisticas (una simple tabla de bigramas obtiene puntuaciones similares en varias tareas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only), embeddings de entrada y salida compartidos |
| Parametros totales | 111.696 (embeddings compartidos contados una vez) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Detalles adicionales de arquitectura: 3 capas, hidden size 48, 4 cabezas de atencion, 2 cabezas key-value, head size 12, MLP size 96 con SwiGLU, vocabulario de 1.024 tokens BPE byte-level con digitos divididos.

## Arquitectura y entrenamiento

Modelo transformer decoder-only estilo Llama con embeddings de entrada y salida atados. El vocabulario es extremadamente pequeno (1.024 tokens BPE byte-level) y el contexto se limita a 256 tokens. La configuracion completa (3 capas, hidden 48, 4 cabezas con GQA de 2 KV heads, MLP SwiGLU de 96) es coherente con un experimento de eficiencia a escala minima.

Entrenamiento: 29.999.104 tokens (3.662 pasos x 32 secuencias x 256 tokens), una sola pasada, sin repeticion de tokens. Datos: primer fichero parquet de cuatro subconjuntos de Cosmopedia (stories, openstax, stanford, web_samples_v2), mezclados con igual numero de secuencias de cada subconjunto en cada paso. El tokenizador se entrenó con 30.000 documentos de FineWeb-Edu (sample/10BT). Receta: AdamW (beta 0.9 y 0.95), learning rate 3e-3 con 100 pasos de warm-up y decaimiento coseno hasta 3e-4, weight decay 0.1 en matrices, gradient clipping 1.0, batch 32, float32, semilla 1. No se incluyó ningun dato de benchmarks en entrenamiento (sin splits de HellaSwag, ARC ni PIQA, ni texto en formato de opcion multiple) y no se realizo comprobacion de solapamiento n-grama entre Cosmopedia y los benchmarks. Los hiperparametros se eligieron sobre un conjunto de desarrollo formado por los splits de entrenamiento de los cuatro benchmarks; los conjuntos de evaluacion se puntuaron una sola vez tras fijar todas las decisiones.

## Capacidades

- Generacion de texto autoregresiva basica, condicionada a un contexto maximo de 256 tokens.
- No dispone de tool calling ni function calling documentados.
- No dispone de soporte de agentes ni de razonamiento multi-paso.
- Solo ingles; sin capacidades multilingues.
- Sin modo de razonamiento extendido, vision, audio ni otras capacidades especiales.
- El propio autor indica que es un modelo de investigacion, no un generador de texto util: las puntuaciones estan unos pocos puntos por encima del azar.

## Casos de uso

- Estudio de evaluacion de modelos miniatura: usar Kotlet-112K como punto de referencia extremo en el SLM Efficiency Leaderboard para analizar que mide la metrica S en el limite de 100K parametros.
- Investigacion sobre lineas base estadisticas: comparar sus puntuaciones con una tabla de bigramas (add-1 smoothing) entrenada sobre los mismos 30M tokens para detectar tareas donde los benchmarks no distinguen un modelo de un conteo simple.
- Analisis de varianza entre semillas: el autor publica tres semillas con receta identica (S = 2.17, 1.60 y 1.43), util para estimar el error estandar (~±0.9) de evaluaciones a esta escala.
- Reproducibilidad de recetas de entrenamiento: el script completo (preparacion de datos, entrenamiento, scoring y baselines) esta publicado, lo que permite reproducir el experimento en una GPU Apple Silicon en menos de un minuto.
- Docencia sobre tokenizacion y vocabulario reducido: el vocabulario de 1.024 tokens BPE byte-level con digitos separados sirve para ilustrar el efecto de un vocabulario minimo en modelos de lenguaje.
- Pruebas de infraestructura de evaluacion: ejecutar `lm-evaluation-harness` contra un checkpoint de 111K parametros es util para validar pipelines de evaluacion, configuraciones de `max_length` y manejo de contextos muy cortos.

## Benchmarks y rendimiento

Evaluacion zero-shot con lm-evaluation-harness 0.4.13, metrica `acc_norm` en porcentaje. HellaSwag y PIQA sobre splits de validacion; ARC-Easy y ARC-Challenge sobre splits de test.

| Modelo | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | S |
|---|---|---|---|---|---|
| Kotlet-112K (seed 1, checkpoint evaluado) | 25.57 | 27.48 | 27.22 | 51.31 | 2.17 |
| Misma receta, seed 2 | 25.46 | 27.36 | 26.79 | 50.71 | 1.60 |
| Misma receta, seed 3 | 25.94 | 27.82 | 26.88 | 49.95 | 1.43 |
| Tabla de bigramas sobre los mismos 30M tokens (add-1 smoothing) | 25.23 | 27.44 | 26.96 | 48.64 | 0.18 |

S es la media corregida por azar del leaderboard: ((HS-25)/0.75 + ((ARC-E-25)/0.75 + (ARC-C-25)/0.75)/2 + (PIQA-50)/0.5) / 3. El error estandar de S en estos conjuntos es aproximadamente ±0.9, principalmente por las 1.838 preguntas de PIQA. La semilla 1 fue el checkpoint elegido antes de puntuar los conjuntos de evaluacion; la media de las tres semillas es 1.73.

Nota de ejecucion: 19 opciones de respuesta de PIQA superan el contexto de 256 tokens del modelo; el harness las rechaza con la longitud por defecto, por lo que esas posiciones se puntuaron fuera del rango entrenado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en float32 (111.696 parametros x 4 bytes ≈ 447 KB de pesos, mas overhead de activaciones y del runtime de transformers).
- GPU recomendadas: cualquier GPU; el autor lo entrenó en una GPU Apple Silicon en 35 segundos. No requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU consumer, incluso en CPU y en dispositivos de muy baja memoria.
- Opciones de despliegue: `transformers` (libreria principal, con `AutoModelForCausalLM` y `AutoTokenizer`); el repo esta etiquetado con `text-generation-inference` y `endpoints_compatible`. No hay ficheros GGUF publicados, por lo que llama.cpp u Ollama requeririan conversion previa.
- Latencia y throughput estimados: no disponibles. El unico dato temporal publicado es el entrenamiento (35 segundos para 30M tokens en una GPU Apple Silicon).

## Comparativa con modelos similares

No hay modelos comparables publicados con los que contrastar directamente en la informacion disponible. La unica linea base proporcionada por el autor es una tabla de bigramas (add-1 smoothing) entrenada sobre los mismos 30M tokens, que obtiene puntuaciones cercanas en HellaSwag, ARC-Easy y ARC-Challenge y ligeramente inferiores en PIQA (48.64 frente a 51.31).

| Modelo | Parametros | Contexto | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | Licencia |
|---|---|---|---|---|---|---|---|
| Kotlet-112K (seed 1) | 111.696 | 256 | 25.57 | 27.48 | 27.22 | 51.31 | Apache 2.0 |
| Tabla de bigramas (30M tokens) | n/a | n/a | 25.23 | 27.44 | 26.96 | 48.64 | n/a |
| Otros modelos de ~100K parametros | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta practicamente en el nivel del azar en las cuatro pruebas evaluadas: HellaSwag esta en azar, en ARC una tabla de bigramas obtiene lo mismo y en PIQA supera a la tabla de bigramas pero dentro de un error estandar del azar.
- Riesgo de alucinacion muy alto: no comprende texto y no debe usarse para nada que requiera comprension.
- Contexto muy limitado (256 tokens); posiciones mas alla de 256 nunca se entrenaron y 19 items de PIQA quedan fuera de ese rango.
- Solo ingles; sin capacidades multilingues.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no es funcionalmente util en produccion.
- Caveat de evaluacion: los hiperparametros se ajustaron sobre los splits de entrenamiento de los benchmarks y no se realizo comprobacion de solapamiento n-grama entre Cosmopedia y los benchmarks; el autor lo advierte explicitamente.
- Uso previsto: estudiar modelos diminutos y metodologia de evaluacion, no generacion de texto real.

## Enlaces

- Hugging Face: https://huggingface.co/3h4x/Kotlet-112K
- Codigo (preparacion de datos, entrenamiento, scoring y baselines): https://github.com/3h4x/3h4x.github.io/blob/master/scripts/2026-12-23-kotlet.py
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
