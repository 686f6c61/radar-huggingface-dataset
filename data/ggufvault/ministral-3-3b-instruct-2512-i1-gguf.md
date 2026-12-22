# ggufvault/Ministral-3-3B-Instruct-2512-i1-GGUF

## Resumen

Ministral-3-3B-Instruct-2512-i1-GGUF es la version cuantizada en formato GGUF del modelo Ministral-3-3B-Instruct-2512 de Mistral AI, publicada por el usuario ggufvault. Se trata de un modelo de generacion de texto de 3,43 mil millones de parametros (etiquetado como 3.85B en la model card) orientado a despliegue local en entornos con recursos limitados, con soporte para llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base pertenece a la familia Ministral 3 de Mistral AI y emplea la arquitectura Mistral3ForConditionalGeneration, con licencia Apache 2.0 y soporte para ocho idiomas (ingles, frances, espanol, aleman, italiano, portugues, neerlandes y chino). Esta variante i1-GGUF aplica cuantizaciones no lineales IQ (IQ4_NL, IQ4_XS, IQ3_M) generadas con llama.cpp y calibradas con el corpus bartowski_v6, que combina conversacion multi-turno, tool calling, razonamiento matematico y codigo.

Su relevancia actual radica en que ofrece un modelo instructivo de Mistral con licencia permisiva y tamano reducido, cuantizado especificamente para inferencia en CPU y GPU de consumo, lo que facilita su integracion en aplicaciones de produccion con requisitos de privacidad o despliegue on-premise.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (transformer) |
| Parametros totales | 3.429.006.336 (3,43B); la model card indica 3.85B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (con proteccion de tensores de salida/embedding en Q8_0) |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien disponible en safetensors en el repo base) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Mistral3ForConditionalGeneration, una familia de transformers decoder-only de Mistral AI. La model card no detalla el numero de capas, dimensiones de atencion ni mecanismos especificos de atencion (como sliding window attention o GQA), por lo que esos datos figuran como no disponibles en la informacion proporcionada.

Esta variante concreta es una cuantizacion post-entrenamiento generada con llama.cpp mediante el metodo i1-GGUF (iMatrix), que aplica cuantizaciones no lineales IQ4_NL, IQ4_XS e IQ3_M con proteccion de tensores criticos (salida y embeddings) en Q8_0. La calibracion se realizo con el corpus bartowski_v6, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, una mezcla estratificada de chat multi-turno, tool calling, razonamiento matematico y codigo. No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Mistral.
- Soporte de tool calling / function calling mediante el formato [AVAILABLE_TOOLS] y [TOOL_CALLS] documentado en la model card.
- Razonamiento y matematicas, reforzado por la inclusion de GSM8K en el corpus de calibracion.
- Generacion de codigo, con python_code_instructions_18k_alpaca en la calibracion.
- Capacidades multilingues en ocho idiomas: ingles, frances, espanol, aleman, italiano, portugues, neerlandes y chino.
- Compatibilidad con plantilla Jinja2 embebida en el GGUF (tokenizer.chat_template) y con el flag --jinja de llama.cpp.
- Compatibilidad con endpoints y runtimes: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (segun tags).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible, pese a que la arquitectura se denomine ConditionalGeneration.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno con la plantilla Mistral y ejecutarse en portatiles o estaciones de trabajo sin GPU dedicada mediante llama.cpp u Ollama, manteniendo los datos en local.
- Atencion al cliente automatizada: con soporte de tool calling, puede invocar funciones para consultar pedidos, estado de cuentas o bases de conocimiento y responder en varios idiomas (es, fr, de, it, pt, nl, en, zh).
- Generacion de codigo asistida en IDE: integrable en LM Studio o extensiones que consuman GGUF, con capacidad para completar y explicar fragmentos de codigo gracias a su calibracion con instrucciones de Python.
- Razonamiento matematico y resolucion de problemas paso a paso: util en entornos educativos o herramientas de calculo asistido, apoyado en la calibracion con GSM8K.
- Agentes ligeros con function calling: adecuado para pipelines donde el modelo decide que herramienta invocar (busqueda, calculadora, APIs internas) en entornos con restricciones de memoria.
- Despliegue en dispositivos edge o contenedores: al ser un GGUF de ~3,4B con cuantizacion IQ3/IQ4, puede ejecutarse en Raspberry Pi, mini-PC o contenedores Docker con Open WebUI para prototipos y demos.
- Traduccion y procesamiento multilingue: soporte nativo de ocho idiomas para tareas de resumen, reescritura o clasificacion en entornos europeos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB con IQ3_M, 2,5-3 GB con IQ4_XS y 3-3,5 GB con IQ4_NL (estimacion basada en el tamano de pesos de un modelo de 3,43B; no confirmada por el autor).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090); en entornos de servidor, A100 o H100 son sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM; tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, vLLM (segun tags del repositorio).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ministral-3-3B-Instruct-2512-i1-GGUF (este) | 3,43B | no disponible | apache-2.0 | GGUF (IQ) | Cuantizacion iMatrix con proteccion Q8_0 |
| Ministral-3-3B-Instruct-2512 (base) | 3,43B | no disponible | apache-2.0 | safetensors | Modelo original de Mistral AI |
| Ministral-3-3B-Instruct-2512-GGUF (ggufvault) | 3,43B | no disponible | apache-2.0 | GGUF (K-quants) | Variante con Q8_0, Q6_K, Q5_K_M, Q4_K_M |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo entrenado por Mistral AI, puede heredar sesgos del corpus de entrenamiento del modelo base.
- Riesgo de alucinacion: la plantilla de sistema del modelo indica explicitamente que debe usar herramientas cuando no este seguro y evitar inventar informacion, lo que sugiere que el riesgo de alucinacion existe y se mitiga con instrucciones.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte multilingue se limita a los ocho idiomas listados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se han identificado restricciones adicionales en la informacion disponible.
- Caveatas para produccion: al ser una cuantizacion IQ3/IQ4, puede haber perdida de calidad respecto al modelo en safetensors, especialmente en tareas de razonamiento y codigo; se recomienda validar en el caso de uso concreto. La fecha de creacion del repositorio (2026-12-21) y el numero reducido de descargas (1175) sugieren que la cuantizacion es reciente y con poca validacion comunitaria.
- La model card no documenta el proceso de entrenamiento del modelo base ni datos de benchmarks, lo que limita la evaluacion objetiva de su rendimiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Ministral-3-3B-Instruct-2512-i1-GGUF
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Modelo base upstream: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Variante K-quants: https://huggingface.co/ggufvault/Ministral-3-3B-Instruct-2512-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
