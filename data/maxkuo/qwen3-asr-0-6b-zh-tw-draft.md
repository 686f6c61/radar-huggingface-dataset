# Maxkuo/Qwen3-ASR-0.6B-zh-TW-draft

## Resumen

Qwen3-ASR-0.6B-zh-TW-draft es un modelo borrador (draft model) de 21 millones de parámetros publicado por Maxkuo, pensado para acelerar la decodificación de Maxkuo/Qwen3-ASR-0.6B-zh-TW, un modelo de reconocimiento automático del habla (ASR) basado en Qwen3. Su función no es transcribir audio por sí mismo, sino proponer tokens candidatos que el modelo base verifica en una sola pasada dentro de un esquema de decodificación especulativa: solo se conservan las propuestas que el modelo principal acepta, de modo que la salida final es idéntica a la que produciría Qwen3-ASR sin el borrador.

La relevancia de este lanzamiento está en la ganancia de velocidad medida: entre 1,8 y 2,9 veces más rápido en NVIDIA y entre 1,5 y 2,3 veces en Apple M5 con MLX (modelo base en 8 bits). El borrador lee estados internos intermedios del modelo base —concretamente la capa 21 de Qwen3-ASR en las posiciones de audio— en lugar de los estados de entrada de la última capa (capa 27), lo que mejora la tasa de aceptación de 3,20 a 3,44 tokens por ronda con 5 conjeturas.

El proyecto se publica junto con un informe técnico (EchoDraft), una demo interactiva y una línea base EAGLE-3 para comparación, y sus pesos funcionan tanto en PyTorch como en MLX. El repositorio ocupa 0,2 GB e incluye el archivo de pesos en `float16` junto con la lista de los 32 768 identificadores de token sobre los que puntúa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Un único bloque: atención sobre los estados de audio de Qwen3-ASR con RoPE del modelo base, seguido de capa feed-forward, sin self-attention |
| Parametros totales | 21.008.640 (~21 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible. Depende del modelo base Qwen3-ASR-0.6B-zh-TW, con el que se usa conjuntamente |
| Tipos de cuantizacion | Los pesos se publican en `float16`. El modelo base asociado dispone de versión en 8 bits para MLX (`Qwen3-ASR-0.6B-zh-TW-mlx-q8`) |
| Idiomas soportados | zh (mandarín), en |
| Licencia | CC BY-SA 4.0 (el modelo base Qwen3-ASR se distribuye bajo Apache-2.0, incluido en el repo como `LICENSE-APACHE-2.0`) |
| Formato de pesos | safetensors (`model.safetensors`, 42 215 288 bytes, SHA-256 `2f5432a1beb9850c407d581fccc129a71f95e1758a63e3fe8b5d892b029a06fc`); convertible a MLX |
| Libreria | pytorch (compatible con MLX) |
| Tamano del repo | 0,2 GB |
| Modelo base | Maxkuo/Qwen3-ASR-0.6B-zh-TW |

## Arquitectura y entrenamiento

El borrador es un modelo auxiliar de un solo bloque que, tras cada token aceptado por Qwen3-ASR-0.6B-zh-TW, recibe: el estado oculto final del modelo base en esa posición (tras la normalización final), las salidas de las capas 7, 14 y 21, el token recién elegido por Qwen, y los estados ocultos de las posiciones de audio del prompt tomados tras la capa 21 (`hidden_states[21]`). Estos últimos los calcula Qwen al procesar el prompt, por lo que el borrador los obtiene sin coste adicional. El bloque aplica atención sobre esos estados de audio con el RoPE de Qwen y una capa feed-forward. Al no tener self-attention, no mantiene ninguna caché que crezca durante la decodificación: de ahí la denominación "cache-free" del informe EchoDraft.

El borrador conjetura un token por vez y puntúa únicamente sobre los 32 768 tokens más frecuentes en sus transcripciones de entrenamiento (el 99,88 % de ellos), reutilizando la matriz de embeddings del propio Qwen. En los experimentos del informe, con los mismos ajustes (modelo base 0.6B-zh-TW, un bloque, 10 épocas, tres semillas), el número de tokens por ronda con 5 conjeturas pasó de 2,83 al leer la salida del codificador de audio tras el proyector, a 3,20 al leer los estados que entran en la última capa (capa 27, lanzamiento anterior) y a 3,44 al leer la capa 21. Las capas 18 a 21 resultaron las mejores en audio de entrenamiento reservado, tanto más superficiales como más profundas rindieron peor. En el modelo de 1,7B, la capa 21 superó a la salida del proyector entre 0,66 y 1,14 tokens por ronda en los mismos conjuntos. El número total de tokens de entrenamiento y la composición exacta del dataset no se detallan en la información disponible, aparte de la mención de transcripciones de reuniones y datasets como AliMeeting, AISHELL-4, Common Voice 19 y AMI empleados en evaluación.

## Capacidades

- Predicción especulativa de tokens para decodificación de ASR en modelos Qwen3-ASR (0.6B y también validada en el 1,7B según el informe).
- Verificación en una sola pasada por parte del modelo base, que decide cada token; el borrador no altera la transcripción más allá de la precisión numérica.
- Funcionamiento sin caché de self-attention, con coste de memoria constante durante la decodificación.
- Compatibilidad con PyTorch sobre GPU NVIDIA y con MLX sobre Apple Silicon (M5), usando los mismos pesos.
- Soporte para flujos de transcripción con VAD (instalación opcional `[vad]`).
- Puntuación restringida a los 32 768 tokens más frecuentes del dominio de entrenamiento.
- No realiza reconocimiento de voz por cuenta propia; no es un `assistant_model` directo para transformers ni vLLM.

## Casos de uso

- Transcripción de reuniones en mandarín en entornos con GPU: combinado con Qwen3-ASR-0.6B-zh-TW, reduce el tiempo de decodificación entre 1,8 y 2,9 veces en NVIDIA, lo que permite procesar grabaciones de AliMeeting o AISHELL-4 con latencia menor sin cambiar las transcripciones.
- Reconocimiento en tiempo real o casi real en servidores con RTX 3060 Ti: la demo del repositorio muestra transcripciones de AliMeeting ejecutándose en esa GPU con 5 conjeturas por ronda, lo que hace viable la transcripción en directo de reuniones con presupuesto de hardware moderado.
- Despliegue local en Mac con Apple Silicon: con la versión MLX en 8 bits del modelo base, el borrador acelera la decodificación entre 1,5 y 2,3 veces en un M5, útil para aplicaciones de dictado o transcripción offline en portátiles.
- Integración en pipelines de transcripción por lotes: al acelerar la fase de decodificación, reduce el coste por hora de audio en flujos que procesan grandes volúmenes de grabaciones (reuniones, entrevistas, conjuntos de datos de investigación).
- Evaluación de técnicas de decodificación especulativa: el lanzamiento incluye una línea base EAGLE-3 publicada y el informe técnico, lo que permite a investigadores reproducir y comparar métodos de decodificación sin caché sobre ASR.
- Transcripción de mandarín de Taiwán y de inglés en reuniones: el modelo se ha evaluado sobre Common Voice 19 test (300 frases de mandarín taiwanés leído) y AMI (913 frases de inglés) sin usarse para entrenamiento, con 3,81 y 3,25 tokens por ronda respectivamente con 5 conjeturas.
- Prototipado en proyectos con presupuesto de VRAM ajustado: con 21 M de parámetros en `float16` y sin caché creciente, el borrador añade una huella de memoria mínima al modelo base de 0,6B.

## Benchmarks y rendimiento

Número medio de tokens que Qwen avanza por ronda, incluyendo el que siempre genera él mismo. Sin borrador, el valor es 1.

| Audio | 1 conjetura | 2 conjeturas | 3 conjeturas | 5 conjeturas |
|---|---|---|---|---|
| Reuniones en mandarín, campo lejano (AliMeeting, 1.101 segmentos) | 1,76 | 2,36 | 2,82 | 3,38 |
| Reunión en mandarín (AISHELL-4 test, 211 segmentos) | 1,77 | 2,35 | 2,78 | 3,31 |
| Mandarín taiwanés leído (Common Voice 19 test, 300 frases) | 1,83 | 2,48 | 3,08 | 3,81 |
| Reuniones en inglés (AMI, 913 frases) | 1,74 | 2,33 | 2,72 | 3,25 |

Ninguno de estos conjuntos se empleó en entrenamiento, salvo el caso de Common Voice 19 test, que comparte corpus con parte de los datos de entrenamiento (hablantes distintos; ninguna de las 300 frases de test aparece completa en los datos de entrenamiento).

Comparación de variantes de lectura de estados (tokens por ronda con 5 conjeturas, media de los cuatro conjuntos anteriores, Qwen3-ASR-0.6B-zh-TW, un bloque, 10 épocas, tres semillas):

| Estados leídos por el borrador | Tokens por ronda |
|---|---|
| Salida del codificador de audio tras el proyector | 2,83 |
| Entrada a la última capa de Qwen (capa 27, versión anterior) | 3,20 |
| Capa 21 de Qwen (esta versión) | 3,44 |

Mejora de velocidad comunicada: 1,8 a 2,9 veces en NVIDIA y 1,5 a 2,3 veces en Apple M5 (MLX, Qwen en 8 bits). La diferencia en tasa de errores de palabra queda dentro del rango de precisión numérica.

## Requisitos de hardware

- VRAM: el borrador ocupa 0,2 GB en el repositorio (pesos en `float16` de 42,2 MB más los 32 768 identificadores de token); el modelo base Qwen3-ASR-0.6B-zh-TW determina la mayor parte del consumo de memoria.
- GPU recomendadas: NVIDIA con PyTorch (la demo oficial se ejecuta en una RTX 3060 Ti); Apple Silicon con MLX (medido en M5). El informe también valida el método en el modelo base de 1,7B.
- GPU de consumo: sí, cabe en tarjetas de gama media como la RTX 3060 Ti, tanto el borrador como el modelo base de 0,6B.
- Opciones de despliegue: PyTorch (GPU NVIDIA) y MLX (Apple Silicon). El autor indica explícitamente que no es un `assistant_model` directo para transformers ni para vLLM; para integrarlo en un bucle propio se parte de `decode_chunk` en el repositorio de GitHub, que lee la capa desde `config.json`.
- Latencia y throughput: la métrica publicada es la de tokens por ronda (ver tabla de benchmarks), con ganancias de 1,8 a 2,9 veces en NVIDIA y 1,5 a 2,3 veces en M5. El número de conjeturas por ronda configurable en la herramienta de prueba es de 5 en NVIDIA y de 4 en el ejemplo de MLX.
- Instalación: `uv pip install --torch-backend=auto "qwen3-asr-draft[vad] @ git+https://github.com/maxkuo-gc/qwen3-asr-draft"` para NVIDIA, o `uv pip install -e ".[vad]" mlx-qwen3-asr` en el clon del repositorio para MLX.

## Comparativa con modelos similares

| Modelo | Parámetros | Función | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Maxkuo/Qwen3-ASR-0.6B-zh-TW-draft | ~21 M | Borrador de decodificación especulativa (capa 21) | no disponible | 3,44 tokens/ronda con 5 conjeturas (0,6B); 1,8-2,9x en NVIDIA | CC BY-SA 4.0 | Hugging Face, PyTorch y MLX |
| Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3 | no disponible | Línea base EAGLE-3 de decodificación especulativa | no disponible | Resultados en el informe EchoDraft | no disponible en la información | Hugging Face |
| Versión anterior del borrador (capa 27) | ~21 M (mismo diseño) | Borrador de decodificación especulativa | no disponible | 3,20 tokens/ronda con 5 conjeturas | CC BY-SA 4.0 | Sustituida por esta versión |
| Maxkuo/Qwen3-ASR-0.6B-zh-TW | 0,6B (según denominación) | Modelo ASR completo | no disponible | Tasa de errores de referencia del repositorio | no disponible | Hugging Face (también versión MLX 8 bits) |

## Limitaciones y advertencias

- No es un modelo de reconocimiento de voz: no puede transcribir por sí solo y solo funciona con Qwen3-ASR-0.6B-zh-TW (versión de precisión completa o versión MLX en 8 bits).
- No es un `assistant_model` directo para transformers ni para vLLM; requiere el bucle de decodificación del repositorio (`decode_chunk`).
- Puntúa solo sobre los 32 768 tokens más frecuentes de sus transcripciones de entrenamiento, por lo que el vocabulario fuera de ese conjunto no puede proponerse como conjetura.
- Idiomas: únicamente chino (mandarín) e inglés. No hay evidencia de soporte para otras lenguas ni de dialectos fuera del mandarín taiwanés evaluado.
- Riesgo de alucinación: no aplica en el sentido habitual, ya que el modelo base decide cada token; las conjeturas no aceptadas se descartan. Las diferencias en tasa de errores de palabra quedan dentro del rango de precisión numérica.
- Sesgos: el vocabulario restringido y el dominio de entrenamiento (reuniones y lectura) pueden desplazar la tasa de aceptación a la baja en audio fuera de ese dominio; no hay datos publicados sobre dominios acústicos distintos.
- Licencia CC BY-SA 4.0: obliga a atribución y a compartir derivados bajo la misma licencia, lo que puede condicionar la distribución comercial de productos que incluyan el borrador. El modelo base Qwen3-ASR se distribuye bajo Apache-2.0.
- La evaluación de Common Voice 19 test comparte corpus con parte de los datos de entrenamiento (hablantes distintos), por lo que sus cifras deben interpretarse con esa cautela.
- La demo publicada en el repositorio incluye transcripciones de AliMeeting bajo la misma licencia CC BY-SA 4.0; verificar los términos antes de reutilizar contenidos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-draft
- Modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW
- Versión MLX en 8 bits del modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-mlx-q8
- Línea base EAGLE-3: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3
- Informe técnico EchoDraft (PDF): https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-draft/blob/main/EchoDraft-report.pdf
- Demo interactiva (Space): https://huggingface.co/spaces/Maxkuo/echodraft
- Repositorio de código (entrenamiento y prueba): https://github.com/maxkuo-gc/qwen3-asr-draft
