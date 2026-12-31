# ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF

## Resumen

`ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF` es una recopilación de ficheros GGUF cuantizados estáticamente (K-Quants) del modelo `mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated`, una versión "abliterated" (con las direcciones de rechazo suprimidas mediante abliteration) de `meta-llama/Meta-Llama-3.1-8B-Instruct`. El repositorio lo mantiene el usuario `ggufvault` y su propósito es facilitar el despliegue local del modelo en runtimes de inferencia en CPU/GPU como llama.cpp, Ollama, LM Studio, Jan u Open WebUI, sin necesidad de disponer de los pesos originales en formato safetensors.

El modelo subyacente es un transformer denso de 8.030.261.312 parámetros (unos 8,03 B) con arquitectura `LlamaForCausalLM` y una ventana de contexto máxima de 131.072 tokens (128K). La cuantización se ha realizado con llama.cpp en cuatro variantes: Q8_0, Q6_K, Q5_K_M y Q4_K_M, con tamaños que van de 8,54 GB a aproximadamente 5,31 GB para la variante recomendada (Q4_K_M).

Su relevancia actual radica en que permite ejecutar un modelo conversacional de 8B con contexto muy largo en hardware de consumo, manteniendo el formato de chat de Llama 3 (plantilla Jinja2 embebida en el GGUF) y eliminando los filtros de rechazo del modelo original, lo que interesa a desarrolladores que necesitan un modelo local sin restricciones de contenido para tareas de generación creativa, análisis de seguridad o investigación sobre alineación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer denso, decoder-only) |
| Parámetros totales | 8.030.261.312 (~8,03 B) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos); variantes iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; el modelo base Llama 3.1 soporta oficialmente 8 idiomas: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | GGUF (también disponible el base en safetensors en `mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated`) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B Instruct: un transformer decoder-only denso con atención por grupos (GQA), RoPE y ventana de contexto extendida a 128K tokens. El repositorio no reentrena el modelo, sino que aplica cuantización estática K-Quant mediante llama.cpp sobre el checkpoint abliterated de `mlabonne`, que a su vez deriva de `meta-llama/Meta-Llama-3.1-8B-Instruct` tras un proceso de abliteration (supresión de la dirección de rechazo en los pesos).

La calibración de las cuantizaciones utiliza el corpus `bartowski_v6` en su variante "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se emplean `--chunks 40` y `--chunk 512`, lo que equivale a unos 20.480 tokens de calibración con mezcla estratificada de chat multi-turno, function/tool calling, razonamiento matemático y código. Los valores de muestreo por defecto del `generation_config.json` son `temperature=0.6` y `top_p=0.9`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Llama 3 (`<|begin_of_text|>`, `<|start_header_id|>`, `<|eot_id|>`).
- Razonamiento y matemáticas (el corpus de calibración incluye GSM8K y datos de chain-of-thought).
- Generación de código (calibrado con `python_code_instructions_18k_alpaca`).
- Soporte de function/tool calling heredado del modelo Instruct original (los tokens especiales `<|eom_id|>` están presentes).
- Ventana de contexto de 128K tokens, adecuada para documentos largos y conversaciones extensas.
- Comportamiento "uncensored": el proceso de abliteration reduce los rechazos del modelo original ante peticiones sensibles.
- Compatibilidad con runtimes de inferencia local vía GGUF: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.
- Capacidades multimodales (visión, audio): no disponibles; es un modelo exclusivamente de texto.

## Casos de uso

- Despliegue local en portátil o estación de trabajo: con la variante Q4_K_M (5,31 GB) el modelo cabe en GPU de consumo de 8 GB VRAM y permite ejecutar un asistente conversacional de 8B con contexto de 128K sin conexión a la nube.
- Asistente de código en IDE local: al estar calibrado con datos de código Python y soportar tool calling, puede integrarse en flujos tipo Continue o similares para autocompletado y generación de funciones dentro de un repositorio.
- Análisis de documentos extensos: la ventana de 128K tokens permite resumir contratos, informes técnicos o transcripciones largas en una única pasada, sin fragmentación agresiva.
- Investigación sobre alineación y seguridad: la variante abliterated es útil para estudiar cómo la supresión de la dirección de rechazo afecta a la tasa de respuestas dañinas y a los benchmarks de seguridad.
- Generación creativa sin restricciones de contenido: escritura de ficción, guiones o diálogos donde el modelo Instruct original rechazaría temáticas sensibles.
- Evaluación de cuantizaciones: el repositorio ofrece cuatro niveles K-Quant con calibración documentada, lo que permite medir el impacto de Q4_K_M frente a Q8_0 en tareas de razonamiento y código.
- Backend de chatbot en Ollama o Open WebUI: el GGUF incluye la plantilla de chat Jinja2 embebida, por lo que se puede cargar directamente con `ollama run` o mediante la API compatible de Ollama.

## Benchmarks y rendimiento

La model card reproduce los benchmarks del modelo base `mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated`. No se han publicado resultados específicos de las cuantizaciones GGUF en la información disponible.

| Benchmark | Score (modelo base abliterated) |
|---|---|
| IFEval (0-Shot, strict accuracy) | 73,29 |
| BBH (3-Shot, normalized accuracy) | 27,13 |
| MATH Lvl 5 (4-Shot, exact match) | 6,42 |
| GPQA (0-shot, acc_norm) | 0,89 |
| MuSR (0-shot, acc_norm) | 3,21 |
| MMLU-PRO (5-shot, accuracy) | 27,81 |

No se han publicado resultados de benchmarks de las cuantizaciones GGUF en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima estimada según la tabla de la model card: Q8_0 ~10,4 GB; Q6_K ~8,3 GB; Q5_K_M y Q4_K_M por debajo (Q4_K_M pesa 5,31 GB en disco, por lo que requiere aproximadamente 6-7 GB de VRAM/RAM para inferencia con overhead).
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para Q8_0 y contextos largos; RTX 4070/4080 o RTX 3060 de 12 GB para Q6_K y Q5_K_M.
- Cabe en GPU de consumo: sí, la variante Q4_K_M cabe en GPUs de 8 GB VRAM (RTX 3070, RTX 4060 Ti 8 GB) y en Apple Silicon con 16 GB de memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio indica compatibilidad con endpoints (`endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF | 8,03 B | 128K | llama3.1 | GGUF | Cuantización K-Quant de la versión abliterated |
| mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated | 8,03 B | 128K | llama3.1 | safetensors | Checkpoint base sin cuantizar del que deriva este repo |
| meta-llama/Meta-Llama-3.1-8B-Instruct | 8,03 B | 128K | llama3.1 | safetensors | Modelo oficial con filtros de seguridad activos |
| ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF | 8,03 B | 128K | llama3.1 | GGUF (iQuants) | Variante con cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M) del mismo autor |

## Limitaciones y advertencias

- El proceso de abliteration elimina o reduce los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido dañino, ilegal o sesgado; no es adecuado para despliegues orientados al público sin filtros adicionales.
- Los benchmarks del modelo base abliterated muestran caídas notables frente al Llama 3.1 8B Instruct original en tareas de razonamiento (MMLU-PRO 27,81, BBH 27,13, GPQA 0,89), lo que sugiere que la abliteration degrada capacidades además de eliminar rechazos.
- Riesgo de alucinación inherente a un modelo de 8B; la ventana de 128K no garantiza recuperación fiable de información en contextos muy largos.
- La licencia llama3.1 impone restricciones de uso comercial (umbral de 700 millones de usuarios mensuales, obligación de mostrar "Built with Llama" y de cumplir la política de uso aceptable de Meta), lo que puede entrar en conflicto con el uso de una variante abliterated.
- La model card no declara la lista de idiomas soportados; el soporte multilingüe se hereda del modelo base y puede degradarse tras la abliteration.
- Las cuantizaciones Q4_K_M y Q5_K_M introducen pérdida de precisión adicional frente a Q8_0; para tareas sensibles a exactitud se recomienda Q6_K o Q8_0.
- El repositorio tiene 1.807 descargas y 0 likes en el momento de la consulta, sin señales de validación comunitaria extensa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated
- Modelo original de Meta: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct
- Variante iMatrix iQuants: https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero Q4_K_M recomendado: https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF/resolve/main/Meta-Llama-3.1-8B-Instruct-abliterated-Q4_K_M.gguf
