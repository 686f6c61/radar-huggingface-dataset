# hletrd/Qwen3.8-27B-Uncensored-GGUF

## Resumen

Qwen3.8-27B-Uncensored-GGUF es una recopilación de cuantizaciones GGUF para llama.cpp de una variante sin censura del modelo Qwen3.8-27B de Alibaba. El trabajo lo publica el autor independiente hletrd y emplea una proyección sin entrenamiento (*training-free projection*, técnica conocida como *abliteration*) para eliminar el comportamiento de rechazo del modelo de lenguaje, manteniendo intacto el codificador de visión, que se distribuye aparte como ficheros *mmproj*.

El modelo base es un transformer denso de 27.320 millones de parámetros con arquitectura multimodal nativa (imagen, vídeo y texto), control flexible de razonamiento y soporte para tareas agénticas de largo alcance. La relevancia de esta ficha radica en que ofrece diez cuantizaciones con métricas de fidelidad publicadas (divergencia KL y acuerdo top-1 frente al BF16 sin censura) y una guía de encaje por memoria de GPU, lo que permite desplegar un modelo de 27B con visión en GPUs de consumo de 16 a 24 GB.

La licencia heredada es Apache-2.0, igual que la del upstream. El repositorio ocupa 170,6 GB y suma 27.479 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (imagen, vídeo y texto), según el modelo base Qwen3.8-27B |
| Parámetros totales | 27.320.697.856 (27,32 B) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | Hasta 256K según la tabla de hardware del autor (32K en 16 GB, 64K en 32 GB, 256K en 48 GB) |
| Tipos de cuantización | Q2_K, IQ3_S, IQ3_M, Q3_K_M, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyectores de visión Q8_0 y F16 |
| Idiomas soportados | Inglés (en) y coreano (ko), según los metadatos del Hub; idiomas adicionales del modelo base no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyectores multimodales mmproj independientes |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3.8-27B original: un modelo denso de 27,32 B de parámetros, multimodal nativo, construido sobre la base arquitectónica de Qwen3.5 según declara la model card del upstream. Incorpora control flexible de razonamiento: el modo *thinking* está activado por defecto, puede desactivarse por petición, la profundidad de razonamiento se ajusta con el parámetro `reasoning_effort` y el contexto de razonamiento de mensajes históricos se conserva mediante `preserve_thinking`. Existen etiquetas think en el formato de chat, aunque no se reproducen aquí.

La modificación que define esta variante es una proyección sin entrenamiento aplicada al modelo de lenguaje para eliminar los rechazos, sin tocar el codificador de visión. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni sobre fases de RLHF o DPO del modelo base. Las cuantizaciones se generaron con una matriz de importancia (`Qwen3.8-27B-Uncensored.imatrix`) y se evaluaron con `llama-perplexity` frente al BF16 sin censura sobre WikiText-2 (80 fragmentos), chat (40 fragmentos) y texto reservado (40 fragmentos), con 512 tokens por fragmento.

## Capacidades

- Generación de texto y razonamiento en modo *thinking* activable o desactivable, con control de esfuerzo mediante `reasoning_effort`.
- Comprensión de imágenes y vídeo (pipeline `image-text-to-text`) mediante el proyector mmproj; el codificador de visión no está modificado.
- Programación y tareas de trabajo profesional, según los *highlights* del modelo base.
- Ejecución agéntica de largo alcance: planificación autónoma y manejo de retroalimentación del entorno.
- Compatibilidad declarada con *harnesses* y herramientas de desarrollo populares.
- Uso conversacional multi-turno con contexto largo (hasta 256K según la configuración de memoria).
- Capacidades multilingües limitadas a inglés y coreano según los metadatos del Hub.
- Comportamiento de rechazo reducido en el submodelo de lenguaje, orientado a dominios sin filtrado.
- No disponible: soporte explícito de *tool calling*, entrada de audio o generación de audio en la información proporcionada.

## Casos de uso

- **Inferencia local multimodal en estación de trabajo**: con la cuantización Q4_K_M (16,9 GB) y el proyector Q8_0 (0,63 GB) el conjunto ocupa 17,5 GB, por lo que cabe en una GPU de 24 GB con margen para caché KV y contexto; útil para prototipos de visión por computador sin servidor externo.
- **Análisis de documentos con imágenes**: transcripción y comprensión de capturas, diagramas o páginas escaneadas en pipelines de extracción de información, aprovechando el soporte nativo `image-text-to-text` y contextos de 32K a 256K según hardware.
- **Agentes autónomos de larga duración**: el modelo base declara mejoras en planificación autónoma y gestión de retroalimentación del entorno, adecuadas para tareas multi-paso en entornos de desarrollo controlados.
- **Investigación en seguridad de IA**: la disponibilidad simultánea de las versiones original y sin censura, junto con las tablas de rechazo en `BENCHMARKS.md`, permite estudiar el efecto de la ablación sobre el comportamiento del modelo.
- **Generación de código en entornos aislados**: integrable en flujos con llama.cpp mediante `llama-server --jinja`; el modo *thinking* con `reasoning_effort` ajustable permite regular el coste de razonamiento en tareas de programación.
- **Escritura creativa sin filtros**: la eliminación de rechazos permite generar contenido que el modelo original rechazaría, útil en trabajos de ficción o guiones siempre que se cumplan los requisitos legales y éticos del usuario.
- **Despliegue en edge o memoria limitada**: las cuantizaciones Q2_K (10,8 GB) e IQ3 (12,6–13,1 GB) permiten ejecutar el modelo en GPUs de 16 GB con 32K de contexto, sacrificando fidelidad (KL medio 0,133633 y 0,063002 respectivamente).

## Benchmarks y rendimiento

Puntuaciones del modelo BF16 antes de la cuantización, con *thinking* desactivado, comparando el original y la variante sin censura:

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original (Qwen3.8-27B) | 82,63 % | 96,82 % | 72,78 % | 76,07 % | 80,41 % |
| Uncensored (variante de hletrd) | 82,92 % | 96,66 % | 72,44 % | 78,13 % | 82,62 % |

Fidelidad de las cuantizaciones frente al BF16 sin censura (KL medio y acuerdo top-1):

| Build | Peso (GB) | KL medio | Top-1 |
|---|---:|---:|---:|
| Q2_K | 10,803 | 0,133633 | 86,45 % |
| IQ3_S | 12,598 | 0,063002 | 91,32 % |
| IQ3_M | 13,117 | 0,051235 | 92,19 % |
| Q3_K_M | 13,355 | 0,048001 | 92,33 % |
| Q4_K_S | 15,428 | 0,022991 | 94,91 % |
| IQ4_XS | 15,545 | 0,023005 | 94,68 % |
| Q4_K_M | 16,876 | 0,015501 | 95,95 % |
| Q5_K_M | 19,866 | 0,005761 | 97,49 % |
| Q6_K | 22,431 | 0,002642 | 98,06 % |
| Q8_0 | 29,047 | 0,001366 | 98,92 % |

El autor advierte que las cuantizaciones por debajo de 4,5 bits por peso (marcadas con asterisco en la model card: Q2_K, IQ3_S, IQ3_M y Q3_K_M) están pensadas para configuraciones con memoria limitada. No se han publicado en la información disponible resultados de esta variante en benchmarks instrumentales de visión.

## Requisitos de hardware

- **16 GB de VRAM**: Q2_K (10,8 GB) con 32K de contexto, según la tabla del autor (incluye caché KV, proyector y 1 GB de búferes).
- **24 GB de VRAM**: Q5_K_M (19,9 GB) con 32K; alternativamente Q4_K_M (16,9 GB) con margen amplio para contexto, validado por el autor con 17,5 GB incluyendo el proyector Q8_0.
- **32 GB de VRAM**: Q6_K (22,4 GB) con 64K de contexto.
- **48 GB o más**: Q8_0 (29,0 GB) con 256K de contexto.
- **GPU de consumo**: cabe en GPUs de 24 GB (por ejemplo RTX 4090) en Q4_K_M y Q5_K_M, y en GPUs de 16 GB en Q2_K o IQ3.
- **Despliegue**: llama.cpp (release b12343 o superior), mediante `llama-server -hf hletrd/Qwen3.8-27B-Uncensored-GGUF:Q4_K_M -ngl 99 -fa on --jinja`. Los ficheros mmproj Q8_0 (0,629 GB) y F16 (0,928 GB) se descargan automáticamente con `-hf`. Para el modelo base en BF16 existe compatibilidad con Transformers, vLLM y SGLang, no verificada para estos GGUF.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (MMLU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B (original) | 27,32 B denso | Hasta 256K en la tabla de esta ficha | 82,63 % | Apache-2.0 | Hugging Face (Transformers, vLLM, SGLang) |
| Qwen3.8-27B-Uncensored (BF16 de hletrd) | 27,32 B denso | Hasta 256K | 82,92 % | Apache-2.0 | Hugging Face |
| Esta ficha (GGUF de hletrd) | 27,32 B denso | 32K–256K según cuantización y memoria | Según build (fidelidad top-1 de 86,45 % a 98,92 %) | Apache-2.0 | GGUF para llama.cpp |
| Alternativas de otros fabricantes de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con el modelo original y con la versión BF16 del propio autor: la variante sin censura iguala o supera ligeramente al original en los cinco benchmarks publicados, con una caída de 0,16 puntos en GSM8K y mejoras de 0,58 en HellaSwag y 2,21 en IFEval. No hay datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos y seguridad**: la eliminación de rechazos elimina las barreras de seguridad del modelo de lenguaje; puede generar contenido sensible, dañino o ilegal bajo responsabilidad exclusiva del usuario.
- **Alucinación**: como todo modelo de lenguaje de 27B, puede producir información falsa; la model card no cuantifica tasas de alucinación.
- **Idiomas**: los metadatos solo declaran inglés y coreano; el rendimiento en castellano no está documentado.
- **Visión**: el codificador de visión no fue modificado, por lo que su comportamiento de seguridad y sus capacidades son los del modelo original; no hay benchmarks de visión en la ficha.
- **Licencia**: Apache-2.0 permite uso comercial, pero la modificación de seguridad puede entrar en conflicto con políticas de proveedores o con normativa de contenidos según jurisdicción; se recomienda revisar `LICENSE` y `NOTICE`.
- **Estabilidad de los ficheros**: el changelog del 22 de diciembre de 2026 indica que los diez GGUF y el proyector Q8_0 fueron reemplazados y que el 28 de diciembre se retiraron puntuaciones KL de chat por medirse sobre textos de prueba incorrectos; conviene descargar las versiones actuales.
- **Memoria y contexto**: las cuantizaciones por debajo de 4,5 bits por peso pierden fidelidad notable (KL medio hasta 0,133633 en Q2_K), lo que puede degradar tareas de razonamiento y código.
- **Compatibilidad**: requiere llama.cpp b12343 o superior; no hay confirmación de despliegue en vLLM o SGLang para estos ficheros GGUF.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF
- Versión BF16 sin censura: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Ficheros de benchmarks: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Números en bruto: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/blob/main/accuracy-by-size.csv
- Matriz de importancia: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/blob/main/Qwen3.8-27B-Uncensored.imatrix
- Proyector Q8_0: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/blob/main/mmproj-Qwen3.8-27B-Uncensored-Q8_0.gguf
- Proyector F16: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/blob/main/mmproj-Qwen3.8-27B-Uncensored-F16.gguf
- Release de llama.cpp b12343: https://github.com/ggml-org/llama.cpp/releases/tag/b12343
- Servicio gestionado del modelo base: https://www.qwencloud.com/models/qwen3.8-27b
