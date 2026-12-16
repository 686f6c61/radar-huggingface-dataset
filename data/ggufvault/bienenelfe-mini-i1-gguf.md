# ggufvault/Bienenelfe-Mini-i1-GGUF

## Resumen

Bienenelfe-Mini-i1-GGUF es la version cuantizada en formato GGUF del modelo Aleph-Alpha/Bienenelfe-Mini, publicada por el usuario ggufvault. Se trata de un modelo de generacion de texto conversacional de arquitectura MoE (Mixture of Experts) con 11,92 mil millones de parametros totales y una ventana de contexto de 262.144 tokens, disenado para despliegue local mediante llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF.

La relevancia de esta publicacion radica en que ofrece cuantizaciones no lineales de tipo IQ (IQ4_NL, IQ4_XS, IQ3_M) generadas con el metodo iMatrix y un corpus de calibracion hibrido que cubre chat multi-turno, tool calling, codigo y razonamiento matematico. Esto permite ejecutar un modelo de casi 12.000 millones de parametros en hardware de consumo con perdidas de calidad reducidas respecto a cuantizaciones K-quant estandar.

El modelo esta orientado a conversacion en aleman e ingles, con soporte de plantilla ChatML compatible con modo de razonamiento configurable (reasoning effort) y function calling, lo que lo hace apto para asistentes locales, agentes y pipelines de generacion de codigo en entornos con requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bienenelfe1ForCausalLM (transformer MoE) |
| Parametros totales | 11,92B |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); K-quants estandar en repo separado (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien fp8 en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Bienenelfe1ForCausalLM, un transformer de tipo Mixture of Experts con 11,92B de parametros totales. El modelo base es Aleph-Alpha/Bienenelfe-Mini, del que esta publicacion es una cuantizacion. La ventana de contexto alcanza 262.144 tokens, lo que habilita tareas de contexto largo como analisis de documentos extensos o conversaciones multi-turno prolongadas.

Las cuantizaciones se generaron con llama.cpp usando el metodo iMatrix (i1-GGUF), con proteccion de tensores de salida y embedding en Q8_0 (perfil `sota_protect`). El corpus de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid), una mezcla estratificada de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, cubriendo chat multi-turno, function/tool calling, chain-of-thought matematico y fragmentos de codigo. Se usaron 40 chunks de 512 tokens (~20.480 tokens de calibracion). No se dispone de informacion sobre el numero total de tokens de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Modo de razonamiento configurable mediante `reasoning_effort` (valores: minimal, low, medium, high, xhigh, max) y posibilidad de desactivar el razonamiento con `enable_thinking=false`.
- Soporte de tool calling / function calling con formato `<tool_call>` y bloque `<tools>` en el prompt de sistema.
- Capacidad de agentes y razonamiento multi-paso, potenciada por el modo de razonamiento y la ventana de 256K tokens.
- Capacidades multilingues limitadas a aleman e ingles.
- Generacion de codigo y resolucion de problemas matematicos (el corpus de calibracion incluye GSM8K y Python code instructions, lo que sugiere cobertura de estas tareas).
- Compatible con endpoints y runtimes de inferencia local (llama.cpp, Ollama, LM Studio, Jan, Open WebUI, vLLM).

## Casos de uso

- Asistente conversacional local en aleman e ingles: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, adecuado para despliegues en escritorio o servidor privado sin dependencia de la nube.
- Atencion al cliente automatizada: la ventana de 256K permite mantener historial extenso de interacciones y documentacion de producto en el mismo prompt, con function calling para consultar sistemas internos.
- Agentes con tool calling: el formato `<tool_call>` y la plantilla ChatML permiten integrar el modelo en flujos de agentes que invocan APIs, bases de datos o herramientas externas.
- Generacion de codigo asistida en local: el corpus de calibracion incluye instrucciones de codigo Python, y el soporte de tool calling lo hace util en pipelines de CI/CD o editores con integracion local.
- Analisis de documentos largos: la ventana de 262.144 tokens permite procesar contratos, informes o repositorios completos en una sola pasada sin chunking agresivo.
- Razonamiento matematico con modo thinking: el parametro `reasoning_effort` permite ajustar la profundidad de razonamiento segun la tarea, desde respuestas directas hasta cadenas de pensamiento extensas.
- Despliegue en entornos con requisitos de privacidad: al ser GGUF y ejecutarse con llama.cpp u Ollama, los datos no salen del equipo, lo que encaja en sectores regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El tamano del repo es de 16,9 GB, lo que da una cota superior del espacio en disco para el conjunto de cuantizaciones; cada archivo individual ocupara menos segun su nivel de cuantizacion (IQ3_M < IQ4_XS < IQ4_NL).
- GPU recomendadas: no disponible. Por el tamano de parametros (11,92B) y el formato GGUF, es plausible su ejecucion en GPUs de consumo con suficiente VRAM para la cuantizacion elegida, pero no se confirma en la informacion.
- Cabe en consumer GPU: no confirmado en la informacion disponible; depende de la cuantizacion seleccionada y de la VRAM de la GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (segun los tags del repositorio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo se posiciona en la categoria de transformers MoE de ~12B con contexto de 256K y licencia Apache 2.0, pero no se han encontrado en la informacion disponibles modelos comparables concretos con datos verificables.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Bienenelfe-Mini-i1-GGUF (este) | 11,92B | 262.144 | apache-2.0 | GGUF |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado principalmente en aleman e ingles, puede presentar sesgos culturales y linguisticos de esos corpus.
- Riesgo de alucinacion: no se cuantifica en la informacion; como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en tareas de hechos o matematicas sin verificacion.
- Limitaciones de contexto o idioma: solo soporta aleman e ingles; el rendimiento en otros idiomas no esta garantizado. La ventana de 256K es nominal y la calidad en contextos muy largos no esta verificada en la informacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Aleph-Alpha/Bienenelfe-Mini y de los datos de calibracion (OpenHermes-2.5, GSM8K, python_code_instructions) por si imponen condiciones adicionales.
- Caveats para produccion: las cuantizaciones IQ de baja precision (IQ3_M, IQ4_XS) pueden degradar el rendimiento en tareas de razonamiento y codigo; se recomienda validar con evaluaciones propias antes de desplegar. El modelo esta etiquetado como `conversational` y su plantilla ChatML requiere `--jinja` en llama.cpp para funcionar correctamente. Los parametros de muestreo por defecto (temperature=1.0, top_p=0.99, top_k=128) pueden no ser optimos para todas las tareas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Bienenelfe-Mini-i1-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- Repositorio de K-quants estandar: https://huggingface.co/ggufvault/Bienenelfe-Mini-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
