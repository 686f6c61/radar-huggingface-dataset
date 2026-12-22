# JayKayDude/Notesmith-Lite-1.7B

## Resumen

Notesmith-Lite-1.7B es un ajuste fino (fine-tune) del modelo LiquidAI/LFM3-1.7B, desarrollado por el usuario JayKayDude, especializado en la generación de notas estructuradas a partir de transcripciones de audio, reuniones y memorandos de voz. El modelo produce como salida un resumen breve, secciones por tema, decisiones y elementos de acción con el formato `Owner: task (deadline)`.

Se trata del hermano pequeño de Notesmith-4B: comparte datos de entrenamiento y receta, pero sobre una base de 1,7B parámetros pensada para velocidad y despliegue en dispositivos con poca memoria. Su arquitectura LFM3 combina capas de convolución, atención completa y atención de ventana deslizante, con contexto de entrenamiento de hasta 32K tokens y soporte arquitectónico de hasta 262K.

Es relevante porque demuestra que un modelo de menos de 2B parámetros puede igualar en tareas acotadas (memorandos de voz) a modelos de 4B sin ajustar, con un tamaño de repositorio de 3,5 GB en bf16 y versiones cuantizadas de 1,0-1,1 GB para MLX y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3: 24 capas (13 de convolución, 6 de atención completa, 5 de atención con ventana deslizante de 256) |
| Parametros totales | 1.728.801.536 (1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenamiento hasta 32K tokens; la arquitectura admite hasta 262K |
| Tipos de cuantizacion | bf16 safetensors (3,5 GB), MLX 4-bit DWQ (1,0 GB), GGUF Q4_K_M (1,1 GB) |
| Idiomas soportados | Inglés (principal); español entrenado ligeramente |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0, license: other) |
| Formato de pesos | safetensors (bf16, con código del modelo LFM3), MLX 4-bit, GGUF |
| Modelo base | LiquidAI/LFM3-1.7B |
| Etiquetas think | Desactivadas en todas las tareas (`enable_thinking=False`) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo se basa en LFM3, una arquitectura híbrida de 24 capas que combina 13 capas de convolución con 6 capas de atención completa y 5 capas de atención de ventana deslizante (ventana de 256 tokens). Esta mezcla reduce el coste computacional frente a un transformer de atención completa, lo que explica su velocidad en despliegue. La arquitectura admite contextos de hasta 262K tokens, aunque el entrenamiento se realizó con ejemplos de hasta 32K tokens.

El ajuste se hizo en dos fases sobre el mismo conjunto de datos y receta que Notesmith-4B: primero SFT (supervised fine-tuning) y después ajuste de preferencias. Según la model card, en un panel anterior la fase de SFT por sí sola igualó la cobertura de LFM3-1.7B sin ajustar (75,4% frente a 75,0%) mientras reducía a la mitad las afirmaciones inventadas; el ajuste de preferencias aportó las mejoras adicionales. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de notas estructuradas a partir de transcripciones: resumen breve, secciones por tema, decisiones y elementos de acción con formato `Owner: task (deadline)`.
- Procesamiento de transcripciones con formato de un turno de hablante por línea (`Speaker 1: ...`) y documentos adjuntos tras una línea `---` con cabecera `Document "name" contents:`.
- Clasificación de tipo de nota (309 de 395 aciertos según la model card).
- Generación de texto conversacional en inglés y, de forma limitada, en español.
- No soporta tool calling, function calling ni agentes multi-paso (no se menciona en la información disponible).
- No tiene capacidades de visión ni audio: trabaja exclusivamente sobre texto (transcripciones).
- Modo de razonamiento desactivado por defecto; el template de chat de LFM3 piensa por defecto, por lo que hay que pasar `enable_thinking=False`.

## Casos de uso

- Memorandos de voz: el modelo genera una nota limpia y rápida a partir de una transcripción corta, con una cobertura de hechos clave del 96,6% frente al 97,3% del 4B sin ajustar. Es su escenario más fuerte.
- Reuniones y llamadas breves: extrae decisiones y elementos de acción en formato `Owner: task (deadline)` a partir de transcripciones de pocos minutos.
- Despliegue en dispositivos con poca memoria: con la versión GGUF Q4_K_M (1,1 GB) o MLX 4-bit (1,0 GB) cabe en portátiles y equipos de consumo, algo inviable para el 4B en los mismos márgenes.
- Procesamiento de alto rendimiento: al ser aproximadamente el doble de rápido que el 4B, es adecuado para lotes grandes de transcripciones cortas donde la latencia importa.
- Aplicaciones de notas en Apple Silicon: la versión MLX 4-bit DWQ (1,0 GB) se integra con `mlx-lm` y `mlx-swift-lm` para apps nativas de macOS/iOS.
- Servidor local con llama.cpp: la versión GGUF permite levantar un `llama-server` con contexto de 32K para procesar transcripciones desde una API local.
- Resumen de documentos adjuntos a una transcripción: el formato de prompt admite documentos tras una línea `---`, útil para notas de reunión con material de apoyo.

## Benchmarks y rendimiento

Evaluación ciega de 60 grabaciones reservadas en siete tipos de nota, juzgadas por un juez LLM que no sabía qué modelo había escrito cada nota (números obtenidos con el GGUF Q4_K_M):

| Metrica | Notesmith-Lite-1.7B | Solo SFT | NeoHorse-1-4B (4B sin ajustar) |
|---|---|---|---|
| Cobertura de hechos clave | 79,7% | 75,3% | 90,0% |
| Errores por nota | 5,42 | 7,02 | 4,20 |
| Errores graves por nota | 1,72 | 2,20 | 0,88 |
| Afirmaciones inventadas (60 notas) | 28 | 62 | 84 |
| Utilidad (1-5) | 3,40 | 3,08 | 4,15 |
| Posición media (de 3 modelos) | 2,05 | 2,48 | 1,37 |

Otros datos medidos:

- Por tipo de nota: memorandos de voz 96,6% de cobertura (4B sin ajustar: 97,3%); conversaciones y clases quedan 20 puntos o más por detrás del 4B.
- Grabaciones largas (32-128K tokens): alrededor del 35% de hechos clave conservados (Notesmith-4B: 55%).
- Clasificación de tipo de nota: 309 de 395.
- Velocidad: aproximadamente 270 (la model card corta la cifra; no se indica la unidad).
- Divergencia KL de la versión MLX DWQ respecto a bf16: 0,53, frente a 0,70 de la cuantización 4-bit estándar (acuerdo top-1: 70% frente a 66%).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3,5 GB en bf16; aproximadamente 1,1 GB con GGUF Q4_K_M; aproximadamente 1,0 GB con MLX 4-bit DWQ.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, cualquier GPU con 4 GB o más de VRAM puede ejecutar la versión cuantizada; para bf16 se recomiendan 6-8 GB.
- Cabe en GPU de consumo: sí, en tarjetas con 4-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090) usando las versiones cuantizadas; en bf16 requiere algo más de margen.
- Opciones de despliegue: `transformers` (con `trust_remote_code=True` y el código LFM3 incluido en el repo), `llama.cpp`/`llama-server` (GGUF, build con soporte LFM3 de finales de octubre de 2026 o posterior), `mlx-lm` (Python, main de GitHub desde el 16 de diciembre de 2026 o primera release posterior) y `mlx-swift-lm` 3.33.0 o superior para apps Swift.
- Latencia y throughput estimados: la model card indica que es aproximadamente el doble de rápido que Notesmith-4B y cita una cifra de velocidad de "about 270" sin unidad; no hay más datos de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (cobertura de hechos clave) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Notesmith-Lite-1.7B | 1,7B | 32K entrenamiento / 262K arquitectura | 79,7% | LFM Open License v1.0 | Hugging Face (bf16, MLX 4-bit, GGUF) |
| Notesmith-4B | 4B (no disponible el detalle) | No disponible | No disponible en esta ficha (el 4B supera al Lite en conversaciones y clases) | LFM Open License v1.0 (presumiblemente, no confirmado) | Hugging Face |
| NeoHorse-1-4B (4B sin ajustar) | 4B | No disponible | 90,0% | No disponible | No disponible |
| LiquidAI/LFM3-1.7B (base sin ajustar) | 1,7B | 32K entrenamiento / 262K arquitectura | 75,0% (panel anterior) | LFM Open License v1.0 | Hugging Face |

## Limitaciones y advertencias

- En grabaciones largas (32-128K tokens) solo conserva alrededor del 35% de los hechos clave, frente al 55% de Notesmith-4B; para conversaciones y clases queda 20 puntos o más por detrás del 4B.
- Riesgo de alucinación: 28 afirmaciones inventadas en 60 notas, aunque es la cifra más baja de los tres modelos comparados.
- El español está entrenado "ligeramente"; el inglés es el idioma principal y no hay garantías de calidad en español.
- Licencia LFM Open License v1.0 (license: other): hay que revisar los términos del archivo LICENSE antes de uso comercial; no se detallan restricciones en la información disponible.
- El template de chat de LFM3 piensa por defecto; es obligatorio pasar `enable_thinking=False` para obtener el comportamiento esperado.
- Requiere `trust_remote_code=True` en `transformers` porque el repo incluye código del modelo LFM3.
- Las versiones MLX y GGUF necesitan builds recientes con soporte LFM3 (llama.cpp de finales de octubre de 2026 o posterior; mlx-lm main desde el 16 de diciembre de 2026).
- Los benchmarks provienen de un panel de 60 grabaciones juzgadas por un LLM; no hay resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.
- El modelo está especializado en notas: no está pensado para código, matemáticas, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JayKayDude/Notesmith-Lite-1.7B
- Versión MLX 4-bit DWQ: https://huggingface.co/JayKayDude/Notesmith-Lite-1.7B-MLX-DWQ-4bit
- Versión GGUF: https://huggingface.co/JayKayDude/Notesmith-Lite-1.7B-GGUF
- Notesmith-4B: https://huggingface.co/JayKayDude/Notesmith-4B
- Modelo base LiquidAI/LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Formato de prompt y definición de métricas: https://huggingface.co/JayKayDude/Notesmith-4B#prompt-format y https://huggingface.co/JayKayDude/Notesmith-4B#performance
