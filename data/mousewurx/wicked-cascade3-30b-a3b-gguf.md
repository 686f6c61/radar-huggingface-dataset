# MouseWurX/Wicked-Cascade3-30B-A3B-GGUF

## Resumen

Wicked-Cascade3-30B-A3B-GGUF es una compilacion de cuantizaciones GGUF del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, publicada por el usuario MouseWurX bajo el metodo propietario WickTrim. El modelo base es un transformer de mezcla de expertos (MoE) orientado a generacion de codigo y flujos agenticos, con 31.577.940.288 parametros totales en pesos y unos 3.000 millones activos por token segun la nomenclatura A3B. La relevancia de esta publicacion radica en que reduce el modelo a archivos de entre 14,3 GB y 22,6 GB, lo que permite ejecutarlo en tarjetas de 16 GB y superiores con llama.cpp, cuando el peso completo en safetensors requeriria mucha mas memoria.

La model card documenta una comparativa cuantitativa de fidelidad frente al modelo original, medida como la tasa de coincidencia en la siguiente palabra predicha en Wikipedia y en codigo. El archivo de 14,3 GB alcanza un 84,7% de coincidencia en Wikipedia y un 94,2% en codigo, frente al 69,1% y 87,2% respectivamente del equivalente estandar de llama.cpp. La cuantizacion emplea imatrix y precision mixta con bloques MXFP4 en combinacion con IQ4_NL, Q5_0 y otros formatos. La licencia es OpenMDW 1.1, del modelo base de NVIDIA, y el autor advierte explicitamente de que no es una publicacion oficial de NVIDIA ni cuenta con su aval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), familia Nemotron-H / Nemotron-Labs-Cascade-3 |
| Parametros totales | 31.577.940.288 |
| Parametros activos | 3.000 millones aproximadamente (designacion A3B); no disponible el desglose exacto |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 de precision mixta (14,3 / 15,2 / 16,0 / 17,0 / 18,0 GB), IQ4_NL (18,9 GB), Q5_0 (22,6 GB); usa imatrix |
| Idiomas soportados | no disponible (la model card no lista idiomas; el modelo base es multilingue segun NVIDIA, sin detalle en la informacion proporcionada) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | GGUF (llama.cpp) |

Especificaciones adicionales derivadas de la model card:

| Dato | Valor |
|---|---|
| Modelo base | nvidia/Nemotron-Labs-Cascade-3-30B-A3B |
| Relacion con el base | Cuantizado |
| Tamano total del repositorio | 151,9 GB |
| Descargas | 29.816 |
| Likes | 1 |
| Modalidad | Solo texto |
| Fecha de publicacion del archivo inicial | 21 de diciembre de 2026, 22:20 UTC |
| Fecha de publicacion de todos los tamanos | 23 de diciembre de 2026, 08:47 UTC |
| Fecha de anuncio del modelo original | 18 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo subyacente es Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, un transformer de mezcla de expertos con arquitectura Nemotron-H y diseno orientado a codificacion y comportamiento agentico. Los metadatos del Hub confirman un total de 31.577.940.288 parametros de pesos, lo que encaja con la convencion A3B de 3.000 millones de parametros activos por token. El modelo es de modalidad estrictamente textual: la model card lo etiqueta con la insignia "Text Only" y aclara que los archivos GGUF solo procesan texto.

No se ha publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO sobre este modelo concreto. Tampoco se detallan innovaciones de atencion o decodificacion especulativa en la model card de la cuantizacion. La contribucion tecnica original de esta publicacion es el metodo WickTrim: cuantizacion GGUF con imatrix y precision mixta MXFP4 que preserva la fidelidad de las predicciones del modelo original. La model card reporta una mejora relevante sobre llama.cpp estandar en tasa de coincidencia de siguiente palabra (84,7% frente a 69,1% en Wikipedia y 94,2% frente a 87,2% en codigo para el archivo de 14,3 GB).

## Capacidades

- Generacion de texto conversacional y no conversacional (pipeline text-generation).
- Generacion y asistencia de codigo, con enfasis en el uso agentico segun las etiquetas del modelo.
- Flujos agenticos y de razonamiento multi-paso (etiqueta agentic-coding).
- Soporte de tool calling: no disponible explicitamente en la informacion proporcionada.
- Capacitaciones multilingues: no disponible en detalle; las etiquetas de la ficha del Hub indican "Idiomas: no disponibles".
- Vision, audio y otras modalidades: no soportadas. La model card indica explicitamente que los archivos son solo de texto ("These files handle text only").
- Modo de pensamiento / thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en local: con 14,3 GB de archivo cabe en una GPU de 16 GB y permite autocompletado, generacion de funciones y refactorizacion en el flujo de trabajo de un desarrollador individual con llama.cpp u Ollama, sin depender de servicios en la nube.
- Automatizacion de tareas de codigo agentico en un entorno aislado: la etiqueta agentic-coding sugiere uso en bucles multi-paso de edicion y verificacion de codigo. Un 94,2% de coincidencia con el modelo completo en codigo reduce el riesgo de desviaciones frente a cuantizaciones estandar.
- Despliegue en estaciones de trabajo con una RTX 4090 o A6000: el archivo IQ4_NL (18,9 GB, 18,5 GB en tarjeta) o Q5_0 (22,6 GB, 22,2 GB en tarjeta) con un 91,9% y 92,5% de coincidencia en Wikipedia respectivamente ofrecen un equilibrio mayor de calidad que el archivo de 14,3 GB.
- Prototipado de agentes de codigo con presupuesto de memoria limitado: con `--cpu-moe` en llama.cpp los expertos se alojan en memoria RAM y solo la parte no experta (2,0 GB segun la model card) reside en la GPU, lo que permite ejecutar el modelo con tarjetas pequenas aceptando mayor latencia.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio publica tasas de coincidencia por archivo y metodologia, lo que lo convierte en un punto de referencia para estudios sobre imatrix y precision mixta en modelos MoE.
- Generacion de codigo en pipelines de CI locales: con un archivo de 18,9 GB y un 97,1% de coincidencia en codigo, se puede integrar el modelo en una tarea de revision estatica o generacion de tests sobre repositorios privados sin enviar codigo a terceros.
- Chat conversacional solo texto en entornos sin acceso a Internet: la licencia OpenMDW 1.1 permite uso restringido solo si se respetan sus terminos, y la ausencia de dependencias de red tras la descarga facilita despliegues internos.

## Benchmarks y rendimiento

Los datos disponibles en la model card son metricas de fidelidad de cuantizacion: porcentaje de veces que el archivo cuantizado elige la misma siguiente palabra que el modelo completo, medido sobre Wikipedia y sobre codigo.

| Archivo | Descarga | Memoria de GPU | Wikipedia (WickTrim) | Wikipedia (llama.cpp estandar) | Codigo (WickTrim) | Codigo (llama.cpp estandar) |
|---|---|---|---|---|---|---|
| 14.3GB-MXFP4 | 14,3 GB | 13,9 GB | 84,7% | 69,1% | 94,2% | 87,2% |
| 15.2GB-MXFP4 | 15,2 GB | 14,8 GB | 85,6% | no hay archivo | 94,5% | no hay archivo |
| 16.0GB-MXFP4 | 16,0 GB | 15,6 GB | 86,4% | no hay archivo | 94,8% | no hay archivo |
| 17.0GB-MXFP4 | 17,0 GB | 16,6 GB | 87,9% | no hay archivo | 95,5% | no hay archivo |
| 18.0GB-MXFP4 | 18,0 GB | 17,6 GB | 89,9% | 88,3% | 96,2% | 95,8% |
| 18.9GB-IQ4_NL | 18,9 GB | 18,5 GB | 91,9% | 91,3% | 97,1% | 97,0% |
| 22.6GB-Q5_0 | 22,6 GB | 22,2 GB | 92,5% | 92,5% | 97,4% | 97,3% |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para este modelo cuantizado ni para el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 13,9 GB (archivo de 14,3 GB) y 22,2 GB (archivo de 22,6 GB) con todos los expertos en GPU. La model card indica que la parte no experta ocupa 2,0 GB en GPU si los expertos se desplazan a memoria RAM mediante `--cpu-moe`.
- GPU recomendadas: RTX 4080/4090 de 16-24 GB para el archivo de 14,3 GB; RTX 3090/4090 de 24 GB o A5000/RTX 5090 para IQ4_NL y Q5_0; A100 40/80 GB o H100 para despliegues de mayor tolerancia con el archivo de mayor tamano y espacio libre para contexto.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) caben todos los archivos publicados; en tarjetas de 16 GB cabe el archivo de 14,3 GB con 13,9 GB de peso mas margen para el contexto; en tarjetas de 12 GB solo con `--cpu-moe`.
- Opciones de despliegue: llama.cpp, Ollama (si soporta su formato GGUF en la misma version), descarga directa desde el Hub; no se documentan soportes nativos de vLLM o TGI para este paquete GGUF.
- Latencia y throughput estimados: no disponibles. La model card advierte de que el modo `--cpu-moe` no ha sido cronometrado con todos los expertos en todos los modelos, por lo que se recomienda medir la latencia en el hardware concreto antes de produccion.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Formato | Licencia | Notas |
|---|---|---|---|---|
| Wicked-Cascade3-30B-A3B-GGUF (este) | 31,58 B / ~3 B | GGUF, 14,3-22,6 GB | OpenMDW 1.1 | Cuantizacion no oficial de NVIDIA; preserva 84,7-92,5% de coincidencia en Wikipedia |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 31,58 B / ~3 B | Safetensors | OpenMDW 1.1 | Modelo base oficial; requiere VRAM o almacenamiento mucho mayores |
| Cuantizaciones estandar gguf de llama.cpp del mismo modelo base | 31,58 B / ~3 B | GGUF | OpenMDW 1.1 (derivada) | En el archivo de 14,3 GB bajan a 69,1% Wikipedia y 87,2% codigo |
| Otros MoE de codigo de ~30B totales | no disponible | no disponible | no disponible | No se proporcionan modelos comparables en la informacion recibida |

## Limitaciones y advertencias

- Cuantizacion no oficial: la model card aclara que la version es de MouseWurX y que NVIDIA no la respalda ni la ha revisado.
- Perdida de fidelidad por cuantizacion: incluso el mejor archivo (Q5_0) solo reproduce el 92,5% de siguiente palabra en Wikipedia y el 97,4% en codigo; los archivos pequenos caen al 84,7% y 94,2%. Esta perdida puede afectar tareas de razonamiento estricto o formatos de salida muy estructurados.
- Modalidad solo texto: los archivos no procesan imagen, audio ni video.
- Idiomas no documentados en la ficha; el modelo base es presumiblemente multilingue pero no hay detalle en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje generativos; la propia cuantizacion introduce divergencias adicionales respecto a la distribucion original del modelo.
- Licencia: OpenMDW 1.1. Revisar los terminos antes de uso comercial y tener en cuenta que las cuantizaciones derivadas heredan restricciones del modelo base.
- Rendimiento medido en tasa de coincidencia, no en calidad de respuesta final: el 84,7% o 92,5% de coincidencia no garantiza equivalencia en tareas de generacion larga, ya que pequenas divergencias se acumulan sobre el contexto.
- `--cpu-moe`: la model card afirma que produce el 100% de coincidencia (los expertos se ejecutan sin cuantizar en CPU) pero no ha cronometrado el rendimiento en todos los expertos, por lo que la latencia real puede ser muy superior.
- No se han publicado datos de benchmarks de tareas (HumanEval, MMLU, GSM8K), por lo que la calidad absoluta del modelo no puede cuantificarse a partir de esta ficha.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/MouseWurX/Wicked-Cascade3-30B-A3B-GGUF
- Modelo base oficial: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Historial de cambios del modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B/commits/main
- Pagina de NVIDIA sobre Nemotron-Cascade-3: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Repositorio WickTrim en GitHub: https://github.com/MouseWurX/WickTrim
- Repositorio Lamplight en GitHub: https://github.com/MouseWurX/lamplight
- Repositorio Lightsmith en GitHub: https://github.com/MouseWurX/Lightsmith
- Informe tecnico de WickTrim (Space): https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Articulo de Lightwell (Space): https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Perfil del autor en Hugging Face: https://huggingface.co/MouseWurX
- Video explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Grafico de memoria por archivo: https://mousewurx-wicktrim-paper.static.hf.space/graphs/memory-cascade.svg
