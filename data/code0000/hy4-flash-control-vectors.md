# Code0000/hy4-flash-control-vectors

## Resumen

HY-4-Flash CAST v3 Control Vectors es un conjunto de vectores de control (control vectors / steering vectors) desarrollado por el usuario Code0000 para modificar el comportamiento del modelo Hunyuan 4 Flash cuando se ejecuta sobre el runtime Radiance. No es un modelo de lenguaje completo, sino un artefacto de representación de apenas 17,5 MB (4.362.240 parámetros en safetensors) que se aplica sobre las activaciones internas del modelo base durante la generación para corregir hábitos indeseados sin reentrenar pesos.

El problema que aborda es concreto: según el autor, Hunyuan 4 Flash tiende a entrar en bucles de razonamiento prolongados con etiquetas think, filtra caracteres chinos (CJK) en respuestas en inglés y alemán, y se vuelve repetitivo en textos largos. Los vectores incluyen ocho modos especializados que un router interno de 0,05 ms activa automáticamente según el tipo de prompt (código, RAG, JSON, escritura creativa, matemáticas, etc.), más un freno de bucles siempre activo.

La relevancia actual reside en su enfoque de "mejora de comportamiento en tiempo de ejecución": en lugar de un fine-tuning completo o de descargar un modelo nuevo de varios gigabytes, se aplica un parche de 17,5 MB con una sobrecarga declarada inferior al 0,2 % por paso, incluso con contexto de 245K. Se distribuye en formato GGUF bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de control (steering vectors) aplicados sobre las activaciones de Hunyuan 4 Flash; no es un transformer independiente |
| Parametros totales | 4.362.240 (17,5 MB por bundle) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 245K en el modelo base según las pruebas del autor (el vector no impone límite propio) |
| Tipos de cuantizacion | Formato GGUF; el autor no detalla variantes de cuantización de los vectores |
| Idiomas soportados | Inglés y alemán (en, de) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors como formato de origen en el repo) |

## Arquitectura y entrenamiento

Los archivos son vectores de dirección en el espacio de activaciones (representation engineering), no pesos de un transformer. Cada bundle de 17,5 MB contiene ocho modos especializados más un freno de bucles. El bundle `universal_v3` incluye cinco modos núcleo (código y tecnología, RAG con anclaje a fuentes, datos estructurados y JSON, revisión crítica, preguntas y respuestas directas) más tres especialistas de escritura (escritura creativa EN/DE, escritura profesional, traducción y edición). El bundle `dev_v3` sustituye esos tres por especialistas técnicos (ingeniería de GPU y LLM con CUDA/ROCm/HIP, investigación en ML, razonamiento profundo y matemáticas).

Un router interno de 0,05 ms lee cada prompt y activa el modo adecuado de forma automática, de modo que el usuario no selecciona el experto manualmente. El freno de bucles detecta razonamiento repetitivo y lo redirige sin truncar matemáticas o lógica productivas. La aplicación se realiza sobre el runtime Radiance, con decodificación especulativa determinista (opción `draft-suffix-global-mib: 0`). El autor no documenta en la información disponible el proceso de obtención de los vectores (dataset, método de extracción, número de muestras ni si hubo optimización supervisada).

## Capacidades

- Modificación del comportamiento del modelo base sin alterar sus pesos: se puede alternar entre modelo stock (`hy4-flash`) y modelo guiado (`hy4-flash:auto`) por petición en el mismo servidor.
- Supresión de bucles de razonamiento con etiquetas think mediante un freno de bucles integrado.
- Eliminación de filtraciones de caracteres CJK en respuestas en inglés y alemán (0 filtraciones declaradas en 168 prompts y en historias largas EN/DE).
- Mejora declarada de código: entre +43 y +45 problemas duros resueltos en LiveCodeBench v6.
- Seguimiento de instrucciones reforzado: 95,6 %–95,8 % en IFEval con 0 cortes por pensamiento infinito.
- Enrutado automático 8 en 1 por prompt (código, RAG, JSON, revisión crítica, Q&A directo, escritura creativa, escritura profesional, traducción/edición en `universal_v3`; o ingeniería GPU, investigación ML y matemáticas en `dev_v3`).
- Anclaje a fuentes en modo RAG y salida limpia de JSON/CSV/tablas en modo estructurado.
- Bilingüe inglés-alemán con traducción y corrección de estilo.
- No se documentan capacidades de visión, audio ni tool calling propias; dependen del modelo base.

## Casos de uso

- Generación de código en producción: el modo de código y el especialista en ingeniería GPU/LLM de `dev_v3` reducen el ruido y las respuestas genéricas, lo que encaja en pipelines donde se necesita código CUDA, ROCm o de motores de inferencia concreto y sin rodeos.
- Extracción de datos y RAG: el modo source-grounded obliga al modelo a ceñirse a los documentos aportados, útil en sistemas de preguntas sobre documentación interna donde las alucinaciones son costosas.
- Salida de JSON para APIs: el modo de datos estructurados genera JSON, CSV y tablas sin texto envolvente, lo que simplifica el parseo en integraciones backend.
- Escritura de documentación y correos profesionales: el modo de escritura profesional de `universal_v3` produce textos de negocio naturales, adecuado para equipos que redactan informes o comunicaciones en inglés y alemán.
- Traducción y corrección EN-DE: el modo de traducción y edición mantiene el tono entre ambos idiomas, útil para localización de contenidos con revisión de estilo integrada.
- Razonamiento matemático profundo: el especialista en matemáticas de `dev_v3` permite pruebas paso a paso sin que el freno de bucles corte razonamientos legítimamente largos, indicado para asistentes de investigación.
- Atención al cliente bilingüe: el modo Q&A directo y la ausencia de filtraciones CJK permiten conversaciones multi-turno en inglés y alemán con respuestas concisas y coherentes.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente en la información disponible):

| Benchmark | Resultado declarado |
|---|---|
| IFEval | 95,6 % / 95,8 % (universal_v3 / dev_v3) |
| LiveCodeBench v6 | 78,3 % / 80,6 % (mejora de +43 a +45 problemas duros) |
| Filtraciones CJK en EN/DE | 0 en 168 prompts e historias largas |
| Sobrecarga por paso | ≤ 0,2 % (incluso a 245K de contexto) |
| Latencia del router | 0,05 ms |

No se aportan resultados comparativos frente al modelo base sin vectores en una tabla completa ni frente a otros modelos; los porcentajes de mejora en LiveCodeBench se expresan como número de problemas resueltos, no como puntos porcentuales absolutos del modelo base.

## Requisitos de hardware

- El vector en sí ocupa 17,5 MB y no requiere VRAM adicional significativa; el coste real lo determina Hunyuan 4 Flash, cuyo tamaño no se especifica en la información disponible.
- Requiere el runtime Radiance con el modelo base Hunyuan 4 Flash cargado; no es desplegable de forma independiente.
- GPU recomendadas: no disponible (depende del modelo base; el autor menciona pruebas a 245K de contexto sin detallar hardware).
- Compatibilidad con GPU de consumo: no disponible para el modelo base; el vector no añade requisitos propios.
- Opciones de despliegue: Radiance (runtime propietario del flujo descrito); se distribuye en GGUF, pero el autor no documenta soporte en llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: sobrecarga declarada ≤ 0,2 % por paso y router de 0,05 ms; el autor afirma que a menudo termina antes en extremo a extremo al recortar bucles de pensamiento.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HY-4-Flash CAST v3 Control Vectors | Vectores de control sobre Hunyuan 4 Flash | 4,36 M (17,5 MB) | Hasta 245K (heredado del base) | Apache 2.0 | Hugging Face, requiere Radiance |
| Hunyuan 4 Flash (stock) | LLM completo | No disponible | No disponible | No disponible en la información | Modelo base |
| Fine-tuning completo del modelo base | Pesos modificados | Tamaño completo del base | El del base | Según el base | Requiere entrenamiento y almacenamiento completo |
| Vectores de control genéricos (representation engineering) | Vectores de dirección | Variables | El del base | Variable | Repos comunitarios |

La comparación cuantitativa con alternativas no está disponible: el autor no publica una tabla frente a otros modelos ni frente al modelo base sin vectores con las mismas métricas.

## Limitaciones y advertencias

- Dependencia total del runtime Radiance y de Hunyuan 4 Flash: los vectores no funcionan de forma autónoma ni se ha documentado su uso en otros motores de inferencia.
- Los benchmarks son declarados por el autor y no se han verificado de forma independiente en la información disponible.
- Solo cubre inglés y alemán; no hay soporte declarado para castellano ni otros idiomas.
- El freno de bucles podría, en teoría, interferir con razonamientos legítimamente largos, aunque el autor afirma que no lo hace; conviene validarlo en dominios propios.
- Riesgo de alucinación heredado del modelo base; el modo RAG lo mitiga pero no lo elimina.
- Sesgos: no documentados por el autor.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Hunyuan 4 Flash y del runtime Radiance deben comprobarse por separado.
- El repositorio tiene pocas señales de adopción (2 likes, 1404 descargas), lo que aconseja evaluarlo con cautela antes de usarlo en producción.
- El autor menciona archivos de configuración y un PDF técnico (`cast_v3_techniques.pdf`) que no se han podido revisar en detalle en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Code0000/hy4-flash-control-vectors
- Configuración universal_v3: `configs/radiance-auto-8expert-universal-v3.yaml` (dentro del repo)
- Configuración dev_v3: `configs/radiance-auto-8expert-dev-v3.yaml` (dentro del repo)
- Informe técnico: `cast_v3_techniques.pdf` (dentro del repo)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
