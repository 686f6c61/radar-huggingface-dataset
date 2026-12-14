# manrongjun/meeting-models

## Resumen

`manrongjun/meeting-models` no es un modelo único, sino un paquete de recursos de inferencia local para macOS (Apple Silicon, macOS 15+) que agrupa varios modelos especializados en el procesamiento de reuniones: detección de voz (VAD), transcripción automática, alineamiento forzado de palabras, diarización de hablantes, traducción, generación de actas/resúmenes y recuperación semántica sobre el historial. El repositorio lo publica el usuario `manrongjun` como soporte del demo local "Moonix" y se distribuye como un ZIP de unos 9,09 GB (12,5 GB de tamaño total del repo).

El componente principal de transcripción es Qwen3-ASR 1.7B en formato MLX de 8 bits (2,17 GB), con una alternativa Qwen3-ASR 0.6B en Core ML (945,6 MB). El resto del pipeline combina Silero VAD, Qwen3 ForcedAligner 0.6B, Nemotron 3 cuantizado Q8_0 para diarización, HY-MT2 1.8B Q4_K_M para traducción, Qwen3.5 4B Q5_K_M para resúmenes y EmbeddingGemma 2 Q8_0 para búsqueda. Es relevante porque muestra un pipeline completo de actas de reunión ejecutado íntegramente en local sobre hardware Apple, sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete multi-modelo (ASR, VAD, diarización, alineamiento, traducción, LLM de resumen, embeddings); arquitecturas internas no detalladas en la model card |
| Parametros totales | No disponible como cifra única; componentes entre 0,6B y 4B (Qwen3-ASR 1.7B, Qwen3-ASR 0.6B, Qwen3 ForcedAligner 0.6B, HY-MT2 1.8B, Qwen3.5 4B, EmbeddingGemma 2) |
| Parametros activos | No disponible (no se indica que ningún componente sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit (MLX), Core ML, Q8_0, Q4_K_M, Q5_K_M |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Mixta: `mixed-model-licenses` (Apache-2.0, MIT y OpenMDW-1.1 según componente) |
| Formato de pesos | MLX, Core ML, GGUF; empaquetado en ZIP con `meeting-models.json` y `MANIFEST.sha256` |

Composición del paquete:

| Uso | Modelo | Tamano |
|---|---|---|
| Detección de voz | Silero VAD | 644 KB |
| Transcripción por defecto | Qwen3-ASR 1.7B 8-bit · MLX | 2,17 GB |
| Transcripción opcional | Qwen3-ASR 0.6B · Core ML | 945,6 MB |
| Alineamiento de palabras | Qwen3 ForcedAligner 0.6B 8-bit | 1,28 GB |
| Diarización de hablantes | Nemotron 3 Q8_0 · CPU | 107 MB |
| Traducción | HY-MT2 1.8B Q4_K_M | 1,13 GB |
| Actas / generación | Qwen3.5 4B Q5_K_M | 3,14 GB |
| Búsqueda histórica | EmbeddingGemma 2 Q8_0 | 309,9 MB |

## Arquitectura y entrenamiento

No se proporcionan detalles de arquitectura ni de entrenamiento de los modelos individuales en la información disponible. La model card describe únicamente la orquestación del paquete: un pipeline secuencial donde Silero VAD segmenta el audio, Qwen3-ASR transcribe, Qwen3 ForcedAligner alinea palabras, Nemotron 3 separa hablantes, HY-MT2 traduce, Qwen3.5 4B genera el acta y EmbeddingGemma 2 indexa el historial para recuperación semántica. Los formatos indican despliegue optimizado para Apple Silicon: MLX para el modelo ASR principal y Core ML para la variante de 0.6B, con GGUF cuantizado para los modelos de traducción y generación.

Tampoco se documentan el número de tokens de entrenamiento, la composición de los datasets ni si hubo etapas de RLHF o DPO. La única garantía técnica explícita es de integridad: el ZIP pasa comprobación CRC completa, los archivos MLX, Core ML y de alineamiento tienen resúmenes verificados, y se publican `MANIFEST.sha256` y `SOURCES.json` con versiones de origen e identidad de cada componente.

## Capacidades

- Detección de actividad de voz (VAD) con Silero VAD.
- Transcripción automática de voz (ASR) en chino e inglés con Qwen3-ASR 1.7B (MLX) o 0.6B (Core ML).
- Alineamiento forzado de palabras para obtener marcas temporales por término con Qwen3 ForcedAligner 0.6B.
- Diarización de hablantes (identificación de quién habla) con Nemotron 3 Q8_0 en CPU.
- Traducción entre chino e inglés con HY-MT2 1.8B.
- Generación de actas y resúmenes de reunión con Qwen3.5 4B.
- Búsqueda semántica sobre el historial de reuniones mediante EmbeddingGemma 2.
- Ejecución local en Apple Silicon sin servicios en la nube.
- No se documenta soporte de tool calling, agentes, visión ni audio generativo.

## Casos de uso

- Actas automáticas de reuniones: el pipeline encadena VAD, ASR, diarización y Qwen3.5 4B para producir un resumen estructurado con hablantes identificados, ejecutándose en local en un Mac.
- Transcripción de reuniones bilingües chino-inglés: Qwen3-ASR más HY-MT2 permiten transcribir y traducir en el mismo flujo sin salir del equipo.
- Búsqueda en el historial de reuniones: EmbeddingGemma 2 indexa las transcripciones y permite recuperar fragmentos por similitud semántica.
- Subtitulado con marcas temporales: Qwen3 ForcedAligner 0.6B genera alineamiento palabra a palabra útil para subtítulos sincronizados.
- Análisis de participación por hablante: la diarización con Nemotron 3 permite medir tiempos de intervención y turnos de palabra.
- Prototipado de aplicaciones de voz en macOS: los formatos MLX y Core ML sirven como referencia de despliegue nativo en Apple Silicon para demos de meeting intelligence.
- Evaluación de pipelines ASR locales: el paquete permite comparar Qwen3-ASR 1.7B (MLX) frente a 0.6B (Core ML) en precisión y consumo en el mismo entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con macOS 15 o superior (requisito explícito de la model card).
- Almacenamiento: ZIP de descarga de unos 9,09 GB; el repositorio ocupa 12,5 GB.
- VRAM/RAM estimada: no disponible. La model card advierte que los tamaños de archivo no representan la memoria de ejecución.
- GPU recomendadas: no disponibles; el paquete está orientado a chips Apple Silicon (MLX y Core ML) y la diarización se ejecuta en CPU.
- Opciones de despliegue: inferencia nativa mediante MLX y Core ML en macOS; los componentes GGUF (HY-MT2 Q4_K_M, Qwen3.5 4B Q5_K_M, Nemotron 3 Q8_0) son compatibles con runtimes GGUF, aunque no se documenta integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros paquetes de meeting intelligence ni con modelos ASR alternativos.

## Limitaciones y advertencias

- Licencia mixta: Apache-2.0, MIT y OpenMDW-1.1 se aplican a componentes distintos; es obligatorio revisar `LICENSES.md` antes de cualquier uso comercial.
- Solo chino e inglés; no se declara soporte de otros idiomas.
- El paquete no incluye SDK, aplicación, grabaciones, transcripciones, configuración de usuario ni credenciales.
- La model card advierte explícitamente de que el empaquetado y la verificación de subida no equivalen a validación de inferencia, precisión de reconocimiento ni calidad en reuniones largas en todos los dispositivos.
- La implementación de descarga, descompresión y verificación del instalador de la aplicación requiere aceptación por separado; las actualizaciones del repositorio no implican que se hayan corregido problemas de memoria o de cierre fallido del instalador.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Longitud de contexto: no disponible, lo que impide valorar el tratamiento de reuniones muy largas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/manrongjun/meeting-models
- Descarga del paquete completo (ZIP, ~9,09 GB): https://huggingface.co/manrongjun/meeting-models/resolve/main/meeting-models-macos-arm64.zip?download=true
- Licencias por componente: https://huggingface.co/manrongjun/meeting-models/blob/main/LICENSES.md
- Manifiesto de sumas SHA-256: https://huggingface.co/manrongjun/meeting-models/blob/main/MANIFEST.sha256
- Fuentes y versiones de los modelos: https://huggingface.co/manrongjun/meeting-models/blob/main/SOURCES.json
