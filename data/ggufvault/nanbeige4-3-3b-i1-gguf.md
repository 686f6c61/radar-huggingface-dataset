# ggufvault/Nanbeige4.3-3B-i1-GGUF

## Resumen

Nanbeige4.3-3B-i1-GGUF es la version cuantizada en formato GGUF del modelo Nanbeige4.3-3B, publicada por el usuario ggufvault. El modelo base lo desarrolla Nanbeige y se distribuye bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto de tipo causal LM orientado a conversacion y uso como agente, con soporte declarado de tool calling y una ventana de contexto maxima de 524.288 tokens.

La cuantizacion se ha realizado con llama.cpp mediante el metodo iMatrix (perfil i1), ofreciendo variantes IQ4_NL, IQ4_XS e IQ3_M con proteccion de tensores de salida y embeddings en Q8_0. El objetivo de esta publicacion es facilitar el despliegue local en entornos como Ollama, llama.cpp, LM Studio, Jan u Open WebUI, reduciendo el peso del modelo respecto a los pesos originales.

El modelo cuenta con 4.169.800.704 parametros segun los metadatos del Hub, aunque la model card lo etiqueta como "4.17B" y el nombre del repositorio indica "3B". Los idiomas soportados declarados son ingles y chino. La relevancia actual radica en disponer de un modelo de contexto muy largo (512K) en un tamano que puede ejecutarse en hardware de consumo mediante cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NanbeigeForCausalLM (transformer causal, custom_code) |
| Parametros totales | 4.169.800.704 (etiquetado como 4.17B; nombre del repo "3B") |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (edicion i1 con iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M disponibles en repo separado |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien transformers en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de tipo decoder-only con arquitectura NanbeigeForCausalLM, que requiere custom_code para cargarse en transformers. La model card de esta cuantizacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se describe ninguna innovacion tecnica especifica del modelo base en la informacion disponible.

En cuanto al proceso de cuantizacion, se ha utilizado llama.cpp con cuantizacion no lineal compacta IQ*, con proteccion de tensores de salida y embeddings en Q8_0 (perfil sota_protect). La calibracion se realizo con el corpus "bartowski_v6" (GGUFVault v6 Hybrid: Chat + Tool + Code + CoT), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Los parametros de calibracion fueron --chunks 40 y --chunk 512, aproximadamente 20.480 tokens de calibracion. La plantilla de chat es ChatML (Qwen / Thinking-Ready), compatible con --jinja, con tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Soporte de tool calling / function calling mediante formato XML (`<tool_call>`, `<function=...>`) o JSON segun configuracion.
- Orientado a uso como agente, con etiquetas think para razonamiento (segun la plantilla "Thinking-Ready").
- Capacidades multilingues limitadas a ingles y chino.
- Contexto extendido de hasta 524.288 tokens, adecuado para documentos largos.
- No se declara soporte multimodal: la plantilla rechaza explicitamente entradas de imagen, video o audio indicando que el modelo no tiene capacidad multimodal.
- Razonamiento matematico y generacion de codigo inferidos por la composicion del corpus de calibracion (gsm8k, instrucciones de codigo Python), aunque no se documentan capacidades especificas en la model card.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 524.288 tokens de ventana, manteniendo el historial completo de la interaccion sin truncar.
- Agentes con tool calling: la plantilla ChatML incluye soporte nativo para definir herramientas en `<tools>` y emitir llamadas en `<tool_call>`, lo que permite integrarlo en flujos de automatizacion que consultan APIs o bases de datos.
- Analisis de documentos extensos: con 512K tokens de contexto puede procesar contratos, informes o expedientes completos en una sola pasada, util para resumen y extraccion de informacion.
- Generacion de codigo asistida: el corpus de calibracion incluye instrucciones de codigo Python, por lo que es adecuado para autocompletado y explicacion de codigo en entornos de desarrollo locales.
- Despliegue local en estaciones de trabajo: al ofrecerse en GGUF con cuantizaciones IQ3_M e IQ4, puede ejecutarse en Ollama o LM Studio en equipos con GPU de consumo, sin depender de la nube.
- Razonamiento matematico asistido: la inclusion de gsm8k en la calibracion sugiere uso para resolver problemas aritmeticos paso a paso en modo think.
- Chatbot bilingue ingles-chino: para aplicaciones que requieran atender usuarios en ambos idiomas dentro del mismo flujo conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta "eval-results" en los tags, pero no incluye tablas ni cifras concretas de MMLU, HumanEval, GSM8K u otras pruebas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, el repositorio completo ocupa 8,2 GB y contiene varias cuantizaciones; una cuantizacion IQ4 de un modelo de ~4,17B parametros suele ocupar del orden de 2,5-3 GB, e IQ3_M algo menos, aunque no se confirma en la informacion.
- GPU recomendadas: no disponibles en la model card. Por tamano, el modelo cuantizado en IQ4 deberia caber en GPU de consumo con 8 GB o mas de VRAM.
- Cabe en consumer GPU: si, previsiblemente en tarjetas de 8 GB o superiores con cuantizacion IQ4/IQ3, aunque no se documenta oficialmente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (mencionados en la model card). Tambien transformers para el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como alternativas de categoria similar (modelos causales de ~3-4B con soporte de contexto largo y cuantizacion GGUF), podrian citarse Qwen2.5-3B o Llama-3.2-3B, pero no se dispone de sus cifras en esta ficha para comparar parametros, contexto y rendimiento de forma verificada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nanbeige4.3-3B-i1-GGUF | 4,17B | 524.288 | apache-2.0 | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse solo en ingles y chino, el comportamiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: no se reportan evaluaciones de fidelidad; como todo modelo generativo, puede producir contenido incorrecto, especialmente en contextos muy largos.
- Limitaciones de contexto o idioma: solo se declaran en y zh; no hay soporte multimodal (la plantilla rechaza imagenes, audio y video).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Nanbeige4.3-3B y sus dependencias de custom_code.
- Caveat de produccion: el modelo requiere custom_code en transformers; en llama.cpp, Ollama y LM Studio se usa el GGUF directamente. La discrepancia entre el nombre "3B" y los 4,17B de parametros debe tenerse en cuenta al planificar recursos.
- La cuantizacion IQ3_M puede degradar la calidad respecto a IQ4; se recomienda IQ4_NL o IQ4_XS para produccion.
- Los archivos estan destinados a inferencia local; no se documenta soporte oficial en servidores de alto rendimiento como vLLM o TGI.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Nanbeige4.3-3B-i1-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Linea upstream: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Cuantizaciones K-Quants estandar: https://huggingface.co/ggufvault/Nanbeige4.3-3B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
