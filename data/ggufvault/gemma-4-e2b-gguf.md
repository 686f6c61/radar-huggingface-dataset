# ggufvault/gemma-4-E2B-GGUF

## Resumen
`ggufvault/gemma-4-E2B-GGUF` es un repositorio de cuantizaciones GGUF estáticas de `google/gemma-4-E2B`, publicado por ggufvault el 14 de diciembre de 2026. El modelo base pertenece a la familia Gemma 4 de Google y se describe con la clase `Gemma4ForConditionalGeneration`, con uso multimodal de tipo `image-text-to-text` y `any-to-any`, orientado a inferencia local y a su integración en pipelines conversacionales con imagen y texto.
El repositorio ofrece cuatro variantes K-quant (`Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M`) generadas con llama.cpp y un proyector multimodal (`mmproj`). El tamaño declarado ronda los 5,12 mil millones de parámetros, aunque los metadatos del Hub informan de 4.647.450.147 pesos completos; esta discrepancia debe tenerse en cuenta al presupuestar memoria.
Su relevancia actual es doble: permite ejecutar un modelo multimodal de la familia Gemma 4 en hardware de consumo mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, y la licencia Apache 2.0 declarada ofrece unas condiciones menos restrictivas que las habituales en la familia Gemma, aunque la model card no documenta comprobaciones adicionales sobre esa licencia en derivados.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | `Gemma4ForConditionalGeneration`; familia Gemma 4, transformer multimodal imagen-texto; detalles internos no disponibles |
| Parámetros totales | 5,12B según la model card; 4.647.450.147 según metadatos del Hub |
| Parámetros activos | no disponible; no se indica que sea MoE |
| Longitud de contexto | no disponible en la model card; el ejemplo de Ollama usa `num_ctx 8192` |
| Tipos de cuantización | GGUF K-quant: `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`; además hay variantes i-quant (`IQ4_NL`, `IQ4_XS`, `IQ3_M`, etc.) en el repositorio `ggufvault/gemma-4-E2B-i1-GGUF` |
| Idiomas soportados | no disponibles en la model card ni en los metadatos del Hub |
| Licencia | apache-2.0 declarada para este repositorio GGUF |
| Formato de pesos | GGUF, junto con proyector `mmproj` para la parte visual; el modelo base usa safetensors |

## Arquitectura y entrenamiento
La arquitectura indicada es `Gemma4ForConditionalGeneration`, un modelo condicional multimodal de la familia Gemma 4 que acepta imagen y texto como entrada y genera texto, tal como refleja el pipeline `image-text-to-text`. El autor no publica detalles sobre dimensiones de capas, mecanismo de atención, posición de las capas de visión ni ratio de mezcla multimodal, por lo que esos apartados deben considerarse no disponibles.
Las cuantizaciones se han calibrado con el corpus `bartowski_v6` de GGUFVault v6 Hybrid, descrito como una mezcla estratificada de chat multiturno, llamadas a funciones, razonamiento matemático y código. La composición declarada incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`; se indica el uso de `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens de calibración. No hay información disponible sobre el entrenamiento del modelo base, incluyendo número de tokens, composición del dataset o fases de ajuste con RLHF o DPO.
El repositorio documenta la configuración de muestreo del modelo fuente (`temperature=1.0`, `top_p=0.95`, `top_k=64`) y un formato de turno Gemma 4 con tokens de parada `<turn|>` y `<eos>`, además de soporte para tool calling nativo mediante `--jinja` en llama-server.

## Capacidades
- Generación de texto condicional a imagen (`image-text-to-text`) y el tag `any-to-any` indica soporte de conversión entre modalidades, aunque las combinaciones concretas no se detallan.
- Descripción, análisis y respuesta a preguntas sobre imágenes mediante el proyector multimodal `mmproj`.
- Generación de código y resolución de instrucciones de programación, evidenciadas por la calibración con `python_code_instructions_18k_alpaca`.
- Razonamiento matemático de cadena de pensamiento, reflejado en la calibración con `GSM8K`.
- Conversación multiturno con formato de turno Gemma 4 y tokens de parada definidos.
- Llamadas a herramientas y funciones nativas cuando se sirve con `--jinja` en llama-server.
- Capacidades multilingües: no disponibles; no se documenta lista de idiomas.
- Capacidades de razonamiento agentico o multimodales adicionales (audio, vídeo) no disponibles.

## Casos de uso
- Atención al cliente multimodal: el modelo procesa capturas o fotos enviadas por el usuario y responde en una conversación multiturno con un contexto configurado como mínimo a 8.192 tokens en Ollama, lo que permite mantener referencias a imágenes previas dentro de la ventana.
- Etiquetado y indexación de imágenes en archivos personales: mediante `llama-mtmd-cli` o `llama-server`, se pueden generar descripciones y metadatos en lotes locales sin enviar datos a servicios externos.
- Asistente de programación local: su calibración en código Python y chat técnico lo hace adecuado para autocompletado, explicación de fragmentos y revisión de código en estaciones de trabajo con 5-6 GB de VRAM.
- Tutor de matemáticas de bachillerato: la calibración con GSM8K ayuda a obtener razonamientos paso a paso para problemas aritméticos y algebraicos, apropiado en despliegues sin conexión en centros educativos.
- Automatización de herramientas internas: con `llama-server --jinja` expone una API compatible con OpenAI y soporta tool calling, lo que permite integrar el modelo en scripts de operaciones o en Open WebUI para consultar APIs internas.
- Asistente de escritorio integrado en Open WebUI, LM Studio o Jan: el modelo se puede servir en `127.0.0.1:8080/v1` y usar como backend local de un chat personal con soporte de imágenes y prompt de sistema.
- Análisis de documentos escaneados o capturas técnicas: la combinación de lectura de imagen y generación de texto permite extraer resúmenes de diagramas, capturas de error o esquemas en entornos con GPU de gama media.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card únicamente describe el corpus de calibración (`bartowski_v6`) y el propósito de las cuantizaciones, sin cifras de MMLU, HumanEval, GSM8K u otras evaluaciones comparativas.

## Requisitos de hardware
- VRAM/RAM mínima por cuantización declarada por el autor: `Q8_0` 4,96 GB de pesos y ~6,1 GB mínimos; `Q6_K` 4,51 GB y ~5,5 GB; `Q5_K_M` 4,29 GB y ~5,2 GB; `Q4_K_M` 4,09 GB y ~5,0 GB.
- Cabe en GPU de consumo de gama media y alta: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB, RTX 4080 16 GB y RTX 4090 24 GB. En GPU de 8 GB, `Q4_K_M` deja margen reducido tras añadir el proyector y la caché de contexto.
- Para servidores, A100, H100 y L40S tienen capacidad sobrada y permiten mayores contextos y concurrencia.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, `llama-server`), Ollama mediante `Modelfile`, LM Studio, Jan, Open WebUI y `llama-swap` con configuración YAML documentada.
- Latencia y throughput estimados: no disponibles; dependen de la cuantización, la longitud de contexto y la GPU, y el autor no publica mediciones.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ggufvault/gemma-4-E2B-GGUF` | 5,12B declarados; 4,65B en metadatos | no disponible | Sí, imagen-texto | apache-2.0 (declarada) | Hugging Face, GGUF K-quant |
| `google/gemma-4-E2B` | mismo modelo base | no disponible | Sí | no disponible en este repositorio | Hugging Face, pesos completos safetensors |
| `ggufvault/gemma-4-E2B-i1-GGUF` | mismo modelo base | no disponible | Sí | no disponible en este repositorio | Hugging Face, GGUF i-quant (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) |

La información proporcionada no incluye benchmarks comparativos con otros modelos de la misma categoría, por lo que no se pueden establecer comparaciones de rendimiento más allá de las variantes del mismo modelo.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la documentación publicada; deben evaluarse antes de usar el modelo en producción.
- Riesgo de alucinación: el autor no reporta tasas; la calibración en chat, código y matemáticas no garantiza exactitud en otras tareas.
- Contexto e idioma: la longitud de contexto del modelo base no se documenta, y la lista de idiomas no está disponible; la configuración de ejemplo usa `num_ctx 8192`, pero el límite real del modelo no se confirma.
- Licencia: la model card y los metadatos del repositorio declaran apache-2.0, pero no se incluye información sobre la licencia del modelo base ni sobre condiciones para derivados o redistribución; conviene revisar la ficha de `google/gemma-4-E2B` antes de un uso comercial.
- Discrepancia de tamaño: la model card indica 5,12B y los metadatos del Hub 4.647.450.147 pesos; los presupuestos de memoria deben calcularse con el mayor de los dos valores.
- El proyector multimodal no aparece listado en los archivos de la ficha; se debe descargar o autodescargar (`--mmproj-auto`) y su tamaño añade consumo de memoria no detallado.
- El uso de `--jinja` es necesario para tool calling nativo; sin él, las llamadas a funciones pueden fallar.
- El tazado de calidad por cuantización es una estimación del autor ("extremadamente alta", "cercana a BF16") sin métricas publicadas.

## Enlaces
- Modelo GGUF: https://huggingface.co/ggufvault/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Variantes i-quant: https://huggingface.co/ggufvault/gemma-4-E2B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Descarga directa de `Q4_K_M`: https://huggingface.co/ggufvault/gemma-4-E2B-GGUF/resolve/main/gemma-4-E2B-Q4_K_M.gguf
- Descarga directa de `Q8_0`: https://huggingface.co/ggufvault/gemma-4-E2B-GGUF/resolve/main/gemma-4-E2B-Q8_0.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Corpus de calibración: `teknium/OpenHermes-2.5`, `openai/gsm8k`, `iamtarun/python_code_instructions_18k_alpaca` (referenciados en la model card)
- Benchmark sin datos de evaluación: no disponible
