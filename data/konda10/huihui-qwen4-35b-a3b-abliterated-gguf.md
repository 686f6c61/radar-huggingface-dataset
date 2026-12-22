# Konda10/Huihui-Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-GGUF es una version sin censura del modelo Qwen4-35B-A3B de Qwen, publicada por Konda10 (replicando el trabajo de huihui-ai) en formato GGUF cuantizado. Se trata de un modelo de arquitectura MoE (Mixture of Experts) de 35.000 millones de parametros totales con 3.000 millones activos por token, disenado para tareas multimodales de imagen-texto a texto, razonamiento eficiente en tokens y uso agentico.

La caracteristica principal es la "abliteration": una tecnica de post-entrenamiento que elimina las direcciones de rechazo en los pesos del modelo, reduciendo drasticamente la tendencia a negarse a responder peticiones. En este caso solo se ablacionaron las capas 3 a 31 (indexadas desde 0). El modelo conserva la licencia Apache 2.0 del modelo base y se distribuye en multiples cuantizaciones GGUF (desde UD-IQ1_S hasta BF16) para su uso con llama.cpp y Ollama.

Su relevancia reside en ofrecer una alternativa local y ejecutable en hardware de consumo para quienes necesitan un modelo multimodal MoE sin filtros de seguridad restrictivos, con soporte para ventanas de contexto muy largas (hasta 262.144 tokens segun los ejemplos de llama.cpp) y modo de razonamiento eficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer multimodal imagen-texto |
| Parametros totales | 35B (19.105.054.720 parametros en pesos completos segun metadatos del Hub) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | Hasta 262.144 tokens (segun ejemplo de llama.cpp con -c 262144) |
| Tipos de cuantizacion | GGUF: UD-IQ1_S hasta BF16 (unsloth), GSQ-RCO (ISTA-DASLab), Swift (ukisai) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que permite un rendimiento cercano a modelos densos mucho mayores con un coste computacional reducido. Incluye capacidades multimodales (pipeline image-text-to-text) y un modo de razonamiento eficiente en tokens ("efficient-thinking", "token-efficient").

El proceso de abliteracion aplicado por huihui-ai elimina las direcciones de rechazo en las capas 3 a 31 (indexadas desde 0), modificando los pesos para suprimir respuestas de negativa. La implementacion se describe como una prueba de concepto "cruda" que no utiliza TransformerLens, sino el enfoque de remove-refusals-with-transformers. Los pesos cuantizados provienen de las versiones GGUF de unsloth, ISTA-DASLab (GSQ-RCO) y ukisai (Swift), con las ponderaciones ablacionadas derivadas de los pesos de Unsloth. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento ni la composicion del dataset del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal (imagen-texto a texto).
- Modo de razonamiento eficiente en tokens ("efficient-thinking"), orientado a reducir el consumo de tokens en tareas de pensamiento.
- Capacidades agenticas y de razonamiento multi-paso ("agentic", "terminal-bench").
- Soporte de tool calling / function calling (inferido de las etiquetas "agentic" y "terminal-bench").
- Capacidades de codigo y matematicas (inferidas del perfil Qwen4, no verificadas en la informacion disponible).
- Capacidades multilingues: no disponible (idiomas no especificados).
- Comportamiento sin censura: rechazos reducidos drasticamente mediante abliteracion.
- Compatible con llama.cpp, Ollama y transformers.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como banco de pruebas para estudiar como la abliteracion afecta al comportamiento de rechazo y a la calidad general, comparando respuestas con el modelo base Qwen4-35B-A3B.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido creativo donde los filtros estandar bloquean temas sensibles; adecuado por su comportamiento sin censura, aunque requiere revision humana.
- Despliegue local en hardware de consumo: gracias a las cuantizaciones GGUF (desde IQ1_S), puede ejecutarse con llama.cpp en GPUs consumer, util para prototipado offline sin dependencia de la nube.
- Agentes autonomos en terminal: las etiquetas "agentic" y "terminal-bench" sugieren uso en tareas de automatizacion de terminal y flujos multi-paso, con contexto largo de hasta 262.144 tokens.
- Procesamiento multimodal de documentos: al ser image-text-to-text, puede extraer y razonar sobre informacion de imagenes y texto combinados en pipelines de analisis documental.
- Evaluacion comparativa de cuantizaciones: el repositorio agrupa variantes de unsloth, ISTA-DASLab y ukisai, lo que permite medir el impacto de distintas tecnicas de cuantizacion (GSQ-RCO, mixed-precision) en calidad y rendimiento.
- Razonamiento eficiente en tokens: el modo "token-efficient" lo hace adecuado para entornos con presupuesto de tokens limitado donde se necesita razonamiento sin excesivo consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion. Con UD-IQ1_S (la mas agresiva) el peso ronda los pocos GB por los 3B activos y el almacenamiento total reducido; en BF16 el modelo completo de 35B requiere aproximadamente 70 GB de VRAM. Las variantes intermedias (Q4, Q5, Q8) se situan entre ambos extremos.
- GPU recomendadas: A100/H100 para BF16 o cuantizaciones altas; RTX 4090 (24 GB) viable con cuantizaciones medias-bajas; GPUs con 8-16 GB posibles solo con cuantizaciones muy agresivas (IQ1_S, IQ2).
- Cabe en consumer GPU: si, con cuantizaciones bajas (IQ1_S a Q4) en GPUs de 8-24 GB, aprovechando que solo 3B parametros estan activos por token.
- Opciones de despliegue: llama.cpp (recomendado, con -c 262144 para contexto completo), Ollama (huihui_ai/Qwen4-abliterated), transformers, y servidores compatibles con GGUF.
- Latencia y throughput: no disponible. El tamano del repo (880,7 GB) indica que contiene todas las variantes de cuantizacion, no un unico peso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-GGUF | 35B totales / 3B activos (MoE) | hasta 262.144 tokens | Apache 2.0 | Version sin censura, GGUF, multimodal |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | no disponible en la info | Apache 2.0 | Modelo original con filtros de seguridad |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos (MoE) | no disponible | Apache 2.0 | Cuantizaciones GGUF del base, con filtros |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos (MoE) | no disponible | Apache 2.0 | Cuantizacion GSQ-RCO del base |

## Limitaciones y advertencias

- Filtrado de seguridad reducido: la abliteracion elimina los rechazos, con riesgo de generar contenido sensible, controvertido o inapropiado. No apto para audiencias publicas, menores o aplicaciones que requieran alta seguridad.
- Solo se ablacionaron las capas 3 a 31; el comportamiento en capas no ablacionadas puede ser inconsistente.
- Riesgo de alucinacion: inherente a los LLM; sin datos de benchmarks no se puede cuantificar el impacto de la abliteracion en la precision.
- Limitaciones de idioma: no se especifican idiomas soportados; el rendimiento multilingue no esta verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los autores recomiendan uso exclusivo en investigacion, pruebas o entornos controlados, evitando produccion o aplicaciones comerciales de cara al publico.
- Responsabilidad legal y etica: el usuario asume toda la responsabilidad por el contenido generado; huihui.ai no garantiza seguridad por defecto.
- Se recomienda monitorizacion en tiempo real y revision manual de las salidas.
- El repositorio es muy grande (880,7 GB) por incluir multiples variantes de cuantizacion; descargar solo la variante necesaria.
- Implementacion descrita como "prueba de concepto cruda"; no se garantiza estabilidad para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Konda10/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio original huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- unsloth GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- ISTA-DASLab GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- ukisai Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Ollama: https://ollama.com/huihui_ai/Qwen4-abliterated
- llama.cpp: https://github.com/ggml-org/llama.cpp
- remove-refusals-with-transformers: https://github.com/Sumandora/remove-refusals-with-transformers
- Documentacion unsloth: https://unsloth.ai/docs/models/Qwen4-35B-A3B
- Ko-fi huihui-ai: https://ko-fi.com/huihuiai
