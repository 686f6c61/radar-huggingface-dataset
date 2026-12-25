# ggufvault/K2-Horizon-7B-i1-GGUF

## Resumen

K2-Horizon-7B-i1-GGUF es la edición cuantizada con iMatrix de K2-Horizon-7B, un modelo denso de generación de texto desarrollado por IFM (Instituto de Fundación Modelos, según la nomenclatura de sus datasets) y empaquetado en formato GGUF por ggufvault para su despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Aunque la etiqueta comercial indica "7B", los metadatos del Hub registran 8.999.178.240 parámetros (~9,00B), una discrepancia habitual en nombres de modelo que conviene tener en cuenta al dimensionar hardware.

Su rasgo más distintivo es la ventana de contexto de 524.288 tokens (512K), inusualmente grande para un modelo denso de esta escala, junto con un template de chat en Jinja2 con soporte explícito de tool calling en tres formatos (json, xml, xml_typed) y presentación de herramientas configurable (json, xml, markdown). La cuantización i1 utiliza protección de tensores de salida y embeddings en Q8_0 y un corpus de calibración híbrido (chat, tool calling, código y razonamiento), lo que la hace relevante para quien quiera ejecutar tareas de agente y contexto largo en GPUs de consumo sin recurrir a modelos MoE de mayor huella.

La licencia Apache 2.0 permite uso comercial sin las restricciones de modelos de peso abierto con licencias personalizadas, y el repo publicado (17,4 GB, 2.989 descargas en diez días) incluye las variantes IQ4_NL, IQ4_XS e IQ3_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | K2HorizonForCausalLM (`k2_horizon`), transformer denso |
| Parametros totales | 8.999.178.240 (~9,00B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (edición i1 con iMatrix); los K-quants estáticos Q8_0, Q6_K, Q5_K_M y Q4_K_M se publican en el repo ggufvault/K2-Horizon-7B-GGUF |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (el modelo base IFM/K2-Horizon-7B está en safetensors/transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso identificado internamente como `K2HorizonForCausalLM` (clase `k2_horizon`), con código personalizado (`custom_code`) en su implementación original. No se ha publicado en la información disponible ni el número de capas, ni la dimensión oculta, ni si emplea atención lineal, decodificación especulativa u otras innovaciones de eficiencia; tampoco se especifica el régimen de entrenamiento (RLHF, DPO o únicamente supervisado).

Los datos de entrenamiento citados son los datasets IFM/K2-Horizon-Pretrain-Data e IFM/K2-Horizon-Midtrain-Data, en una única etapa de preentrenamiento y otra de midtraining, sin que se detallen el volumen en tokens ni la composición del corpus. Lo que sí documenta la ficha es el proceso de cuantización: se aplicó iMatrix con el corpus de calibración `bartowski_v6` (GGUFVault v6 Hybrid), combinando `calibration_datav5.txt` de bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (~20.480 tokens de calibración) y protección de tensores de salida y embeddings en Q8_0 mediante el perfil `sota_protect`.

## Capacidades

- Generación de texto y razonamiento conversacional en inglés, con plantilla Jinja2 embebida en el GGUF lista para `--jinja`.
- Tool calling / function calling con dos ejes configurables: presentación de herramientas (`tool_presentation_format`: json, xml, markdown) y formato de llamada (`tool_call_format`: json, xml, xml_typed).
- Soporte de JSON Schema en las definiciones de herramientas, incluyendo inlining de `$defs`, expansión de `$ref` con fusión de anotaciones del sitio de uso y detección de referencias circulares.
- Descendencia de conversaciones multi-turno con ventana de hasta 524.288 tokens.
- Capacidad de razonamiento matemático y generación de código inferida de la composición del corpus de calibración (GSM8K, Python code instructions), no documentada como capacidad oficial del modelo base.
- Compatibilidad de endpoints (`endpoints_compatible`) en el Hub, apta para despliegues gestionados.
- No se documentan capacidades de visión, audio, thinking mode ni multilingüismo más allá del inglés.

## Casos de uso

- Atención al cliente automatizada: gestiona hilos multi-turno de larga duración gracias a una ventana de 524.288 tokens, lo que permite arrastrar historiales completos y documentación de producto sin truncar el contexto.
- Agentes con herramientas en local: el template Jinja2 nativo para tool calling en json/xml/xml_typed permite construir agentes que llaman APIs, ejecutan búsquedas o consultan bases de datos sin adaptadores externos.
- Análisis de documentos extensos: resumen, extracción de entidades y preguntas sobre informes o contratos que superan con holgura los 100.000 tokens, en una sola pasada y con infraestructura de consumo.
- Asistente de programación offline: dado el corpus de calibración con instrucciones de código Python, puede usarse para autocompletado, explicación de código y generación de tests integrado en IDE mediante LM Studio u Ollama.
- Razonamiento matemático paso a paso: útil para resolución de problemas y verificación de cálculos dentro de pipelines de evaluación o tutorización automatizada.
- Despliegue en entornos con requisitos de privacidad: al ser GGUF y ejecutarse con llama.cpp sobre hardware local, encaja en escenarios donde los datos no pueden salir de la red interna y la licencia Apache 2.0 no impone restricciones adicionales.
- Prototipado de agentes multi-paso: la combinación de contexto largo y tool calling permite implementar bucles de planificación-ejecución-revisión sobre repositorios o bases de conocimiento completas antes de migrar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha del modelo únicamente documenta la metodología y los parámetros de calibración (`bartowski_v6`, 40 chunks de 512 tokens, perfil `sota_protect`), sin métricas de MMLU, HumanEval, GSM8K ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo completo ocupa 17,4 GB, por lo que las variantes IQ4_NL e IQ4_XS se sitúan en el entorno de 5-6 GB de pesos para ~9B parámetros, e IQ3_M por debajo de 5 GB; el peso total dependerá de la longitud de contexto activa por el KV cache.
- GPU recomendadas: para contexto de 512K completos se necesita una GPU de centro de datos (A100 80 GB, H100 80 GB o similares) salvo cuantizaciones agresivas del KV cache. Para uso práctico con contextos de 8K-32K, una RTX 4090 (24 GB) ejecuta las variantes IQ4 cómodamente con margen para el KV cache.
- Cabida en GPU de consumo: sí. Una RTX 3060 de 12 GB o una RTX 4070 de 12 GB pueden cargar IQ4_XS o IQ3_M con contextos moderados; GPUs de 8 GB quedan justas y requerirían offloading parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (todos citados en la ficha); el modelo base en safetensors admite vLLM y TGI, aunque la ficha no lo confirma para K2HorizonForCausalLM.
- Latencia y throughput: no disponible. No se publican mediciones de tokens por segundo ni latencias de primera petición.

## Comparativa con modelos similares

No se han publicado en la información disponible resultados de benchmarks que permitan una comparativa numérica fiable con modelos de ~9B como Llama 3.1 8B, Qwen2.5 7B o Mistral 7B. A modo de contraste de especificaciones declaradas:

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| K2-Horizon-7B-i1-GGUF | ~9,00B | 524.288 | apache-2.0 | GGUF |
| Llama 3.1 8B | ~8B | 128.000 | Llama Community License (restricciones) | GGUF, safetensors |
| Qwen2.5 7B | ~7,6B | 131.072 | Apache 2.0 (según variante) | GGUF, safetensors |
| Mistral 7B v0.3 | ~7,2B | 32.000 | Apache 2.0 | GGUF, safetensors |

El contexto de 524.288 tokens es el elemento diferenciador frente a sus rivales de escala, aunque los datos de rendimiento no permiten validar cuánta capacidad efectiva conserva el modelo en ventanas extremas.

## Limitaciones y advertencias

- Ventana de contexto declarada de 524.288 tokens sin documentación de las pruebas de "aguja en el pajar" o de degradación en contextos largos; la capacidad efectiva puede ser inferior.
- Solo inglés: la ficha declara `language: en` y no hay evidencia de multilingüismo, por lo que el uso en castellano degradaría la calidad.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación, ni detalles del postentrenamiento que permitan acotarlo.
- Discrepancia entre la etiqueta "7B" del nombre y los ~9,00B de parámetros reales: los cálculos de VRAM y throughput deben hacerse sobre los 9B.
- K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) no se incluyen en este repo: si se requiere compatibilidad máxima o menor pérdida de calidad, hay que acudir a ggufvault/K2-Horizon-7B-GGUF.
- Licencia Apache 2.0: permite uso comercial, pero la arquitectura `K2HorizonForCausalLM` marcada como `custom_code` exige verificar la disponibilidad de implementaciones compatibles en el runtime elegido (llama.cpp y derivados, no vLLM ni TGI a la fecha).
- El template de chat contiene macros complejas (expansión de `$ref`, inlining de `$defs`): requiere un runtime con soporte de Jinja2 completo (`--jinja`) para que el tool calling funcione como se documenta.
- No se especifican sesgos conocidos, composición del dataset de preentrenamiento ni filtros de seguridad aplicados.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/ggufvault/K2-Horizon-7B-i1-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Repo de K-quants estándar: https://huggingface.co/ggufvault/K2-Horizon-7B-GGUF
- Organización cuantizadora: https://huggingface.co/ggufvault
- Datasets de entrenamiento: https://huggingface.co/datasets/IFM/K2-Horizon-Pretrain-Data y https://huggingface.co/datasets/IFM/K2-Horizon-Midtrain-Data
- llama.cpp: https://github.com/ggml-org/llama.cpp
