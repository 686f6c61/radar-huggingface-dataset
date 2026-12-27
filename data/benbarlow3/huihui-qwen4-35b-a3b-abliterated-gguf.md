# Benbarlow3/Huihui-Qwen4-35B-A3B-abliterated-GGUF

## Resumen
Huihui-Qwen4-35B-A3B-abliterated-GGUF es una version sin filtros de seguridad (abliterated) del modelo Qwen/Qwen4-35B-A3B, distribuida en formato GGUF por el usuario Benbarlow3 a partir del trabajo de huihui-ai. El modelo base es un transformer MoE de Qwen con 35B parametros totales y 3B activos (segun el nombre), pero los metadatos del Hub indican 19.105.054.720 parametros en los pesos. El pipeline declarado es image-text-to-text, por lo que el modelo base soporta entrada de imagen y texto.

La relevancia de esta ficha es practica: permite ejecutar un modelo MoE de gran tamano con una fraccion reducida de parametros activos mediante llama.cpp o Ollama, con cuantizaciones mixtas (GSQ-RCO) y un parche que adapta variantes ya cuantizadas de Unsloth. La abliteracion elimina total o parcialmente los mecanismos de rechazo en las capas 3 a 31 (indexadas desde 0), lo que cambia el comportamiento del modelo en contenido sensible.

La licencia es Apache 2.0, heredada del modelo base, pero el autor advierte explicitamente de que no hay garantias de seguridad y recomienda uso en investigacion o entornos controlados. El repositorio ocupa 880,7 GB, lo que indica que contiene muchas variantes de cuantizacion en subdirectorios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag qwen4_moe), con soporte image-text-to-text |
| Parametros totales | 35B segun nombre; 19.105.054.720 segun metadatos del Hub |
| Parametros activos | 3B segun nombre (A3B) |
| Longitud de contexto | 262.144 tokens (segun el ejemplo de llama.cpp con -c 262144) |
| Tipos de cuantizacion | GGUF: UD-IQ1_S hasta BF16 (Unsloth); GSQ-RCO mixta (ISTA-DASLab y ukisai-Swift) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Capas abliteradas | Capas 3-31 (0-indexadas) |
| Libreria | transformers |

## Arquitectura y entrenamiento
El modelo es una variante abliterada del Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y 3B activos. La abliteracion se aplica solo a las capas 3 a 31 (indexadas desde 0), modificando los pesos para reducir la probabilidad de respuestas de rechazo. El procedimiento se basa en remove-refusals-with-transformers, una implementacion de prueba de concepto que no usa TransformerLens.

No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. Los tags indican capacidades de razonamiento, efficient-thinking, token-efficient, post-training, agentic y terminal-bench, pero no se detallan los datos de entrenamiento. Las cuantizaciones mixtas GSQ-RCO provienen de ISTA-DASLab y ukisai-Swift, y los pesos abliterados de estas variantes derivan de los pesos de Unsloth.

## Capacidades
- Generacion de texto y razonamiento, con modo efficient-thinking y token-efficient segun los tags.
- Entrada multimodal image-text-to-text (pipeline declarado).
- Soporte de agentes y razonamiento multi-paso (tags agentic y terminal-bench).
- Posible soporte de tool calling o function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la informacion disponible.
- Comportamiento sin filtros de seguridad en las capas abliteradas, orientado a investigacion.

## Casos de uso
- Evaluacion de seguridad de modelos: comparar el comportamiento del modelo abliterado frente al Qwen4 original para medir la eficacia de tecnicas de alineacion.
- Investigacion en red-teaming: generar y analizar respuestas a prompts adversarios en entornos controlados.
- Ejecucion local de un MoE grande: desplegar el modelo con llama.cpp u Ollama en equipos con VRAM limitada gracias a las cuantizaciones IQ1_S a BF16 y 3B parametros activos.
- Pruebas de agentes y terminal: usar los tags agentic y terminal-bench para experimentar con flujos multi-paso en entornos de laboratorio.
- Prototipado multimodal: aprovechar el pipeline image-text-to-text para probar aplicaciones de vision y texto en fase de investigacion.
- Analisis de cuantizaciones: comparar variantes GSQ-RCO de ISTA-DASLab y ukisai-Swift con las de Unsloth aplicando el parche patch-unsloth.
- Generacion de texto sin restricciones en entornos aislados: casos internos donde se requiere contenido no filtrado y se asume la responsabilidad legal.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Los tags mencionan terminal-bench, pero no se incluyen cifras.

## Requisitos de hardware
- VRAM estimada: no disponible de forma exacta; con 35B totales y 3B activos, las variantes IQ1_S a Q4 requieren mucho menos que un modelo denso de 35B.
- GPU recomendadas: no se especifican en la model card.
- GPU de consumo: las cuantizaciones baja (IQ1_S, Q2, Q3) estan pensadas para ejecutarse en GPU de consumo, pero no hay cifras oficiales.
- Despliegue: llama.cpp, Ollama (huihui_ai/Qwen4-abliterated), y variantes compatibles con el pipeline transformers.
- Contexto: el ejemplo de llama.cpp usa -c 262144, lo que indica soporte de contexto largo si la memoria lo permite.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-GGUF | 35B totales / 3B activos (19,1B en metadatos) | 262.144 tokens | Apache 2.0 | GGUF en Hub, Ollama |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hub, transformers |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF en Hub |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | no disponible | GGUF en Hub |

## Limitaciones y advertencias
- La abliteracion de las capas 3-31 reduce los filtros de seguridad; el autor advierte de riesgo de contenido sensible o controvertido.
- No es apto para todas las audiencias ni para entornos publicos o aplicaciones de alta seguridad.
- El autor recomienda uso en investigacion, pruebas y entornos controlados, evitando produccion o aplicaciones comerciales publicas.
- No hay garantias de seguridad por defecto; huihui.ai no asume responsabilidad por las consecuencias del uso.
- El repositorio de 880,7 GB indica multiples variantes; descargar solo la cuantizacion necesaria.
- La abliteracion es una implementacion de prueba de concepto y puede degradar otras capacidades del modelo.
- Idiomas soportados no disponibles, lo que limita la planificacion de despliegues multilingues.
- Licencia Apache 2.0 permite uso comercial, pero el propio autor desaconseja produccion publica por los riesgos de contenido.

## Enlaces
- Hugging Face: https://huggingface.co/Benbarlow3/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio original huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- remove-refusals-with-transformers: https://github.com/Sumandora/remove-refusals-with-transformers
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Documentacion de Unsloth: https://unsloth.ai/docs/models/Qwen4-35B-A3B
- GGUF de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- GGUF de ukisai-Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Ollama: https://ollama.com/huihui_ai/Qwen4-abliterated
- llama.cpp: https://github.com/ggml-org/llama.cpp
