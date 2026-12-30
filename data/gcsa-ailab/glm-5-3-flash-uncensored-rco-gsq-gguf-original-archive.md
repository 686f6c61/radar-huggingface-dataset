# GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive

## Resumen

GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive es una derivacion no oficial y comunitaria de zai-org/GLM-5.3-Flash, publicada por GCSA-AiLab en formato GGUF. Se trata de un archivo que recopila tres cuantizaciones (Q4, Q6 y Q8_0) del modelo base con una LoRA v2 ya fusionada y modificaciones experimentales del comportamiento de rechazo (abliteration), orientadas a reducir los filtros de seguridad del modelo original.

El modelo subyacente, GLM-5.3-Flash de Z.ai, es un transformer disperso de tipo MoE con 320.000 millones de parametros totales y 18.000 millones activos por token, distribuidos en 45 capas donde cada capa MoE selecciona 8 de 288 expertos enrutados mas un experto compartido. La configuracion original soporta hasta 1.048.576 tokens de contexto y fue entrenada de forma nativa con texto, imagen y video, aunque esta version GGUF no incluye proyector visual separado y debe emplearse solo con texto y codigo.

Su relevancia practica es limitada pero especifica: permite ejecutar un modelo de escala 320B en entornos con memoria muy grande mediante llama.cpp u otros runtimes GGUF, y ofrece una variante sin los filtros de rechazo habituales para investigacion sobre comportamiento de modelos. El repositorio completo ocupa 705,2 GB en el Hub, con 29.304 descargas y 16 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con atencion lineal y dispersa (modelo base GLM-5.3-Flash); 45 capas, 8 de 288 expertos enrutados mas 1 experto compartido por capa |
| Parametros totales | 320B (313.326.811.966 segun metadatos del Hub) |
| Parametros activos | 18B por token |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuracion original |
| Tipos de cuantizacion | Q4 (127,659 GiB), Q6 (218,759 GiB), Q8_0 (310,318 GiB) |
| Idiomas soportados | No disponible (no declarados en la model card ni en los metadatos) |
| Licencia | MIT |
| Formato de pesos | GGUF (libreria gguf), con LoRA v2 ya fusionada |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de 45 capas. Cada capa MoE enruta cada token hacia 8 de 288 expertos mas un experto compartido, lo que da 18B de parametros activos sobre un total de 320B. Segun la model card del autor, la arquitectura combina atencion dispersa y atencion lineal para reducir el coste computacional de las entradas largas, lo que permite alcanzar una ventana de hasta 1.048.576 tokens en la configuracion original. El pretraining se realizo sobre aproximadamente 30 billones (trillion) de tokens multimodales, y el modelo se entreno de forma nativa con texto, imagen y video. Dispone de tres niveles de esfuerzo de razonamiento.

Esta variante comunitaria parte de ese modelo base e incorpora una LoRA v2 ya fusionada en los pesos, junto con tecnicas de abliteration y ajustes experimentales del comportamiento de rechazo. No se han publicado en la informacion disponible datos sobre la composicion exacta del dataset de la LoRA, el volumen de tokens de ese ajuste, ni si hubo fases de RLHF o DPO especificas para esta derivacion. Tampoco se detalla la metodologia de cuantizacion mas alla de los tres niveles ofrecidos.

## Capacidades

- Generacion de texto y razonamiento en tres niveles de esfuerzo configurables (herencia del modelo base).
- Generacion y comprension de codigo, orientada a la planificacion de llamadas a herramientas.
- Planificacion de secuencias de tool calls para aplicaciones.
- Capacidad multimodal nativa en el modelo base (texto, imagen y video a texto), aunque esta version GGUF carece de proyector visual separado y se limita a texto y codigo.
- Conversacion multi-turno (etiqueta conversational) y compatibilidad con endpoints.
- Ventana de contexto de hasta 1.048.576 tokens en configuracion original.
- Comportamiento de rechazo reducido de forma experimental (abliteration), pensado para investigacion sobre seguridad y censura de modelos.

## Casos de uso

- Investigacion sobre comportamiento de modelos: el modelo permite estudiar como varian las tasas de rechazo y la calidad de respuesta tras aplicar abliteration y fusionar una LoRA, comparando con el GLM-5.3-Flash original en el mismo prompt y tarea.
- Analisis de codigo en entornos aislados: al estar cuantizado en GGUF, puede desplegarse con llama.cpp en un servidor dedicado para tareas de revision de codigo y generacion de parches sin dependencia de API externa, aunque el coste de memoria es elevado (127 GiB en Q4).
- Generacion de texto largo con contexto extenso: la ventana de hasta 1M tokens permite resumir documentos muy largos o mantener hilos de conversacion largos, si bien el modelo no incluye vision en esta variante.
- Planificacion de agentes y tool calling en prototipos: el modelo base esta orientado a planificar secuencias de llamadas a herramientas, por lo que esta version puede usarse en pruebas de orquestacion de agentes antes de pasar a un modelo con licencia y salvaguardas estandar.
- Procesamiento de codigo en pipelines locales de CI/CD experimentales: puede integrarse en llama.cpp para generar o revisar diffs en entornos controlados donde no se requiera conectividad externa.
- Evaluacion comparativa de cuantizaciones: el archivo incluye Q4, Q6 y Q8_0 del mismo modelo, lo que permite medir la perdida de calidad por cuantizacion en tareas de codigo y razonamiento.
- Entornos de investigacion en seguridad de IA: permite analizar como la fusion de LoRA y la abliteration afectan a la fidelidad factual, la alucinacion y las respuestas a prompts sensibles, bajo supervision y revision manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 128 GiB para Q4, 219 GiB para Q6 y 311 GiB para Q8_0, segun los tamanos de fichero publicados (sin contar overhead de contexto KV).
- GPU recomendadas: configuraciones multi-GPU con gran memoria agregada; el modelo Q4 requiere al menos una GPU de 192 GB (por ejemplo H200) o varias GPUs de 80 GB (A100/H100) en paralelo. Q6 y Q8 exigen configuraciones de 4 a 8 aceleradores de 80 GB o superiores.
- No cabe en GPU de consumo de 24 GB ni de 48-80 GB individuales en ninguna de las cuantizaciones publicadas; en CPU requeriria RAM equivalente a la del fichero y throughput muy bajo.
- Opciones de despliegue: llama.cpp u otros runtimes GGUF compatibles; vLLM y TGI no son la ruta principal para este fichero, aunque existen convertidores y backends GGUF experimentales.
- No hay datos publicados de latencia ni throughput en la informacion disponible; con 18B de parametros activos por token, el throughput depende criticamente del ancho de banda de memoria del sistema.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive | 320B (18B activos) | 1.048.576 tokens | GGUF (Q4, Q6, Q8_0) | MIT | Derivacion comunitaria con abliteration y LoRA v2 fusionada; sin vision en esta version |
| zai-org/GLM-5.3-Flash (original) | 320B (18B activos) | 1.048.576 tokens | pesos originales del Hub | MIT | Modelo oficial, multimodal nativo, con filtros de seguridad estandar |
| GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q4 / Q6 / Q8_0 | 320B (18B activos) | 1.048.576 tokens | GGUF | MIT | Mismas versiones del archivo, empaquetadas individualmente para descarga selectiva |
| Alternativas de la misma escala en GGUF | No disponible | No disponible | No disponible | No disponible | No se han identificado comparables directos en la informacion proporcionada |

## Limitaciones y advertencias

- Filtrado de seguridad reducido de forma experimental: el autor advierte de que puede generar contenido sensible, controvertido o inapropiado.
- No apto para todos los publicos: los resultados pueden no ser adecuados para espacios publicos, menores ni aplicaciones con requisitos de seguridad elevados.
- Riesgo de alucinacion: no hay datos publicados de evaluacion de fidelidad para esta derivacion; la fusion de LoRA y la abliteration pueden degradar la precision factual.
- Esta version GGUF no incluye proyector visual: las capacidades de imagen y video del modelo base no estan operativas aqui.
- Idiomas soportados no declarados; no hay garantia documentada de calidad en castellano.
- Licencia MIT con recomendaciones del autor de uso en investigacion y entornos controlados, evitando despliegues directos en produccion o aplicaciones comerciales de cara al publico.
- El modelo no ha pasado optimizacion de seguridad rigurosa; GCSA-AiLab declina responsabilidad por las consecuencias del uso.
- Tamano y requisitos de memoria (127-311 GiB por cuantizacion) lo alejan de entornos de consumo y encarecen cualquier prueba comparativa a escala.
- Recomendaciones del autor: supervision en tiempo real, revision manual de salidas y verificacion del cumplimiento legal aplicable.
- No aplicar de nuevo la LoRA original: los pesos ya llevan la LoRA v2 fusionada.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive
- Version Q4: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q4
- Version Q6: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q6
- Version Q8_0: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q8_0
- Modelo base oficial: https://huggingface.co/zai-org/GLM-5.3-Flash
- Configuracion oficial del modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/config.json
- Licencia MIT del modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/LICENSE
- Documentacion de Z.ai: https://docs.z.ai/guides/vlm/glm-5.3-flash
- Guia de uso (ingles): https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive/blob/main/docs/en.md
- Guia de uso (chino simplificado): https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive/blob/main/docs/zh-CN.md
- Guia de uso (chino tradicional): https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive/blob/main/docs/zh-TW.md
- Guia de uso (japones): https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive/blob/main/docs/ja.md
- Guia de uso (coreano): https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive/blob/main/docs/ko.md
- Guia de uso (frances): https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive/blob/main/docs/fr.md
- Guia de uso (portugues): https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive/blob/main/docs/pt.md
- Detalles tecnicos (ingles): https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive/blob/main/docs/technical-en.md
- Detalles tecnicos (chino simplificado): https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive/blob/main/docs/technical-zh-CN.md
