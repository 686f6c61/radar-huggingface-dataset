# ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF

## Resumen

Repositorio de cuantizaciones GGUF en formato i1 (iMatrix) del modelo Meta-Llama-3.1-8B-Instruct-abliterated, publicado por el usuario ggufvault. Se trata de una versión "abliterated" (sin las direcciones de rechazo del modelo original) del Llama 3.1 8B Instruct de Meta, cuantizada con llama.cpp para su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base tiene 8.030 millones de parámetros, arquitectura LlamaForCausalLM y una ventana de contexto de 131.072 tokens. Este repositorio concreto ofrece únicamente dos cuantizaciones no lineales de 4 bits (IQ4_NL e IQ4_XS) con protección de tensores de salida y embeddings en Q8_0, calibradas con el corpus híbrido bartowski_v6 (chat, tool calling, código y chain-of-thought).

Es relevante para desarrolladores que necesitan ejecutar un modelo conversacional de 8B en hardware de consumo con restricciones de memoria, manteniendo el contexto largo de Llama 3.1 y un comportamiento sin filtros de rechazo. La licencia es llama3.1, con las restricciones de uso comercial que impone Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.312 (8,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw); tensores de salida y embeddings protegidos en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (cuantizado con llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de la familia Llama 3.1 con 8,03B de parámetros, derivado de meta-llama/Meta-Llama-3.1-8B-Instruct y posteriormente modificado mediante la técnica de abliteration por mlabonne, que elimina las direcciones de activación asociadas al rechazo de peticiones. El modelo base de Meta fue entrenado con datos masivos de texto y ajustado con instrucciones y preferencias humanas (RLHF), aunque la model card del repositorio no detalla el número de tokens de entrenamiento ni la composición del dataset original.

La cuantización de este repositorio emplea el método i1 de ggufvault, basado en iMatrix con cuantizaciones no lineales IQ*, usando el corpus de calibración bartowski_v6 Hybrid (chat multi-turno, function/tool calling, GSM8K para matemáticas y python_code_instructions_18k_alpaca para código), con 40 chunks de 512 tokens (~20.480 tokens de calibración). Se aplica protección sota_protect sobre tensores de salida y embeddings, fijándolos en Q8_0 para reducir la degradación de calidad. El chat template es el de Llama 3, embebido en el GGUF y compatible con `--jinja`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Llama 3.
- Razonamiento y matemáticas (el corpus de calibración incluye GSM8K y chain-of-thought).
- Generación de código (calibración con python_code_instructions_18k_alpaca).
- Soporte de tool calling / function calling (incluido en la calibración; tokens especiales `<|eom_id|>` para llamadas a herramientas).
- Contexto largo de hasta 131.072 tokens, útil para documentos extensos y conversaciones prolongadas.
- Comportamiento "uncensored" / abliterated: menor tendencia a rechazar peticiones que el Instruct original.
- Capacidades multilingües: no disponibles en la información del repositorio (Llama 3.1 soporta oficialmente 8 idiomas, pero no se detalla aquí).
- No dispone de visión ni audio.

## Casos de uso

- Asistente conversacional local sin filtros: el modelo puede gestionar diálogos multi-turno en aplicaciones de escritorio (LM Studio, Jan, Open WebUI) con un contexto de hasta 131K tokens, útil para prototipado rápido y uso personal donde se requiere menor censura.
- Generación de código en local: al estar calibrado con datos de código Python y soportar tool calling, puede integrarse en editores o pipelines de desarrollo para autocompletar y explicar código sin enviar datos a la nube.
- Análisis de documentos largos: con 131K tokens de contexto, puede resumir, extraer información o responder preguntas sobre contratos, informes o libros completos en una sola pasada.
- Agentes y automatización con herramientas: el soporte de function calling permite construir agentes que consulten APIs o ejecuten acciones multi-paso en entornos controlados.
- Educación y experimentación en IA: al ser un modelo abliterated de 8B ejecutable en GPU de consumo, es adecuado para investigar el efecto de la abliteration, comparar cuantizaciones IQ4 y estudiar comportamiento sin refusal.
- Atención al cliente o chatbots de nicho: para despliegues donde se necesita un tono menos restrictivo o respuestas más directas, aunque requiere revisión de seguridad propia.
- Razonamiento matemático asistido: la calibración con GSM8K y CoT lo hace utilizable para resolver problemas paso a paso en entornos offline.

## Benchmarks y rendimiento

Los benchmarks reportados en la model card corresponden al modelo base mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated (no a la cuantización concreta):

| Benchmark | Puntuación |
|---|---:|
| IFEval (0-Shot, strict accuracy) | 73,29 |
| BBH (3-Shot, normalized accuracy) | 27,13 |
| MATH Lvl 5 (4-Shot, exact match) | 6,42 |
| GPQA (0-shot, acc_norm) | 0,89 |
| MuSR (0-shot, acc_norm) | 3,21 |
| MMLU-PRO (5-shot, accuracy) | 27,81 |

No se han publicado resultados de benchmarks específicos para las cuantizaciones IQ4_NL e IQ4_XS de este repositorio.

## Requisitos de hardware

- VRAM/RAM mínima: ~6,0 GB para IQ4_XS (4,89 GB de archivo) y ~6,2 GB para IQ4_NL (5,10 GB de archivo), según la model card.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070, RTX 4090); en A100/H100 el modelo queda muy desaprovechado, pero funciona.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más (con margen ajustado para IQ4_XS); también en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también compatible con endpoints (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles en la información proporcionada.
- Parámetros de muestreo recomendados por el autor: temperature=0,6, top_p=0,9.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este repo (Llama-3.1-8B-Instruct-abliterated i1-GGUF) | 8,03B | 131.072 | llama3.1 | GGUF (IQ4_NL, IQ4_XS) |
| mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated | 8,03B | 131.072 | llama3.1 | safetensors (modelo base) |
| meta-llama/Meta-Llama-3.1-8B-Instruct | 8,03B | 131.072 | llama3.1 | safetensors, GGUF comunitarios |
| ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF | 8,03B | 131.072 | llama3.1 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |

Rendimiento comparativo entre estas variantes: no disponible en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina direcciones de rechazo, lo que reduce la seguridad del modelo: puede generar contenido sensible, ofensivo o peligroso con mayor facilidad. Requiere filtros y revisión propios en producción.
- Riesgo de alucinación presente, como en cualquier modelo de 8B; los benchmarks del base muestran puntuaciones bajas en GPQA (0,89) y MuSR (3,21), indicando debilidad en razonamiento avanzado y multi-paso.
- La cuantización a 4 bits introduce degradación adicional de calidad frente al modelo en safetensors, aunque se mitiga con protección Q8_0 en tensores críticos.
- Licencia llama3.1: impone restricciones de uso comercial y requiere cumplir la política de uso aceptable de Meta; además, el modelo derivado abliterated puede entrar en conflicto con dichas políticas.
- Idiomas soportados no detallados en el repositorio; el rendimiento multilingüe puede degradarse tras la abliteration y la cuantización.
- El contexto de 131K tokens es nominal; en la práctica, el rendimiento con contextos muy largos puede degradarse y el consumo de memoria aumenta considerablemente.
- El repositorio solo ofrece dos cuantizaciones IQ4; para otras (Q4_K_M, Q5_K_M, etc.) hay que acudir al repositorio hermano enlazado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF
- Modelo base (abliterated): https://huggingface.co/mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated
- Modelo upstream original: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct
- Repositorio con cuantizaciones K-quants: https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo IQ4_XS: https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF/resolve/main/Meta-Llama-3.1-8B-Instruct-abliterated.i1-IQ4_XS.gguf
- Archivo IQ4_NL: https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF/resolve/main/Meta-Llama-3.1-8B-Instruct-abliterated.i1-IQ4_NL.gguf
