# Dontplaycrazy/Huihui-Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-GGUF es una version "abliterated" (sin mecanismos de rechazo) del modelo Qwen/Qwen4-35B-A3B, una arquitectura Mixture-of-Experts (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token. La version abliterada se ha generado mediante la tecnica de abliteration, que elimina las direcciones de rechazo en las capas 3 a 31 (indexadas desde cero) sin necesidad de reentrenar el modelo completo.

El repositorio, publicado por Dontplaycrazy, distribuye exclusivamente pesos en formato GGUF para su uso con llama.cpp y Ollama, e incluye variantes cuantizadas procedentes de Unsloth, ISTA-DASLab y ukisai-Swift, con esquemas de cuantizacion mixta GSQ-RCO. El modelo base es multimodal (image-text-to-text) y esta orientado a tareas de razonamiento, agentes y uso en terminal, con soporte de "thinking mode" eficiente en tokens.

Su relevancia radica en que ofrece una alternativa sin filtros de seguridad para investigacion y entornos controlados, manteniendo la eficiencia de un MoE de solo 3B parametros activos, lo que permite ejecutarlo en hardware de consumo con cuantizaciones agresivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer multimodal (image-text-to-text) |
| Parametros totales | 35B (19.105.054.720 parametros reportados en metadatos del Hub) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | Hasta 262.144 tokens (ejemplo de llama-cli con -c 262144) |
| Tipos de cuantizacion | GGUF: UD-IQ1_S hasta BF16 (Unsloth), GSQ-RCO (ISTA-DASLab), variantes ukisai-Swift |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. Es multimodal (procesa imagen y texto) y esta disenado para razonamiento con "thinking mode" eficiente en tokens, orientado a cargas agenticas y de terminal (tags: agentic, terminal-bench, efficient-thinking, token-efficient).

La version abliterated aplica la tecnica de abliteration descrita en el repositorio remove-refusals-with-transformers, que identifica y elimina las direcciones de rechazo en las capas 3 a 31 (indexadas desde cero), sin usar TransformerLens. Los pesos abliterados de Unsloth se reutilizan como base para las cuantizaciones de ISTA-DASLab y ukisai-Swift. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con "thinking mode" eficiente en tokens.
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text).
- Capacidades agenticas y de razonamiento multi-paso (tags: agentic, terminal-bench).
- Uso en entornos de terminal y tareas de codigo (tag: terminal-bench).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Sin filtros de rechazo (abliterated/uncensored) en las capas 3 a 31.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, comparando respuestas frente al modelo base para analizar que tipos de contenido se desbloquean tras la abliteration.
- Evaluacion de cuantizaciones GSQ-RCO: los pesos GGUF de ISTA-DASLab y ukisai-Swift permiten medir la perdida de calidad de distintas cuantizaciones mixtas sobre un MoE de 3B activos en tareas de razonamiento.
- Despliegue local en hardware de consumo: con cuantizaciones UD-IQ1_S o similares, el modelo puede ejecutarse mediante llama.cpp u Ollama en equipos con GPU de gama alta de consumo, aprovechando que solo 3B parametros estan activos por token.
- Agentes de terminal y automatizacion: los tags agentic y terminal-bench indican que el modelo esta orientado a tareas de ejecucion de comandos y razonamiento multi-paso, util en pipelines de automatizacion controlados.
- Procesamiento de imagenes y texto en un solo modelo: al ser image-text-to-text, puede usarse para descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados en entornos de investigacion.
- Generacion de codigo sin restricciones de contenido: en entornos de desarrollo controlados, el modelo puede generar codigo y explicaciones tecnicas sin las negativas tipicas de modelos alineados, aunque requiere revision manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 19.105.054.720 parametros en pesos, una cuantizacion de 4 bits rondaria los 10-12 GB y una de 1 bit (UD-IQ1_S) aproximadamente 3-5 GB, aunque estos calculos son estimaciones y no aparecen en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente si con cuantizaciones bajas (UD-IQ1_S a Q4), pero no se confirma en la informacion.
- Opciones de despliegue: llama.cpp (ejemplo con `-c 262144`), Ollama (`ollama run huihui_ai/Qwen4-abliterated`), y el parche patch-unsloth para aplicar la abliteration sobre cuantizaciones de Unsloth, ISTA-DASLab y ukisai-Swift.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-GGUF | 35B totales / 3B activos | hasta 262.144 tokens | Apache 2.0 | GGUF | Version abliterated, sin filtros en capas 3-31 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Modelo original con alineacion de seguridad |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF (UD-IQ1_S a BF16) | Cuantizaciones del modelo base, con filtros |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | no disponible | GGUF (GSQ-RCO) | Cuantizacion mixta del modelo base |

## Limitaciones y advertencias

- Riesgo de salidas sensibles o controvertidas: el filtrado de seguridad se ha reducido significativamente en las capas 3 a 31; el autor recomienda revision rigurosa de las salidas.
- No apto para todas las audiencias: las salidas pueden ser inapropiadas para entornos publicos, menores o aplicaciones que requieran alta seguridad.
- Responsabilidad legal y etica: el usuario debe garantizar el cumplimiento de leyes locales; el autor declina responsabilidad sobre las consecuencias.
- Uso recomendado solo para investigacion, pruebas o entornos controlados, evitando produccion o aplicaciones comerciales de cara al publico.
- Se recomienda monitorizacion en tiempo real y revision manual de las salidas.
- Sin garantias de seguridad por defecto: el modelo no ha pasado optimizacion de seguridad rigurosa.
- La abliteration es una implementacion "cruda" y de prueba de concepto, por lo que puede degradar capacidades del modelo base.
- Idiomas soportados no disponibles; no se confirma el soporte multilingue.
- El repositorio tiene 0 descargas y 0 likes, y el tamano del repo es de 880,7 GB, lo que implica un coste de almacenamiento elevado para las variantes cuantizadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Dontplaycrazy/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Documentacion Unsloth: https://unsloth.ai/docs/models/Qwen4-35B-A3B
- Cuantizaciones ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cuantizaciones ukisai-Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Ollama: https://ollama.com/huihui_ai/Qwen4-abliterated
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ko-fi del autor: https://ko-fi.com/huihuiai
