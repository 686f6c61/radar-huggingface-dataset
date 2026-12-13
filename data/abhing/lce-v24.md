# abhing/lce-v24

## Resumen

lce-v24 es un ajuste fino (finetune) publicado por el usuario abhing sobre el modelo base Qwen/Qwen3.5-9B-Base, desarrollado por el equipo Qwen de Alibaba. Se distribuye como un modelo multimodal de tipo image-text-to-text, es decir, acepta entradas conjuntas de imagen y texto y genera respuestas textuales, apoyandose en la arquitectura Qwen3.5 de fusion temprana vision-lenguaje. El repositorio contiene pesos en formato safetensors con aproximadamente 9.410 millones de parametros y un tamano total de 19,3 GB.

La relevancia de esta ficha radica en que el modelo hereda las caracteristicas tecnicas de la familia Qwen3.5: arquitectura hibrida que combina Gated DeltaNet (atencion lineal) con atencion con compuertas, entrenamiento con prediccion multi-token (MTP) y una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000. El ajuste especifico realizado por abhing no esta documentado en la informacion disponible, por lo que las capacidades descritas corresponden al modelo base declarado.

Al tratarse de un finetune sin descargas ni interacciones registradas en el momento de la consulta, debe evaluarse con cautela: no hay model card propia del autor que describa el dataset de ajuste, el metodo (SFT, DPO, RLHF) ni los objetivos concretos del entrenamiento. La licencia Apache 2.0 facilita su uso comercial, pero la ausencia de documentacion sobre el proceso de ajuste limita la trazabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido con encoder de vision; capas Gated DeltaNet (atencion lineal) y Gated Attention |
| Parametros totales | 9.409.813.744 (aproximadamente 9B) |
| Parametros activos | no disponible (no se declara configuracion MoE en la informacion del repositorio) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 201 idiomas y dialectos (segun el modelo base Qwen3.5) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3.5 para el tramo de 9B: 32 capas con un layout hibrido de 8 bloques compuestos por 3 subcapas de Gated DeltaNet seguidas de 1 subcapa de Gated Attention, cada una acompanada de su FFN. La dimension oculta es 4096, la dimension intermedia del FFN es 12288 y el embedding de tokens es de 248.320 entradas (con padding). Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; Gated Attention usa 16 cabezas para Q y 4 para KV con dimension de cabeza 256 y RoPE de dimension 64. El modelo incorpora un encoder de vision y se entrena con fusion temprana sobre tokens multimodales, ademas de prediccion multi-token (MTP) en varios pasos.

Segun la model card del modelo base, el entrenamiento combina preentrenamiento y postentrenamiento, con escalado de aprendizaje por refuerzo en entornos multiagente y una infraestructura que alcanza cerca del 100 % de eficiencia en entrenamiento multimodal respecto al entrenamiento solo texto. No se dispone de informacion sobre el dataset, el numero de tokens ni el metodo de ajuste especifico aplicado por abhing para producir lce-v24.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa entradas de imagen y texto de forma conjunta y genera respuestas textuales.
- Razonamiento, codigo y matematicas: el modelo base declara paridad con Qwen3 y mejora sobre Qwen3-VL en benchmarks de razonamiento, codigo, agentes y comprension visual.
- Comprension visual: al ser un modelo image-text-to-text, puede describir imagenes, responder preguntas sobre ellas y extraer informacion visual.
- Soporte multilingue amplio: 201 idiomas y dialectos segun la documentacion del modelo base.
- Contexto largo: ventana nativa de 262.144 tokens, extensible hasta 1.010.000, adecuada para documentos extensos o conversaciones prolongadas.
- Compatibilidad de despliegue: pesos en formato Transformers compatibles con vLLM, SGLang y KTransformers, segun la model card del base.
- Tool calling y agentes: no confirmado de forma explicita para este finetune en la informacion disponible; el modelo base se enmarca en entornos de agentes y RL multiagente.

## Casos de uso

- Analisis de documentos extensos con imagenes intercaladas: gracias a los 262.144 tokens de contexto nativo, el modelo puede procesar informes, contratos o manuales que combinen texto largo y figuras, resumiendo y respondiendo preguntas sobre el contenido completo.
- Atencion al cliente multimodal: un asistente que reciba capturas de pantalla o fotos de productos junto con la consulta del usuario y responda en varios idiomas, aprovechando la cobertura de 201 idiomas del modelo base.
- Extraccion de informacion de facturas y formularios escaneados: el pipeline image-text-to-text permite enviar la imagen del documento y obtener campos estructurados en texto, integrable en flujos de digitalizacion.
- Generacion asistida de codigo con contexto de capturas: el modelo puede recibir una imagen de un error o de una interfaz y generar codigo o explicaciones, util en herramientas de desarrollo.
- Descripcion automatica de imagenes para accesibilidad: generacion de texto alternativo y descripciones detalladas en multiples idiomas para catalogos o plataformas web.
- Analisis de contenido audiovisual en texto e imagen: procesamiento de materiales de formacion o divulgacion que mezclan graficos y texto para producir resumenes o guiones.
- Investigacion en ajuste fino multimodal: al ser un finetune sobre un base de 9B con licencia Apache 2.0, sirve como punto de partida para experimentos academicos de adaptacion a dominios concretos.

## Benchmarks y rendimiento

La model card del modelo base incluye resultados de benchmarks para Qwen3.5-9B frente a GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking y Qwen3-30BA3B-Thinking-2507. Los datos disponibles en la informacion proporcionada son parciales (categoria Knowledge & STEM):

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80,8 | 74,8 | 82,7 | 80,9 | 82,5 | 79,1 |
| MMLU-Redux | 91,0 | 87,8 | 92,5 | 91,4 | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks especificos del finetune lce-v24, ni datos completos del resto de categorias del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): aproximadamente 18,8 GB solo para pesos, mas memoria para el encoder de vision, cache KV y overhead del runtime; en la practica se recomienda al menos 24 GB.
- Cuantizacion a 8 bits: alrededor de 9,5 GB de pesos; a 4 bits: alrededor de 5 GB, aunque la informacion disponible no detalla los tipos de cuantizacion soportados por este repositorio.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para despliegue en BF16 con contexto largo; RTX 4090 (24 GB) puede alojar el modelo en BF16 con margen ajustado o en cuantizacion para mayor contexto.
- GPU de consumo: posible en RTX 4090, RTX 3090 y, con cuantizacion agresiva, en GPUs de 12-16 GB, aunque el contexto largo incrementa la memoria de cache KV.
- Opciones de despliegue: Transformers, vLLM, SGLang y KTransformers segun la model card del base; llama.cpp u Ollama no estan confirmados para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lce-v24 (finetune de Qwen3.5-9B) | 9,4B | 262.144 (ext. 1.010.000) | no disponible (base: 82,5) | Apache 2.0 | Hugging Face |
| Qwen3.5-9B | 9B | 262.144 (ext. 1.010.000) | 82,5 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B | 4B | no disponible | 79,1 | Apache 2.0 | Hugging Face |
| Qwen3-30BA3B-Thinking-2507 | 30B (MoE) | no disponible | 80,9 | no disponible | Hugging Face |
| GPT-OSS-20B | 20B | no disponible | 74,8 | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia de model card propia: el autor no documenta el dataset, el metodo de ajuste ni los objetivos de lce-v24, lo que impide verificar que el finetune mantenga las capacidades del base o si introduce sesgos especificos.
- Riesgo de alucinacion: como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en tareas de razonamiento visual o contexto muy largo; requiere validacion en produccion.
- Sesgos conocidos: no documentados para este finetune; los sesgos del base Qwen3.5 tampoco se detallan en la informacion disponible.
- Idiomas: aunque el base declara 201 idiomas, no hay evaluacion especifica del finetune por idioma; el rendimiento en lenguas minoritarias puede degradarse.
- Contexto largo: la extension hasta 1.010.000 tokens no garantiza recuperacion fiable de informacion en posiciones lejanas; conviene validar con pruebas de aguja en pajar.
- Licencia: Apache 2.0 permite uso comercial, pero el finetune no aporta garantias adicionales y el autor no ofrece soporte ni mantenimiento.
- Madurez: cero descargas y cero interacciones en el momento de la consulta; no hay evidencia de comunidad ni de pruebas independientes.
- Despliegue: la compatibilidad con vLLM, SGLang y KTransformers se declara para el base; no esta confirmada para este repositorio concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abhing/lce-v24
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Modelo postentrenado de referencia: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
