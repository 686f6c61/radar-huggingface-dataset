# ggufvault/granite-4.2-3b-GGUF

## Resumen

`ggufvault/granite-4.2-3b-GGUF` es la version cuantizada en formato GGUF del modelo `ibm-granite/granite-4.2-3b` de IBM, publicada por el usuario ggufvault. El modelo base emplea la arquitectura `GraniteForCausalLM` con 3.659.737.600 parametros totales (3,66B) y una ventana de contexto maxima de 131.072 tokens, y esta orientado a generacion de texto conversacional con soporte de razonamiento (etiquetas think), tool calling y function calling.

La cuantizacion se ha realizado con llama.cpp mediante K-Quants estaticos (`Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M`), lo que permite ejecutar el modelo en local con Ollama, llama.cpp, LM Studio, Jan u Open WebUI sin necesidad de GPU de gran memoria. La plantilla de chat es ChatML (compatible con modo thinking) y admite tool calling en formato estructurado.

Su relevancia radica en que ofrece un modelo de 3,66B con licencia Apache 2.0 y soporte para ocho idiomas (ingles, aleman, espanol, frances, japones, portugues, arabe y checo) en un formato listo para despliegue local, con 2.184 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer decodificador) |
| Parametros totales | 3.659.737.600 (3,66B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); versión i1 con IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (conversion via llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `GraniteForCausalLM`, un transformer decodificador con 3.659.737.600 parametros totales. La cuantizada mantiene la plantilla de chat ChatML (denominada "Qwen / Thinking-Ready" en la model card) con capacidad de razonamiento mediante etiquetas think, y soporte de tool calling con un formato `<tools>...</tools>` y respuestas `<tool_call>...</tool_call>`. Los tokens de parada son `<|im_end|>` y `<|im_start|>`.

La informacion sobre entrenamiento del modelo base no se detalla en la model card, mas alla de la pertenencia a la familia Granite 4.x (linaje `ibm-granite/granite-4.1-3b-base`). Respecto a la cuantizacion, ggufvault indica un corpus de calibracion propio llamado `bartowski_v6` ("GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)") que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de estratificar chat multi-turno, tool calling, cadena de pensamiento matematica y fragmentos de codigo.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Razonamiento con modo thinking (etiquetas think) y parametro opcional de esfuerzo de razonamiento (`reasoning_effort` / `low_effort`).
- Tool calling y function calling con esquema JSON construido a partir de las herramientas declaradas.
- Resolucion de tareas de codigo y matematicas mediante calibracion especifica (train set de Python y GSM8K).
- Capacidad multilingue en ocho idiomas: ingles, aleman, espanol, frances, japones, portugues, arabe y checo.
- Compatibilidad con pipelines de `transformers`, `llama.cpp`, `ollama` y `lmstudio`, y con endpoints compatibles (ver tags).

## Casos de uso

- Asistente local en portatil o estacion de trabajo: el modelo cabe en memoria RAM/VRAM con cuantizacion Q4_K_M y permite mantener conversaciones multi-turno con contexto largo (131.072 tokens) sin acceso a la nube.
- Atencion al cliente automatizada: con plantilla ChatML, tool calling y contexto extendido, el modelo puede gestionar sesiones largas con consulta de servicios externos.
- Automatizacion de agentes en IDE: integrado en LM Studio o Ollama, ejecuta function calling para lanzar operaciones (busqueda, ejecucion) en tareas de codigo.
- Traduccion y asistencia multilingue en los ocho idiomas soportados (por ejemplo, atencion en espanol, frances y portugues desde un mismo endpoint).
- Generacion de codigo reproducible en pipelines locales: el modelo puede integrarse en flujos CI/CD o scripts de generacion de codigo en entornos sin GPU dedicada.
- Resolucion de problemas matematicos paso a paso: el modo thinking permite trazas de razonamiento antes de la respuesta final, util en tutoria o evaluacion formativa.
- Prototipado y evaluacion de investigacion: su licencia Apache 2.0 y tamano permiten hacer fine-tuning y experimentos sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el mix de calibracion (GSM8K, OpenHermes, codigo Python), pero no aporta puntuaciones de evaluacion ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada (inferencia, solo pesos): aprox. 3,7 GB en Q8_0 (coeficiente ~1,0), ~3,0 GB en Q6_K, ~2,5 GB en Q5_K_M y ~2,2 GB en Q4_K_M; a estos valores hay que anadir el overhead de la clave-valor, que depende de la longitud de contexto usada.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM libre (RTX 3060, RTX 4060, RTX 4070 en adelante) para Q4_K_M/Q5_K_M; Q8_0 requiere ~6 GB para trabajar con comodidad. Para contexto muy largo (cercano a 128K), se recomienda GPU de 16 GB o mas (RTX 4090, A100, H100) o tecnicas de KV cache cuantizada.
- Cabe en GPU consumer: si, en tarjetas de 4 GB o superiores con cuantizaciones Q4_K_M y ventana de contexto moderada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y endpoints compatibles con llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cuantizacion GGUF |
|---|---|---|---|---|
| granite-4.2-3b (base) | 3,66B | 131.072 | Apache 2.0 | no (pesos originales) |
| ggufvault/granite-4.2-3b-GGUF | 3,66B | 131.072 | Apache 2.0 | Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| ggufvault/granite-4.2-3b-i1-GGUF | 3,66B | 131.072 | Apache 2.0 | IQ4_NL, IQ4_XS, IQ3_M |
| granite-4.1-3b-base (predecesor) | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de otras comparativas numericas con modelos equivalentes (Llama 3.2 3B, Qwen 2.5 3B, Phi-3.5 mini) en la informacion proporcionada, por lo que no se ofrecen datos de rendimiento frente a ellos.

## Limitaciones y advertencias

- Riesgo de alucinacion no cuantificado en la model card; el modelo puede inventar hechos o APIs, especialmente en tool calling.
- Al ser una cuantizacion agresiva (Q4_K_M y Q5_K_M), puede haber degradacion frente a los pesos originales en tareas de razonamiento largo; conviene validar en el caso de uso concreto.
- La ventana de 131.072 tokens es nominal; el uso efectivo puede verse limitado por el overhead de memoria de la KV cache y por el comportamiento del modelo en posiciones lejanas.
- Sesgos conocidos no documentados en la model card; el modelo esta entrenado principalmente con datos en ingles, aunque se declaran ocho idiomas, y el rendimiento puede ser desigual entre ellos.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft; no obstante, el autor de la cuantizacion (ggufvault) no ofrece garantia de soporte ni mantenimiento.
- El repositorio proviene de un publicador de terceros no oficial; conviene verificar los checksums/archivos antes de integrarlos en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/granite-4.2-3b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Linaje 4.1: https://huggingface.co/ibm-granite/granite-4.1-3b-base
- Variante i1 (imatrix): https://huggingface.co/ggufvault/granite-4.2-3b-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
