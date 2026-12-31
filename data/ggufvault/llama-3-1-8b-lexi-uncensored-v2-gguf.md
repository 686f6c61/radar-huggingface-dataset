# ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-GGUF

## Resumen

Llama-3.1-8B-Lexi-Uncensored-V2-GGUF es una conversión cuantizada en formato GGUF del modelo Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2, un ajuste fino de Llama 3.1 8B con las restricciones de contenido reducidas. El repositorio lo mantiene el usuario ggufvault y ofrece cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp para su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base cuenta con 8.030.261.312 parámetros (8,03 B) y una ventana de contexto de 131.072 tokens, heredada de la arquitectura Llama 3.1. Su relevancia actual radica en que permite ejecutar un modelo conversacional de 8 B con contexto largo en hardware de consumo, sin depender de API externas, y con una plantilla de chat compatible con function calling.

La ficha describe las características del paquete GGUF y de su modelo base; los detalles de entrenamiento del ajuste fino original no están publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.312 (8,03 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estáticas K-Quant); iQuants ponderados IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (con plantilla Jinja2 embebida en tokenizer.chat_template) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LlamaForCausalLM de Llama 3.1, un transformer decoder-only denso de 8,03 B de parámetros con ventana de contexto de 131.072 tokens. La plantilla de chat es la de Llama 3, copiada del modelo base Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2, con 4.613 caracteres y compatible con `--jinja`. Los tokens de parada son `<|eot_id|>` y `<|eom_id|>`.

La cuantización se realizó mediante conversión estática K-Quant con llama.cpp. El corpus de calibración empleado fue `bartowski_v6` (GGUFVault v6 Hybrid, con mezcla de chat, tool calling, código y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibración). No se dispone de información sobre el proceso de entrenamiento del ajuste fino original (datos, número de tokens, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla Llama 3.
- Ventana de contexto de 131.072 tokens, adecuada para documentos largos y conversaciones extensas.
- Soporte de function calling / tool calling mediante el formato JSON de Llama 3.1 (`{"name": ..., "parameters": ...}`) y el bloque `Environment: ipython`.
- Compatibilidad con agentes y razonamiento multi-paso gracias a la plantilla de herramientas y a la ventana de contexto amplia.
- Capacidades multilingües: no disponibles en los metadatos del repositorio.
- Ajuste fino orientado a reducir restricciones de contenido (modelo "uncensored"), lo que amplía el rango de respuestas en temas sensibles.
- Ejecución local en runtimes GGUF (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).
- Parámetros de muestreo recomendados por el autor: `temperature=0.6`, `top_p=0.9`.

## Casos de uso

- Asistente conversacional local: el modelo puede mantener diálogos multi-turno en el equipo del usuario mediante Ollama o LM Studio, sin enviar datos a servicios externos, aprovechando la plantilla Llama 3 y los 131.072 tokens de contexto.
- Procesamiento de documentos largos: resúmenes, extracción de información y preguntas sobre contratos, informes o código fuente de decenas de miles de tokens, gracias a la ventana de contexto extendida.
- Agentes con tool calling: integración en flujos donde el modelo invoca funciones (APIs, consultas a bases de datos, ejecución de código) usando el formato JSON de Llama 3.1 y el bloque `Environment: ipython`.
- Generación de código en local: el corpus de calibración incluye instrucciones de Python (`python_code_instructions_18k_alpaca`), por lo que el modelo es adecuado para autocompletado y generación de scripts en entornos sin conexión.
- Razonamiento matemático asistido: la calibración incluye GSM8K y cadena de pensamiento, lo que permite usar el modelo para resolver problemas aritméticos paso a paso en aplicaciones educativas o de análisis.
- Despliegue en hardware de consumo: con cuantizaciones Q4_K_M o Q5_K_M el modelo cabe en GPUs de 8-12 GB, lo que permite prototipado y demos en portátiles o estaciones de trabajo sin GPU de datacenter.
- Investigación sobre alineación y seguridad: al ser un ajuste "uncensored", sirve como referencia para estudiar el efecto de reducir restricciones de contenido en las respuestas del modelo.

## Benchmarks y rendimiento

Los benchmarks reportados por el modelo base (copiados de Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2) son los siguientes:

| Benchmark | Puntuación |
|---|---:|
| IFEval (0-Shot) (strict accuracy) | 77,92 |
| BBH (3-Shot) (normalized accuracy) | 29,69 |
| MATH Lvl 5 (4-Shot) (exact match) | 16,92 |
| GPQA (0-shot) (acc_norm) | 4,36 |
| MuSR (0-shot) (acc_norm) | 7,77 |
| MMLU-PRO (5-shot) (accuracy) | 30,9 |

No se han publicado resultados de benchmarks específicos para las cuantizaciones GGUF en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (8,03 B de parámetros):
  - Q8_0: aproximadamente 8,5-9 GB.
  - Q6_K: aproximadamente 6,5-7 GB.
  - Q5_K_M: aproximadamente 5,5-6 GB.
  - Q4_K_M: aproximadamente 4,5-5 GB.
  - Añadir espacio para la caché KV, que crece con la longitud de contexto (hasta 131.072 tokens).
- GPU recomendadas: A100 40/80 GB, H100 para contexto máximo y alto throughput; RTX 4090 (24 GB) para Q8_0 con contexto largo; RTX 3090/4080 (16-24 GB) para Q6_K y Q5_K_M.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más con Q4_K_M o Q5_K_M; en 6 GB con cuantizaciones más agresivas no incluidas en este repositorio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también es compatible con endpoints (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Llama-3.1-8B-Lexi-Uncensored-V2-GGUF (este) | 8,03 B | 131.072 | llama3.1 | GGUF | Ajuste uncensored, cuantizaciones K-Quant |
| Meta-Llama-3.1-8B-Instruct | 8,03 B | 131.072 | llama3.1 | safetensors, GGUF | Modelo oficial con alineación estándar |
| Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2 | 8,03 B | 131.072 | llama3.1 | safetensors | Modelo base sin cuantizar del que deriva este repositorio |
| Mistral-7B-Instruct-v0.3 | 7,25 B | 32.768 | Apache 2.0 | safetensors, GGUF | Alternativa de contexto menor y licencia más permisiva |

## Limitaciones y advertencias

- Al ser un ajuste "uncensored", el modelo puede generar contenido sensible, ofensivo o inapropiado con mayor frecuencia que la versión oficial de Llama 3.1; requiere filtros y políticas de uso en producción.
- Riesgo de alucinación inherente a modelos de 8 B, especialmente en tareas de conocimiento factual y matemáticas avanzadas (MATH Lvl 5: 16,92; GPQA: 4,36).
- Idiomas soportados no documentados en el repositorio; el rendimiento multilingüe no está garantizado.
- La licencia llama3.1 impone restricciones de uso comercial (política de uso aceptable de Meta) que deben revisarse antes de desplegar en producción.
- Las cuantizaciones Q4_K_M y Q5_K_M introducen pérdida de precisión respecto al modelo en safetensors; conviene validar la calidad en la tarea concreta.
- El contexto de 131.072 tokens exige memoria KV considerable; en GPU de consumo puede ser necesario reducir la longitud efectiva.
- Los benchmarks disponibles corresponden al modelo base y no a las versiones cuantizadas.
- El repositorio tiene 0 likes y 2.758 descargas en el momento de la consulta; la comunidad de validación es limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-GGUF
- Modelo base: https://huggingface.co/Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2
- Repositorio de iQuants: https://huggingface.co/ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
