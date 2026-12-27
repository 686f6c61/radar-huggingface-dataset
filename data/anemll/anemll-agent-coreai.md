# anemll/anemll-agent-coreai

## Resumen

ANEMLL Agent Core AI es un paquete de evaluación privado con cuatro rutas de inferencia local para la aplicación AnemllAgentHost 0.5.2 (build 32) en Apple Silicon con macOS 27. Lo publica el proyecto anemll y no es un único modelo, sino un bundle de 57 ficheros de runtime que ocupa 5.327.715.916 bytes (4,96 GiB). Reúne reconocimiento de voz en inglés, recuperación de controles por embeddings, ranking de objetivos de interfaz y grounding visual con inferencia de texto corta.

Cada componente proviene de un modelo upstream distinto: Whisper small.en (MIT) para transcripción, EmbeddingGemma 2 (Apache 2.0) para recuperación, Jeff macOS v3 (Apache 2.0) para ranking y Gemma 4 E2B IT (Apache 2.0) para grounding visual e inferencia de texto. La aplicación anfitriona decide la acción final sobre el escritorio: el bundle no constituye un agente autónomo extremo a extremo y no incluye el planificador Qwen 35B, el servidor Forge ni los permisos de escritorio.

Es relevante ahora por su enfoque de agentes de uso de ordenador totalmente locales en Apple Silicon mediante el framework Core AI, con descarga versionada y verificación por SHA-256, y porque su distribución es privada: el conjunto Jeff macOS v3 se entrenó con ejemplos generados en sesión y requiere revisión de procedencia antes de redistribuirse.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Bundle de cuatro modelos: Whisper small.en (encoder-decoder), EmbeddingGemma 2 (grafo de texto), Jeff macOS v3 (seis chunks Core AI con cabeza de decisión) y Gemma 4 E2B IT (decoder Forge 4K Tree8, drafter, lookup tables y encoder de visión nativo) |
| Parámetros totales | No disponible (el paquete no publica recuento de parámetros; ocupa 4,96 GiB) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible en general; el componente de recuperación soporta hasta 320 tokens |
| Tipos de cuantización | No disponible (formato nativo Core AI compilado para Apple Silicon) |
| Idiomas soportados | Inglés (en) |
| Licencia | Componentes con licencias separadas: Apache 2.0 y MIT (campo de metadatos `other`, con detalle en ACKNOWLEDGMENTS.md) |
| Formato de pesos | Directorios `.aimodel` de Core AI, con tokenizadores, configuraciones y tablas auxiliares |

Desglose de componentes:

| Función | Paquete | Tamaño | Licencia |
|---|---|---:|---|
| Reconocimiento de voz en inglés | Whisper small.en | 485 MB | MIT |
| Recuperación de controles | EmbeddingGemma 2 | 564 MB | Apache 2.0 |
| Ranking de objetivos | Jeff macOS v3 | 1,53 GB | Apache 2.0 |
| Grounding visual e inferencia de texto corta | Gemma 4 E2B IT | 2,75 GB | Apache 2.0 |

## Arquitectura y entrenamiento

El bundle integra cuatro rutas de inferencia independientes que comparten una única descarga versionada (revisión `caa0dae10567e0a57a10c2dff76aeedb38905c10`). Whisper small.en aporta encoder, decoder con prefill de pistas por lotes, filtros mel y vocabulario. EmbeddingGemma 2 proporciona un grafo de texto para hasta 320 tokens, la matriz de embeddings del host y el tokenizador. Jeff macOS v3 se compone de seis chunks Core AI, una cabeza de decisión, tokenizador base, configuración e embeddings de entrada. Gemma 4 E2B IT incluye decoder Forge 4K Tree8, drafter, lookup tables, tokenizador y encoder de visión nativo.

No se publican datos de entrenamiento propio en la ficha: los componentes derivan de modelos upstream (Whisper de OpenAI, Gemma de Google DeepMind, EmbeddingGemma de la familia Gemma) y Jeff macOS v3 se entrenó con ejemplos derivados de sesión, según indica el propio autor. No hay información sobre número de tokens, composición del dataset, RLHF, DPO ni técnicas de decodificación especulativa salvo la mención del drafter incluido en el paquete de Gemma 4. Se requiere revisión de procedencia y redistribución antes de sacar el bundle de la evaluación privada.

## Capacidades

- Transcripción de comandos hablados en inglés con Whisper small.en.
- Recuperación de controles relevantes mediante similitud de embeddings sobre grafo de texto de hasta 320 tokens.
- Ranking de una lista corta de posibles objetivos de interfaz con Jeff macOS v3 (función consultiva).
- Localización visual de un control dentro de una imagen mediante grounding de Gemma 4 E2B IT.
- Inferencia de texto corta con Gemma 4 E2B IT.
- Soporte de visión nativa a través del encoder de Gemma 4 E2B IT.
- Integración con AnemllAgentHost 0.5.2 (build 32) mediante Swift y C en macOS.
- No documenta tool calling, function calling ni razonamiento multi-paso autónomo; la decisión final de acción en el escritorio recae siempre en la aplicación anfitriona.

## Casos de uso

- Automatización de escritorio asistida por voz: el host captura un comando en inglés, Whisper small.en lo transcribe y el pipeline de recuperación propone controles concretos para que la aplicación ejecute la acción tras confirmación.
- Localización de controles en capturas de pantalla: dado un objetivo textual, Gemma 4 E2B IT devuelve coordenadas sobre la imagen para que el host verifique visibilidad y foco antes de actuar.
- Ranking de menús u opciones de interfaz: Jeff macOS v3 puntúa alternativas como "Export as PDF" frente a otras y ayuda a preseleccionar el objetivo correcto sin autorizar acciones por sí solo.
- Asistencia de productividad local sin nube: transcripción y búsqueda de controles en macOS con inferencia en Apple Silicon, lo que evita enviar audio o imágenes a servicios externos.
- Prototipado de agentes de computer-use para investigación: el bundle permite evaluar rutas de voz, recuperación, ranking y grounding de forma aislada con datos sintéticos antes de integrar un planificador externo.
- Evaluación de despliegue Core AI en macOS 27: útil para medir tiempos de carga, compilación y ejecución de `.aimodel` en Apple Silicon con el arnés de pruebas del host.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha describe únicamente un smoke test con entradas fijas (transcribir un clip sintético "Open Safari", rankear "Export as PDF" frente a dos alternativas, seleccionar "Zoom In" entre tres entradas de menú y localizar un botón Search en una imagen sintética). Estas pruebas estrechas solo demuestran capacidad de carga y funcionamiento básico en una máquina, no precisión sobre voz real, aplicaciones arbitrarias ni otros sistemas operativos.

## Requisitos de hardware

- Apple Silicon con macOS 27 como configuración de referencia; el bundle está compilado para el framework Core AI y no se ofrece versión CUDA ni ROCm.
- Espacio en disco: 5.327.715.916 bytes (4,96 GiB) para los 57 ficheros, más espacio adicional para descargas y compilación Core AI.
- VRAM/unified memory estimada: no disponible; el paquete no publica requisitos de memoria unificada ni por componente.
- GPU recomendadas: no disponible; el autor solo indica Apple Silicon.
- Compatibilidad con GPU de consumo: no disponible fuera de Apple Silicon.
- Despliegue: integración nativa en AnemllAgentHost (Swift y C) mediante directorios `.aimodel`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor advierte de que el primer uso puede tardar considerablemente más que la inferencia en caliente.

## Comparativa con modelos similares

| Modelo / paquete | Enfoque | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| ANEMLL Agent Core AI | Bundle local para computer-use en macOS (voz, embeddings, ranking, visión) | 4,96 GiB | No disponible (320 tokens en recuperación) | Apache 2.0 + MIT por componente | Descarga en Hugging Face con acceso previo y verificación SHA-256 |
| Whisper small.en (upstream) | ASR en inglés | 485 MB en el paquete | Ventana de audio Whisper estándar | MIT | Público |
| Gemma 4 E2B IT (upstream) | LLM multimodal pequeño | 2,75 GB en el paquete | No disponible | Apache 2.0 | Público |
| EmbeddingGemma 2 (upstream) | Embeddings de texto | 564 MB en el paquete | 320 tokens en este paquete | Apache 2.0 | Público |

No hay datos de rendimiento comparativo entre estas alternativas en la información disponible.

## Limitaciones y advertencias

- Bundle de evaluación privado: el propio autor pide mantenerlo privado hasta completar la revisión de procedencia de los datos de entrenamiento y redistribución de Jeff macOS v3, que usó ejemplos derivados de sesión.
- Whisper small.en solo cubre inglés; deben verificarse nombres, negaciones e identificadores de destino tras la transcripción.
- La similitud por embeddings puede situar en primer lugar un control parecido aunque el objetivo solicitado no exista.
- Jeff es consultivo en esta build: su probabilidad por sí sola no puede autorizar una acción.
- Las coordenadas visuales pueden quedar obsoletas o señalar el control equivocado; antes de actuar hay que revisar visibilidad, propiedad de la ventana, foco y efecto esperado, y exigir confirmación separada en operaciones con consecuencias.
- El paquete no incluye agente autónomo extremo a extremo; hacen falta la aplicación standalone, el planificador Qwen 35B, el servidor Forge, los permisos de escritorio y las credenciales del cliente.
- La inferencia en frío puede ser mucho más lenta que la caliente y la primera compilación Core AI requiere tiempo y espacio extra.
- Licencia no unificada: los metadatos indican `other` con licencias separadas (Apache 2.0 y MIT); cada componente conserva sus términos upstream y es necesario revisar ACKNOWLEDGMENTS.md, NOTICE y LICENSES.
- Sin datos públicos de benchmarks ni de requisitos de memoria unificada, lo que dificulta planificar despliegues en hardware distinto al de la máquina de pruebas del autor.

## Enlaces

- Hugging Face: https://huggingface.co/anemll/anemll-agent-coreai
- Licencias y créditos: https://huggingface.co/anemll/anemll-agent-coreai/blob/main/ACKNOWLEDGMENTS.md
- Avisos: https://huggingface.co/anemll/anemll-agent-coreai/blob/main/NOTICE
- Checksums de runtime: https://huggingface.co/anemll/anemll-agent-coreai/blob/main/SHA256SUMS
- Licencia Whisper: https://huggingface.co/anemll/anemll-agent-coreai/blob/main/LICENSES/Whisper-MIT.txt
- Licencia EmbeddingGemma: https://huggingface.co/anemll/anemll-agent-coreai/blob/main/LICENSES/EmbeddingGemma-Apache-2.0.txt
- Licencia Apache 2.0: https://huggingface.co/anemll/anemll-agent-coreai/blob/main/LICENSES/Apache-2.0.txt
