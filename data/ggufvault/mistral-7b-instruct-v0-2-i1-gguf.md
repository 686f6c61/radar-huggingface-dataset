# ggufvault/Mistral-7B-Instruct-v0.2-i1-GGUF

## Resumen

`ggufvault/Mistral-7B-Instruct-v0.2-i1-GGUF` es una cuantización GGUF del modelo instructivo Mistral-7B-Instruct-v0.2 de Mistral AI, publicada por ggufvault con la edición i1 basada en matrices de importancia (imatrix). Los pesos proceden de `mistralai/Mistral-7B-Instruct-v0.2`, un transformer causal entrenado para conversación y ajustado por instrucciones, con 7.241.732.096 parámetros en precisión completa y una ventana de contexto de 32.768 tokens.

El repositorio no distribuye el modelo original en `safetensors`, sino ficheros GGUF pensados para inferencia local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. En concreto se ofrecen cuantizaciones no lineales de cuatro bits del perfil i1 (`IQ4_NL` e `IQ4_XS`), con tensores de salida y embedding protegidos en `Q8_0` y calibración sobre un corpus híbrido de chat, herramientas, código y razonamiento matemático. Es relevante porque permite ejecutar un modelo de 7B con 32K de contexto en hardware de consumo, manteniendo el formato de chat Mistral y la plantilla de tool calling.

La licencia es Apache 2.0, lo que facilita el uso comercial sin restricciones adicionales, y el repositorio indica compatibilidad con endpoints. En el momento de la consulta acumula 1.122 descargas y 0 me gusta, con fecha de creación en diciembre de 2026 y última actualización en la misma fecha.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso, clase `MistralForCausalLM` |
| Parámetros totales | 7.241.732.096 (7,24B) |
| Parámetros activos | No aplica: el modelo no es MoE |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | GGUF i1: `IQ4_NL` e `IQ4_XS` (cuantización no lineal con protección `Q8_0` en salida y embedding). Existen aparte cuantizaciones estáticas `Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M` en el repositorio hermano |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); etiqueta de librería `transformers` |

Otros datos del repositorio: tamaño total de 8,3 GB, pipeline `text-generation`, etiquetas de conversacional, `mistral-common`, `imatrix`, `llama.cpp`, `ollama`, `lmstudio` y `eval-results`. El motivo de consulta del modelo base aparece como `finetuned`/`quantized`.

## Arquitectura y entrenamiento

El modelo base es `mistralai/Mistral-7B-Instruct-v0.2`, un transformer causal denso de 7,24B parámetros con decodificación autorregresiva estándar y ventana de contexto de 32.768 tokens. La arquitectura declarada en el repositorio es `MistralForCausalLM`, y la plantilla de conversación es la de Mistral, copiada del modelo original e integrada en el GGUF en `tokenizer.chat_template` en forma de plantilla Jinja2 (`--jinja` listo). La información proporcionada no detalla la composición del dataset de preentrenamiento ni las fases de alineación del modelo original.

El proceso de cuantización sí está documentado. Se empleó llama.cpp con cuantizaciones compactas no lineales `IQ*` y un perfil de protección de tensores (`sota_protect`, corpus de referencia `bartowski_v6`). La calibración usó el corpus "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de cubrir conversación multi-turno, llamada a funciones, cadena de pensamiento matemática y fragmentos de código. Los parámetros de pase indicados son `--chunks 40` y `--chunk 512`, unos 20.480 tokens de calibración. Los tensores de salida y de embedding se mantienen en `Q8_0` para limitar la degradación en la proyección final.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 32.768 tokens.
- Ajuste por instrucciones siguiendo la plantilla Mistral: etiquetas de prompt `[INST]` y `[/INST]`, con soporte de bloque `SYSTEM_PROMPT`.
- Llamada a funciones y herramientas mediante el bloque `AVAILABLE_TOOLS` y `TOOL_CALLS`, con argumentos en JSON según la plantilla documentada.
- Razonamiento matemático y de cadena de pensamiento, reflejado en la calibración con `gsm8k`.
- Generación y explicación de código, contemplada en la calibración con instrucciones de código Python.
- Tokens de parada declarados: `[/INST]` y `</s>`.
- Compatibilidad con endpoints y con los runtimes llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidades multimodales (visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Asistentes conversacionales locales: el modelo permite mantener conversaciones multi-turno con hasta 32.768 tokens de contexto usando la plantilla Mistral, lo que resulta adecuado para despliegues en escritorio o en servidor propio sin dependencia de API externa.
- Llamada a funciones en aplicaciones propias: la plantilla documentada incluye `AVAILABLE_TOOLS` y `TOOL_CALLS`, de modo que el modelo puede emitir llamadas en JSON que el orquestador ejecute contra bases de datos o servicios internos.
- Agentes de varios pasos: la combinación de tool calling y 32K de contexto permite encadenar consultas y mantener el historial de acciones dentro de la misma ventana.
- Asistencia a la programación en local: el ajuste por instrucciones y la calibración con instrucciones de código Python lo hacen utilizable para explicar, revisar y completar fragmentos de código con una herramienta tipo LM Studio u Open WebUI.
- Resolución de problemas matemáticos guiados: la calibración con `gsm8k` orienta el modelo hacia respuestas paso a paso, útil en tutores o cuadernos interactivos.
- Enrutado y clasificación de texto en pipelines: al ser un modelo de 7B cuantizado a cuatro bits, puede desplegarse en una GPU de consumo para tareas de extracción, resumen o clasificación con prompts de sistema largos.
- Evaluación comparativa de cuantizaciones: las etiquetas `eval-results` y la existencia de un repositorio hermano con cuantizaciones K-quant permiten comparar calidad y tamaño entre perfiles i1 y estáticos en un mismo entorno de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye la etiqueta `eval-results` y menciones a calibración, pero no se proporcionan cifras de MMLU, HumanEval, GSM8K ni de perplejidad para esta cuantización.

## Requisitos de hardware

- Tamaño del repositorio: 8,3 GB en total, repartido entre los distintos ficheros GGUF de la edición i1.
- Con cuantizaciones de cuatro bits (`IQ4_NL`, `IQ4_XS`) sobre 7,24B parámetros, el peso del modelo se sitúa en torno a los 4 GB; la VRAM necesaria depende además de la ventana de contexto activa y del tamaño de la caché KV, que no se detalla en la información proporcionada.
- GPU de consumo: el tamaño de los ficheros permite ejecución en tarjetas con 8 GB o más de VRAM, y la ventana de 32K exige más memoria; no se indica una asignación concreta por modelo de GPU.
- GPU de centro de datos: no se detallan recomendaciones para A100 o H100 en la información disponible.
- Opciones de despliegue documentadas: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; también figura la etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| ggufvault/Mistral-7B-Instruct-v0.2-i1-GGUF | 7,24B | 32.768 | GGUF i1 (`IQ4_NL`, `IQ4_XS`) | Apache 2.0 | Cuantización no lineal con protección `Q8_0` y calibración híbrida |
| ggufvault/Mistral-7B-Instruct-v0.2-GGUF | 7,24B | 32.768 (según modelo base) | GGUF K-quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) | Apache 2.0 | Mismo modelo base con cuantizaciones estáticas, citado en la model card |
| mistralai/Mistral-7B-Instruct-v0.2 | 7,24B | 32.768 | `safetensors` (modelo original) | Apache 2.0 | Referencia en precisión completa; requiere más memoria |

No se dispone de otros modelos comparables con datos verificados en la información proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base ni de la cuantización en la información disponible.
- Riesgo de alucinación inherente a los modelos de 7B ajustados por instrucciones; no hay evaluación publicada en el repositorio que cuantifique este riesgo.
- Los idiomas soportados no están declarados; la model card no incluye la lista de idiomas y el campo de idiomas del Hub aparece vacío, por lo que no se garantiza un rendimiento multilingüe.
- La cuantización a cuatro bits introduce pérdida de precisión respecto al modelo original; el repositorio no publica métricas de degradación comparativas.
- La calibración se realizó con unos 20.480 tokens y un corpus híbrido, lo que puede favorecer dominios concretos (chat, herramientas, código, matemáticas) frente a otros.
- La licencia Apache 2.0 permite uso comercial, pero conviene mantener la atribución y revisar los términos del modelo base.
- El formato GGUF está orientado a llama.cpp y runtimes compatibles; aunque la etiqueta de librería es `transformers`, el uso con esa librería requiere soporte específico de GGUF y no es el flujo principal documentado.
- La plantilla de chat Jinja2 es extensa y tiene reglas estrictas (rechaza conversaciones vacías y roles inesperados); una integración incorrecta puede provocar errores de plantilla.
- El modelo no es MoE y no dispone de capacidades multimodales según la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Mistral-7B-Instruct-v0.2-i1-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Cuantizaciones K-quant del mismo autor: https://huggingface.co/ggufvault/Mistral-7B-Instruct-v0.2-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
