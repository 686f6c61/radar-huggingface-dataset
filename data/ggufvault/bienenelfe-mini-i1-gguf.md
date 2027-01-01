# ggufvault/Bienenelfe-Mini-i1-GGUF

## Resumen

Bienenelfe-Mini-i1-GGUF es la version cuantizada en formato GGUF del modelo Aleph-Alpha/Bienenelfe-Mini, un modelo de lenguaje de tipo Mixture of Experts (MoE) con 11,92 mil millones de parametros totales y una ventana de contexto de 262.144 tokens. La cuantizacion ha sido realizada por ggufvault mediante el metodo i1-GGUF con iMatrix, generando variantes compactas no lineales (IQ4_NL, IQ4_XS e IQ3_M) optimizadas para despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo esta disenado para generacion de texto conversacional y soporta llamadas a herramientas (tool calling) mediante un formato ChatML con plantilla Jinja2 embebida, ademas de un modo de razonamiento configurable mediante el parametro `reasoning_effort`. La cuantizacion aplica proteccion de tensores de salida y embeddings en Q8_0 y emplea el corpus de calibracion bartowski_v6, que combina datos de chat multi-turno, tool calling, matematicas de cadena de pensamiento y codigo.

Su relevancia actual radica en que ofrece una alternativa cuantizada y desplegable localmente de un modelo MoE de 11,92B con contexto muy largo (256K tokens) y licencia Apache 2.0, lo que facilita su adopcion tanto en entornos de investigacion como en produccion sobre hardware de consumo o servidores con GPU unica. El repositorio acumula 6.632 descargas desde su publicacion en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bienenelfe1ForCausalLM (MoE, transformer decoder-only) |
| Parametros totales | 11.924.513.024 (11,92B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (proteccion Q8_0 en salida/embeddings) |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (calibracion imatrix, perfil sota_protect) |

Datos adicionales de la model card:

| Parametro | Valor |
|---|---|
| Modelo base | Aleph-Alpha/Bienenelfe-Mini |
| Tamano del repositorio | 22,8 GB |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 6.236 caracteres, compatible con `--jinja` |
| Tokens EOS | `<|im_end|>`, `<|im_start|>` |
| Corpus de calibracion | bartowski_v6 (GGUFVault v6 Hybrid: Chat + Tool + Code + CoT) |
| Parametros de calibracion | `--chunks 40`, `--chunk 512` (~20.480 tokens) |
| Defaults de generacion | temperature=1.0, top_p=0.99, top_k=128, min_p=0.0 |
| Cuantizaciones K-Quants estandar | Disponibles por separado en ggufvault/Bienenelfe-Mini-GGUF |

## Arquitectura y entrenamiento

Bienenelfe-Mini emplea la arquitectura Bienenelfe1ForCausalLM, un transformer decoder-only de tipo Mixture of Experts con 11,92 mil millones de parametros totales. El numero de parametros activos por token no esta disponible en la informacion proporcionada, aunque la etiqueta `moe` confirma la naturaleza de mezcla de expertos. El modelo soporta una ventana de contexto maxima de 262.144 tokens, lo que lo situa en la gama de contexto largo.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se documenta la plantilla de chat, derivada de ChatML (Qwen / Thinking-Ready), que incluye logica Jinja2 para controlar el esfuerzo de razonamiento mediante `reasoning_effort` (valores `minimal`, `low`, `medium`, `high`, `xhigh`, `max` o `none`) o mediante `enable_thinking=false`. La plantilla tambien gestiona el formato de tool calling con las etiquetas `<tools>`, `<tool_call>` y `<tool_call>`, y las etiquetas think para el modo de razonamiento.

La cuantizacion i1-GGUF se realizo con llama.cpp usando calibracion imatrix sobre el corpus bartowski_v6, una mezcla estratificada multidominio que combina `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El perfil de proteccion de tensores `sota_protect` preserva en Q8_0 las capas de salida y los embeddings, y se aplico sobre 40 chunks de 512 tokens (~20.480 tokens de calibracion).

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento explicito con modo thinking configurable mediante `reasoning_effort` (desde `none` hasta `max`) o `enable_thinking`.
- Soporte de tool calling y function calling en formato JSON mediante etiquetas `<tool_call>` y el bloque `<tools>` en el mensaje de sistema.
- Razonamiento matematico de cadena de pensamiento (el corpus de calibracion incluye GSM8K).
- Generacion de codigo (el corpus de calibracion incluye instrucciones de codigo Python).
- Capacidades multilingues limitadas a aleman e ingles.
- Compatibilidad con plantillas Jinja2 (`--jinja`) en llama.cpp y con la convencion ChatML de Qwen.
- Integracion directa con runtimes de inferencia local: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Etiquetado como `endpoints_compatible` en el Hub, lo que indica compatibilidad con endpoints de inferencia gestionados.

## Casos de uso

- Atencion al cliente automatizada en aleman e ingles: el modelo puede mantener conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite incluir historiales largos, politicas de empresa y documentacion de referencia en el prompt de sistema sin truncamiento.
- Agentes con tool calling en flujos multi-paso: la plantilla ChatML soporta la declaracion de herramientas en JSON y la generacion de llamadas `<tool_call>`, lo que permite integrar el modelo en agentes que consultan APIs, bases de datos o motores de busqueda en cadenas de varios pasos.
- Asistente de codigo en entornos locales: el modelo se distribuye en GGUF y funciona en llama.cpp u Ollama, por lo que puede desplegarse sin dependencia de la nube en estaciones de trabajo de desarrolladores para autocompletado, generacion de funciones y explicacion de codigo Python.
- Razonamiento matematico con cadena de pensamiento: activando `reasoning_effort` en `medium` o `high`, el modelo genera trazas de razonamiento antes de la respuesta final, util para resolver problemas tipo GSM8K o verificaciones aritmeticas en pipelines de analisis.
- Procesamiento de documentos largos: la ventana de 256K tokens permite indexar contratos, informes tecnicos o transcripciones extensas y realizar preguntas de resumen o extraccion sobre ellos en una sola pasada.
- Despliegue en portatiles y equipos de sobremesa: las variantes IQ4_XS e IQ3_M reducen el peso del modelo para ejecutarse en GPU de consumo o incluso en modo CPU con llama.cpp, habilitando prototipado y pruebas offline.
- Chat conversacional con control de esfuerzo de razonamiento: el parametro `reasoning_effort` permite ajustar la latencia y el coste computacional por peticion, usando `low` para respuestas rapidas y `high` para tareas complejas.
- Integracion en interfaces de escritorio y web locales: el modelo es compatible con LM Studio, Jan y Open WebUI, lo que facilita su uso como backend de asistentes personales sin salida a Internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporcionan cifras exactas en la model card. Como referencia orientativa basada en los 11,92B parametros totales en formato GGUF:
  - IQ3_M: aproximadamente 5-6 GB de pesos, mas overhead de contexto KV.
  - IQ4_XS: aproximadamente 6-7 GB de pesos.
  - IQ4_NL: aproximadamente 7-8 GB de pesos.
  - Nota: estas cifras son estimaciones tecnicas no confirmadas por el autor; el autor no publica requisitos de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: con las cuantizaciones IQ4_XS e IQ3_M es tecnicamente viable en GPU de consumo con 8-12 GB de VRAM, aunque el autor no lo confirma; los K-Quants Q4_K_M y superiores requieren mas memoria.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, vLLM (etiqueta `vllm` presente). Compatible con `--jinja` para la plantilla de chat.
- Latencia y throughput: no disponibles en la informacion proporcionada. Los defaults de generacion son temperature=1.0, top_p=0.99, top_k=128 y min_p=0.0.
- Tamanos de repositorio: 22,8 GB en total para todas las variantes cuantizadas.

## Comparativa con modelos similares

No se dispone de datos comparativos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada. La unica comparativa directa documentada es con las cuantizaciones K-Quants estandar del mismo modelo base:

| Version | Formato | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bienenelfe-Mini-i1-GGUF (esta ficha) | GGUF | iMatrix IQ4_NL, IQ4_XS, IQ3_M | Apache 2.0 | ggufvault/Bienenelfe-Mini-i1-GGUF |
| Bienenelfe-Mini-GGUF | GGUF | K-Quants Q8_0, Q6_K, Q5_K_M, Q4_K_M | Apache 2.0 | ggufvault/Bienenelfe-Mini-GGUF |
| Aleph-Alpha/Bienenelfe-Mini | Pesos originales | FP8 (etiqueta fp8) | Apache 2.0 | Aleph-Alpha/Bienenelfe-Mini |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada. Al estar entrenado principalmente en aleman e ingles, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinacion: no se documenta una evaluacion cuantitativa; como todo modelo de lenguaje, puede generar contenido plausible pero incorrecto, especialmente en modo de razonamiento bajo (`reasoning_effort` en `low` o `none`).
- Limitaciones de contexto e idioma: la ventana maxima es de 262.144 tokens, pero el rendimiento efectivo en el extremo superior de contexto no esta validado. Los idiomas soportados son solo aleman e ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia. No se documentan restricciones adicionales.
- Caveats para produccion: el modelo base se publica con etiqueta `fp8`; la cuantizacion i1-GGUF introduce perdida de precision adicional, especialmente en IQ3_M. La model card no cuantifica la degradacion de calidad por cuantizacion. Los parametros activos no se publican, por lo que el coste real de inferencia por token no puede estimarse a partir de los datos disponibles. Los parametros de calibracion se limitan a ~20.480 tokens, lo que puede sub-optimizar capas para dominios muy alejados del corpus bartowski_v6.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Bienenelfe-Mini-i1-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- Variante K-Quants: https://huggingface.co/ggufvault/Bienenelfe-Mini-GGUF
- Perfil del autor en el Hub: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Assets de marca: https://huggingface.co/datasets/ggufvault/brand-assets
