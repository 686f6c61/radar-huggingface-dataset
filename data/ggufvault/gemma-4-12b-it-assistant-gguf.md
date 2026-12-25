# ggufvault/gemma-4-12B-it-assistant-GGUF

## Resumen

`ggufvault/gemma-4-12B-it-assistant-GGUF` es el repositorio de cuantizaciones GGUF estáticas en formato K-Quant publicadas por ggufvault a partir del modelo base `google/gemma-4-12B-it-assistant`. Aunque el nombre del repositorio alude a 12B, los metadatos del Hub y la model card indican 422.857.220 parámetros (423M) y ficheros de peso de entre 0,41 GB y 0,47 GB según la cuantización, por lo que las cifras de tamaño del nombre y del cuerpo real de parámetros no coinciden.

El modelo emplea la arquitectura `Gemma4UnifiedAssistantForCausalLM` (`gemma4_unified_assistant`), orientada a generación de texto y conversación asistida con soporte declarado de tool calling, cadena de pensamiento y razonamiento matemático. Su interés práctico ahora es que permite desplegar localmente una variante del asistente Gemma 4 en equipos con menos de 2 GB de memoria libre mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, sin necesidad de GPU de centro de datos.

La conversión se realizó con llama.cpp usando cuantización K-Quant estática (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) calibrada con el corpus `bartowski_v6` de GGUFVault, que mezcla conversación multiturno, tool calling, código y razonamiento matemático.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Gemma4UnifiedAssistantForCausalLM` (`gemma4_unified_assistant`), transformer causal con pesos GGUF |
| Parámetros totales | 422.857.220 (423M según la model card; el identificador del repositorio menciona 12B) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` (K-Quant estática); existe un repositorio separado de iQuants ponderadas con iMatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M`, etc.) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base `google/gemma-4-12B-it-assistant`) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Gemma4UnifiedAssistantForCausalLM`, una variante de transformer causal empaquetada para conversación asistida y compatible con tool calling. El repositorio no describe en detalle la composición interna de capas, mecanismos de atención ni si utiliza atención lineal o ventana deslizante, por lo que esos datos figuran como no disponibles.

La cuantización se realizó con llama.cpp mediante conversión estática K-Quant, tomando la fuente `google/gemma-4-12B-it-assistant` y calibrando con el corpus `bartowski_v6` de GGUFVault, descrito como mezcla híbrida de chat, tool calling, código y cadena de pensamiento. La composición declarada del dataset de calibración combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. No se proporcionan datos sobre el número de tokens de entrenamiento del modelo base, composición del dataset de preentrenamiento ni si se aplicó RLHF, DPO u otra alineación.

La model card define como valores por defecto de generación `temperature=1.0`, `top_p=0.95` y `top_k=64`, y describe un formato de prompt específico de Gemma 4 basado en turnos con tokens de parada `<turn|>` y `<eos>`. En relación con el razonamiento, el repositorio solo menciona el uso de etiquetas think en el formato de conversación; no detalla el mecanismo interno de razonamiento.

## Capacidades

- Generación de texto conversacional multiturno con formato de turnos de Gemma 4.
- Razonamiento matemático y aritmético, según los datos del modelo base (AIME 2026 sin herramientas y GSM8K en el corpus de calibración).
- Generación y finalización de código, con referencias del modelo base a LiveCodeBench v6, Codeforces y Python.
- Tool calling y function calling, según la etiqueta `any-to-any` y el corpus de calibración que incluye material de herramientas.
- Capacidades multilingües, con referencia del modelo base a MMMLU en las cifras publicadas.
- Capacidades de visión y audio declaradas para la familia Gemma 4 en las tablas del modelo base (MMMU Pro, MATH-Vision, MedXPertQA MM, CoVoST, FLEURS), aunque el repositorio cuantizado solo declara `text-generation` como pipeline.
- Contexto largo en el modelo base, con datos publicados de MRCR v2 a 128k sobre la variante de 12B Unified.
- Razonamiento de múltiples pasos y uso en agentes, según el formato de turnos y la etiqueta de asistente unificado.
- Compatibilidad con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistencia conversacional local en portátiles: los ficheros `Q4_K_M` (0,41 GB) y `Q5_K_M` (0,41 GB) caben en equipos sin GPU dedicada, permitiendo un asistente en local con llama.cpp u Ollama sin conexión a la nube.
- Escritura y revisión de código en IDE: la cuantización `Q8_0` conserva degradación mínima frente a BF16 según la model card, y el formato GGUF se integra en flujos con LM Studio o extensiones locales.
- Automatización de tareas con herramientas: el soporte declarado de tool calling y function calling permite conectar el modelo a APIs locales mediante llama.cpp y servidor compatible con OpenAI.
- Procesamiento de documentación y resúmenes: los datos del modelo base indican buena capacidad en MMMLU y OmniDocBench, útil para extracción de información de documentos siempre que el contexto real del fichero cuantizado lo permita.
- Entornos de investigación con recursos limitados: el tamaño de 423M parámetros en GGUF permite replicar experimentos de cuantización y medir degradación `Q8_0` frente a `Q4_K_M` en un mismo banco.
- Prototipado de asistentes con razonamiento paso a paso: las etiquetas think y el formato de turnos de Gemma 4 permiten pruebas de prompt engineering sobre razonamiento matemático y lógica sin infraestructura grande.
- Servicios de chat embebidos en aplicaciones de escritorio: los ficheros de menos de 0,5 GB permiten incluir inferencia offline en aplicaciones locales con Open WebUI o Jan.

## Benchmarks y rendimiento

La model card del repositorio reproduce las tablas del modelo base `google/gemma-4-12B-it-assistant` como referencia previa a la cuantización. No hay mediciones específicas de las versiones GGUF publicadas en el repositorio.

| Benchmark | Gemma 4 12B Unified | Gemma 4 31B | Gemma 4 26B A4B | Gemma 3 27B (sin think) |
|---|---:|---:|---:|---:|
| MMLU Pro | 77,2 % | 85,2 % | 82,6 % | 67,6 % |
| AIME 2026 sin herramientas | 77,5 % | 89,2 % | 88,3 % | 20,8 % |
| LiveCodeBench v6 | 72,0 % | 80,0 % | 77,1 % | 29,1 % |
| Codeforces ELO | 1659 | 2150 | 1718 | 110 |
| GPQA Diamond | 78,8 % | 84,3 % | 82,3 % | 42,4 % |
| Tau2 (media de 3) | 69,0 % | 76,9 % | 68,2 % | 16,2 % |
| BigBench Extra Hard | 53,0 % | 74,4 % | 64,8 % | 19,3 % |
| MMMLU | 83,4 % | 88,4 % | 86,3 % | 70,7 % |
| MMMU Pro (visión) | 69,1 % | 76,9 % | 73,8 % | 49,7 % |
| OmniDocBench 1.5 (distancia de edición media, menor es mejor) | 0,164 | 0,131 | 0,149 | 0,365 |
| MATH-Vision | 79,7 % | 85,6 % | 82,4 % | 46,0 % |
| MedXPertQA MM | 48,7 % | 61,3 % | 58,1 % | No disponible |
| CoVoST (audio) | 38,5 | No disponible | No disponible | No disponible |
| FLEURS (menor es mejor) | 0,069 | No disponible | No disponible | No disponible |
| MRCR v2 8 needle 128k | 43,4 % | 66,4 % | 44,1 % | 13,5 % |

No se han publicado benchmarks propios del repositorio GGUF ni comparativas entre las cuantizaciones `Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M`.

## Requisitos de hardware

- VRAM/RAM mínima estimada según la model card: `Q4_K_M` y `Q5_K_M` aproximadamente 1,0 GB; `Q6_K` aproximadamente 1,0 GB; `Q8_0` aproximadamente 1,1 GB.
- Tamaño de fichero: `Q4_K_M` 0,39 GB, `Q5_K_M` 0,41 GB, `Q6_K` 0,43 GB y `Q8_0` 0,47 GB.
- GPU recomendadas: no se indica un listado de GPU específico en la información disponible; con 423M parámetros las cuantizaciones caben en cualquier GPU de consumo con 2 GB o más de VRAM, así como en CPU.
- GPU de consumo: sí cabe, en modelos tipo RTX 3060, RTX 4060, RTX 4090 o tarjetas de gama baja con al menos 1 GB de memoria dedicada, así como en Apple Silicon con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con OpenAI a partir de llama.cpp.
- Latencia y throughput: no disponible en la información proporcionada.
- Ejecución en CPU: viable por el tamaño reducido del fichero, aunque no se documentan cifras de tokens por segundo.
- Repositorio de iQuants adicional: `ggufvault/gemma-4-12B-it-assistant-i1-GGUF` para cuantizaciones ponderadas con iMatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M`, etc.).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento de referencia |
|---|---|---|---|---|---|
| ggufvault/gemma-4-12B-it-assistant-GGUF | 423M (según metadatos; nombre sugiere 12B) | No disponible | Apache 2.0 | GGUF en Hugging Face | Sin benchmarks propios; hereda tabla del modelo base |
| google/gemma-4-12B-it-assistant | No disponible (base del anterior) | No disponible | Apache 2.0 | Modelo base en Hugging Face | MMLU Pro 77,2 %; LiveCodeBench v6 72,0 % |
| ggufvault/gemma-4-12B-it-assistant-i1-GGUF | 423M (según repositorio) | No disponible | Apache 2.0 | GGUF iQuant en Hugging Face | No disponible |
| Gemma 4 31B | No disponible | No disponible | Apache 2.0 (según familia) | Pesos originales | MMLU Pro 85,2 %; LiveCodeBench v6 80,0 % |

La comparativa directa con alternativas fuera de la familia Gemma no está soportada por los datos proporcionados, ya que no se incluyen métricas de otros modelos ni tamaños equivalentes de referencia.

## Limitaciones y advertencias

- Discrepancia de nomenclatura: el identificador del repositorio menciona 12B, mientras que los metadatos del Hub y la model card declaran 422.857.220 parámetros; conviene verificar el tamaño real antes de planificar presupuestos de memoria o comparaciones.
- La cuantización introduce pérdida de precisión frente a BF16; la model card indica degradación mínima para `Q8_0` y `Q6_K`, pero no cuantifica la pérdida para `Q4_K_M` ni `Q5_K_M`.
- Los benchmarks publicados corresponden al modelo base y puedan no reflejar el rendimiento real de las versiones GGUF cuantizadas.
- Las capacidades de visión y audio aparecen en las tablas del modelo base, pero el repositorio cuantizado declara `text-generation` como pipeline; no se confirma que las cuantizaciones GGUF conserven dichas modalidades.
- No se especifica la longitud de contexto efectiva del modelo cuantizado; el dato de MRCR v2 a 128k corresponde al modelo base de 12B Unified.
- No se indican idiomas soportados de forma explícita; el dato de MMMLU sugiere cobertura multilingüe en el modelo base, pero no hay lista oficial en el repositorio.
- Licencia Apache 2.0 en el repositorio de cuantización; deben revisarse las condiciones del modelo base `google/gemma-4-12B-it-assistant` para uso comercial, ya que la model card no las detalla.
- Riesgo de alucinación no evaluado en el repositorio; se recomienda validación humana en tareas críticas.
- La fecha de actualización (24 de diciembre de 2026) es reciente y el repositorio acumula 788 descargas y 0 likes, por lo que el ecosistema de validación comunitaria es limitado.
- El formato de prompt exige tokens y estructura específicos de Gemma 4 (`<bos>`, `<|turn>`, `<turn|>`, `<eos>`); un uso incorrecto del chat template degrada la calidad de las respuestas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-assistant
- Repositorio de iQuants ponderadas: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Fichero Q4_K_M: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-GGUF/resolve/main/gemma-4-12B-it-assistant-Q4_K_M.gguf
- Fichero Q8_0: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-GGUF/resolve/main/gemma-4-12B-it-assistant-Q8_0.gguf
- Fichero Q6_K: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-GGUF/resolve/main/gemma-4-12B-it-assistant-Q6_K.gguf
- Fichero Q5_K_M: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-GGUF/resolve/main/gemma-4-12B-it-assistant-Q5_K_M.gguf
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
