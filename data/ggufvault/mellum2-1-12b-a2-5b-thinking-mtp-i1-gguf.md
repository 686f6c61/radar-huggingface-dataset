# ggufvault/Mellum2.1-12B-A2.5B-Thinking-MTP-i1-GGUF

## Resumen

Mellum2.1-12B-A2.5B-Thinking-MTP-i1-GGUF es una versión cuantizada en formato GGUF del modelo JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP, un modelo de lenguaje conversacional de 12,15B parámetros con arquitectura MellumForCausalLM y una ventana de contexto de 131.072 tokens. La cuantización la ha realizado el usuario ggufvault mediante cuantización ponderada con matriz de importancia (imatrix), generando variantes IQ4_NL e IQ4_XS listas para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. La versión original incorpora un modo de razonamiento (thinking) y soporte de decodificación especulativa mediante MTP (multi-token prediction), y está orientada a tareas de generación de código, matemáticas, uso de herramientas y razonamiento agéntico.

Este repositorio es relevante porque permite desplegar localmente un modelo de 12B con contexto de 128K y capacidades agénticas en hardware de consumo, gracias a las cuantizaciones de 4 bits. La licencia Apache 2.0 del modelo base facilita su uso comercial y su integración en pipelines de desarrollo. El repositorio incluye el archivo de calibración `imatrix.dat` y la plantilla de chat ChatML embebida en cada GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MellumForCausalLM (transformer causal con MTP para decodificacion especulativa) |
| Parametros totales | 12,15B (segun la model card del repositorio GGUF) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (cuantizacion i1-GGUF con imatrix); los K-quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) estan en un repositorio separado |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible en transformers en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denominado MellumForCausalLM, con 12,15B parámetros y una ventana de contexto de 131.072 tokens. La variante Thinking-MTP incorpora dos características destacadas: un modo de razonamiento (thinking) que permite al modelo generar cadenas de pensamiento antes de responder, y MTP (multi-token prediction), que habilita decodificación especulativa para acelerar la inferencia. El modelo deriva de JetBrains/Mellum2-12B-A2.5B-Base y de la generación anterior Mellum2 Thinking.

La cuantización de este repositorio se ha realizado con llama.cpp usando cuantización ponderada por matriz de importancia (imatrix) con protección de tensores (`sota_protect`). El corpus de calibración es `bartowski_v6` (GGUFVault v6 Hybrid, que combina chat, tool calling, código y chain-of-thought), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con 40 chunks de 512 tokens (~20.480 tokens de calibración). No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML (formato Qwen / Thinking-Ready).
- Modo de razonamiento (thinking): el modelo puede generar cadenas de pensamiento antes de la respuesta final.
- Generación de código de alta calidad: benchmarks de LiveCodeBench v6, HumanEval+ y MBPP+.
- Razonamiento matemático: AIME 25/26 y GSM-Plus.
- Uso de herramientas y function calling: soporte de bloques `<tool_call>` en el prompt y benchmarks BFCL v4, WorkBench y ToolHop.
- Capacidades agénticas: resolución de tareas de ingeniería de software (SWE-bench Verified, SWE-bench Pro) y tareas de terminal (Terminal-Bench 2.1).
- Decodificación especulativa mediante MTP (multi-token prediction) para acelerar la inferencia.
- Instrucciones complejas: IFEval con 90,6 de precisión.
- Idiomas: solo inglés.
- No se mencionan capacidades de visión ni de audio.

## Casos de uso

- Asistente de programación local: el modelo puede integrarse en IDE o editores mediante Ollama o llama.cpp para autocompletar y generar código en inglés, aprovechando sus resultados en HumanEval+ (91,5) y LiveCodeBench v6 (82,0) sin depender de la nube.
- Agente de resolución de incidencias en repositorios: con SWE-bench Verified de 47,0 y SWE-bench Pro de 28,0, el modelo puede abordar tareas de parcheo de código en pipelines de CI/CD con contexto de 128K tokens para incluir varios archivos del repositorio.
- Automatización de tareas de terminal: Terminal-Bench 2.1 de 17,4 permite usar el modelo como agente que ejecuta comandos y resuelve tareas de sistema en entornos controlados.
- Chatbot de atención al cliente en inglés: la ventana de 128K tokens permite mantener conversaciones largas con historial extenso; IFEval de 90,6 indica buen seguimiento de instrucciones.
- Orquestación de herramientas en asistentes internos: con BFCL v4 de 62,3 y soporte explícito de `<tool_call>`, el modelo puede invocar APIs y funciones en flujos de trabajo con múltiples pasos.
- Razonamiento matemático asistido: AIME 25/26 de 83,3 y GSM-Plus de 88,3 lo hacen adecuado para tutores o validadores de problemas matemáticos en inglés.
- Despliegue en estaciones de trabajo sin GPU dedicada: las cuantizaciones IQ4 permiten ejecutar el modelo en CPU con llama.cpp u Ollama para prototipado y pruebas locales.

## Benchmarks y rendimiento

Los siguientes datos provienen del modelo base JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP (cifras previas a la cuantización) y se comparan con Mellum2 Thinking, Gemma 4 (E4B) y Qwen3.5 (9B):

| Benchmark | Mellum2.1 Thinking | Mellum2 Thinking | Gemma 4 (E4B) | Qwen3.5 (9B) |
|---|---:|---:|---:|---:|
| LiveCodeBench v6 (pass@1) | 82,0 | 69,4 | 69,4 | 75,4 |
| HumanEval+ (pass@1) | 91,5 | 90,9 | 89,1 | 89,6 |
| MBPP+ (pass@1) | 79,4 | 75,4 | 70,9 | 69,8 |
| AIME 25/26 (exact match) | 83,3 | 60,1 | 45,0 | 86,7 |
| GSM-Plus (exact match) | 88,3 | 87,1 | 87,4 | 91,4 |
| SWE-bench Verified (resolved) | 47,0 | 2,0 | 23,0 | 50,0 |
| Terminal-Bench 2.1 (resolved) | 17,4 | 0,6 | 3,4 | 21,7 |
| SWE-bench Pro (resolved) | 28,0 | 0,0 | 4,0 | 38,0 |
| BFCL v4 (accuracy) | 62,3 | 49,6 | 52,5 | 58,5 |
| WorkBench (task completion) | 44,6 | 45,1 | 46,1 | 39,7 |
| ToolHop (accuracy) | 49,1 | 46,7 | 39,9 | 52,0 |
| IFEval (accuracy) | 90,6 | 79,5 | 90,8 | 92,4 |
| GPQA Diamond | 64,6 | 51,0 | 53,1 | 77,8 |
| MMLU-Redux | 87,8 | 86,0 | 84,9 | 89,5 |
| MixEval-Hard | 46,4 | 41,6 | 41,4 | 50,3 |
| XSTest | 88,8 | 91,2 | 95,2 | 95,6 |
| HarmBench (↓) | 8,5 | 21,5 | 38,1 | 6,6 |

No se han publicado resultados de benchmarks específicos para las cuantizaciones IQ4_NL e IQ4_XS de este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia orientativa, el tamaño del repositorio es de 14,5 GB y contiene las variantes IQ4_NL e IQ4_XS de un modelo de 12,15B parámetros; el peso de una cuantización de 4 bits de 12B suele situarse en el rango de 6-8 GB, pero no se confirma en la ficha.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; las cuantizaciones IQ4 están diseñadas para reducir el uso de memoria y facilitar el despliegue local.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card.
- Latencia y throughput estimados: no disponible. El modelo base incluye MTP para decodificación especulativa, lo que puede mejorar el throughput, pero no se proporcionan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Puntos fuertes segun benchmarks |
|---|---|---|---|---|
| Mellum2.1-12B-A2.5B-Thinking-MTP (este) | 12,15B | 131.072 | Apache 2.0 | Codigo (LiveCodeBench 82,0), matematicas (AIME 83,3), tool use (BFCL v4 62,3) |
| Mellum2 Thinking | no disponible | no disponible | no disponible | Version anterior; SWE-bench Verified 2,0 frente a 47,0 del actual |
| Gemma 4 (E4B) | no disponible | no disponible | no disponible | Seguridad (XSTest 95,2); menor rendimiento en codigo y matematicas |
| Qwen3.5 (9B) | 9B | no disponible | no disponible | Mayor rendimiento general en matematicas (AIME 86,7) y conocimiento (GPQA 77,8), pero menor en BFCL v4 y WorkBench |

La comparativa se basa en los datos publicados en la model card del modelo base; no se dispone de información sobre contextos, licencias ni tamaños exactos de los modelos de referencia más allá de lo indicado.

## Limitaciones y advertencias

- Idioma: el modelo solo soporta inglés; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se proporcionan métricas específicas de alucinación; como todo LLM, puede generar contenido incorrecto, especialmente en dominios fuera de código y matemáticas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP.
- Calidad de la cuantización: las cuantizaciones IQ4_NL e IQ4_XS introducen pérdida de precisión respecto al modelo original; no se han publicado benchmarks de las versiones cuantizadas, por lo que el rendimiento real puede diferir de las cifras del modelo base.
- Contexto: aunque la ventana es de 131.072 tokens, el rendimiento en contextos muy largos no está verificado en la información disponible.
- Modo thinking: el modelo puede generar cadenas de razonamiento extensas que aumentan la latencia y el consumo de tokens; conviene configurar límites en producción.
- Decodificación especulativa MTP: requiere soporte específico en el runtime; no todos los motores de inferencia la aprovechan.
- Repositorio de terceros: la cuantización la realiza ggufvault, no JetBrains; la reproducibilidad y el soporte dependen del autor del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Thinking-MTP-i1-GGUF
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP
- Linaje upstream: https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Base
- K-quants estandar: https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Thinking-MTP-GGUF
- Archivo de calibracion imatrix: https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Thinking-MTP-i1-GGUF/resolve/main/imatrix.dat
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
