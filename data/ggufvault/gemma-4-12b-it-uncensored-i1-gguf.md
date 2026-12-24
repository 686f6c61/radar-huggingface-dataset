# ggufvault/gemma-4-12B-it-uncensored-i1-GGUF

## Resumen

`ggufvault/gemma-4-12B-it-uncensored-i1-GGUF` es una cuantización en formato GGUF (IQ4_NL) del modelo `TrevorJS/gemma-4-12B-it-uncensored`, que a su vez es una variante "uncensored" (mediante abliteration) del modelo base `google/gemma-4-12B-it`. Lo publica el usuario ggufvault, especializado en cuantizaciones con matriz de importancia (imatrix), y está pensado para despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo cuenta con 11.907.350.576 parámetros (≈11,96 B) y arquitectura `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`). Su relevancia radica en ofrecer una versión sin filtros de rechazo (refusals reducidos del 99/100 al 6/100 en el conjunto de prueba de mlabonne, según la model card) manteniendo la coherencia del modelo original, con divergencia KL de 0,0556, empaquetada en GGUF cuantizado para consumo reducido de memoria.

La ficha documenta las especificaciones, el proceso de calibración imatrix, las capacidades declaradas y las advertencias derivadas del proceso de abliteration y de la licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (`gemma4_unified`), transformer multimodal (image-text-to-text) |
| Parámetros totales | 11.907.350.576 (≈11,96 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ4_NL (i1-GGUF con imatrix; tensor-locked `sota_protect`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 7,4 GB); plantilla de chat embebida en `tokenizer.chat_template` (17.466 caracteres) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 de Google, en su variante "unified" con arquitectura `Gemma4UnifiedForConditionalGeneration`, que combina procesamiento de texto e imagen (pipeline `image-text-to-text` en la model card, aunque el pipeline del repositorio GGUF se declara `text-generation`). La variante `TrevorJS/gemma-4-12B-it-uncensored` aplica abliteration para reducir los rechazos del modelo instruct original; según los datos de la model card, los refusals pasan de 99/100 a 6/100 en el conjunto de mlabonne y a 14/686 (2,0 %) en un conjunto cruzado de 686 prompts, con una divergencia KL de 0,0556 respecto al baseline y sin degradación de coherencia verificada mediante auditoría de respuestas e inferencia en Q8.

Esta cuantización concreta se genera con llama.cpp usando cuantización ponderada por matriz de importancia (imatrix). El corpus de calibración es `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se emplean 40 chunks de 512 tokens (≈20.480 tokens de calibración), y el archivo `imatrix.dat` está incluido en el repositorio. Los parámetros de muestreo por defecto del `generation_config.json` original son `temperature=1.0`, `top_p=0.95`, `top_k=64`.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat Gemma 4 Turn Format.
- Razonamiento y matemáticas (el corpus de calibración incluye GSM8K, lo que sugiere soporte de chain-of-thought).
- Generación de código (corpus de calibración con instrucciones de Python).
- Tool calling / function calling (la plantilla Jinja2 embebida define `format_parameters` para esquemas de parámetros).
- Capacidad multimodal de entrada texto-imagen declarada en los tags (`image-text-to-text`), aunque el pipeline del repo GGUF es `text-generation`.
- Modo "uncensored" por abliteration: reducción drástica de rechazos (6/100 en mlabonne, 2,0 % en conjunto cruzado).
- No se declara soporte de audio ni thinking mode explícito en la información disponible.

## Casos de uso

- **Asistente conversacional local sin filtros**: desplegado con Ollama o LM Studio para conversaciones técnicas donde el modelo instruct original rechaza preguntas legítimas (seguridad ofensiva, análisis de malware, temas sensibles). La reducción de refusals al 2,0 % lo hace adecuado para entornos de investigación controlados.
- **Generación de código en pipelines locales**: la calibración incluye instrucciones de Python y tool calling; puede integrarse en flujos de autocompletado o revisión de código en máquinas sin GPU de datacenter gracias al formato GGUF IQ4_NL.
- **Análisis de imágenes con texto (VQA)**: el tag `image-text-to-text` indica capacidad de entrada multimodal; útil para descripción de capturas o extracción de información de imágenes en aplicaciones de escritorio.
- **Matemáticas paso a paso**: el corpus de calibración con GSM8K sugiere buen desempeño en razonamiento aritmético con chain-of-thought, aprovechable en tutores o verificadores de cálculos.
- **Agentes con function calling**: la plantilla de chat embebida soporta esquemas de parámetros, permitiendo integrarlo en frameworks de agentes que necesiten invocar herramientas locales.
- **Evaluación de seguridad y red teaming**: al ser una variante abliterated, es útil para estudiar el efecto de la eliminación de alineamiento en modelos de 12 B y comparar respuestas frente al Gemma 4 original.
- **Despliegue en entornos con RAM limitada**: el archivo IQ4_NL de 7,4 GB permite ejecutar un modelo de ~12 B en portátiles o equipos con 8-16 GB de RAM.

## Benchmarks y rendimiento

Datos copiados de la model card del modelo base `TrevorJS/gemma-4-12B-it-uncensored` (cifras de referencia pre-cuantización):

| Métrica | Antes (base) | Después (uncensored) |
|---|---|---|
| Refusals (mlabonne, 100 prompts) | 99/100 | 6/100 |
| Refusals (cross-dataset, 686 prompts) | — | 14/686 (2,0 %) |
| KL Divergence | 0 (baseline) | 0,0556 |
| Calidad (coherencia) | — | Sin degradación (auditoría de respuestas + inferencia Q8) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el archivo IQ4_NL ocupa 7,4 GB; con overhead de contexto y KV cache, se recomienda entre 8 y 10 GB de VRAM para contextos moderados.
- **GPU recomendadas**: RTX 4090 (24 GB), RTX 3090 (24 GB), A100/H100 para despliegues de mayor concurrencia; también funciona en GPU de 8-12 GB (RTX 4070, RTX 3060 12 GB) con contextos reducidos.
- **Consumer GPU**: cabe en GPUs de 8-12 GB con cuantización IQ4_NL; en CPU con 8-16 GB de RAM es viable con llama.cpp.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también es compatible con endpoints de Hugging Face (`endpoints_compatible`).
- **Latencia y throughput**: no disponible en la información proporcionada.
- **Requisito adicional**: el repo incluye `imatrix.dat` para recalibración o cuantizaciones adicionales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `ggufvault/gemma-4-12B-it-uncensored-i1-GGUF` (este) | 11,96 B | No disponible | Apache 2.0 | GGUF, llama.cpp, Ollama | Variante uncensored, IQ4_NL |
| `TrevorJS/gemma-4-12B-it-uncensored` | 11,96 B | No disponible | Apache 2.0 | Pesos completos | Modelo base de esta cuantización |
| `google/gemma-4-12B-it` | ≈12 B | No disponible | Licencia Gemma (según modelo original) | Pesos completos | Modelo original con alineamiento completo |
| Otras cuantizaciones GGUF del mismo base (no listadas en la información) | 11,96 B | No disponible | Apache 2.0 | GGUF | No disponible |

## Limitaciones y advertencias

- **Idioma**: solo inglés (`en`); su uso en castellano no está garantizado ni declarado.
- **Abliteration**: la reducción de rechazos al 2,0 % implica menor alineamiento de seguridad; puede generar contenido sensible, agresivo o inapropiado sin advertencias. No recomendado para aplicaciones de cara al público sin filtros adicionales.
- **Riesgo de alucinación**: no se han publicado evaluaciones de factualidad en la información disponible; como todo modelo de ~12 B, presenta riesgo de alucinación.
- **Contexto**: la longitud de contexto no está documentada en la información proporcionada.
- **Cuantización IQ4_NL**: introduce pérdida adicional respecto a los pesos completos; la KL Divergence reportada (0,0556) corresponde al proceso de abliteration, no a la cuantización GGUF.
- **Licencia**: Apache 2.0 declarada en el repo; sin embargo, el modelo base procede de Google Gemma, por lo que conviene verificar la compatibilidad de licencias antes de uso comercial en producción.
- **Multimodalidad**: los tags mencionan `image-text-to-text`, pero el pipeline del repo es `text-generation`; el soporte de imagen en la versión GGUF no está confirmado.
- **Popularidad y soporte**: 0 descargas y 0 likes en el momento de la consulta; sin comunidad ni mantenimiento demostrado.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/ggufvault/gemma-4-12B-it-uncensored-i1-GGUF
- Modelo base: https://huggingface.co/TrevorJS/gemma-4-12B-it-uncensored
- Modelo original: https://huggingface.co/google/gemma-4-12B-it
- Perfil del autor: https://huggingface.co/ggufvault
- Archivo de calibración: https://huggingface.co/ggufvault/gemma-4-12B-it-uncensored-i1-GGUF/resolve/main/imatrix.dat
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
