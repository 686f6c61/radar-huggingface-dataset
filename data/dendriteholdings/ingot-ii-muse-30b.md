# dendriteholdings/Ingot-II-Muse-30B

## Resumen

Ingot-II-Muse-30B es un modelo cuantizado en formato GGUF de 27.854.794.240 parámetros publicado por dendriteholdings y derivado de meta-models/Muse-Glimmer-1.5-30B (relación declarada en el Hub: cuantizado). El repositorio ocupa 10,8 GB y contiene una única pieza de pesos con el layout y tokenizador del modelo dendriteholdings/Ingot-genesis-Muse-30B-11GB. El autor lo describe como espejo público del envío de un minero que ganó en Ingot, subred de Bittensor en la que los mineros cuantizan un modelo profesor fijo y el validador corona la copia que más se le aproxima.

La relevancia es de tipo experimental y de infraestructura, no de capacidades nuevas: el modelo no aporta un checkpoint original, sino una cuantización evaluada por fidelidad al profesor BF16 mediante divergencia KL por token de respuesta (0,02953, frente a 0,03672 del modelo vigente al que superó en la misma evaluación). Su valor está en servir de referencia reproducible de una técnica de compresión agresiva (un peso de 27,85 B en 10,8 GB) y en documentar el procedimiento de puntuación de la subred.

Asume tareas conversacionales de generación de texto y se ejecuta con el fork Dendrite de llama.cpp, no con llama.cpp estándar. Es un artefacto de publicación reciente (creado y actualizado el 29 de diciembre de 2026) con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint derivado de meta-models/Muse-Glimmer-1.5-30B, cuantizado) |
| Parametros totales | 27.854.794.240 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; esquema concreto de bits no disponible (10,8 GB de fichero para 27,85 B de parametros) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (unico fichero Ingot-II-Muse-30B.gguf) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Libreria / runtime | llama.cpp (fork Dendrite, commit 40e2018879d328e41cb0695ecaa862755172612c) |
| Tarea (pipeline) | text-generation, conversacional |
| Autor | dendriteholdings |
| Minero origen | hotkey 5Eym3Qf5KjQPziMsSRfMDH4jtiauiQp4rgPJK5s6nzmb4ewh (uid 224), envio 411c0068-ae55-4ac3-aff1-6764e876fd96 |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna (tipo de transformer, atención lineal, decodificación especulativa u otras innovaciones) ni sobre el entrenamiento del modelo base Muse-Glimmer-1.5-30B en la documentacion disponible. Lo único que la model card afirma es la relación de derivación: cuantización del checkpoint BF16 del profesor meta-models/Muse-Glimmer-1.5-30B.

El proceso documentado es de cuantización evaluada, propia de la subred Ingot de Bittensor: un profesor fijo en BF16, mineros que compiten enviando copias comprimidas y un validador que corona la cuantización que permanece mas cerca del profesor. La métrica es Kullback-Leibler (profesor frente a modelo) de las distribuciones de siguiente token sobre los tokens de respuesta de cada dominio, ponderando los dominios por su proporcion en las muestras; menor es mejor. El modelo obtuvo KL 0,02953 en su evaluación ganadora, frente a 0,03672 del modelo corona anterior en la misma evaluación. Los pesos son el envío del minero byte a byte, sin retoque por parte del publicador.

Es relevante notar que el layout y el tokenizador del GGUF son los de Ingot-genesis-Muse-30B-11GB, y que llama.cpp estándar no puede cargarlo: requiere el fork Dendrite de llama.cpp de PrismML en el commit concreto 40e2018879d328e41cb0695ecaa862755172612c.

## Capacidades

- Generación de texto conversacional (pipeline declarado text-generation con etiqueta conversational).
- Razonamiento, matemáticas y código: no disponible de forma explícita en la documentación; la puntuación KL se calcula sobre dominios de respuesta, sin detalle de cuáles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multistep: no disponible.
- Capacidades multilingües: no disponible (idiomas sin declarar).
- Capacidad especial: no disponible; no se documentan modo de pensamiento, visión ni audio.
- Compatibilidad con endpoints: etiqueta endpoints_compatible en el Hub.

## Casos de uso

- Validación reproducible de una cuantización: descargar el GGUF y ejecutarlo con el fork Dendrite en el commit exacto (40e2018879d328e41cb0695ecaa862755172612c) para verificar el KL 0,02953 frente al profesor BF16 es una tarea directa y medible con las herramientas publicadas.
- Punto de referencia en compresión agresiva de LLM: comparar la pérdida de calidad de este envio (KL 0,02953) con la de otras cuantizaciones propias sobre el mismo profesor permite calibrar hasta dónde se puede bajar el tamaño (27,85 B de parámetros en 10,8 GB) antes de degradar la distribución de salida.
- Alojamiento de bajo coste de un asistente conversacional: el fichero de 10,8 GB cabe en una GPU de consumo con 16 a 24 GB de VRAM y un servidor llama-server expone la API; es adecuado cuando el objetivo es ahorrar memoria aunque se sacrifique algo de fidelidad al profesor.
- Investigación sobre subredes de Bittensor: el registro de la hotkey del minero (uid 224), el identificador del envío y la métrica concreta lo convierten en un objeto de estudio para analizar cómo se puntúa la fidelidad de cuantizaciones en Ingot.
- Reproducción de resultados en CI: el comando exacto de compilación (cmake con GGML_CUDA=ON) y los flags (llama-server -m ... -ngl 99 -fa on --jinja) permiten montar un job automatizado que compruebe compatibilidad de binarios y comportamiento del modelo tras cambios en el fork.
- Evaluación de compatibilidad de runtimes: sirve para probar qué rompe llama.cpp estándar frente al fork Dendrite en el layout GGUF de la familia Ingot-genesis, útil si se desarrollan conversores o servidores de inferencia.

## Benchmarks y rendimiento

Datos de fidelidad al profesor publicados en la model card (KL por token de respuesta, distribuciones de siguiente token, dominios ponderados por su proporción en las muestras; menor es mejor):

| Modelo | KL(profesor ‖ modelo) |
|---|---|
| Ingot-II-Muse-30B (evaluación ganadora) | 0,02953 |
| Modelo corona al que superó (misma evaluación) | 0,03672 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- Tamano del fichero GGUF: 10,8 GB; con 27,85 B de parámetros y unos 10,8 GB de pesos, el esquema real está por debajo de 4 bits por parámetro, de modo que la VRAM mínima de inferencia ronda los 12 a 14 GB incluyendo contexto y overhead.
- Cabe en GPU de consumo: con margen en RTX 4080 Super / RTX 4090 (16 y 24 GB) y en tarjetas de 12 GB solo con contexto corto; la longitud de contexto no está declarada, por lo que el margen exacto no se puede fijar.
- GPU recomendadas: no hay datos de referencia del autor; por tamano, una RTX 4090 o una A6000 son el mínimo cómodo, y A100/H100 quedan sobredimensionadas salvo para servir en lote.
- Despliegue: exclusivamente fork Dendrite de llama.cpp (PrismML) en el commit 40e2018879d328e41cb0695ecaa862755172612c; el README indica que llama.cpp estándar no lo ejecuta. No hay constancia de soporte en vLLM, TGI, Ollama ni otros runtimes.
- Sensor de atención: el procedimiento publicado usa flash attention activada (--fa on), 99 capas volcadas a GPU (-ngl 99) y plantillas Jinja (--jinja).
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Metrica disponible | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Ingot-II-Muse-30B | 27.854.794.240 | GGUF, 10,8 GB | no disponible | KL 0,02953 frente al profesor | no disponible | Fork Dendrite de llama.cpp (commit 40e20188) |
| Ingot-genesis-Muse-30B-11GB | no disponible | GGUF, ~11 GB | no disponible | no disponible | no disponible | llama.cpp (mismo layout y tokenizador) |
| meta-models/Muse-Glimmer-1.5-30B (profesor) | ~30 B (aproximado por nombre y por el base model declarado) | BF16 (referido como profesor BF16) | no disponible | referencia de la métrica KL | no disponible | no disponible |

Los dos primeros comparten familia, layout y tokenizador; el tercero es el profesor contra el que se mide. No se dispone de más modelos comparables con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la publicación no documenta evaluación de sesgos del modelo base.
- Riesgo de alucinación: no evaluado. El único indicador publicado es la cercanía al profesor (KL 0,02953), que mide fidelidad a una distribución, no corrección factual.
- Contexto e idiomas: ambos sin declarar, lo que impide planificar aplicaciones que dependan de ventana larga o multilingüismo.
- Licencia no disponible en el Hub, por lo que el uso comercial no puede considerarse autorizado sin localizar los términos del modelo base meta-models/Muse-Glimmer-1.5-30B y del propietario de los pesos del minero; la model card no incluye términos.
- Restricción de runtime: no funciona con llama.cpp estándar ni, previsiblemente, con runners que no usen ese layout; hay que fijar el commit 40e2018879d328e41cb0695ecaa862755172612c del fork Dendrite.
- Naturaleza del artefacto: es un espejo de un envío de competición, con 0 descargas y 0 likes; no hay mantenimiento, versionado ni soporte documentados.
- La métrica KL se calculó solo sobre tokens de respuesta y dominios ponderados por su proporción en las muestras; no se especifican los dominios ni el conjunto de evaluación, por lo que el valor no es reproducible fuera de la evaluación publicada sin reconstruirla.
- Ausencia de benchmarks estandar impide compararlo con modelos abiertos de tamaño similar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-II-Muse-30B
- Fork de llama.cpp usado: https://github.com/DendriteLabs/llama.cpp
- Commit exacto con el que se puntuó: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Referencia de layout y tokenizador: https://huggingface.co/dendriteholdings/Ingot-genesis-Muse-30B-11GB
- Modelo base (profesor): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
