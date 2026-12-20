# morel-ai/morel-flash-0.3b

## Resumen

MoreL Flash 0.3B es un modelo de lenguaje de 290,7 millones de parámetros desarrollado por MoreL AI (墨理AI). Su principal particularidad es que sustituye la autoatención completa por una memoria lineal recurrente basada en una regla delta con compuerta y decaimiento ("decayaf"), intercalada con atención de ventana deslizante en la mitad de sus capas. El resultado es un modelo de complejidad lineal en la longitud de secuencia, con un estado recurrente de tamaño constante, lo que evita que el coste de decodificación crezca con el contexto.

El modelo está preentrenado sobre 4,55B tokens (aproximadamente 80 % inglés y 20 % chino) y posteriormente ajustado con SFT sobre unos 11k diálogos bilingües. Es un modelo de investigación de escala reducida: el propio autor reconoce que su pérdida en texto real está a la par, sin superarla, con la de un Transformer de especificaciones equivalentes. Su interés radica en validar empíricamente la arquitectura delta-rule lineal y en ofrecer una alternativa de inferencia muy ligera (157 MB en int4, unos 36 tok/s en una VM compartida de 4 núcleos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 10 capas delta-rule (memoria lineal con decaimiento) + 10 capas de atención con ventana deslizante |
| Parametros totales | 290.743.296 (290,7M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; entrenamiento con secuencia de 2048 tokens |
| Tipos de cuantizacion | fp16 (checkpoint publicado); int4 disponible vía MoreLFlow |
| Idiomas soportados | Inglés y chino |
| Licencia | MIT |
| Formato de pesos | safetensors (fp16) y formato de checkpoint original de PyTorch |

Datos adicionales de arquitectura: 20 capas, dimensión oculta 1024, 16 cabezas, FFN SwiGLU de 2816, vocabulario de 32.768 (tokenizador SporePiece v1), piso de decaimiento alpha 0.9 y posicionamiento absoluto (capas delta con estilo NoPE).

## Arquitectura y entrenamiento

La arquitectura alterna dos tipos de capa. Diez capas emplean una regla delta con compuerta y decaimiento que mantiene un estado asociativo `S` de tamaño fijo, de modo que el coste de decodificación no depende de la longitud del contexto. Las otras diez capas usan atención de ventana deslizante, probablemente para recuperar precisión local que la memoria recurrente no captura. El vocabulario es de 32.768 tokens con un tokenizador propio denominado SporePiece v1.

El preentrenamiento utilizó FineWeb-Edu (inglés) y Ultra-FineWeb (chino) sobre 4,55B tokens vistos (el 95,7 % de un plan de 2 épocas y 4,76B tokens), con secuencia de 2048 y programación de learning rate coseno. El ajuste SFT se realizó en dos etapas sobre SporeChat Simple (1200), SporeChat Logic (576), un paquete de conocimiento (199, repetido) y unos 9,2k diálogos suplementarios. El checkpoint base es `morel-flash-03b-1220-base` (paso 17333). El autor reporta una velocidad de entrenamiento de aproximadamente 18k tok/s en una única W7900D con PyTorch compile.

## Capacidades

- Generación de texto bilingüe inglés-chino, orientada a preguntas y respuestas directas y a continuación de texto.
- Memoria de largo alcance: en pruebas sintéticas controladas de recuperación, la variante delta2 alcanza un 92,9 % de aciertos totales a T128 (8 semillas), con un error de respuesta ausente de aproximadamente el 3,6 %.
- Decodificación de coste lineal: el estado recurrente es de tamaño constante, por lo que la latencia no crece con el contexto.
- Inferencia muy ligera: 157 MB en int4 mediante MoreLFlow.
- Razonamiento matemático y de código: limitado, según el propio autor.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Demostración e investigación de arquitecturas lineales: el modelo sirve como banco de pruebas reproducible para comparar reglas delta con atención completa a escala 0,3B, con checkpoint base y código de entrenamiento publicados.
- Clasificación y etiquetado de texto bilingüe en entornos con recursos mínimos: al caber en 157 MB en int4, puede ejecutarse en contenedores pequeños o máquinas virtuales de 4 núcleos para tareas de etiquetado por lotes.
- Asistente de continuación de texto en inglés o chino: adecuado para autocompletado y generación de texto breve en aplicaciones donde el coste de cómputo sea la restricción principal.
- Prototipado de sistemas de memoria recurrente: la arquitectura de estado fijo permite experimentar con recuperación de información a largo plazo sin el coste cuadrático de la atención completa.
- Evaluación de cuantización int4 en producción: el soporte de MoreLFlow permite medir el impacto de la cuantización en un modelo pequeño antes de aplicarla a modelos mayores.
- Educación y divulgación técnica: por su tamaño reducido y su documentación transparente, es útil para explicar el funcionamiento de las reglas delta y la memoria asociativa en charlas o talleres.
- Filtrado y moderación básica de contenido en dos idiomas: con SFT sobre diálogos, puede emplearse como primer filtro en pipelines donde no se justifique un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos cuantitativos reportados por el autor son:

| Metrica | Valor |
|---|---|
| Perdida de validación en texto real (seq 4096) | 6,4046 (Transformer de referencia: 6,4029) |
| Recuperación sintética T128, acierto total | 92,9 % (8 semillas) |
| Error de respuesta ausente (recuperación sintética) | ~3,6 % |
| Velocidad de entrenamiento | ~18k tok/s en W7900D |
| Velocidad de inferencia int4 | ~36 tok/s en VM compartida de 4 núcleos |

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,6 GB en fp16 (290,7M parámetros × 2 bytes) más el estado recurrente y las cachés de ventana deslizante; unos 157 MB en int4.
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM es suficiente; el autor entrenó en una AMD W7900D.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo actual (RTX 3060, RTX 4060, RTX 4090) e incluso en iGPU con memoria suficiente.
- Opciones de despliegue: MoreLFlow (int4, repositorio del autor); el formato safetensors permite cargarlo con PyTorch o transformers si la arquitectura está soportada; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~36 tok/s en int4 sobre una VM compartida de 4 núcleos; no se reportan cifras en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| MoreL Flash 0.3B | 290,7M | No disponible (entrenado a 2048) | Híbrida delta-rule + ventana deslizante | MIT | Bilingüe EN/ZH, coste lineal |
| Qwen2.5-0.5B | ~494M | 32.768 tokens | Transformer denso | Apache 2.0 | Bilingüe EN/ZH, benchmarks públicos |
| SmolLM2-360M | ~362M | 8.192 tokens | Transformer denso | Apache 2.0 | Inglés, benchmarks públicos |
| Mamba-370M | ~370M | No disponible | SSM selectivo | Apache 2.0 | Referencia de modelos de estado |

Los datos de Qwen2.5-0.5B, SmolLM2-360M y Mamba-370M se incluyen como referencia de categoría; no se dispone de comparaciones directas publicadas por el autor de MoreL Flash frente a estos modelos.

## Limitaciones y advertencias

- Es un modelo de investigación de 0,3B: el propio autor advierte que su pérdida en texto real no supera a la de un Transformer de especificaciones equivalentes (6,4046 frente a 6,4029), por lo que no hay ventaja de calidad demostrada.
- Razonamiento matemático y de código limitado, según la model card.
- Idiomas: solo inglés y chino; no hay soporte declarado de español ni de otros idiomas.
- Longitud de contexto: no se especifica una ventana máxima; el entrenamiento se realizó con secuencias de 2048, por lo que el rendimiento más allá de esa longitud no está validado.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; en un modelo de este tamaño y con SFT sobre diálogos, el riesgo es alto.
- Sesgos: no se documentan evaluaciones de sesgo; el corpus (FineWeb-Edu y Ultra-FineWeb) puede introducir sesgos propios de datos web filtrados.
- Licencia MIT: permite uso comercial, pero el modelo se distribuye sin garantías y con documentación de rendimiento muy limitada.
- Ecosistema: no hay soporte confirmado en vLLM, llama.cpp, Ollama ni TGI; la inferencia práctica depende de MoreLFlow o de código propio.
- Adopción mínima: 5 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/morel-ai/morel-flash-0.3b
- Sitio del autor: https://morel.run
- Repositorio de inferencia MoreLFlow: https://github.com/morel-ai-lab/morelflow
- Repositorio de entrenamiento: https://github.com/morel-ai-lab/morel-flash
