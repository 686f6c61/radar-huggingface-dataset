# ggufvault/granite-4.0-h-1b-GGUF

## Resumen

`ggufvault/granite-4.0-h-1b-GGUF` es un repositorio de cuantizaciones GGUF estáticas (Q8_0, Q6_K, Q5_K_M y Q4_K_M) del modelo `ibm-granite/granite-4.0-h-1b` de IBM, generadas con llama.cpp por el usuario ggufvault. El modelo subyacente pertenece a la familia Granite 4.0 Hybrid y emplea la arquitectura `GraniteMoeHybridForCausalLM`, con 1.461.538.368 parámetros (aproximadamente 1,46B) y una ventana de contexto máxima de 131.072 tokens. El objetivo del repositorio es facilitar el despliegue local en runtimes ligeros como Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de infraestructura de GPU de datacenter.

La relevancia de esta variante radica en que combina la etiqueta `granitemoehybrid` con un tamaño compacto de 1,46B, lo que permite ejecutar inferencia en CPU o en GPUs de consumo con un consumo de memoria moderado y una ventana de contexto muy amplia (128K) para su escala. El repositorio incluye además una plantilla de chat Jinja2 compatible con tool calling y con documentos adjuntos, con etiquetas XML `<tools>` y `<tool_call>`, lo que facilita su uso en flujos de agentes y de respuesta aumentada por recuperación (RAG).

La ficha describe tanto el repositorio de cuantizaciones como el modelo base al que referencia, indicando explícitamente cuándo un dato no está disponible en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoeHybridForCausalLM (híbrida tipo MoE, según la etiqueta `granitemoehybrid`) |
| Parametros totales | 1.461.538.368 (aproximadamente 1,46B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticas); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertidos desde safetensors del modelo base) |

Datos adicionales del repositorio: pipeline `text-generation`, librería declarada `transformers`, tamaño del repo 5,4 GB, 4.460 descargas y 0 likes en el momento de la consulta. Token de parada/EOS: `<|end_of_text|>`. Plantilla de chat Jinja2 embebida en cada archivo GGUF (compatible con `--jinja`).

## Arquitectura y entrenamiento

El modelo base es `ibm-granite/granite-4.0-h-1b`, cuya arquitectura declarada en los metadatos es `GraniteMoeHybridForCausalLM`. La información disponible en la model card no detalla la composición interna de la arquitectura híbrida (proporción de capas de atención frente a capas recurrentes o de mezcla de expertos), ni el número de parámetros activos por token, ni la ventana de contexto efectiva distinta de la máxima declarada de 131.072 tokens.

Respecto al entrenamiento del modelo base, la información proporcionada no incluye el número de tokens, la composición del corpus, ni si se aplicaron técnicas de RLHF, DPO u otros ajustes por preferencias. El modelo figura como conversacional (`conversational`) y se vincula al linaje `ibm-granite/granite-4.0-h-1b-base`.

En lo que respecta al proceso de cuantización de esta variante concreta, se documenta una conversión estática mediante K-Quants de `llama.cpp`, calibrada con el corpus `bartowski_v6` en su variante «GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)». La composición del conjunto de calibración combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el propósito declarado de cubrir chat multi-turno, llamadas a funciones/herramientas, matemáticas con cadena de pensamiento y fragmentos de código. La plantilla de chat, copiada del tokenizador del modelo base (6.418 caracteres), soporta herramientas inyectadas en etiquetas XML `<tools>`, llamadas en etiquetas `<tool_call>` y documentos en etiquetas `<documents>`.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat Jinja2 incluida.
- Soporte de tool calling y function calling mediante etiquetas XML `<tool_call>` con argumentos en JSON.
- Modo de documentos adjuntos para respuesta fundamentada (RAG) mediante etiquetas `<documents>`, con instrucción explícita de no responder si la información no está en los documentos.
- Ventana de contexto de hasta 131.072 tokens, adecuada para entradas muy extensas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Otros modos especiales (visión, audio, modo de razonamiento con etiquetas think): no disponibles en la información proporcionada.
- Ejecución local en runtimes de Cuantización GGUF: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- **Asistente conversacional local en entornos con recursos limitados:** al ser un modelo de 1,46B en formato GGUF, permite mantener conversaciones multi-turno en portátiles con CPU o en GPUs de consumo, con cuantizaciones Q4_K_M o Q5_K_M para reducir el consumo de memoria.
- **Procesado de documentos extensos (resumen, extracción, Q&A):** la ventana de 131.072 tokens permite incluir informes o contratos completos en el contexto sin troceado previo agresivo, útil para extraer campos estructurados o responder preguntas sobre un único documento.
- **RAG con salida controlada:** la plantilla incluye el bloque `<documents>` y una instrucción explícita para responder solo con base en los documentos, lo que reduce respuestas fuera de contexto en pipelines de búsqueda aumentada.
- **Agentes con tool calling sencillos:** la plantilla Jinja2 describe el uso de herramientas en `<tool_call>` con JSON, permitiendo integrar el modelo en flujos de agente con unas pocas herramientas locales (consulta de base de datos, cálculo, acceso a ficheros) en un servicio de bajo coste.
- **Generación asistida de fragmentos de código:** el corpus de calibración incluye instrucciones de código en Python y código CoT, lo que orienta las cuantizaciones a mantener calidad en tareas de autocompletado y explicación de código dentro de un editor o un script de CLI.
- **Despliegue en escritorio y local-first:** compatible con LM Studio, Jan y Ollama, permite a desarrolladores individuales probar prototipos sin enviar datos a APIs externas, manteniendo la privacidad de las conversaciones.
- **Matemáticas básicas con cadena de pensamiento:** la calibración con `openai/gsm8k` sugiere un comportamiento razonable en problemas de aritmética de varios pasos, útil para prototipos de tutores o calculadoras conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye cifras de MMLU, HumanEval, GSM8K ni de otras evaluaciones, y tampoco se han proporcionado métricas de latencia o throughput para las cuantizaciones Q8_0, Q6_K, Q5_K_M y Q4_K_M.

## Requisitos de hardware

- **VRAM estimada para inferencia:** no se han publicado mediciones específicas. Como referencia orientativa por tamaño de pesos: Q8_0 ronda 1,5–1,6 GB, Q6_K alrededor de 1,2 GB, Q5_K_M alrededor de 1,1 GB y Q4_K_M alrededor de 0,9–1,0 GB, a los que hay que sumar la caché KV, que crece con la longitud de contexto hasta los 131.072 tokens y puede dominar el consumo en contextos muy largos.
- **GPUs recomendadas:** no disponibles en la información proporcionada. Por tamaño, el modelo cabe en GPUs de consumo con 4–8 GB de VRAM para contextos cortos; en contextos muy largos conviene disponer de 8–16 GB.
- **Cabe en GPU de consumo:** sí, en tarjetas tipo RTX 3060 (12 GB), RTX 4060/4070 y similares para las cuantizaciones Q4_K_M y Q5_K_M en contextos moderados; con Q8_0 el margen se reduce y podría ser necesario descargar capas a CPU en GPUs de 8 GB.
- **Opciones de despliegue:** llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todos citados en la model card). El repositorio está etiquetado como `endpoints_compatible`.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| granite-4.0-h-1b (GGUF, este repo) | 1,46B | 131.072 | Apache 2.0 | Hugging Face (GGUF) |
| ibm-granite/granite-4.0-h-1b (original) | 1,46B | 131.072 | Apache 2.0 | Hugging Face (safetensors) |
| ggufvault/granite-4.0-h-1b-i1-GGUF (iQuants) | 1,46B | 131.072 | Apache 2.0 | Hugging Face (GGUF) |

La información proporcionada no incluye otros modelos comparables de la misma categoría ni datos de rendimiento comparativos. Las tres entradas anteriores difieren únicamente en el formato y el método de cuantización, no en arquitectura ni en licencia.

## Limitaciones y advertencias

- **Sesgos y alucinaciones:** la model card no documenta evaluaciones de sesgo ni tasas de alucinación. Como todo modelo conversacional de 1,46B, el riesgo de alucinar es apreciable en tareas factuales, y conviene aplicar modos de documento o verificación externa en entornos de producción.
- **Datos de entrenamiento no documentados:** no se detalla el corpus de preentrenamiento, el número de tokens ni si se aplicaron ajustes por preferencias (RLHF/DPO), lo que dificulta estimar el comportamiento fuera de dominio.
- **Idiomas no declarados:** la información no especifica la lista de idiomas soportados; no debe asumirse buen rendimiento en español sin evaluarlo antes.
- **Cuantización estática:** las K-Quants de este repositorio degradan calidad respecto al modelo en bf16/fp16; para tareas sensibles conviene usar Q8_0 o el modelo original. Los iQuants (IQ4_NL, IQ4_XS, IQ3_M) están en un repositorio separado y no han sido evaluados aquí.
- **Contexto de 131.072 tokens:** aunque está declarado, no se han publicado métricas de calidad en longitudes tan altas; la caché KV puede hacer inviable el contexto máximo en GPUs de consumo.
- **Versión de la plantilla de chat:** la plantilla Jinja2 está copiada del tokenizador del modelo base y requiere usar `--jinja` en llama.cpp para que las herramientas y documentos funcionen correctamente.
- **Licencia:** Apache 2.0, permiso de uso comercial siempre que se respeten las atribuciones y avisos estándar de la licencia.
- **Caveat para producción:** al ser un repositorio comunitario de cuantizaciones (no oficial de IBM), conviene verificar hashes y reproducir evaluaciones antes de desplegarlo en servicios críticos.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ggufvault/granite-4.0-h-1b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-1b
- Linaje base: https://huggingface.co/ibm-granite/granite-4.0-h-1b-base
- Repositorio de iQuants: https://huggingface.co/ggufvault/granite-4.0-h-1b-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
