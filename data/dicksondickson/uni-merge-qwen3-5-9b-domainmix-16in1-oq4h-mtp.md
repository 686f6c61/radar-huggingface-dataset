# dicksondickson/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-oQ4h-mtp

## Resumen

Uni-Merge-Qwen3.5-9B-DomainMix-16in1-oQ4h-mtp es una cuantizacion de 4 bits del modelo inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1, publicado por el usuario dicksondickson. El checkpoint original es un merge de dominios de 16 modelos (segun indica el nombre 16in1) construido sobre la arquitectura Qwen3.5 de 9.000 millones de parametros aproximadamente, y esta version cuantizada esta pensada para ejecutarse en Apple Silicon mediante la libreria oMLX.

La relevancia de esta ficha radica en que es una adaptacion practica para hardware de consumo de Apple: la cuantizacion se ha realizado con oMLX 0.8.9 activando imatrix, y los tensores considerados importantes se mantienen en bf16 para evitar perdida de precision en los componentes criticos. El resultado ocupa 6,5 GB en el repositorio y se distribuye en formato MLX con pesos safetensors.

Al publicarse bajo licencia MIT, el checkpoint puede reutilizarse comercialmente, aunque hereda las limitaciones y sesgos del modelo base y de los 16 modelos fusionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia Qwen3.5 (transformer denso); no se detalla la variante exacta en la informacion disponible |
| Parametros totales | alrededor de 9.000 millones segun el nombre del modelo; el recuento no esta verificado |
| Parametros activos | no aplica (modelo denso, no MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (oQh / oQ4h) con imatrix; tensores importantes en bf16 |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), bf16 en tensores selectos |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1, que a su vez parte de la arquitectura Qwen3.5. Por el sufijo del nombre, el modelo base es un merge de 16 adaptaciones o modelos especializados en dominios distintos, combinando sus capacidades en un unico checkpoint de aproximadamente 9.000 millones de parametros. No se especifica si la fusion se hizo mediante tecnicas como model soup, TIES, DARE o similares, ni se documenta el regimen de entrenamiento del modelo base (tokens, composicion del dataset, RLHF o DPO).

La innovacion tecnica documentada de esta version es la cuantizacion con oMLX 0.8.9 usando imatrix: se calibran las escalas de cuantizacion para preservar los tensores mas sensibles en bf16 y reducir el error de cuantizacion en 4 bits. El sufijo "mtp" sugiere soporte de multi-token prediction, aunque no se aporta documentacion adicional que lo confirme.

## Capacidades

- Generacion de texto en ingles y probablemente multilingue, dado el origen Qwen, aunque los idiomas no estan documentados.
- Razonamiento y resolucion de tareas generales gracias a la naturaleza densa del modelo y al merge de dominios.
- Generacion y edicion de codigo (capacidad habitual en Qwen3.5; no confirmada por benchmarks de esta version cuantizada).
- Posible soporte de tool calling y function calling heredado del modelo base, no verificado en la informacion disponible.
- Capacidad de seguir instrucciones y conversaciones multi-turno, condicionada a la longitud de contexto no documentada.
- Multi-token prediction potencial segun el sufijo "mtp" del identificador.
- Optimizacion especifica para Apple Silicon: se ejecuta via oMLX en chips M3 o superiores gracias al mantenimiento de bf16 en tensores importantes.

## Casos de uso

- Asistente personal en Mac con Apple Silicon: el modelo puede ejecutarse en local mediante oMLX, lo que permite un asistente privado sin dependencia de la nube para tareas de redaccion, resumen y preguntas frecuentes.
- Prototipado de aplicaciones de lenguaje en escritorio: al estar en 4 bits y ocupar 6,5 GB, cabe en un MacBook con 16 GB de memoria unificada, ideal para desarrolladores que prueban prompts y flujos sin GPU dedicada.
- Investigacion sobre cuantizacion con imatrix: servir como referencia reproducible para comparar el impacto de mantener tensores en bf16 frente a cuantizaciones uniformes de 4 bits.
- Generacion de codigo en entornos de desarrollo de Apple: integracion en asistentes de IDE en macOS para autocompletar y refactorizar sin enviar codigo a terceros.
- Experimentacion con merges multi-dominio: evaluar como se comporta un 16-in-1 en tareas diversas (resumen, traduccion, codigo, matematica) y si el merge conserva capacidades del modelo original.
- Despliegue de chat offline en equipos Apple: uso en escenarios con requisitos de privacidad como procesamiento de documentos internos, siempre que se validen las capacidades reales del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 6,5 GB, lo que da una estimacion practica de la memoria necesaria para cargar los pesos en 4 bits.
- VRAM/memoria unificada estimada: entre 7 y 9 GB para inferencia con overhead de contexto, segun la cuantizacion.
- GPU recomendadas: Apple M3 o superiores (requisito explicito del autor por el uso de bf16 en tensores importantes); GPUs NVIDIA no son el objetivo principal de este checkpoint MLX.
- Compatibilidad con GPU de consumo: si cabe en MacBook con 16 GB de memoria unificada; en NVIDIA seria necesario convertir el formato, lo que no esta documentado.
- Opciones de despliegue: oMLX (https://github.com/jundot/omlx); otros frameworks MLX no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| Uni-Merge-Qwen3.5-9B-DomainMix-16in1-oQ4h-mtp | ~9.000 M (4 bits) | no disponible | MIT | Apple Silicon (oMLX) |
| inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 (base) | ~9.000 M | no disponible | no disponible en esta ficha | GPU/CPU generica |
| Qwen3.5 de 9B en formato GGUF (4 bits) | ~9.000 M | no disponible | variable segun el Qwen original | NVIDIA/CPU via llama.cpp |

La comparativa se limita al modelo base del que deriva y a un hipotetico equivalente de Qwen3.5 en GGUF, dado que no hay datos verificados de terceros en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce degradacion frente al modelo original, especialmente en tareas de razonamiento matematico y codigo complejo; no hay benchmarks que cuantifiquen esa perdida.
- El modelo base es un merge de 16 dominios sin documentacion del proceso de fusion: puede contener interferencias entre modelos, colapso de capacidades o sesgos sumados.
- No se documentan los idiomas soportados ni la longitud de contexto, por lo que no se puede garantizar su rendimiento en castellano ni en conversaciones largas.
- Riesgo de alucinacion habitual en modelos de 9B sin verificacion de datos; usar con validacion humana en contextos criticos.
- La licencia MIT se aplica a este checkpoint, pero conviene revisar la licencia de inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 y de los modelos Qwen3.5 subyacentes, que pueden imponer condiciones adicionales.
- Requiere chip Apple M3 o superior por el bf16 en tensores sensibles; no esta garantizado su funcionamiento en M1/M2 ni en entornos no MLX.
- Sin pipeline definido ni data de origen en la model card: la reproducibilidad de los resultados depende de que el autor documente la configuracion de oMLX.
- Modelo con 0 descargas y 1 like en el momento de la consulta: no hay validacion comunitaria ni feedback de uso.

## Enlaces

- Hugging Face: https://huggingface.co/dicksondickson/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-oQ4h-mtp
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- oMLX (repositorio): https://github.com/jundot/omlx
