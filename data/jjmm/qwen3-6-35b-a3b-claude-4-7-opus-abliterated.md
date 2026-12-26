# jjmm/Qwen3.6-35B-A3B-Claude-4.7-Opus-abliterated

## Resumen

Qwen3.6-35B-A3B-Claude-4.7-Opus-abliterated es una variante sin censura (abliterated) del modelo destilado lordx64/Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled, publicada por el usuario jjmm en Hugging Face. Se trata de un modelo Mixture-of-Experts (MoE) de la familia Qwen 3.6 con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token (segun la nomenclatura 35B-A3B), orientado a generacion de texto, razonamiento con cadenas de pensamiento y entrada multimodal imagen-texto.

El modelo parte de una destilacion de razonamiento generada con Unsloth sobre la arquitectura Qwen3.6, a la que posteriormente se aplico una tecnica de abliteration para eliminar los comportamientos de rechazo. El resultado es un modelo capaz de seguir cadenas de razonamiento extensas y de responder sin los filtros de seguridad tipicos de los modelos alineados, lo que lo hace relevante para investigacion sobre seguridad, estudios de alineacion y escenarios controlados donde se necesita un comportamiento sin restricciones de contenido.

Su relevancia practica radica en que combina tres elementos poco frecuentes: arquitectura MoE eficiente (solo ~3.000 millones de parametros activos), destilacion de razonamiento con etiquetas think y pesos liberados bajo licencia Apache-2.0. Todo ello con un tamano de repositorio de 71,9 GB, coherente con un modelo de 35.000 millones de parametros en precision alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), tipo transformer, modelo base Qwen3.6 (tipo qwen3_5_moe en transformers) |
| Parametros totales | ~35.000 millones (segun nomenclatura 35B; no verificado) |
| Parametros activos | ~3.000 millones (segun nomenclatura A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; existe version GGUF para Ollama publicada por huihui_ai |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; tambien disponible en formato Ollama (GGUF) via huihui_ai |

## Arquitectura y entrenamiento

El modelo utiliza una arquitectura Mixture-of-Experts de la familia Qwen3.6, con etiquetas que indican qwen3_5_moe y pipeline image-text-to-text, lo que sugiere soporte multimodal de entrada imagen-texto. El entrenamiento combina dos fases: primero, una destilacion de razonamiento a partir del modelo lordx64/Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled, realizada con Unsloth y basada en cadenas de pensamiento (chain-of-thought) con etiquetas think; segundo, un proceso de abliteration que identifica y elimina las direcciones de activacion responsables de los rechazos, permitiendo responder sin las restricciones de seguridad del modelo original.

La tecnica de abliteration empleada se basa en la implementacion remove-refusals-with-transformers de Sumandora, descrita por el autor como una prueba de concepto sin TransformerLens. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales. Tampoco se detallan innovaciones tecnicas adicionales mas alla de la destilacion de razonamiento y la abliteration.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con cadenas de pensamiento extensas (etiquetas think) gracias a la destilacion del modelo base.
- Entrada multimodal imagen-texto (segun el tag image-text-to-text y el pipeline del modelo).
- Procesamiento eficiente con arquitectura MoE: solo ~3.000 millones de parametros activos por token, lo que reduce el coste de inferencia frente a un modelo denso de 35.000 millones.
- Comportamiento sin censura: ausencia de rechazos en respuestas a peticiones que el modelo original rechazaria.
- Soporte de despliegue en Ollama mediante la version huihui_ai/qwen3.6-abliterated:35b-Claude-4.7.
- No consta informacion sobre tool calling, function calling, capacidades de agentes o soporte multilingue adicional; se indica "no disponible" en esos apartados.

## Casos de uso

- Investigacion en seguridad y alineacion: el modelo permite estudiar el comportamiento de sistemas sin filtros de seguridad y comparar sus respuestas con las del modelo original alineado, lo que ayuda a disenar metodologias de red-teaming y evaluacion de riesgos.
- Pruebas de estres de modelos: al eliminar los rechazos, se puede evaluar la robustez de las salvaguardas de otros sistemas de deteccion de contenido generado por IA.
- Generacion de texto creativo sin restricciones editoriales: en entornos de investigacion controlados, el modelo puede abordar tematicas que los modelos alineados rechazan, como narrativa oscura o escenarios controvertidos.
- Destilacion y transferencia de razonamiento: dado que hereda cadenas de pensamiento destiladas, puede emplearse para generar datos sinteticos de razonamiento en idioma ingles que alimenten entrenamientos posteriores.
- Analisis de documentos e imagenes en entornos internos: su capacidad image-text-to-text permite extraer y razonar sobre contenido visual cuando se prescinde de filtros corporativos sobre imagenes sensibles.
- Evaluacion del impacto de la abliteration: comparar metrics de calidad y coherencia entre el modelo original y esta variante para cuantificar el coste de eliminar los rechazos.
- Experimental QA interna: en pipelines de investigacion donde se requiera un modelo desplegado localmente y sin politicas de contenido restrictivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el tamano del repositorio es de 71,9 GB, lo que orienta el requisito en el entorno de 70-80 GB en precision alta (BF16/FP16), sin que este dato figure de forma explicita en la model card.
- En cuantizacion de 8 bits o 4 bits (no documentada para esta variante), el modelo de 35.000 millones de parametros requeriria aproximadamente 35-45 GB y 20-25 GB respectivamente; estos estimados no estan confirmados por el autor y deben verificarse.
- GPU recomendadas: no disponible; no se documentan GPUs de referencia.
- Cabe en consumer GPU: no disponible; con 35.000 millones de parametros y cuantizacion de 4 bits podria plantearse en GPUs con 24 GB (por ejemplo, RTX 4090) de forma muy justa, pero la informacion proporcionada no lo confirma.
- Opciones de despliegue: transformers, Ollama (via huihui_ai/qwen3.6-abliterated:35b-Claude-4.7). No se documenta soporte para vLLM, llama.cpp, TGI u otros.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| jjmm/Qwen3.6-35B-A3B-Claude-4.7-Opus-abliterated | ~35B totales / ~3B activos (no verificado) | no disponible | Apache-2.0 | Hugging Face, Ollama |
| huihui-ai/Huihui-Qwen3.6-35B-A3B-Claude-4.7-Opus-abliterated | ~35B totales / ~3B activos (no verificado) | no disponible | Apache-2.0 | Hugging Face, Ollama |
| lordx64/Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled | ~35B totales / ~3B activos (no verificado) | no disponible | no disponible | Hugging Face |
| Modelo original alineado (familia Qwen3.6-35B-A3B) | ~35B totales / ~3B activos (no verificado) | no disponible | no disponible | Hugging Face |

Los modelos comparables comparten arquitectura y tamano; la diferencia principal de esta variante es el proceso de abliteration, que elimina los rechazos pero no modifica la arquitectura ni las capacidades base.

## Limitaciones y advertencias

- Riesgo de salidas sensibles o controvertidas: el autor advierte que el filtrado de seguridad se ha reducido significativamente, por lo que el modelo puede generar contenido inapropiado, ofensivo o controvertido.
- No apto para todo publico: los resultados pueden no ser adecuados para entornos publicos, usuarios menores de edad o aplicaciones con requisitos de seguridad altos.
- Responsabilidad legal y etiqueta: el usuario debe asegurar el cumplimiento de las leyes locales y estandares eticos; el autor declina responsabilidad por las consecuencias.
- Uso recomendado solo para investigacion, pruebas o entornos controlados, evitando su uso directo en produccion o en aplicaciones comerciales de cara al publico.
- Se recomienda monitorizacion en tiempo real y revision manual de las salidas para evitar la difusion de contenido inapropiado.
- Sin garantias de seguridad por defecto: el modelo no ha sido sometido a optimizacion de seguridad rigurosa.
- Idioma limitado al ingles segun los metadatos; no hay evidencia de soporte multilingue.
- Riesgo de alucinacion: no disponible de forma especifica, pero al ser una destilacion de razonamiento no verificada, debe asumirse el riesgo tipico de los modelos generativos.
- Longitud de contexto no documentada, lo que limita su uso en tareas que dependan de ventanas largas sin validacion previa.
- El recuento de parametros no esta verificado y el tamano del repositorio (71,9 GB) sugiere pesos en precision alta, con implicaciones de despliegue no documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jjmm/Qwen3.6-35B-A3B-Claude-4.7-Opus-abliterated
- Modelo base en Hugging Face: https://huggingface.co/lordx64/Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled
- Modelo original abliterated de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3.6-35B-A3B-Claude-4.7-Opus-abliterated
- Repositorio remove-refusals-with-transformers: https://github.com/Sumandora/remove-refusals-with-transformers
- Ollama: https://github.com/ollama/ollama/releases
- Version en Ollama del modelo: https://ollama.com/huihui_ai/qwen3.6-abliterated:35b-Claude-4.7
- Ko-fi de huihui.ai: https://ko-fi.com/huihuiai
