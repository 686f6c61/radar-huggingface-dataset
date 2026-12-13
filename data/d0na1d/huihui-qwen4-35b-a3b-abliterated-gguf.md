# D0na1d/Huihui-Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-GGUF es una version "abliterated" (sin rechazos) del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario D0na1d en Hugging Face y derivada del trabajo original de huihui-ai. La abliteracion elimina la direccion de rechazo en las capas 3 a 31 (indexadas desde 0) mediante una implementacion basada en transformers que no requiere TransformerLens, lo que reduce drásticamente la probabilidad de que el modelo se niegue a responder. El modelo base es un transformer de tipo MoE (mezcla de expertos) con 35B parametros totales y aproximadamente 3B activos por token, lo que lo situa en la categoria de modelos eficientes en inferencia.

El repositorio es un paquete de cuantizaciones GGUF que agrupa variantes de tres fuentes distintas: Unsloth (desde UD-IQ1_S hasta BF16), ISTA-DASLab (GSQ-RCO) y ukisai (Swift GSQ-RCO). Incluye un parche "patch-unsloth" que permite aplicar la abliteracion sobre las cuantizaciones ya existentes sin duplicar almacenamiento. El modelo soporta entrada de imagen y texto (pipeline image-text-to-text) y esta orientado a razonamiento eficiente, uso agentico y despliegue en terminal, con licencia Apache 2.0.

La relevancia actual reside en dos factores: por un lado, ofrece una alternativa sin filtros de seguridad para investigacion sobre alineacion y robustez; por otro, su naturaleza MoE con solo 3B parametros activos permite ejecutarlo en hardware de consumo con cuantizaciones agresivas, manteniendo una ventana de contexto de 262.144 tokens segun el ejemplo de llama.cpp incluido en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 35B (19.105.054.720 parametros segun metadatos del Hub para los pesos completos) |
| Parametros activos | Aproximadamente 3B (denominacion A3B) |
| Longitud de contexto | 262.144 tokens (segun ejemplo de llama.cpp con `-c 262144`) |
| Tipos de cuantizacion | GGUF: UD-IQ1_S hasta BF16 (Unsloth), GSQ-RCO (ISTA-DASLab), Swift GSQ-RCO (ukisai) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 880,7 GB); el modelo base en transformers |
| Pipeline | image-text-to-text |
| Capas abliteradas | 3 a 31 (indexadas desde 0) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos: 35B parametros totales de los cuales aproximadamente 3B se activan por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad del modelo completo. El pipeline declarado es image-text-to-text, lo que indica soporte multimodal de entrada (imagen y texto). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base y no estan incluidos en la informacion proporcionada.

La innovacion principal de esta publicacion es la abliteracion selectiva: se elimina la direccion de rechazo unicamente en las capas 3 a 31, preservando el resto de la red. La implementacion es una prueba de concepto "cruda" basada en transformers, sin TransformerLens. Ademas, el repositorio incluye un parche (patch-unsloth) que permite aplicar la abliteracion sobre cuantizaciones GGUF ya publicadas de Unsloth, ISTA-DASLab y ukisai, evitando re-descargar o re-cuantizar los pesos. Las etiquetas del modelo mencionan razonamiento eficiente, eficiencia de tokens y uso agentico, aunque no se aportan detalles tecnicos sobre el mecanismo de "thinking" ni sobre el post-entrenamiento.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con etiquetas think para modos de razonamiento segun las etiquetas del modelo.
- Procesamiento de entrada multimodal imagen-texto (pipeline image-text-to-text).
- Generacion de codigo y uso en entornos de terminal (etiqueta terminal-bench).
- Soporte de uso agentico y flujos de varios pasos (etiqueta agentic).
- Razonamiento eficiente en tokens (etiquetas efficient-thinking y token-efficient).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Sin filtros de rechazo en las capas abliteradas, lo que permite responder a peticiones que el modelo base rechazaria.

## Casos de uso

- Investigacion sobre alineacion y robustez: el modelo permite estudiar como la abliteracion afecta a la distribucion de respuestas y a la calibracion, comparando con el modelo base Qwen4-35B-A3B en entornos controlados.
- Despliegue local en hardware de consumo: gracias a los aproximadamente 3B parametros activos y a las cuantizaciones UD-IQ1_S, puede ejecutarse con llama.cpp en GPUs consumer, usando el comando incluido en la model card con contexto de 262.144 tokens.
- Analisis de documentos largos: la ventana de contexto de 262.144 tokens permite procesar libros, expedientes o bases de codigo completas en una sola pasada, util para resumen y extraccion de entidades.
- Tareas agenticas en terminal: con la etiqueta terminal-bench y soporte de razonamiento multi-paso, puede emplearse en agentes que ejecutan comandos, interpretan salidas y corrigen errores en pipelines de automatizacion.
- Evaluacion de seguridad de sistemas: al carecer de filtros de rechazo, sirve como banco de pruebas para medir la eficacia de clasificadores de contenido y guardrails en produccion.
- Prototipado de asistentes multimodales: el pipeline image-text-to-text permite construir demos que combinan capturas de pantalla o diagramas con instrucciones de texto, por ejemplo para soporte tecnico visual.
- Generacion de codigo en entornos controlados: util para experimentar con generacion de parches y refactorizaciones donde se necesita que el modelo no rechace peticiones por motivos de politica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion. La variante UD-IQ1_S reduce el peso a aproximadamente 1 bit por parametro con mezclas, lo que permite caber en GPUs de 24 GB; las variantes BF16 requieren del orden de 70 GB o mas solo para pesos, sin contar cache KV.
- GPU recomendadas: para BF16, A100 80 GB o H100; para cuantizaciones intermedias (Q4/Q5), RTX 4090 (24 GB) o A6000 (48 GB); para UD-IQ1_S, GPUs consumer de 24 GB.
- Cabe en GPU consumer: si, con las cuantizaciones mas agresivas (UD-IQ1_S y similares) en tarjetas de 24 GB, aunque el contexto de 262.144 tokens exige cache KV adicional considerable.
- Opciones de despliegue: llama.cpp (comando incluido en la model card), Ollama mediante `huihui_ai/Qwen4-abliterated`, y variantes GGUF compatibles con el ecosistema llama.cpp.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-GGUF | 35B | ~3B | 262.144 | Apache 2.0 | GGUF en Hugging Face, Ollama |
| Qwen/Qwen4-35B-A3B (base) | 35B | ~3B | no disponible | Apache 2.0 | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | 35B | ~3B | no disponible | Apache 2.0 | GGUF en Hugging Face |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B | ~3B | no disponible | no disponible | GGUF en Hugging Face |

Las alternativas comparten la misma arquitectura MoE y el mismo modelo base; la diferencia principal es la presencia o ausencia de abliteracion y el esquema de cuantizacion. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos en las capas 3 a 31, por lo que el modelo puede generar contenido sensible, controvertido o inapropiado; el propio autor advierte de que no es apto para todas las audiencias.
- Riesgo elevado de alucinacion y de respuestas no verificadas, agravado por la ausencia de filtros de seguridad.
- No se han publicado datos sobre sesgos, idiomas soportados ni evaluaciones de calidad; no hay garantias de comportamiento multilingue.
- La licencia Apache 2.0 permite uso comercial, pero el autor recomienda restringir el uso a investigacion, pruebas o entornos controlados y no emplearlo en produccion o aplicaciones publicas.
- El contexto de 262.144 tokens implica un consumo de memoria muy alto para la cache KV, lo que puede hacer inviable esa longitud en GPUs consumer.
- La implementacion de abliteracion se describe como una prueba de concepto "cruda"; puede degradar capacidades del modelo base de forma no medida.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- El parche patch-unsloth requiere ejecutar comandos manualmente y su correcta aplicacion no esta verificada de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/D0na1d/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio original de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Documentacion Unsloth: https://unsloth.ai/docs/models/Qwen4-35B-A3B
- Cuantizaciones ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cuantizaciones ukisai Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Herramienta de abliteracion: https://github.com/Sumandora/remove-refusals-with-transformers
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://github.com/ollama/ollama/releases
- Modelo en Ollama: https://ollama.com/huihui_ai/Qwen4-abliterated
