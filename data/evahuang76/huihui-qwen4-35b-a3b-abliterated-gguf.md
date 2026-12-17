# Evahuang76/Huihui-Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-GGUF es una version "abliterated" (sin rechazos) del modelo Qwen4-35B-A3B, una arquitectura MoE (Mixture of Experts) multimodal de tipo image-text-to-text desarrollada originalmente por Qwen. La version abliterated ha sido generada mediante la tecnica de abliteracion, que elimina selectivamente las direcciones de rechazo en las capas 3 a 31 (indexadas desde 0) para reducir los comportamientos de negacion del modelo.

El repositorio, publicado por el usuario Evahuang76, redistribuye cuantizaciones GGUF procedentes de tres fuentes distintas (unsloth, ISTA-DASLab y ukisai-Swift), ademas de incluir un parche ("patch-unsloth") que permite aplicar la abliteracion sobre variantes cuantizadas existentes de Qwen4-35B-A3B, desde UD-IQ1_S hasta BF16. El modelo base tiene aproximadamente 19.105.054.720 parametros en sus pesos completos y esta orientado a tareas de razonamiento, uso agentico y eficiencia de tokens.

La relevancia de esta ficha radica en que documenta una variante sin censura de un modelo MoE multimodal de gran tamano, con licencia Apache 2.0, pensada para entornos de investigacion y pruebas controladas, no para produccion directa ni aplicaciones comerciales publicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), multimodal image-text-to-text |
| Parametros totales | 19.105.054.720 (segun metadatos del Hub; el nombre indica 35B-A3B) |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa -c 262144) |
| Tipos de cuantizacion | GGUF: UD-IQ1_S hasta BF16; GSQ-RCO (ISTA-DASLab y ukisai-Swift); cuantizaciones de unsloth |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE (Mixture of Experts) con capacidades multimodales de tipo image-text-to-text, segun el pipeline declarado. Los tags del repositorio indican caracteristicas de razonamiento ("reasoning", "efficient-thinking", "token-efficient"), post-entrenamiento orientado a uso agentico ("agentic", "terminal-bench") y cuantizacion de precision mixta ("mixed-precision", "gsq", "rco").

La variante abliterated se ha obtenido mediante abliteracion, una tecnica que identifica y elimina las direcciones de activacion asociadas a los rechazos del modelo. Segun la model card, solo se han ablacionado las capas 3 a 31 (indexadas desde 0). La implementacion se describe como una prueba de concepto "cruda" que no utiliza TransformerLens. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento, con modos de "thinking" eficiente y orientado a ahorro de tokens.
- Procesamiento multimodal image-text-to-text (entrada de imagenes y texto).
- Soporte de uso agentico y tareas de terminal (tag "terminal-bench").
- Capacidades de cuantizacion mixta de precision (GSQ-RCO) para reducir huella de memoria.
- Ejecucion en llama.cpp y Ollama mediante formatos GGUF.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el efecto de la abliteracion en las capas 3-31 y comparar el comportamiento con el modelo base Qwen4-35B-A3B en entornos controlados de laboratorio.
- Pruebas de robustez de filtros de contenido: util para evaluar como responden sistemas de moderacion ante un modelo sin rechazos, en condiciones de sandbox y con revision manual.
- Evaluacion de cuantizaciones GGUF: permite comparar el rendimiento de variantes UD-IQ1_S, GSQ-RCO y BF16 en tareas de razonamiento y uso agentico, midiendo el impacto de la precision en la calidad de salida.
- Desarrollo de agentes de terminal en entornos aislados: el tag "terminal-bench" y el soporte agentico lo hacen adecuado para prototipos de automatizacion de tareas de linea de comandos en contenedores sin exposicion publica.
- Experimentos de eficiencia de tokens: los modos "efficient-thinking" y "token-efficient" permiten medir el coste de razonamiento en flujos de trabajo con presupuesto de tokens limitado.
- Analisis multimodal en investigación: la pipeline image-text-to-text permite probar tareas de descripcion o extraccion de informacion a partir de imagenes en entornos de prueba, siempre con revision humana de las salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 880.7 GB e incluye cuantizaciones desde UD-IQ1_S (baja precision) hasta BF16 (alta precision). La variante UD-IQ1_S es la que menor huella de memoria requiere.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible; depende de la cuantizacion elegida. Las variantes de baja precision (UD-IQ1_S) son las candidatas a caber en GPUs consumer, pero no se confirma en la informacion.
- Opciones de despliegue: llama.cpp (ejemplo con `-c 262144`), Ollama (`ollama run huihui_ai/Qwen4-abliterated`), y cuantizaciones compatibles con el ecosistema GGUF. El modelo base se distribuye en transformers/safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-GGUF | 19.105.054.720 (metadatos Hub) | no disponible | apache-2.0 | GGUF en HF, Ollama |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (segun nombre) | no disponible | apache-2.0 | HF, transformers |
| unsloth/Qwen4-35B-A3B-GGUF | no disponible | no disponible | no disponible | GGUF en HF |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | GGUF en HF |

La comparativa se limita a las variantes del mismo modelo base referenciadas en la model card; no se dispone de datos de rendimiento comparativo ni de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion reduce significativamente el filtrado de seguridad, con riesgo de generar contenido sensible, controvertido o inapropiado.
- No es adecuado para audiencias generales, menores ni aplicaciones que requieran alta seguridad.
- La model card recomienda uso exclusivo en investigacion, pruebas o entornos controlados, evitando produccion directa o aplicaciones comerciales publicas.
- No se han aplicado garantias de seguridad por defecto; el autor declara no ser responsable de las consecuencias de su uso.
- Se recomienda monitorizacion en tiempo real y revision manual de las salidas.
- La abliteracion solo afecta a las capas 3-31 (indexadas desde 0); el resto del comportamiento del modelo base se mantiene.
- La implementacion se describe como una prueba de concepto "cruda", sin TransformerLens, lo que puede implicar efectos secundarios no caracterizados.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero aplicable como en cualquier LLM.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las advertencias de la model card desaconsejan su uso en produccion publica.
- Idiomas soportados y longitud de contexto: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Evahuang76/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de abliteracion (remove-refusals-with-transformers): https://github.com/Sumandora/remove-refusals-with-transformers
- Cuantizaciones unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Documentacion unsloth: https://unsloth.ai/docs/models/Qwen4-35B-A3B
- Cuantizaciones ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cuantizaciones ukisai-Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Ollama: https://ollama.com/huihui_ai/Qwen4-abliterated
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ko-fi del autor: https://ko-fi.com/huihuiai
