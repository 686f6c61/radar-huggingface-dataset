# iamjiunnlee/gavelscribe-models

## Resumen

GavelScribe Models es un repositorio agregado por iamjiunnlee (Jiunn Lee Studio) que reúne los ficheros de modelo que utiliza la aplicación GavelScribe para procesar reuniones en local: transcripción de audio en mandarín y taiwanés, diarización de hablantes y generación de actas con tareas pendientes. El repositorio no entrena modelos propios, sino que convierte y cuantiza modelos de terceros a formatos ggml y ONNX, y distribuye un GGUF oficial sin modificar.

El paquete combina cuatro copias cuantizadas de dos modelos ASR de MediaTek Research (Breeze-ASR-25 y Breeze-ASR-26, en q5_0 para GPU y q8_0 para CPU), un modelo de diarización de NVIDIA (Nemotron 3 Diarization, en int8 ONNX) y Gemma 4 E4B de Google en cuantización q4_0 GGUF para tareas de resumen y extracción de acciones. Los pesos declarados en los metadatos del Hub suman 7.463.013.674 parámetros, con un tamaño de repositorio de 10,7 GB.

Es relevante por su enfoque totalmente local: los seis artefactos son formatos estándar (ggml, ONNX, GGUF) que se ejecutan sin servicios en la nube, con una licencia mixta (Apache-2.0 para los modelos de MediaTek y Google, OpenMDW-1.1 para el de NVIDIA) y publicados en un único repositorio para verificación mediante SHA-256. El contexto, la arquitectura y el pipeline de cada componente no están documentados en el repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (repo agregado: asr/speaker-segmentation + LLM) |
| Parámetros totales | 7.463.013.674 (metadatos del Hub, agregados) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | q5_0, q8_0 (ggml, Breeze), int8 (ONNX, Nemotron), q4_0 (GGUF, Gemma 4 E4B QAT) |
| Idiomas soportados | zh (mandarín con mezcla de inglés), nan (taiwanés) |
| Licencia | mixed-apache-2.0-and-openmdw-1.1 (Apache-2.0 para Breeze y Gemma; OpenMDW-1.1 para Nemotron) |
| Formato de pesos | ggml (.bin), ONNX (.onnx), GGUF (.gguf) |

## Arquitectura y entrenamiento

No hay información sobre la arquitectura interna de los modelos originales en la documentación del repositorio. El autor indica explícitamente que todos los modelos fueron entrenados por sus desarrolladores originales y que su intervención se limita a conversión y cuantización: los Breeze-ASR-25 se convirtieron a ggml y cuantizaron a q5_0 y q8_0 desde el commit cffe7ccb…; los Breeze-ASR-26 desde el commit 7b99268…; el Nemotron 3 Diarization proviene del proyecto sherpa-onnx (speaker-segmentation-models, versión 2026-12-21) y se convirtió a int8; y Gemma 4 E4B es el artefacto GGUF q4_0 oficial de Google, sin modificación.

No se proporcionan detalles de dataset, número de tokens, técnicas de alineación, RLHF/DPO ni innovaciones de decodificación. Sí se documentan SHA-256 y tamaños exactos de los seis ficheros, lo que permite verificar integridad de la descarga. La cuantización QAT de Gemma 4 E4B sugiere entrenamiento con cuantización consciente, aunque el repositorio no lo describe.

## Capacidades

- Transcripción de voz a texto en mandarín y en contenido mixto mandarín-inglés mediante Breeze-ASR-25.
- Reconocimiento de taiwanés como función de apoyo, con corrección manual obligatoria según el autor, y uso cruzado con el motor de mandarín como referencia.
- Diarización de hablantes: identificar quién habla en cada momento mediante Nemotron 3 Diarization (int8 ONNX).
- Redacción de actas y extracción de decisiones y tareas pendientes en local con Gemma 4 E4B instruido (formato GGUF).
- Ejecución conversacional orientada a tareas (tag "conversational") y compatibilidad con endpoints (tag "endpoints_compatible").
- Procesamiento sin conexión a la nube: todos los artefactos son formatos para inferencia local.
- Doble perfil de ejecución: variantes q8_0 para CPU y q5_0 para GPU en los modelos ASR.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio generativo ni modos de razonamiento (etiquetas think) en los modelos de este repositorio.

## Casos de uso

- Acta de reunión completamente local: la aplicación encadena Breeze-ASR-25/26 para transcribir la grabación, Nemotron 3 Diarization para asignar cada intervención a un hablante y Gemma 4 E4B para producir un resumen con decisiones y tareas. El valor está en que ningún dato de voz o texto sale del ordenador.
- Transcripción de soporte telefónico en mandarín: Breeze-ASR-25 en q8_0 sobre CPU permite procesar llamadas en servidores sin GPU, y la diarización separa al agente del cliente para posteriores análisis de calidad.
- Investigación etnográfica o periodística en taiwanés: usar Breeze-ASR-26 como primer pase y Breeze-ASR-25 para contraste, aplicando corrección humana posterior, tal como recomienda el autor.
- Actas para equipos de habla china en empresas: la instalación en un portátil con GPU se puede hacer con las variantes q5_0 de Breeze y el GGUF q4_0 de Gemma 4 E4B (5,15 GB), sin necesidad de infraestructura externa.
- Generación de actas y seguimiento de acciones en flujos de trabajo: Gemma 4 E4B puede recibir la transcripción ya etiquetada por hablante y devolver listas de tareas con responsable y fecha; el repositorio no detalla prompts ni integraciones, pero el GGUF es compatible con runtimes de LLM locales.
- Servicios de subtitulado offline en entornos con restricciones de red (aulas, organismos públicos, hospitales): la combinación de ASR en ggml y LLM en GGUF permite instalar el pipeline en máquinas sin salida a Internet.
- Investigación sobre pipelines ASR + diarización + LLM en repositorio único y con hashes verificables: el repositorio sirve como referencia reproducible de cuantizaciones concretas (q5_0, q8_0, int8, q4_0).
- Aplicaciones de accesibilidad: transcripción en tiempo real en mandarín con las variantes q5_0 sobre GPU, para un rendimiento mayor que las q8_0 de CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Breeze-ASR-25/26 q5_0: 1.080.732.108 bytes por fichero (≈1,0 GiB); adecuado para GPU con 6 GB de VRAM o más.
- Breeze-ASR-25/26 q8_0: 1.656.129.708 bytes por fichero (≈1,54 GiB); recomendado para CPU.
- Nemotron 3 Diarization int8: 104.148.546 bytes (≈99 MiB en disco, más activaciones ONNX); cabe en CPU y en cualquier GPU de consumo.
- Gemma 4 E4B q4_0 GGUF: 5.154.941.280 bytes (≈4,8 GiB); requiere aproximadamente 6–8 GB de VRAM si se ejecuta en GPU, o 6 GB de RAM en CPU.
- Pipeline completo en paralelo (ambos ASR, diarización y LLM): presupuesto estimado de 8–10 GB de VRAM si se usan las variantes GPU; no hay medidas oficiales de throughput ni latencia.
- GPU recomendadas (orientativas, sin datos publicados por el autor): NVIDIA RTX 4090, A100 o H100 para inferencia concurrente; RTX 3060 de 12 GB o Apple Silicon con 16 GB de memoria unificada para uso de escritorio.
- Opciones de despliegue: llama.cpp u Ollama para los GGUF y ggml; sherpa-onnx u ONNX Runtime para el modelo de diarización. No se documentan despliegues con vLLM ni TGI.
- Banda sonora de latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Función | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GavelScribe Models (este repo) | ASR zh/nan + diarización + LLM local | 7.463.013.674 en total | no disponible | Mixta (Apache-2.0 + OpenMDW-1.1) | Hugging Face |
| Breeze-ASR-25 (original, MediaTek Research) | ASR zh/en mixto | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Breeze-ASR-26 (original, MediaTek Research) | ASR nan (taiwanés) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Nemotron 3 Diarization (NVIDIA) | Diarización de hablantes | no disponible | no disponible | OpenMDW-1.1 | Hugging Face |
| Gemma 4 E4B-it-qat-q4_0-gguf (Google) | LLM instruido | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de métricas publicadas para comparar rendimiento real entre este repositorio y esos modelos. El repositorio es esencialmente una redistribución cuantizada de los anteriores, por lo que la comparación relevante es con las versiones originales en precisión completa.

## Limitaciones y advertencias

- El autor advierte de que el reconocimiento en taiwanés es una función de ayuda y requiere revisión humana; no debe usarse para transcripción automática sin supervisión.
- Repositorio agregado: no hay trabajo de entrenamiento propio, y los modelos subyacentes dependen de los licenciantes originales (MediaTek, NVIDIA, Google).
- Licencia mixta: Gemma 4 E4B y Breeze bajo Apache-2.0, pero Nemotron 3 Diarization queda sujeto a OpenMDW-1.1; debe revisarse antes de uso comercial.
- No hay información de sesgos, alucinaciones, ventana de contexto ni cobertura de idiomas más allá de zh y nan.
- El repositorio no documenta el pipeline real de la aplicación GavelScribe ni los prompts usados con Gemma 4 E4B, así que la reproducibilidad fuera de la app es limitada.
- Pepeline declarado en el Hub no disponible; no se especifica el tipo de tarea ni entradas/salidas esperadas por el repositorio.
- Tamaño elevado del repositorio (10,7 GB), sin revisión por pares ni evidencia de benchmarks publicados.
- Las variantes .bin ggml (q5_0/q8_0) y el ONNX int8 no tienen formatos estándar de cuantización con precisión documentada más allá de la etiqueta.
- El README indica que la herramienta GavelScribe descarga y verifica automáticamente los ficheros; usuarios externos deben replicar esa verificación con los SHA-256 dados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/iamjiunnlee/gavelscribe-models
- Licencia del repo: https://huggingface.co/iamjiunnlee/gavelscribe-models/blob/main/README.md
- Breeze-ASR-25 (MediaTek Research): https://huggingface.co/MediaTek-Research/Breeze-ASR-25
- Breeze-ASR-26 (MediaTek Research): https://huggingface.co/MediaTek-Research/Breeze-ASR-26
- Nemotron 3 Diarization (NVIDIA): https://huggingface.co/nvidia/Nemotron-3-Diarization
- Gemma 4 E4B GGUF oficial: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-gguf
