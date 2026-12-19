# Nairod785/Confucius4-R2T2-Q4_K_M-GGUF

## Resumen

Confucius4-R2T2-Q4_K_M-GGUF es una cuantización GGUF del modelo de reconocimiento automático del habla (ASR) netease-youdao/Confucius4-R2T2 (1.7B parámetros), publicada por el usuario Nairod785. El modelo base está orientado a transcripción de voz multilingüe con soporte de streaming en tiempo real, y esta versión cuantizada emplea una matriz de importancia (imatrix) calibrada con 93 clips de voz multilingües sin fuga de datos para preservar la precisión del modelo original tras la cuantización.

El repositorio ofrece dos formatos equivalentes sin pérdida: un GGUF único con tokenizador y configuración embebidos para streaming nativo en transcribe.cpp y audio.cpp, y un par dividido (LM + mmproj) para transcripción offline con llama.cpp. La versión Q4_K_M ocupa 1.318,2 MB y obtiene un WER medio del 4,37% en FLEURS de 6 idiomas, a solo +0,13 puntos porcentuales del modelo F16 original.

Es relevante porque demuestra que un modelo ASR de 1.7B puede ejecutarse en hardware de consumo con pérdida de precisión mínima, habilitando transcripción en tiempo real multilingüe sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LM + proyector de audio), base Qwen3-ASR |
| Parametros totales | 1.7B (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q3_K_M (GGUF); F16 y Q8_0 en el modelo base |
| Idiomas soportados | 31 idiomas: zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, hu, mk, ro |
| Licencia | netease-youdao-model-use-license-agreement (other) |
| Formato de pesos | GGUF (single-file streaming y split llama.cpp con mmproj) |

## Arquitectura y entrenamiento

El modelo base Confucius4-R2T2 de NetEase Youdao se construye sobre una arquitectura Qwen3-ASR: un modelo de lenguaje transformer acoplado a un proyector multimodal de audio (mmproj) que convierte las características acústicas en tokens comprensibles para el LM. En el repositorio cuantizado, el LM se almacena con cuantización K-quant y el proyector de audio se mantiene en F16 para preservar la calidad de la representación acústica. Los embeddings de tokens atados se almacenan en Q5_1 para compatibilidad con el kernel GET_ROWS de CUDA en audio.cpp.

La cuantización se calibró con una matriz de importancia de 93 clips de voz multilingües sin fuga de datos, cubriendo más de 10 idiomas. Se protegieron capas específicas (L2 y L24-27) y proyecciones concretas (v_proj en Q6_K) para minimizar la degradación en los outliers. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 31 idiomas, con detección automática de idioma sin pistas explícitas.
- Streaming en tiempo real con fragmentos de audio de 80 a 2.000 ms mediante transcribe.cpp y audio.cpp.
- Transcripción offline por lotes mediante llama.cpp (llama-mtmd-cli y llama-server con --jinja).
- Soporte de decodificación greedy con evaluación de precisión verificada en FLEURS.
- Compatibilidad con CPU y CUDA (corregido en la revisión de diciembre de 2026 para el kernel GET_ROWS).
- No se mencionan capacidades de generación de texto libre, tool calling, agentes ni visión en la información disponible.

## Casos de uso

- Transcripción en tiempo real de reuniones y videollamadas: el modelo procesa fragmentos de audio de 80-2.000 ms con detección automática de idioma, lo que permite subtitulado en vivo multilingüe sin configurar el idioma de origen.
- Atención al cliente por voz: con 31 idiomas soportados y un WER del 4,37% en 6 idiomas principales, puede transcribir llamadas entrantes en centros de contacto internacionales para su posterior análisis o enrutamiento.
- Generación de subtítulos para contenido audiovisual: el formato GGUF único con streaming nativo permite integrarse en pipelines de postproducción para subtitular vídeos en múltiples idiomas con un footprint de 1,3 GB.
- Asistentes de voz en dispositivos edge: la cuantización Q3_K_M (1.194,4 MB) cabe en GPUs de consumo y sistemas embebidos con 2 GB de VRAM, habilitando dictado por voz local sin conexión.
- Archivado y búsqueda de audio histórico: la transcripción offline con llama.cpp permite procesar grandes volúmenes de grabaciones en servidores con CPU o GPU para indexar y buscar contenido hablado.
- Accesibilidad para personas con discapacidad auditiva: la baja latencia del streaming (fragmentos desde 80 ms) permite generar subtítulos casi instantáneos en aplicaciones de comunicación.
- Análisis de llamadas para cumplimiento normativo: la transcripción multilingüe con WER bajo facilita la auditoría automática de conversaciones en entornos regulados.

## Benchmarks y rendimiento

Evaluación en FLEURS completo de 6 idiomas (4.733 enunciados), modo de detección automática de idioma, decodificación greedy:

| Modelo | Tamano (MB) | WER 6 idiomas | eval600 (N=600) | vs F16 |
|---|---:|---:|---:|---:|
| F16 (referencia) | 4.090 | 4,24% | 4,24% | — |
| Q4_K_M | 1.318,2 | 4,37% | 4,06% | +0,13 pp |
| Q3_K_M | 1.194,4 | 4,52% | 4,41% | +0,28 pp |
| Q8_0 (referencia) | ~2.477 | No disponible | No disponible | — |

La versión Q4_K_M reduce el WER en 0,87 puntos porcentuales respecto a la versión estática de septiembre de 2026 (5,24%) y en 2,31 pp en ruso. El repositorio incluye BENCHMARKS.md con intervalos de confianza bootstrap al 95% y registros JSON sin procesar. No se dispone de resultados detallados por idioma en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB para Q4_K_M (1.318,2 MB de pesos más overhead de contexto y buffers), y 1,4-1,8 GB para Q3_K_M.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 y GPUs integradas modernas.
- Cabe en GPU de consumo: sí, en cualquier GPU con 2 GB o más de VRAM; también en CPU con 2 GB de RAM libre.
- Opciones de despliegue: transcribe.cpp y audio.cpp (streaming en tiempo real, CPU y CUDA), llama.cpp (llama-mtmd-cli y llama-server con --jinja para offline), y el formato split con mmproj.
- Latencia y throughput: no se proporcionan cifras concretas de latencia o throughput en la información disponible; el streaming admite fragmentos desde 80 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS 6 idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Confucius4-R2T2 Q4_K_M | 1.7B | No disponible | 4,37% | NetEase Youdao (other) | GGUF en HF |
| Confucius4-R2T2 Q3_K_M | 1.7B | No disponible | 4,52% | NetEase Youdao (other) | GGUF en HF |
| Confucius4-R2T2 0.6B Q8_0 | 0.6B | No disponible | 7,01% | NetEase Youdao (other) | GGUF en HF (repo companion) |
| Confucius4-R2T2 0.6B F16 | 0.6B | No disponible | 7,02% | NetEase Youdao (other) | GGUF en HF (repo companion) |

La comparativa se limita a variantes del mismo modelo base, ya que no se proporcionan datos de modelos ASR alternativos (Whisper, etc.) en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo multilingüe entrenado con datos de origen probablemente asiático, puede presentar sesgos de dominio no evaluados.
- Riesgo de alucinación: como todo modelo ASR, puede generar transcripciones plausibles pero incorrectas en audio con ruido, acentos no representados o idiomas de baja representación.
- Limitaciones de contexto o idioma: aunque soporta 31 idiomas, la evaluación de precisión se limita a 6 idiomas (en, de, fr, es, it, ru); el rendimiento en los 25 restantes no está verificado en la información disponible.
- Restricciones de licencia: la licencia NetEase Youdao Model Use License Agreement puede imponer restricciones para uso comercial; es necesario revisar el texto completo de LICENSE antes de desplegar en producción.
- Caveat de producción: la versión Q3_K_M requiere audio.cpp PR #1727 (no fusionado en la información disponible) para aceptar los tipos de peso Q3_K/Q5_1/IQ4_XS; la versión Q4_K_M es la recomendada para producción.
- La corrección CUDA de diciembre de 2026 implica que las descargas del 15-16 de diciembre deben re-descargarse para evitar fallos en audio.cpp.
- El modelo es una obra derivada: según la cláusula 4.1(a) de la licencia, las modificaciones no están respaldadas por el titular original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nairod785/Confucius4-R2T2-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/netease-youdao/Confucius4-R2T2
- Repositorio companion 0.6B: https://huggingface.co/Nairod785/Confucius4-R2T2-0.6B-GGUF
- audio.cpp: https://github.com/0xShug0/audio.cpp
- audio.cpp PR #1727: https://github.com/0xShug0/audio.cpp/pull/1727
- Benchmarks detallados: BENCHMARKS.md (en el repositorio de Hugging Face)
