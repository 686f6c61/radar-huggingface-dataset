# ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-GGUF

## Resumen

Llama-3.1-8B-Lexi-Uncensored-V2-GGUF es la versión cuantizada en formato GGUF del modelo Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2, un ajuste fino de Llama 3.1 8B de Meta con las restricciones de contenido alineadas relajadas. La cuantización la publica el repositorio ggufvault y está pensada para despliegue local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo conserva la arquitectura LlamaForCausalLM del original, con 8.030.261.312 parámetros y una ventana de contexto de 131.072 tokens. Se distribuye en cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M), lo que permite ejecutarlo en GPU de consumo con distintos compromisos de calidad y memoria.

Su relevancia práctica radica en que ofrece un modelo conversacional de 8B sin filtros de contenido, con plantilla de chat de Llama 3 y soporte de tool calling, en un formato directamente ejecutable en hardware modesto. La licencia es llama3.1, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parámetros totales | 8.030.261.312 (8,03B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estáticas); iQuants IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Llama 3.1 con 8,03B de parámetros y contexto nativo de 128K tokens. La cuantización se ha realizado con llama.cpp mediante conversión estática K-Quant, generando los cuatro niveles Q8_0, Q6_K, Q5_K_M y Q4_K_M.

El proceso de calibración emplea el corpus bartowski_v6 (GGUFVault v6 Hybrid), que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La mezcla es estratificada multi-dominio: chat multi-turno, function/tool calling, razonamiento matemático con cadena de pensamiento y fragmentos de código. Los parámetros de calibración son `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens de calibración.

El ajuste fino del modelo base (Lexi-Uncensored-V2) relaja la alineación de contenido del Llama 3.1 original. No se dispone de detalles sobre el dataset de ese ajuste fino ni sobre si se usó RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat de Llama 3 (`<|begin_of_text|>`, `<|start_header_id|>`, `<|eot_id|>`).
- Razonamiento y matemáticas, con calibración específica sobre GSM8K.
- Generación de código, con calibración sobre instrucciones de Python.
- Soporte de tool calling / function calling mediante el formato JSON de Llama 3.1 (`{"name": ..., "parameters": ...}` con token de fin `<|eom_id|>`).
- Capacidad de agentes y razonamiento multi-paso, heredada de Llama 3.1.
- Ventana de contexto de 131.072 tokens para conversaciones y documentos largos.
- Comportamiento sin filtros de contenido (uncensored) en el ajuste fino base.
- Plantilla Jinja2 embebida en el GGUF (`tokenizer.chat_template`, 4.613 caracteres), compatible con `--jinja` en llama.cpp.

## Casos de uso

- Asistente conversacional local sin filtros: ejecutado con Ollama o LM Studio en una GPU de consumo, el modelo mantiene conversaciones multi-turno sobre temas que los modelos alineados rechazan, gracias a su ajuste fino uncensored y a la ventana de 128K tokens.
- Generación de código en local: con calibración sobre instrucciones de Python y soporte de tool calling, puede integrarse en editores o pipelines de desarrollo que requieran ejecución offline sin enviar código a la nube.
- Agentes con function calling: el formato JSON de Llama 3.1 y el token `<|eom_id|>` permiten construir agentes que invocan herramientas externas en flujos multi-paso.
- Procesamiento de documentos largos: la ventana de 131.072 tokens permite resumir, extraer información o responder preguntas sobre contratos, informes o bases de código extensas en una sola pasada.
- Investigación sobre alineación y seguridad: como modelo uncensored de 8B, sirve para estudiar comportamiento sin filtros, comparar respuestas frente a Llama 3.1 alineado y evaluar riesgos de contenido.
- Prototipado en hardware limitado: las cuantizaciones Q4_K_M y Q5_K_M permiten desplegar el modelo en portátiles con GPU de 8-12 GB de VRAM para pruebas de concepto sin infraestructura cloud.
- Chatbot de atención al cliente con contexto largo: la combinación de contexto de 128K y tool calling permite gestionar conversaciones extensas con acceso a sistemas internos mediante funciones.

## Benchmarks y rendimiento

Resultados reportados por el modelo base (copiados de Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2):

| Benchmark | Puntuación |
|---|---|
| IFEval (0-Shot, strict accuracy) | 77,92 |
| BBH (3-Shot, normalized accuracy) | 29,69 |
| MATH Lvl 5 (4-Shot, exact match) | 16,92 |
| GPQA (0-shot, acc_norm) | 4,36 |
| MuSR (0-shot, acc_norm) | 7,77 |
| MMLU-PRO (5-shot, accuracy) | 30,9 |

No se han publicado resultados de benchmarks específicos de las cuantizaciones GGUF en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q8_0 aproximadamente 8,5 GB; Q6_K aproximadamente 6,6 GB; Q5_K_M aproximadamente 5,7 GB; Q4_K_M aproximadamente 4,9 GB (solo pesos, sin contar caché KV).
- GPU recomendadas: A100, H100 o L40S para contexto largo (128K) y throughput alto; RTX 4090 o RTX 3090 para uso local con contexto medio; RTX 4070 Ti / 4080 para cuantizaciones Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: sí, desde 8 GB de VRAM con Q4_K_M (contexto reducido) hasta 12-16 GB para Q6_K/Q8_0 con contexto amplio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio también indica compatibilidad con transformers y endpoints.
- Latencia y throughput estimados: no disponible.
- Tamaño total del repositorio: 26,8 GB (incluye todas las cuantizaciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.1-8B-Lexi-Uncensored-V2-GGUF (este) | 8,03B | 131.072 | llama3.1 | GGUF en HF | Ajuste uncensored, cuantizado K-Quant |
| Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2 | 8,03B | 131.072 | llama3.1 | Pesos originales en HF | Modelo base sin cuantizar |
| Meta Llama 3.1 8B Instruct | 8,03B | 131.072 | llama3.1 | HF, GGUF oficial | Alineado con filtros de contenido |
| Mistral 7B Instruct | 7,2B | 32.768 | Apache 2.0 | HF, GGUF | Licencia más permisiva, contexto menor |

## Limitaciones y advertencias

- El ajuste fino uncensored relaja las salvaguardas de contenido: puede generar respuestas dañinas, ilegales o sesgadas sin rechazo, lo que exige moderación adicional en producción.
- Riesgo de alucinación inherente a un modelo de 8B; los benchmarks reportados (MMLU-PRO 30,9; GPQA 4,36) indican rendimiento limitado en conocimiento avanzado y razonamiento científico.
- Idiomas soportados no disponibles en la información: el modelo base Llama 3.1 está orientado principalmente a inglés, con soporte multilingüe limitado.
- Licencia llama3.1: uso comercial permitido con condiciones (atribución, política de uso aceptable de Meta, umbral de 700 millones de usuarios mensuales); revisar los términos antes de desplegar.
- Las cuantizaciones Q4_K_M y Q5_K_M introducen pérdida de calidad respecto a los pesos originales; para tareas sensibles a precisión se recomienda Q8_0 o el modelo sin cuantizar.
- El contexto de 128K requiere memoria KV considerable; en GPU de consumo habrá que reducir la longitud efectiva de contexto.
- No se han publicado benchmarks de las cuantizaciones concretas ni datos de latencia/throughput.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-GGUF
- Modelo base: https://huggingface.co/Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2
- Repositorio iQuants: https://huggingface.co/ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
