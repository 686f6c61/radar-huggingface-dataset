# ggufvault/Qwen3-1.7B-Base-i1-GGUF

## Resumen

`ggufvault/Qwen3-1.7B-Base-i1-GGUF` es una colección de cuantizaciones GGUF del modelo base Qwen3-1.7B-Base (Qwen, 1.720.574.976 parámetros) realizada por el usuario ggufvault. No es un modelo nuevo, sino una redistribución optimizada para inferencia local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El problema que resuelve es el despliegue en hardware modesto: el modelo original en pesos completos ocupa aproximadamente 3,3 GB, mientras que las cuantizaciones IQ3_M, IQ4_XS e IQ4_NL reducen el peso de forma sustancial manteniendo tensores críticos (embeddings y capa de salida) en Q8_0. La arquitectura es Qwen3ForCausalLM (transformer decoder-only) con 32.768 tokens de ventana de contexto.

Su relevancia inmediata radica en que combina una licencia Apache 2.0 permisiva con cuantizaciones «imatrix» calibradas sobre un corpus mixto (chat, herramientas, código y razonamiento), lo que permite ejecutar un modelo de 1,72B parámetros en CPU o en GPUs de consumo con calidad razonable para tareas conversacionales y de generación de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.720.574.976 (1,72B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (con protección Q8_0 en tensores de salida y embeddings) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Datos adicionales del repositorio: tamaño del repo 3,3 GB, librería declarada `transformers`, pipeline `text-generation`, plantilla de chat ChatML (con soporte de etiquetas think) heredada del modelo base.

## Arquitectura y entrenamiento

El modelo subyacente sigue la arquitectura Qwen3ForCausalLM, un transformer decoder-only de 1,72B parámetros y ventana de 32.768 tokens. La cuantización se ha generado con llama.cpp aplicando el método iMatrix (cuantización no lineal compacta de tipo IQ*), con el perfil `sota_protect` que mantiene en Q8_0 los tensores de embeddings y de salida para limitar la degradación.

La calibración utiliza el corpus `bartowski_v6` (GGUFVault v6 Hybrid), que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Es una mezcla estratificada de conversación multi-turno, llamadas a funciones y herramientas, razonamiento matemático y código Python. No se ha publicado información sobre datos de pretraining, número de tokens, composición del dataset original ni fases de RLHF/DPO del modelo base en esta ficha.

## Capacidades

- Generación de texto en formato conversacional con plantilla ChatML (roles system, user, assistant).
- Soporte de tool calling / function calling mediante etiquetas XML `<tool_call>` y `<tools>`, con esquema JSON de argumentos.
- Razonamiento en varios pasos: la plantilla incluye etiquetas think para separar contenido de razonamiento, con soporte `--jinja` en llama.cpp.
- Resolución de problemas matemáticos por la presencia de gsm8k en la calibración (no implica rendimiento verificado).
- Generación de código, especialmente Python, por la inclusión de instrucciones de código en el corpus.
- Uso como modelo base para fine-tuning o como motor de autocompletado y generación libre.
- Capacidades multilingües: no disponibles (no hay listado de idiomas en la información).
- Sin capacidades de visión, audio ni modalidad mixta.

## Casos de uso

- Asistente chat local en escritorio: con la plantilla ChatML embebida y la ventana de 32.768 tokens, el modelo puede gestionar conversaciones multi-turno en Ollama, LM Studio o Jan sin conexión a la nube, ideal para entornos corporativos con restricciones de privacidad.
- Desarrollo de agentes con tool calling: el chat template soporta el esquema `<tools>`/`<tool_call>` con JSON de argumentos, lo que permite integrar el modelo en frameworks de agentes para ejecutar funciones externas (consultas a API, base de datos, sistema de archivos).
- Generación y autocompletado de código en el editor: el corpus de calibración incluye instrucciones de Python de `python_code_instructions_18k_alpaca`, lo que da al cuantizado una cierta sensibilidad a código; puede conectarse a extensiones de editor vía API local compatible con llama.cpp.
- Inferencia en CPU o equipos sin GPU: con cuantizaciones IQ3_M e IQ4_XS el modelo cabe en varios cientos de megabytes, lo que permite ejecutarlo en portátiles o servidores sin aceleración dedicada.
- Base para fine-tuning ligero sobre GGUF: aunque el formato GGUF no es el ideal para entrenamiento, la disponibilidad de pesos cuantizados facilita tareas de evaluación rápida y prototipado antes de decidir si entrenar el modelo original.
- Procesamiento de documentos con contexto largo: la ventana de 32.768 tokens permite resumir o extraer información de documentos de decenas de miles de palabras en un único prompt, útil para pipelines documentales locales.
- Servidor HTTP local con compatibilidad OpenAI: el repositorio declara `endpoints_compatible`, por lo que puede exponerse vía `llama-server` o Ollama como API compatible con clientes que hablan el protocolo OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para IQ3_M, en torno a 1,2-1,5 GB para IQ4_XS e IQ4_NL, más el overhead del contexto KV (a 32.768 tokens puede añadir 1-2 GB adicionales según batch y cuantización del KV cache).
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM; modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobrados para este tamaño.
- Cabe en GPUs de consumo: sí, incluso en equipos integrados o CPU-only; en una RTX 4090 se pueden usar ventanas de contexto muy amplias y batch grandes.
- Opciones de despliegue: llama.cpp (CLI y `llama-server`), Ollama, LM Studio, Jan y Open WebUI, según la model card.
- Latencia y throughput estimados: no disponible; no se reportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ggufvault/Qwen3-1.7B-Base-i1-GGUF | 1,72B | 32.768 | Apache 2.0 | GGUF cuantizado (IQ4_NL, IQ4_XS, IQ3_M) |
| Qwen/Qwen3-1.7B-Base (original) | 1,72B | 32.768 | Apache 2.0 | safetensors en HF |
| ggufvault/Qwen3-1.7B-Base-GGUF (K-quants estándar) | 1,72B | 32.768 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| Llama 3.2 1B | 1,24B | 128.000 | Llama 3.2 Community License | Safetensors y múltiples GGUF comunitarios |

Los tres primeros comparten arquitectura y pesos origen; la diferencia es la familia de cuantización (IQ* con imatrix frente a K-quants estándar). Llama 3.2 1B es un modelo comparable en tamaño pero con contexto mucho mayor y licencia más restrictiva que Apache 2.0. No se dispone de comparativas de rendimiento numéricas entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se han publicado en la información disponible; el modelo base Qwen3 hereda sesgos típicos de corpus web, pero no hay documentación específica aquí.
- Riesgo de alucinación: inherente a un modelo de 1,72B sin RLHF documentado; el cuantizado puede incrementar ligeramente la pérdida de precisión frente al original.
- Limitación de contexto: 32.768 tokens es inferior a la ventana de modelos contemporáneos (Llama 3.2 1B ofrece 128.000), lo que restringe tareas de contexto muy largo.
- Idiomas: no hay lista oficial de idiomas soportados en la información; no asumir multilingüismo amplio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3-1.7B-Base por si añade condiciones adicionales en su model card.
- El cuantizado IQ3_M es agresivo (3 bits efectivos) y puede degradar tareas de razonamiento o de generación de código; IQ4_XS o IQ4_NL son más seguros para uso general.
- La model card no reporta evaluación de calidad tras cuantización (perplejidad, benchmarks), por lo que el impacto exacto de IQ* frente a K-quants estándar no está verificado numéricamente.
- Repositorio con 0 likes y 2.068 descargas en el momento de la redacción: puede no contar con el mantenimiento o las pruebas de otros cuantizadores más asentados.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Qwen3-1.7B-Base-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Repositorio de K-quants estándar del mismo autor: https://huggingface.co/ggufvault/Qwen3-1.7B-Base-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
