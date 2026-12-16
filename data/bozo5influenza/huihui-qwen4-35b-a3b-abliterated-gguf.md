# Bozo5Influenza/Huihui-Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-GGUF es una version sin censura (mediante abliteracion) del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por huihui-ai y redistribuida en el repositorio de Bozo5Influenza. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35B de parametros totales y 3B activos por token, disenado para tareas de razonamiento, codigo, agentes y comprension de imagen y texto. La abliteracion elimina las direcciones de rechazo en las capas 3 a 31 (indexadas desde 0), reduciendo de forma drastica los filtros de seguridad del modelo original.

El repositorio agrupa cuantizaciones GGUF en varios formatos (desde UD-IQ1_S hasta BF16) provenientes de Unsloth, ISTA-DASLab y ukisai-Swift, junto con un parche que permite convertir las cuantizaciones existentes de Unsloth en versiones abliteradas sin duplicar el almacenamiento. La licencia declarada es Apache 2.0, heredada del modelo base, y el pipeline es image-text-to-text, lo que confirma su caracter multimodal. El tamano del repositorio (880,7 GB) refleja la acumulacion de multiples variantes cuantizadas.

Es relevante ahora porque combina tres tendencias actuales: modelos MoE eficientes con pocos parametros activos, razonamiento con modo de pensamiento optimizado en tokens, y despliegue local via llama.cpp y Ollama. La abliteracion lo hace interesante para investigacion sobre seguridad y alineacion, pero lo desaconseja para produccion sin filtros adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal image-text-to-text |
| Parametros totales | 35B (metadatos del Hub: 19.105.054.720 pesos) |
| Parametros activos | 3B (segun el nombre del modelo, A3B) |
| Longitud de contexto | 262.144 tokens (segun el ejemplo de llama.cpp con -c 262144) |
| Tipos de cuantizacion | GGUF: UD-IQ1_S hasta BF16; variantes GSQ-RCO (ISTA-DASLab) y ukisai-Swift |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), transformers |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35B de parametros totales y 3B activos por token, lo que reduce el coste computacional por inferencia manteniendo la capacidad de un modelo de mayor tamano. El pipeline image-text-to-text indica soporte multimodal (entrada de imagen y texto). Los tags del repositorio mencionan tecnicas de post-entrenamiento orientadas a eficiencia de tokens ("efficient-thinking", "token-efficient", "reasoning") y evaluacion agentica ("agentic", "terminal-bench"), aunque no se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO.

La modificacion principal respecto al modelo original es la abliteracion: se eliminan las direcciones de rechazo en las capas 3 a 31 (indexadas desde 0), segun indica la model card. El autor la describe como una implementacion "cruda, proof-of-concept" para eliminar rechazos sin usar TransformerLens. Las cuantizaciones proceden de tres fuentes (Unsloth, ISTA-DASLab y ukisai-Swift) y existe un parche (patch-unsloth) que permite aplicar la abliteracion sobre las cuantizaciones GGUF ya existentes de Unsloth, desde UD-IQ1_S hasta BF16, ahorrando espacio de almacenamiento.

## Capacidades

- Generacion de texto, razonamiento y modo de pensamiento eficiente en tokens (tags "reasoning", "efficient-thinking").
- Procesamiento multimodal image-text-to-text (entrada de imagenes junto con texto).
- Generacion de codigo y tareas agenticas (tags "agentic", "terminal-bench").
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion, aunque los tags agenticos sugieren compatibilidad.
- Razonamiento multi-paso y uso en agentes: inferido de los tags "agentic" y "terminal-bench", sin detalles concretos.
- Capacidades multilingues: no disponible.
- Eliminacion de rechazos (abliterated/uncensored): el modelo responde a peticiones que el modelo base rechazaria.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de un LLM sin filtros de rechazo, comparando sus respuestas con las del Qwen4-35B-A3B original para analizar que direcciones de activacion controlan el rechazo.
- Evaluacion de robustez de filtros: util para probar sistemas de moderacion de contenido frente a un modelo que genera salidas potencialmente sensibles, midiendo la eficacia de capas de seguridad externas.
- Despliegue local en entornos controlados: con cuantizaciones GGUF desde UD-IQ1_S, el modelo puede ejecutarse en llama.cpp u Ollama en equipos de consumo, adecuado para laboratorios de investigacion aislados.
- Generacion de codigo en pipelines internos: el modelo base esta orientado a tareas agenticas y terminal-bench, por lo que puede integrarse en flujos de automatizacion de desarrollo en entornos no publicos.
- Procesamiento multimodal de documentos: gracias al pipeline image-text-to-text, puede extraer informacion de imagenes y texto combinados en tareas de investigacion.
- Razonamiento con contexto largo: la ventana de 262.144 tokens permite analizar repositorios, documentos extensos o conversaciones multi-turno largas en entornos de prueba.
- Experimentacion con cuantizacion mixta: las variantes GSQ-RCO de ISTA-DASLab y ukisai-Swift permiten comparar precision y rendimiento en distintos esquemas de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Con UD-IQ1_S (aprox. 1 bit por peso) el modelo de 35B puede requerir del orden de 8-10 GB; con BF16 serian necesarios aproximadamente 70 GB. No se proporcionan cifras oficiales en la informacion disponible.
- GPU recomendadas: no disponible en la informacion. Por tamano, las cuantizaciones bajas podrian caber en RTX 4090 (24 GB) o RTX 3090; las versiones BF16 requeririan A100/H100 de 80 GB.
- Cabe en consumer GPU: si, en cuantizaciones bajas (UD-IQ1_S y similares), aunque no hay datos confirmados en la ficha.
- Opciones de despliegue: llama.cpp (ejemplo oficial con `-c 262144`), Ollama (`ollama run huihui_ai/Qwen4-abliterated`), transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-GGUF | 35B totales / 3B activos (MoE) | 262.144 tokens | Apache 2.0 | GGUF en Hugging Face, Ollama |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos (MoE) | no disponible | Apache 2.0 | GGUF en Hugging Face |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos (MoE) | no disponible | no disponible | GGUF en Hugging Face |

La diferencia clave frente a las alternativas es la abliteracion (eliminacion de rechazos), ausente en el modelo base y en las cuantizaciones estandar de Unsloth e ISTA-DASLab. El resto de especificaciones (arquitectura MoE, contexto, licencia) se hereda del modelo base.

## Limitaciones y advertencias

- La abliteracion reduce significativamente el filtrado de seguridad: el modelo puede generar contenido sensible, controvertido o inapropiado. La propia model card advierte de que no es apto para todos los publicos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card recomienda explicitamente limitar su uso a investigacion, pruebas o entornos controlados y evitar produccion o aplicaciones comerciales de cara al publico.
- La model card indica que huihui.ai no asume responsabilidad por las consecuencias derivadas del uso del modelo.
- Solo se ablacionaron las capas 3 a 31 (indexadas desde 0); el comportamiento en capas fuera de ese rango no esta documentado.
- La implementacion de abliteracion se describe como "cruda, proof-of-concept", lo que sugiere posibles artefactos o degradaciones no evaluadas.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento en castellano u otros idiomas.
- El repositorio acumula multiples cuantizaciones (880,7 GB), por lo que conviene descargar solo la variante necesaria.
- Se recomienda monitorizacion en tiempo real y revision manual de las salidas antes de cualquier uso externo.

## Enlaces

- Hugging Face: https://huggingface.co/Bozo5Influenza/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Repositorio original de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Documentacion Unsloth: https://unsloth.ai/docs/models/Qwen4-35B-A3B
- Cuantizaciones ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cuantizaciones ukisai-Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Parche patch-unsloth: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF/tree/main/patch-unsloth
- Ollama: https://ollama.com/huihui_ai/Qwen4-abliterated
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Metodo de abliteracion (remove-refusals-with-transformers): https://github.com/Sumandora/remove-refusals-with-transformers
- Ko-fi de huihui-ai: https://ko-fi.com/huihuiai
