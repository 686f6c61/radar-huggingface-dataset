# litert-community/Muse-Glimmer-1.5-30B

## Resumen

Muse-Glimmer-1.5-30B en formato LiteRT-LM es una conversión cuantizada del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, empaquetada por la comunidad litert-community en un único archivo `.litertlm` autocontenido. El objetivo es la inferencia local y privada en dispositivos de sobremesa y portátiles, con soporte de texto e imágenes en un mismo archivo y aceleración por GPU mediante el backend ML Drift de Google.

El modelo base es un vision-language de 30B parámetros con una ventana de contexto de 256K tokens por defecto, ampliable hasta 1M mediante el parámetro `--max-num-tokens`. La conversión emplea cuantización INT4 blockwise con activaciones en FP16, lo que reduce el peso en disco a 16,5 GiB y permite ejecutarlo en Macs de 32 GB o más. Incluye modo de razonamiento (thinking) activado por defecto y soporte de tool calling.

Su relevancia actual radica en que ofrece una alternativa de despliegue on-device verificada sobre Apple Silicon con Metal, con un servidor compatible con la API de OpenAI (`litert-lm serve`) y una calidad preliminar comparable a la release oficial GGUF con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; runtime LiteRT-LM) |
| Parametros totales | 30B (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K por defecto, hasta 1M con `--max-num-tokens` |
| Tipos de cuantizacion | INT4 blockwise con activaciones FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (archivo único autocontenido, 16,5 GiB en disco) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base (tipo de transformer, número de capas, mecanismo de atención) ni sobre el proceso de entrenamiento, el volumen de tokens, la composición del dataset o si se aplicaron técnicas de RLHF o DPO. La información disponible se limita al pipeline declarado (`image-text-to-text`), que indica que el modelo procesa texto e imágenes conjuntamente.

La aportación técnica de esta ficha es el empaquetado: la conversión a LiteRT-LM integra texto y visión en un solo archivo `.litertlm`, con cuantización INT4 blockwise y activaciones FP16. El runtime LiteRT-LM, construido sobre LiteRT, ofrece aceleración por GPU mediante ML Drift (Metal nativo en Apple Silicon) y expone un servidor compatible con OpenAI. No se han añadido datos de entrenamiento durante la conversión.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto (desactivable con `--thinking=false` o `reasoning_effort: "none"`).
- Comprensión de imágenes (vision-language) en el mismo archivo que el modelo de texto.
- Tool calling y function calling.
- Tareas agénticas y razonamiento multi-paso (el autor recomienda mantener thinking activado para código, matemáticas, tool calling y agentes).
- Contexto largo de hasta 256K por defecto y 1M opcional.
- Servidor compatible con la API de OpenAI en `http://localhost:9379/v1`.
- Inferencia local y privada en macOS, Windows, Linux, Android, iOS y web (solo macOS con Apple Silicon está verificado).

## Casos de uso

- Asistente local de análisis de documentos e imágenes: el modelo puede recibir una imagen adjunta (`--attachment=image.png`) y responder preguntas sobre ella, aprovechando la ventana de 256K tokens para incluir documentos extensos junto a la consulta.
- Automatización agéntica en escritorio: con tool calling y thinking activado, puede orquestar llamadas a herramientas locales a través del servidor OpenAI-compatible, integrándose en flujos de trabajo de un solo equipo sin enviar datos a la nube.
- Generación y revisión de código en local: el autor recomienda mantener el modo thinking para tareas de código; el modelo puede servir como backend de un asistente de programación conectado a `litert-lm serve`.
- Procesamiento de imágenes médicas o confidenciales: al ejecutarse completamente en local con backend GPU, permite analizar imágenes sensibles sin salida de datos a servicios externos.
- Razonamiento matemático y resolución de problemas multi-paso: el modo thinking por defecto está orientado a este tipo de tareas, con la opción de desactivarlo para respuestas rápidas.
- Chat multi-turno con contexto muy largo: la ventana de 256K (hasta 1M) permite mantener conversaciones extensas o analizar repositorios y corpus completos en una sola sesión.
- Prototipado de aplicaciones de visión por computador: el pipeline `image-text-to-text` y el servidor OpenAI-compatible facilitan integrar el modelo en aplicaciones existentes sin reescribir el cliente.

## Benchmarks y rendimiento

Datos preliminares publicados por el autor (Apple M5 Max, Metal GPU):

| Benchmark | LiteRT-LM | GGUF oficial (llama.cpp, INT4-Q4_K) |
|---|---:|---:|
| MMLU (subconjunto de 100 preguntas) | 85% | 84% |
| HumanEval (164 completo) | 97,6% | no disponible |
| ARC-Challenge (subconjunto de 100 preguntas) | 95% | no disponible |

El autor indica que la velocidad y la calidad son comparables a la release oficial GGUF y que se publicarán cifras de rendimiento detalladas próximamente.

## Requisitos de hardware

- VRAM/GPU memory: aproximadamente 14 GB con 8K de contexto, 22 GB con el contexto por defecto de 256K y 45 GB con 1M (medido en Apple M5 Max).
- Peso en disco: 16,5 GiB para el archivo `.litertlm`.
- GPU recomendadas: Apple Silicon con Metal (plataforma verificada: macOS sobre Apple Silicon). El soporte para NVIDIA TensorRT-RTX está anunciado como próximo.
- Cabe en equipos consumer: sí, en Macs con 32 GB o más de memoria unificada; el contexto máximo requiere configuraciones de gama alta (45 GB a 1M).
- Opciones de despliegue: LiteRT-LM (CLI `litert-lm run` y servidor `litert-lm serve` compatible con OpenAI); requiere `litert-lm-nightly >= 0.21.0.dev20261217`.
- Backend por defecto: CPU para texto y visión; es necesario pasar `--backend=gpu --vision-backend=gpu` o configurarlo en `~/.litert-lm/config.json` para usar la GPU.
- Latencia y throughput: no disponibles de forma detallada; el autor indica que se publicarán cifras próximamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento MMLU |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (LiteRT-LM, esta ficha) | 30B | 256K / 1M | `.litertlm` INT4 | Apache 2.0 | 85% (subconjunto 100) |
| Muse-Glimmer-1.5-30B-GGUF (llama.cpp, INT4-Q4_K) | 30B | no disponible | GGUF | Apache 2.0 | 84% (subconjunto 100) |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa comparable documentada es la release oficial GGUF del mismo modelo base, con calidad y velocidad similares según el autor.

## Limitaciones y advertencias

- Solo macOS sobre Apple Silicon (Metal GPU) está verificado; otras plataformas (Windows, Linux, Android, iOS, web) no están verificadas todavía.
- El backend por defecto es CPU para texto y visión; sin configurar explícitamente la GPU el rendimiento será mucho menor.
- El consumo de memoria GPU crece con el contexto: 14 GB a 8K, 22 GB a 256K y 45 GB a 1M.
- El modo thinking está activado por defecto, lo que aumenta la latencia en respuestas simples; debe desactivarse explícitamente para respuestas directas.
- Requiere una versión nightly del runtime (`litert-lm-nightly >= 0.21.0.dev20261217`), lo que implica posible inestabilidad.
- Los benchmarks publicados son preliminares y parciales (subconjuntos de 100 preguntas en MMLU y ARC-Challenge).
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni limitaciones específicas del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base original.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Muse-Glimmer-1.5-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Release GGUF oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- LiteRT-LM (documentación): https://developers.google.com/edge/litert-lm
- LiteRT: https://developers.google.com/edge/litert
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Guía de configuración CLI: https://developers.google.com/edge/litert-lm/cli/configuration
- Blog ML Drift: https://developers.googleblog.com/ml-drift-next-gen-gpu-aiml-inference-at-the-edge/
