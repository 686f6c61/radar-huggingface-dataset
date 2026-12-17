# AlperKTS/KTS-Bilge-9B-Reasoning-MLX-8bit

## Resumen

KTS-Bilge-9B-Reasoning-MLX-8bit es la cuantización en 8 bits para Apple Silicon (formato MLX) del modelo de razonamiento KTS-Bilge-9B-Reasoning, desarrollado por el usuario independiente AlperKTS (KTS) sobre el modelo base BILGEM-AI/Bilge-9B-base. Es un modelo de generación de texto de aproximadamente 9.000 millones de parámetros, orientado a turco e inglés, con modos de razonamiento configurables (high, medium, low y off) mediante etiquetas think y el parámetro `reasoning_effort`.

El modelo resuelve el problema de disponer de un asistente de razonamiento en turco de calidad, con soporte de cadena de pensamiento (CoT) y ajuste específico para matemáticas, lógica, código, textos literarios y traducción. La versión MLX-8bit está pensada para ejecutarse en Macs con chip Apple Silicon usando la librería mlx-lm, con un consumo aproximado de 9,5 GB de memoria y una calidad cercana al modelo en BF16.

Su relevancia radica en que combina un ajuste fino extenso sobre datasets turcos (SFT, CoT y DPO) con una cuantización optimizada para hardware de consumo de Apple, lo que permite ejecutar localmente un modelo de razonamiento de 9B sin GPU NVIDIA. Es un modelo experimental y comunitario, no una publicación oficial de TÜBİTAK/BİLGEM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (según tag `qwen3`), con modo de razonamiento configurable |
| Parametros totales | 9B (según nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit MLX (`group_size=64`); existen variantes MLX-4bit, GGUF y BF16 del mismo modelo |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (etiquetada como `other`; enlace a https://bilge.gov.tr/license) |
| Formato de pesos | safetensors (MLX), librería `mlx` |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3 (transformer decoder-only) y deriva de BILGEM-AI/Bilge-9B-base, sobre el que AlperKTS realizó un ajuste fino de razonamiento e instrucción. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, pero lista los conjuntos de datos utilizados: MarulAI/Marul-SFT-TR, cisimcik/turkish-chat-max-25k, serhatkagans/turkish-chat-sft-v3, AlicanKiraz0/Turkce-Atlas-Instruct, AlicanKiraz0/Turkish-SFT-Dataset-v1.0, AlicanKiraz0/Turkish-CoT-Instruct-Dataset, erythropygia/ThinkingData-200K-Turkish, yeniguno/turkish-university-entrance-exam-questions, husnu/tquad2, además de varios datasets de DPO como cbarkinozer/LFM3-1.7B-Turkish-DPO-Constraint-Following-Dataset, malhajar/distilabel-intel-orca-dpo-pairs-tr, veripazari/Turkish-STEM-DPO-Dataset y malhajar/orca_dpo_pairs-tr. La presencia de datasets de DPO indica que hubo una fase de alineación por preferencias tras el SFT.

La innovación destacable es el sistema de modos de razonamiento con cuatro niveles (`high`, `medium`, `low`, `off`), controlables mediante `reasoning_effort` y `enable_thinking`, con presupuestos de tokens de pensamiento recomendados (1536, 1024, 768 y 0 respectivamente) y ajustes de muestreo específicos por modo. La versión MLX-8bit aplica cuantización de 8 bits con `group_size=64`, lo que reduce el peso a aproximadamente 9,5 GB de memoria manteniendo una calidad cercana a la del modelo sin cuantizar.

## Capacidades

- Generación de texto en turco e inglés con razonamiento multi-paso mediante cadena de pensamiento (etiquetas think).
- Modos de razonamiento configurables: high (razonamiento general y lógica compleja), medium (matemáticas, código y análisis de párrafos), low (razonamiento rápido, poesía y textos literarios) y off (chat rápido y traducción sin latencia de pensamiento).
- Resolución de problemas matemáticos y de lógica con verificación de condiciones.
- Generación de código y análisis técnico.
- Redacción literaria, poesía y traducción con estilo natural en turco.
- Conversación multi-turno con plantilla de chat y prompt de sistema recomendado.
- Ajuste específico para preguntas de examen de acceso a la universidad turca y comprensión lectora (datasets TQUAD2 y de exámenes).
- No se documenta soporte de tool calling, visión, audio ni capacidades de agente en la información disponible.

## Casos de uso

- Asistente educativo en turco: el modelo puede resolver problemas de matemáticas y lógica paso a paso usando el modo `medium` o `high`, con presupuesto de pensamiento de 1024-1536 tokens, adecuado para preparación de exámenes de acceso a la universidad (dataset de exámenes turcos incluido en el entrenamiento).
- Atención al cliente en turco: conversaciones multi-turno con el modo `off` para respuestas rápidas sin latencia de razonamiento, o `low` para consultas que requieren algo de análisis.
- Generación y revisión de código: con el modo `medium` (`reasoning_effort="medium"`, `max_tokens=2560`), el modelo puede asistir en tareas de programación y análisis técnico en turco e inglés.
- Traducción turco-inglés: el modo `off` (`enable_thinking=False`) ofrece traducción con cero latencia de pensamiento, adecuado para pipelines de traducción por lotes.
- Redacción literaria y poesía en turco: el modo `low` está específicamente ajustado para textos literarios y poesía, con temperatura recomendada de 0.45.
- Despliegue local en Mac para privacidad de datos: mediante `mlx_lm.server` exponiendo una API compatible con OpenAI en localhost, permite integrar el modelo en aplicaciones sin enviar datos a la nube, con ~9,5 GB de memoria en Apple Silicon.
- Análisis de documentos y comprensión lectora: el ajuste sobre TQUAD2 y datasets de CoT permite responder preguntas sobre texto proporcionado en el contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria estimada para inferencia: aproximadamente 9,5 GB en la versión MLX-8bit (`group_size=64`), según la model card.
- Hardware objetivo: Apple Silicon (Mac con chip M-series). La librería `mlx` está diseñada exclusivamente para Apple Silicon.
- GPU recomendadas: chips Apple Silicon con al menos 16 GB de memoria unificada para la versión 8-bit; para la variante MLX-4bit se requiere menos memoria. Para NVIDIA/CPU existen las variantes GGUF y BF16 del mismo modelo.
- Cabe en GPU de consumo: sí, en Macs con Apple Silicon de 16 GB o más; no está pensado para GPU NVIDIA (para eso existe la versión GGUF).
- Opciones de despliegue: `mlx_lm.generate` (CLI), `mlx_lm.server` (servidor con API compatible con OpenAI), y la librería Python `mlx_lm`. Para NVIDIA/CPU se recomienda la versión GGUF; para BF16, la versión completa.
- Latencia y throughput: no disponibles en la información proporcionada. La model card indica que el modo `off` elimina la latencia de pensamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KTS-Bilge-9B-Reasoning-MLX-8bit | 9B | No disponible | tr, en | bilge-community-1.0 | MLX (Apple Silicon), variantes GGUF/BF16/MLX-4bit |
| KTS-Bilge-9B-Reasoning (BF16) | 9B | No disponible | tr, en | bilge-community-1.0 | safetensors (formato completo) |
| KTS-Bilge-9B-Reasoning-MLX-4bit | 9B | No disponible | tr, en | bilge-community-1.0 | MLX 4-bit (menor memoria) |
| KTS-Bilge-9B-Reasoning-GGUF | 9B | No disponible | tr, en | bilge-community-1.0 | GGUF (NVIDIA/CPU) |

No se dispone de datos de benchmarks para comparar el rendimiento con modelos de otros autores. Las alternativas listadas son las propias variantes de cuantización del mismo modelo, que difieren en formato, memoria y hardware objetivo, no en arquitectura ni capacidades.

## Limitaciones y advertencias

- Modelo experimental y comunitario: no es una publicación oficial de TÜBİTAK/BİLGEM ni cuenta con aprobación o certificación de dicha institución.
- La licencia `bilge-community-1.0` (etiquetada como `other`) impone condiciones específicas de uso; es necesario revisar el enlace https://bilge.gov.tr/license antes de cualquier uso comercial.
- El recuento de parámetros (9B) no está verificado según la información de Hugging Face; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- No se documentan datos de benchmarks, por lo que el rendimiento real frente a otros modelos de razonamiento no está validado públicamente.
- La longitud de contexto no está especificada, lo que limita la planificación de aplicaciones que dependan de ventanas largas.
- El modelo está orientado principalmente al turco; el soporte de inglés existe pero el ajuste fino se centra en datasets turcos, por lo que el rendimiento en inglés puede ser inferior.
- Riesgo de alucinación inherente a los modelos de razonamiento con cadena de pensamiento; la model card recomienda un prompt de sistema y ajustes de muestreo específicos que conviene respetar.
- La cuantización 8-bit introduce una pérdida mínima pero no nula de calidad frente al modelo BF16.
- Exclusivo para Apple Silicon en esta versión; para otros entornos debe usarse la variante GGUF o BF16.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-8bit
- Modelo base de razonamiento: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Variante MLX-4bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-4bit
- Variante GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF
- Variante BF16: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning
- Licencia: https://bilge.gov.tr/license
