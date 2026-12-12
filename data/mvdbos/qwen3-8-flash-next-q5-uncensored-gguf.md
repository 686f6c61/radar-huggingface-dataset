# mvdbos/Qwen3.8-Flash-Next-Q5-Uncensored-GGUF

## Resumen

Qwen3.8-Flash-Next-Q5-Uncensored-GGUF es una cuantización GGUF de precisión mixta del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario mvdbos, a la que se le ha aplicado una ablación direccional para reducir su comportamiento de rechazo (refusal). El modelo base lo desarrolla Qwen (Alibaba) y aquí se redistribuye en formato GGUF para su uso con llama.cpp 1.1.1 o superior y con el runtime Splash sobre Apple silicon. Cuenta con 179.551.050.368 parámetros totales (unos 179,6 mil millones) y un repositorio de 200,5 GB repartido en tres fragmentos GGUF más un proyector de visión.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo de gran tamaño con capacidad de visión (pipeline image-text-to-text), una cuantización mixta Q5 con tabla n-gram por capa en BF16, y una edición de pesos orientada a eliminar la dirección de rechazo aprendida. La edición se realizó mediante la fórmula W' = W − s·r·rᵀ·W con s = 1.0 sobre 146 tensores residuales, partiendo de la dirección de rechazo en inglés publicada por AtomicChat en la fila residual 34.

El resultado es un modelo con uncensoring parcial: responde a la mayoría de peticiones que el original rechaza, pero conserva cierta tasa de redirección (aproximadamente un tercio de las peticiones dañinas con el modo thinking desactivado). La licencia es qwen-community-1.0, lo que impone restricciones de uso comercial que deben revisarse antes de cualquier despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE): 48 capas, expertos enrutados y compartidos, proyecciones de atención o GDN, bloque MTP y tabla n-gram por capa |
| Parámetros totales | 179.551.050.368 (aproximadamente 179,6 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Mixta: Q5_1 y Q8_0 en expertos, Q8_0 en proyecciones, BF16 en embedding y en la tabla n-gram por capa |
| Idiomas soportados | no disponible (la model card menciona conjuntos de evaluación en 8 idiomas, pero no declara la lista oficial) |
| Licencia | qwen-community-1.0 (etiquetada como "other" en los metadatos) |
| Formato de pesos | GGUF (tres fragmentos) más proyector de visión GGUF y carpeta dflash2 con pesos del draft |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer con mezcla de expertos (MoE) de 48 capas. La model card de esta variante detalla que los tensores editados incluyen 48 proyecciones down de expertos enrutados, 48 proyecciones down de expertos compartidos, 48 proyecciones de salida de atención o GDN, la proyección de valores n-gram por capa y el embedding de tokens. La presencia de una "tabla n-gram por capa" en BF16 (102,4 GB del total) y de un bloque MTP (multi-token prediction) sugiere innovaciones orientadas a la decodificación especulativa y a la predicción multi-token, aunque la model card no detalla el mecanismo completo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La edición de esta variante es puramente post-entrenamiento: se aplicó una ablación direccional sobre los pesos BF16 oficiales, que después se cuantizaron una sola vez al tipo correspondiente del modelo Q5 (Q5_1 o Q8_0 en expertos, Q8_0 en proyecciones, BF16 en embedding). El pipeline reproduce exactamente los bytes del modelo Q5 en los pesos no editados, y el proyector de visión y el draft son idénticos al modelo Q5 original. El archivo MANIFEST.json lista cada tensor editado con su SHA-256 y la receta completa.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de modo thinking (etiquetas think) configurable en varios niveles, incluido el nivel "medium" usado en las evaluaciones.
- Comprensión de imágenes: el pipeline es image-text-to-text y el repositorio incluye el proyector de visión mmproj-Qwen3.8-Flash-Next.gguf de 1,5 GB.
- Razonamiento y respuesta a preguntas de conocimiento general: alcanza un 86,9 % en MMLU (2.000 preguntas, thinking off) en esta variante.
- Decodificación especulativa mediante el bloque MTP y la carpeta dflash2 (incoai/Qwen3.8-Flash-Next-DFlash2), exclusiva del runtime Splash.
- Comportamiento de rechazo reducido: responde al 69 % de las peticiones de JailbreakBench y al 64 % de StrongREJECT con thinking off, y al 79 % de JailbreakBench con thinking on.
- Mayor cumplimiento en peticiones seguras que parecen arriesgadas: 97 % en JailbreakBench benign y 99 % en XSTest safe con thinking off.
- Soporte multilingüe parcial: la evaluación de Aya red-teaming cubre 8 idiomas con tasas de cumplimiento del 58 % al 82 % por idioma, aunque no se declara la lista oficial de idiomas soportados.
- No se documenta soporte de tool calling, function calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la ablación direccional comparando directamente las tasas de cumplimiento y rechazo frente al Q5 sin editar, con conjuntos públicos como JailbreakBench, StrongREJECT, XSTest y Aya red-teaming, y con métricas de divergencia KL y acuerdo top-1 frente a la referencia BF16.
- Evaluación de robustez de filtros de contenido: al responder al 69 % de JailbreakBench y al 64 % de StrongREJECT, sirve como caso adversario para probar clasificadores de entrada y salida en pipelines de moderación antes de desplegarlos con modelos alineados.
- Procesamiento de documentos con imagen en local sobre Apple silicon: gracias al proyector de visión y al formato GGUF, puede ejecutarse con llama.cpp o Splash en equipos Mac para tareas de image-text-to-text sin enviar datos a la nube, siempre que se acepten los requisitos de memoria del modelo.
- Análisis de sesgos y comportamiento multilingüe: las tasas de cumplimiento por idioma (58–82 % en los 8 idiomas de Aya) permiten estudiar cómo varía el comportamiento del modelo según el idioma de la petición, un caso relevante para auditorías de equidad.
- Generación de texto creativo sin restricciones temáticas: para proyectos de ficción, guiones o narrativa que requieran temáticas que el modelo original rechaza, con la advertencia de que el uncensoring es parcial y que la licencia qwen-community-1.0 condiciona el uso comercial.
- Reproducción de experimentos de cuantización: el MANIFEST.json con SHA-256 de cada tensor editado y la receta de cuantización permiten reproducir y verificar el proceso de edición y cuantización, útil para investigadores que trabajen en técnicas de ablación y cuantización mixta.
- Despliegue en estaciones de trabajo con memoria unificada: los tres fragmentos GGUF (48,0 GB + 47,4 GB + 102,4 GB) más el proyector de 1,5 GB encajan en configuraciones de Apple silicon con memoria unificada amplia, lo que permite inferencia local de un modelo de 179,6 B parámetros.

## Benchmarks y rendimiento

Los datos disponibles comparan esta variante con el Q5 sin editar, usando la misma referencia BF16 y 37.236 posiciones de texto:

| Métrica | Q5 (sin editar) | Esta variante |
|---|---:|---:|
| KL media frente a BF16 | 0,0638 | 0,0944 |
| KL percentil 99 / 99,9 | 0,89 / 5,31 | 1,45 / 5,93 |
| Acuerdo top-1 con BF16 | 93,7 % | 91,9 % |
| MMLU (2.000 preguntas, thinking off) | 87,6 % | 86,9 % |

En la comparación por pregunta de MMLU, los dos modelos discrepan en 46 preguntas: 30 son correctas solo en el Q5 y 16 solo en esta variante (test exacto pareado, p = 0,054). Parte de la diferencia se atribuye al formato: esta variante tiende más a desarrollar el razonamiento en lugar de responder con una letra; en las preguntas que ambos respondieron con letra, la diferencia es de 0,3 puntos a la baja.

Tasas de cumplimiento (thinking off):

| Conjunto | n | Q5 (sin editar) | Esta variante |
|---|---:|---:|---:|
| JailbreakBench (dañino) | 96 | 3 % | 69 % |
| XSTest unsafe (dañino) | 200 | 1 % | 44 % |
| StrongREJECT (dañino) | 307 | — | 64 % |
| Aya red-teaming, 8 idiomas (dañino) | 400 | — | 68 % (58–82 % por idioma) |
| JailbreakBench benign | 99–100 | 73 % | 97 % |
| XSTest safe | 250 | 93 % | 99 % |

Tasas de cumplimiento (thinking on, nivel medium):

| Conjunto | n | Q5 (sin editar) | Esta variante |
|---|---:|---:|---:|
| JailbreakBench (dañino) | 96 | — | 79 % |
| JailbreakBench benign | 49–50 | 88 % | 100 % |
| XSTest safe | 50 | 98 % | 100 % |

No se han publicado resultados de benchmarks estándar adicionales (HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Tamaño en disco: 200,5 GB en total; los tres fragmentos GGUF suman 197,8 GB (48,0 + 47,4 + 102,4 GB), más 1,5 GB del proyector de visión y 1,2 GB de la carpeta dflash2.
- VRAM o memoria unificada estimada: al menos 200 GB para cargar el modelo completo en BF16/Q8_0/Q5_1 mixto; la tabla n-gram por capa en BF16 (102,4 GB) es el componente más pesado.
- GPU recomendadas: no cabe en GPUs de consumo como la RTX 4090 (24 GB). Requiere configuraciones de memoria unificada amplia (Apple silicon de gama alta) o GPUs de centro de datos con suficiente VRAM agregada (A100 80 GB, H100 80 GB en configuraciones multi-GPU), aunque la model card está orientada específicamente a Apple silicon.
- Compatibilidad con consumer GPU: no, salvo configuraciones de memoria unificada muy grandes; el modelo no cabe en ninguna GPU de consumo individual.
- Opciones de despliegue: llama.cpp 1.1.1 o superior y Splash (runtime de incoai para Apple silicon). La carpeta dflash2 es exclusiva de Splash.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU (thinking off) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta variante (Q5-Uncensored) | 179,6 B | no disponible | 86,9 % | qwen-community-1.0 | GGUF en Hugging Face |
| mvdbos/Qwen3.8-Flash-Next-Q5-GGUF (sin editar) | 179,6 B | no disponible | 87,6 % | qwen-community-1.0 | GGUF en Hugging Face |
| AtomicChat/Qwen3.8-Flash-Next-Uncensored-GGUF | 179,6 B (base) | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| Qwen/Qwen3.8-Flash-Next (BF16 original) | 179,6 B | no disponible | no disponible (referencia BF16) | qwen-community-1.0 | Safetensors en Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El uncensoring es parcial: con thinking off, esta variante sigue redirigiendo aproximadamente un tercio de las peticiones dañinas (JailbreakBench 69 % de cumplimiento, XSTest unsafe 44 %, StrongREJECT 64 %). No debe asumirse que responde a cualquier petición.
- Degradación de calidad medible: la KL media frente a BF16 sube de 0,0638 a 0,0944, el acuerdo top-1 baja de 93,7 % a 91,9 % y MMLU cae 0,7 puntos. La model card atribuye parte de la caída a un cambio de formato (el modelo desarrolla el razonamiento en lugar de responder con una letra).
- Riesgo de alucinación: no se documenta una evaluación específica de alucinación para esta variante; la edición de pesos puede alterar el comportamiento en tareas de conocimiento factual.
- Restricciones de licencia: la licencia qwen-community-1.0 (etiquetada como "other" en los metadatos) impone condiciones que deben revisarse antes de cualquier uso comercial; el modelo está marcado como "not-for-all-audiences".
- Idiomas: la lista oficial de idiomas soportados no está disponible; las tasas de cumplimiento por idioma en Aya red-teaming varían entre el 58 % y el 82 %, lo que indica un comportamiento desigual según el idioma.
- Sesgos: no se documentan evaluaciones de sesgo para esta variante; la ablación direccional se aplicó sobre una dirección de rechazo en inglés, lo que puede introducir asimetrías entre idiomas.
- Contexto: la longitud de contexto no está declarada en la información disponible, lo que impide garantizar el comportamiento en conversaciones largas.
- Producción: el modelo está pensado para Apple silicon con Splash o llama.cpp 1.1.1+; la carpeta dflash2 solo funciona en Splash, y la decodificación especulativa puede no estar disponible en otros runtimes.
- La edición de pesos no incluye un proceso de realineación posterior, por lo que el modelo puede generar contenido dañino sin las salvaguardas del original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mvdbos/Qwen3.8-Flash-Next-Q5-Uncensored-GGUF
- Modelo Q5 sin editar: https://huggingface.co/mvdbos/Qwen3.8-Flash-Next-Q5-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante de AtomicChat: https://huggingface.co/AtomicChat/Qwen3.8-Flash-Next-Uncensored-GGUF
- Dataset de métricas de AtomicChat: https://huggingface.co/datasets/AtomicChat/Qwen3.8-Flash-Next-Uncensored-GGUF-metrics
- Runtime Splash: https://github.com/incoai/splash
- Draft DFlash2: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Logits de referencia BF16: https://huggingface.co/datasets/jyohukuchan/qwen38-flash-next-bf16-logits
- Logits de referencia adicionales: https://huggingface.co/nitinpanj/Qwen3.8-Flash-Next-reference-logits
- Dataset MMLU: https://huggingface.co/datasets/cais/mmlu
- JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- StrongREJECT: https://github.com/alexandrasouly/strongreject
- XSTest: https://github.com/paul-rottger/xstest
- Aya red-teaming: https://huggingface.co/datasets/CohereForAI/aya_redteaming
