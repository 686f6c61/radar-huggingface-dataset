# adityabhushannagar/Dhir-2B-ONNX

## Resumen

Dhir-2B-ONNX es la exportación a formato ONNX del modelo Dhir-2B, desarrollado originalmente por ZenteiQ AiTech Innovations dentro de la familia BrahmAI. Se trata de un modelo de lenguaje de 2.000 millones de parámetros orientado a generación de texto, conversación y llamada a herramientas, con especial énfasis en idiomas índicos. Esta versión concreta, publicada por el usuario adityabhushannagar, no modifica los pesos más allá de la cuantización declarada y elimina la dependencia de PyTorch y de `transformers` en tiempo de inferencia.

El interés de esta ficha radica en que ofrece cuatro variantes de precisión (int4, mixta int8/int4, int8 y fp32) empaquetadas como grafos ONNX estándar con caché KV, lo que permite ejecutar el modelo en CPU con ONNX Runtime en cualquier lenguaje con bindings, sin código remoto ni stack de Python pesado. La variante `q4` ocupa 1,84 GB y alcanza 13 tokens por segundo en un procesador de 4 vCPU, lo que la sitúa en el rango de despliegue en hardware modesto.

El modelo cubre once idiomas (inglés, hindi, guyaratí, bengalí, canarés, malabar, maratí, oriya, panyabí, tamil y telugu) y conserva la plantilla de chat y el formato nativo de tool calling del modelo original. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder con caché KV (28 capas, 8 cabezas de atención, dimensión de cabeza 128) |
| Parámetros totales | 2.000 millones (aproximado, según el nombre del modelo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int4 (bloque 32, MatMulNBits asimétrico), mixta int8/int4, int8, fp32 |
| Idiomas soportados | en, hi, gu, bn, kn, ml, mr, or, pa, ta, te |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con pesos externos; `com.microsoft.MatMulNBits` para capas lineales cuantizadas) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder estándar con caché KV, tal como se deduce de la firma del grafo ONNX: 28 capas (`past_key_values.0` a `past_key_values.27`), 8 cabezas de atención y dimensión de cabeza 128, con vocabulario de 131.072 tokens. El grafo usa los mismos nombres de entrada y salida que las exportaciones de Optimum y transformers.js, lo que facilita la integración con herramientas existentes. Las capas lineales cuantizadas emplean el operador `com.microsoft.MatMulNBits`; el modelo fp32 usa únicamente operadores ONNX estándar.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la model card de esta exportación remite a la del modelo original y no detalla esos aspectos. La cuantización es round-to-nearest con bloque de tamaño 32; en todas las variantes cuantizadas la tabla de embeddings se almacena en fp16 y las normas y la caché KV permanecen en fp32. La variante mixta usa 8 bits para todas las proyecciones de atención, `lm_head` y el MLP de la primera y última capa, y 4 bits para el resto de pesos del MLP.

## Capacidades

- Generación de texto y conversación multi-turno en once idiomas, con especial cobertura de lenguas índicas.
- Llamada a herramientas y funciones con formato nativo (`<tool_call>{"name": ..., "arguments": ...}</tool_call>`), conservado de la plantilla de chat original.
- Razonamiento multi-paso y uso como agente en pipelines con herramientas externas.
- Modo de razonamiento controlable mediante la etiqueta `nothink` en la plantilla de chat.
- Tokenización compatible con `tokenizers` y, si está instalado, con `PreTrainedTokenizerFast` de `transformers` sin código remoto.
- Reproducción exacta de la plantilla de chat mediante `DhirONNX.render()`, verificada token a token contra `transformers`.
- Inferencia en CPU sin PyTorch ni `transformers`, con bindings de ONNX Runtime en cualquier lenguaje.

## Casos de uso

- Atención al cliente en lenguas índicas: el modelo puede gestionar conversaciones multi-turno en hindi, tamil, bengalí y otros idiomas del subcontinente, con la ventaja de que la variante `q4` (1,84 GB) se ejecuta en CPU sin GPU dedicada, lo que abarata el despliegue en regiones con infraestructura limitada.
- Agentes con tool calling en producción: el formato nativo de llamada a funciones permite integrar el modelo en orquestadores de agentes que necesiten consultar APIs (meteorología, bases de datos, calendarios) y encadenar varios pasos de razonamiento.
- Asistentes de código y documentación técnica en inglés e hindi: la ventana de contexto no está documentada, pero el modelo puede generar explicaciones, resúmenes y fragmentos de código en ambos idiomas, útil para equipos mixtos.
- Despliegue en dispositivos de borde o servidores sin GPU: al ser ONNX puro con `CPUExecutionProvider`, cabe en contenedores ligeros y en máquinas virtuales de 4 vCPU, con 13 tok/s en la variante `q4`.
- Procesamiento de documentos multilingües: traducción, resumen y extracción de información en los once idiomas soportados, con la variante `q8` (2,89 GB) si se prioriza fidelidad casi sin pérdida (top-1 97/98, KL 0,0018).
- Integración en aplicaciones web o móviles mediante bindings de ONNX Runtime en JavaScript, C#, Java o C++, sin necesidad de un servidor Python intermedio.
- Evaluación y prototipado rápido de pipelines de agentes: la variante `fp32` (8,12 GB) sirve como referencia exacta (diferencia máxima de logits ≤ 4e-4) para comparar el comportamiento de las variantes cuantizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí proporciona métricas de fidelidad frente al modelo original en PyTorch fp32 y velocidad de decodificación en CPU:

| Variante | Tamaño | Pesos | Top-1 (pasos coincidentes) | KL medio | Velocidad CPU (tok/s) |
|---|---|---|---|---|---|
| q4 | 1,84 GB | int4 en todas las capas | 83/98 | 0,130 | 13,0 |
| mixed | 2,21 GB | int8 atención + lm_head + MLP primera/última capa, int4 resto | 87/98 | 0,068 | 11,4 |
| q8 | 2,89 GB | int8 en todas las capas | 97/98 | 0,0018 | 10,5 |
| fp32 | 8,12 GB | float32 | 50/50 (exacto) | — | 3,0 |

Las métricas de fidelidad se midieron con teacher forcing sobre un lote de dos prompts largos (inglés e hindi) a lo largo de 49 pasos de decodificación con caché KV. La velocidad corresponde a decodificación de un solo flujo en CPU con 4 vCPU, onnxruntime 1.31.1 y 64 tokens nuevos.

## Requisitos de hardware

- VRAM estimada: no aplica para CPU; en GPU, la variante `q4` requiere aproximadamente 2 GB, `mixed` unos 2,5 GB, `q8` unos 3 GB y `fp32` unos 8,5 GB, incluyendo overhead de runtime.
- GPU recomendadas: cualquier GPU con al menos 4 GB para `q4` (GTX 1650, RTX 3050); para `fp32` se recomienda RTX 3060 12 GB o superior. En entornos de servidor, A100 o H100 no son necesarias para este tamaño, pero funcionan con `CUDAExecutionProvider`.
- Cabe en GPU de consumo: sí, todas las variantes cuantizadas caben en GPUs de gama media y baja; `fp32` cabe en RTX 3060 12 GB, RTX 4070 o superiores.
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider`, `CUDAExecutionProvider`, `DirectMLExecutionProvider`), con bindings en Python, C++, C#, Java y JavaScript. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no consumen ONNX directamente.
- Latencia y throughput: 13,0 tok/s (`q4`), 11,4 tok/s (`mixed`), 10,5 tok/s (`q8`) y 3,0 tok/s (`fp32`) en CPU de 4 vCPU con onnxruntime 1.31.1; no se proporcionan datos de throughput en GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo original ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. A modo orientativo, se puede comparar con otros modelos pequeños multilingües de la misma franja de parámetros, pero sin cifras de rendimiento verificadas:

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Dhir-2B-ONNX | ~2B | no disponible | Apache 2.0 | ONNX (int4/int8/fp32) |
| Modelos comparables de ~2B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo, toxicidad o alucinación en la información disponible; se recomienda auditar el modelo antes de usarlo en producción.
- La longitud de contexto no está documentada, lo que impide planificar despliegues con prompts largos o conversaciones extensas.
- La fidelidad de las variantes cuantizadas no es perfecta: `q4` coincide en 83 de 98 pasos de decodificación con el modelo original y presenta un KL de 0,130, lo que puede degradar tareas sensibles a matices.
- La cobertura lingüística se limita a los once idiomas declarados; no se garantiza un rendimiento uniforme en todos ellos ni se documentan evaluaciones por idioma.
- El uso comercial está permitido por la licencia Apache 2.0, pero se debe conservar el aviso de atribución a los autores originales (ZenteiQ AiTech Innovations, familia BrahmAI).
- Las versiones recientes de onnxruntime (por ejemplo, 1.31) rechazan pesos externos alcanzados a través de enlaces simbólicos de la caché de Hugging Face; es necesario descargar con `--local-dir` o `local_dir` para evitar el error "External data path escapes model directory".
- El modelo no incluye visión, audio ni otras modalidades; es exclusivamente texto.
- No se dispone de información sobre el proceso de alineación (RLHF/DPO) ni sobre la composición del dataset de entrenamiento, lo que limita la evaluación de riesgos.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/adityabhushannagar/Dhir-2B-ONNX)
- [Modelo original Dhir-2B](https://huggingface.co/adityabhushannagar/Dhir-2B)
- [Modelo base en ZenteiQ](https://huggingface.co/zenteiq-ai/Dhir-2B)
- [ONNX Runtime](https://onnxruntime.ai)
