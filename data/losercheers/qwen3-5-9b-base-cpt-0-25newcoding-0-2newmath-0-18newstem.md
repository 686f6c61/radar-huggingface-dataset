# losercheers/Qwen3.5-9B-Base-CPT-0.25newcoding-0.2newmath-0.18newstem

## Resumen

Qwen3.5-9B-Base-CPT-0.25newcoding-0.2newmath-0.18newstem es un ajuste por continued pre-training (CPT) del modelo base Qwen3.5-9B-Base, publicado por el usuario losercheers en Hugging Face. El nombre del repositorio sugiere una mezcla de datos de entrenamiento continuado orientada a tres dominios: codigo (peso 0,25), matematicas (peso 0,2) y STEM (peso 0,18), aunque el autor no documenta la composicion exacta del dataset ni la metodologia del CPT en la model card.

El modelo subyacente, Qwen3.5-9B-Base, es un modelo causal multimodal desarrollado por el equipo Qwen (Alibaba) que combina un encoder de vision con un language model de 9B parametros. Emplea una arquitectura hibrida con Gated DeltaNet (atencion lineal) y Gated Attention intercaladas, junto con capas FFN, y fue preentrenado con fusion temprana de tokens multimodales. Soporta de forma nativa 262.144 tokens de contexto, extensible hasta 1.010.000.

La relevancia de esta ficha radica en que el CPT sobre un modelo base multimodal de contexto largo permite especializar el modelo en dominios tecnicos (codigo, matematicas, STEM) manteniendo las capacidades de vision y la ventana de contexto extendida. No obstante, al tratarse de un modelo base (no instruido) con un unico ajuste CPT y sin datos publicados de benchmarks, su evaluacion practica requiere validacion propia por parte del desarrollador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; hibrida Gated DeltaNet (atencion lineal) + Gated Attention + FFN |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (la model card cita "sparse Mixture-of-Experts" como rasgo de la familia, pero no se detalla el numero de expertos ni parametros activos para este tamano) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible (formato safetensors; compatible con cuantizacion via vLLM, SGLang, etc.) |
| Idiomas soportados | no disponible en esta ficha; la familia Qwen3.5 declara soporte de 201 idiomas y dialectos |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B-Base: 32 capas con un layout hibrido de 8 bloques, cada uno compuesto por 3 sub-bloques (Gated DeltaNet seguido de FFN) y 1 sub-bloque (Gated Attention seguido de FFN). La Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; la Gated Attention usa 16 cabezas para Q y 4 para KV con dimension de cabeza 256 y RoPE de dimension 64. La dimension oculta es 4096, la dimension intermedia del FFN es 12288 y el vocabulario (con padding) es de 248.320 tokens. El modelo incorpora MTP (multi-token prediction) entrenado con multiples pasos.

El preentrenamiento original de Qwen3.5 combina fusion temprana de tokens multimodales y aprendizaje por refuerzo escalado en entornos multiagente. Sobre esa base, este repositorio aplica un continued pre-training con una mezcla sesgada hacia codigo, matematicas y STEM (segun los pesos indicados en el nombre). No se documenta en la model card el numero de tokens de CPT, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO posteriores. El autor indica que los tokens de control (etiquetas tipo im_start e im_end) fueron entrenados para permitir LoRA-style PEFT con la plantilla de chat oficial.

## Capacidades

- Generacion de texto autoregresiva sobre un modelo base (no instruido): requiere prompting cuidadoso o ajuste fino para tareas de instruccion.
- Razonamiento, codigo y matematicas: el CPT esta orientado explicitamente a estos dominios segun los pesos del nombre del repositorio.
- Comprension de imagenes: el pipeline declarado es image-text-to-text, con encoder de vision integrado por fusion temprana.
- Contexto largo: ventana nativa de 262.144 tokens, extensible hasta 1.010.000, adecuada para documentos extensos y repositorios de codigo.
- Soporte de tool calling / function calling: no confirmado para este checkpoint base; la familia Qwen3.5 lo declara a nivel de modelo, pero no se verifica en esta ficha.
- Capacidades de agente y razonamiento multi-paso: la familia las declara, pero este checkpoint es base y no ha sido post-entrenado para agentes.
- Multilingue: la familia declara 201 idiomas, aunque esta ficha no aporta evaluacion especifica.
- Modo thinking: no disponible para este checkpoint base.

## Casos de uso

- Ajuste fino supervisado (SFT) para asistentes de codigo: al ser un modelo base con CPT en codigo, sirve como punto de partida para SFT con datos propios de un lenguaje o framework, aprovechando la ventana de 262K tokens para incluir repositorios completos en el contexto de entrenamiento.
- Generacion y revision de codigo en pipelines internos: el sesgo hacia codigo del CPT y el soporte de vLLM/SGLang permiten desplegarlo como servicio de autocompletado o revision en CI/CD, previa validacion con un conjunto de evaluacion propio.
- Razonamiento matematico asistido: util como base para experimentos de CPT o SFT en problemas de matematicas (el nombre indica un 20% de peso en datos de matematicas), por ejemplo en generacion de soluciones paso a paso o verificacion de derivaciones.
- Analisis de documentos tecnicos con imagenes: el encoder de vision y el contexto largo permiten procesar papers, diagramas y tablas en una sola pasada para tareas de extraccion o resumen, aunque al ser base requiere formato de prompt adecuado.
- Investigacion en CPT y mezclas de datos: el repositorio documenta una receta de mezcla (codigo/matematicas/STEM) que puede replicarse o compararse en experimentos de continued pre-training sobre modelos multimodales.
- Base para LoRA-style PEFT: el autor indica que los tokens de control fueron entrenados para permitir PEFT eficiente con la plantilla de chat oficial, lo que reduce el coste de adaptacion al no requerir reentrenar embeddings con el vocabulario de 248K tokens.
- Procesamiento de repositorios completos: con 262K tokens de contexto se pueden analizar bases de codigo de tamano medio para tareas de documentacion automatica o deteccion de patrones, siempre con validacion humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 18 GB solo para pesos (8,95B parametros), mas overhead de KV cache y activaciones; en la practica se recomienda 24 GB o mas para contexto moderado.
- Cuantizacion: en 8 bits, unos 9-10 GB de pesos; en 4 bits, unos 5-6 GB, aunque no se documentan cuantizaciones oficiales (GGUF/AWQ/GPTQ) para este checkpoint.
- GPU recomendadas: A100 40/80 GB o H100 para contexto largo completo (262K tokens) y despliegue en produccion; RTX 4090 (24 GB) viable en BF16 con contexto reducido o en cuantizacion 8/4 bits.
- GPU de consumo: cabe en RTX 4090 y, con cuantizacion agresiva, en GPUs de 16 GB; no se garantiza en GPUs de 8 GB.
- Opciones de despliegue: transformers, vLLM y SGLang (segun la model card); llama.cpp/Ollama no confirmados para esta arquitectura hibrida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-9B-Base (este CPT) | ~9B | 262K nativo / 1,01M extensible | apache-2.0 | Base multimodal con CPT en codigo/matematicas/STEM |
| Qwen3.5-9B-Base (original) | ~9B | 262K nativo / 1,01M extensible | apache-2.0 | Sin CPT adicional; referencia de partida |
| Qwen3-VL (familia) | no disponible | no disponible | no disponible | La model card indica que Qwen3.5 supera a Qwen3-VL en razonamiento, codigo, agentes y vision |
| Qwen3 (familia) | no disponible | no disponible | no disponible | La model card indica paridad cross-generacional con Qwen3 |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un modelo base, no instruido: no sigue instrucciones de forma fiable sin SFT o prompting especifico; no debe usarse directamente como asistente conversacional.
- Sin benchmarks publicados: no hay evidencia cuantitativa del efecto del CPT en codigo, matematicas o STEM; el rendimiento debe validarse con evaluaciones propias.
- Riesgo de alucinacion: inherente a los modelos generativos, especialmente en dominios tecnicos donde el CPT puede reforzar patrones plausibles pero incorrectos.
- Sesgos: no documentados por el autor; los sesgos del modelo base subyacente se heredan sin mitigacion conocida.
- Idiomas: aunque la familia declara 201 idiomas, no hay evaluacion especifica de este checkpoint; el CPT puede haber desplazado el equilibrio linguistico hacia el ingles tecnico.
- Licencia: apache-2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3.5-9B-Base (enlazada en la model card) y las condiciones de uso de Qwen.
- Arquitectura hibrida: el soporte en herramientas de inferencia puede ser limitado fuera de transformers, vLLM y SGLang; verificar compatibilidad antes de desplegar en produccion.
- Repositorio con muy poca traccion (1 descarga, 0 likes): sin validacion de la comunidad; tratar como experimental.

## Enlaces

- Hugging Face: https://huggingface.co/losercheers/Qwen3.5-9B-Base-CPT-0.25newcoding-0.2newmath-0.18newstem
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
