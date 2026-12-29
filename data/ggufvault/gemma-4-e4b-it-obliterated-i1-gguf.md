# ggufvault/gemma-4-E4B-it-OBLITERATED-i1-GGUF

## Resumen
`ggufvault/gemma-4-E4B-it-OBLITERATED-i1-GGUF` es un repositorio de pesos cuantizados en formato GGUF del modelo `OBLITERATUS/gemma-4-E4B-it-OBLITERATED`, una variante abliterada (eliminación de mecanismos de rechazo) de `google/gemma-4-E4B-it`. Lo publica el usuario ggufvault y está pensado para despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El conjunto de pesos completos registrado en el Hub suma 7.518.069.290 parámetros, aunque la model card del cuantizador indica 8.00B; el repo ocupa 5,9 GB.

El modelo base es multimodal de la familia Gemma 4 con arquitectura `Gemma4ForConditionalGeneration`, entrada de texto e imagen (`image-text-to-text`) y procesador visual separado (`mmproj`). La cuantización emplea iMatrix ponderada con `IQ4_XS` y protección de tensores (`sota_protect`, corpus de referencia `bartowski_v6`). Es relevante porque ofrece una opción de inferencia local con post-entrenamiento modificado para reducir rechazos, manteniendo las cifras de referencia publicadas por Google para la variante E4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (modelo de lenguaje con atención transformer + codificador multimodal para visión; detalles internos no disponibles) |
| Parametros totales | 7.518.069.290 según metadatos del Hub; 8.00B según la model card del cuantizador |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada (la tabla de referencia menciona una evaluación MRCR v2 a 128k para la familia, sin confirmar el contexto máximo del modelo) |
| Tipos de cuantizacion | IQ4_XS (iMatrix ponderada); cuantizaciones K-quant estáticas disponibles en repositorio separado (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con `mmproj` para visión; plantilla de chat Jinja incrustada |

## Arquitectura y entrenamiento
El modelo pertenece a la familia Gemma 4 y la model card del cuantizador lo etiqueta como `Gemma4ForConditionalGeneration`, con soporte multimodal texto-imagen mediante un componente `mmproj` en el GGUF. El repositorio es una cuantización posterior: los pesos de `OBLITERATUS/gemma-4-E4B-it-OBLITERATED` se convierten con llama.cpp aplicando iMatrix ponderada y una cuantización `IQ4_XS` con protección selectiva de tensores (`sota_protect`) y corpus de referencia `bartowski_v6`.

La model card cita como composición del corpus de calibración `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo declarado de cubrir chat multiturno, llamadas a herramientas, razonamiento matemático encadenado y código. No se informa en la documentación disponible de los datos de preentrenamiento, el número de tokens, ni del proceso de alineamiento (RLHF/DPO) del modelo base. El post-entrenamiento "obliterado" se describe como eliminación de rechazos, sin detallar el método.

## Capacidades
- Generación de texto y conversación multiturno con plantilla Gemma 4 Turn Format (`<bos><|turn>system`, `<|turn>user`, `<|turn>model`) y tokens de parada `<turn|>` y `<eos>`.
- Entrada multimodal texto-imagen (`image-text-to-text`) mediante `mmproj`.
- Razonamiento y matemáticas encadenadas, con resultados de referencia en AIME 2026 (42,5% sin herramientas) y GPQA Diamond (58,6%).
- Generación de código de referencia en LiveCodeBench v6 (52,0%) y Codeforces ELO 940.
- Llamadas a funciones y herramientas: la plantilla Jinja incluye macros `format_parameters` y formateo de argumentos, por lo que soporta function calling.
- Comportamiento "abliterated": reduce rechazos, orientado a uso sin censura.
- Capacidades de audio en la familia Gemma 4 E4B referenciadas en la tabla (CoVoST 35,54; FLEURS 0,08), aunque la documentación del cuantizador no confirma que el GGUF las exponga.
- Capacidades multilingües: MMMLU 76,6% como cifra de referencia; el conjunto exacto de idiomas no está disponible.

## Casos de uso
- Asistente local de escritorio o terminal: ejecutado con llama.cpp u Ollama en una máquina con GPU de consumo, sirve para generar respuestas de chat con entrada de imagen (capturas de pantalla, diagramas) gracias a `mmproj`.
- Descripción y extracción de información de imágenes: usar el modelo en flujos donde se envían fotos de documentos o figuras y se pide resumen o transcripción; OmniDocBench 1.5 de referencia es 0,181 (distancia de edición media, menor es mejor).
- Automatización con function calling: integrar el modelo en agentes locales mediante su plantilla Jinja de herramientas y consumir los tokens `<turn|>`/`<eos>` como parada, útil en asistentes de escritorio que deben invocar comandos o APIs locales.
- Generación de código en herramientas de edición: con LiveCodeBench v6 52,0% y calibration con Python instructions, es adecuado para autocompletado o generación de scripts en un IDE con privacidad total de datos.
- Tutoría matemática de nivel medio: AIME 42,5% sin herramientas y GSM8K en calibración lo hacen apropiado para problemas paso a paso en entornos educativos sin conexión.
- Entorno de pruebas de robustez y red teaming: la variante abliterada se usa para evaluar el impacto de eliminar rechazos, comparando respuestas con la versión original `google/gemma-4-E4B-it`.
- Prototipado de agentes multi-paso: con Tau2 de referencia 42,2% y soporte de herramientas, sirve para entornos de desarrollo local con LM Studio u Open WebUI antes de escalar a modelos mayores.

## Benchmarks y rendimiento
Cifras copiadas por la model card de `google/gemma-4-E4B-it` (referencia previa a la cuantización); no son mediciones del GGUF i1.

| Benchmark | Gemma 4 E4B | Gemma 4 E2B | Gemma 4 12B Unified | Gemma 3 27B (no think) |
|---|---|---|---|---|
| MMLU Pro | 69.4% | 60.0% | 77.2% | 67.6% |
| AIME 2026 no tools | 42.5% | 37.5% | 77.5% | 20.8% |
| LiveCodeBench v6 | 52.0% | 44.0% | 72.0% | 29.1% |
| Codeforces ELO | 940 | 633 | 1659 | 110 |
| GPQA Diamond | 58.6% | 43.4% | 78.8% | 42.4% |
| Tau2 (media de 3) | 42.2% | 24.5% | 69.0% | 16.2% |
| BigBench Extra Hard | 33.1% | 21.9% | 53.0% | 19.3% |
| MMMLU | 76.6% | 67.4% | 83.4% | 70.7% |
| MMMU Pro (visión) | 52.6% | 44.2% | 69.1% | 49.7% |
| OmniDocBench 1.5 | 0.181 | 0.290 | 0.164 | 0.365 |
| MATH-Vision | 59.5% | 52.4% | 79.7% | 46.0% |
| CoVoST | 35.54 | 33.47 | 38.5* | - |
| FLEURS (menor es mejor) | 0.08 | 0.09 | 0.069* | - |
| MRCR v2 8 needle 128k | 25.4% | 19.1% | 43.4% | 13.5% |

No se han publicado resultados de benchmarks del propio GGUF cuantizado ni de la variante abliterada en la información disponible.

## Requisitos de hardware
- VRAM estimada: el repo completo ocupa 5,9 GB; el fichero `IQ4_XS` de un modelo de ~8B suele situarse alrededor de 4,5-5 GB, más el `mmproj` y el contexto KV. No se publican cifras exactas en la documentación.
- GPU recomendadas: no disponibles. Por tamaño, cualquier GPU con 8 GB o más debería poder ejecutar la cuantización `IQ4_XS` con contexto moderado; modelo orientado a `llama.cpp`, no a servidores de alta gama.
- GPU de consumo: sí cabe en consumer GPU de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4090) ejecutando `IQ4_XS` o las variantes K-quant disponibles en el repo separado.
- Despliegue: llama.cpp (runtime de referencia), Ollama, LM Studio, Jan y Open WebUI, según la model card; compatible con endpoints (`endpoints_compatible`) y `--jinja`.
- Latencia y throughput: no disponibles.
- Configuración de muestreo recomendada: `temperature=1.0`, `top_p=0.95`, `top_k=64`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma 4 E4B OBLITERATED IQ4_XS (este) | 7.52B (Hub) / 8.00B (card) | no disponible | apache-2.0 | GGUF i1 en Hugging Face | Abliterado, multimodal |
| Gemma 4 E4B OBLITERATED GGUF K-quant | ~8B | no disponible | apache-2.0 | GGUF (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) | Mismo modelo base, sin iMatrix |
| google/gemma-4-E4B-it | ~8B | no disponible | no disponible en la información | Hugging Face | Base sin abliterar |
| Gemma 4 E2B | menor | no disponible | no disponible en la información | Hugging Face | Referencia E2B: MMLU Pro 60,0%, LiveCodeBench 44,0% |

No se dispone de datos de contexto ni de mediciones directas del GGUF para comparar latencia o calidad de cuantización.

## Limitaciones y advertencias
- Alucinación: como todo modelo pequeño (~8B), la fiabilidad en razonamiento complejo es limitada (GPQA Diamond 58,6%, Tau2 42,2%); verificar salidas críticas.
- Eliminación de rechazos: la variante "obliterated" puede producir contenido sensible sin filtro; conviene aplicar moderación en producción.
- Licencia: el repo declara apache-2.0, pero el modelo base es Gemma de Google, que normalmente usa una licencia propia; verificar los términos reales del modelo base antes de uso comercial.
- Idiomas: la lista de idiomas soportados no está disponible; no asumir cobertura multilingüe fuera de lo indicado.
- Contexto largo: la referencia MRCR v2 a 128k del E4B es solo 25,4%, por lo que la recuperación en ventanas largas es débil.
- Diferencias de cuantización: los benchmarks mostrados son del modelo base sin abliterar y sin cuantizar; no representan fidelidad tras `IQ4_XS` ni tras el proceso de abliteración.
- Checkpoint muy reciente: creado el 2026-12-29, sin descargas ni likes; sin validación comunitaria.
- Metadatos inconsistentes: 7.518.069.290 parámetros en el Hub frente a 8.00B en la card; confirmar tamaño real antes de dimensionar hardware.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-E4B-it-OBLITERATED-i1-GGUF
- Modelo base abliterado: https://huggingface.co/OBLITERATUS/gemma-4-E4B-it-OBLITERATED
- Modelo original: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio K-quant: https://huggingface.co/ggufvault/gemma-4-E4B-it-OBLITERATED-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
