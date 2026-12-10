# johnnyasantoss/qwen4-35b-a3b-uncensored-STQ-3bpw

## Resumen

El modelo identificado como `johnnyasantoss/qwen4-35b-a3b-uncensored-STQ-3bpw` es un checkpoint publicado en Hugging Face por el usuario johnnyasantoss. Por su nomenclatura, se trata presumiblemente de una variante del supuesto modelo Qwen4 con arquitectura de mezcla de expertos (MoE), 35 mil millones de parametros totales y aproximadamente 3 mil millones de parametros activos por token, afinada para eliminar restricciones de alineacion (uncensored) y cuantizada a 3 bits por peso mediante un esquema denominado STQ.

La model card publicada no contiene mas informacion que la declaracion de licencia Apache 2.0. No se documentan datos de entrenamiento, arquitectura detallada, idiomas soportados, proceso de cuantizacion ni resultados de evaluacion. El repositorio registra cero descargas y cero likes en el momento de la consulta, y las fechas de creacion y actualizacion son identicas (10 de diciembre de 2026), lo que sugiere una publicacion sin mantenimiento posterior.

La relevancia de esta ficha es limitada y fundamentalmente critica: se trata de un artefacto sin documentacion tecnica verificable, con un nombre que referencia un modelo base cuya existencia y caracteristicas no estan confirmadas en la informacion disponible. Cualquier evaluacion en produccion deberia tratarse con extrema cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la nomenclatura "a3b" sugiere mezcla de expertos con aproximadamente 3 mil millones de parametros activos, sin confirmar) |
| Parametros totales | 35 mil millones (inferido del identificador, no confirmado) |
| Parametros activos | aproximadamente 3 mil millones (inferido del identificador "a3b", no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits por peso (STQ), segun el identificador; no se detalla el esquema exacto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (la cuantizacion a 3 bpw sugiere formatos tipo GGUF, AWQ o similar, sin confirmar) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo. El identificador sugiere una estructura de mezcla de expertos con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, patron habitual en modelos MoE de eficiencia alta. El sufijo "uncensored" indica un proceso de afinamiento orientado a reducir los rechazos de contenido, presumiblemente mediante fine-tuning sobre datasets sin filtrado de seguridad, aunque no se documenta ni el dataset ni el metodo (SFT, DPO u otro).

La cuantizacion STQ a 3 bits por peso implica una compresion agresiva que reduce el peso en memoria a aproximadamente 13-14 GB para 35 mil millones de parametros, a costa de una perdida de calidad no cuantificada por el autor. No se publican detalles sobre el numero de tokens de entrenamiento, la composicion del corpus, el uso de RLHF ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento general: presumiblemente heredadas del modelo base, sin verificar.
- Generacion de codigo y matematicas: no confirmado.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Vision o audio: no disponible.
- Comportamiento "uncensored": el autor declara la eliminacion de restricciones de alineacion, sin especificar el alcance.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo puede emplearse como sujeto de estudio para medir como el fine-tuning sin filtrado afecta a la tasa de rechazos y a la calidad de las respuestas, comparandolo con el modelo base si estuviera disponible.
- Experimentacion con cuantizacion extrema: util para analizar la degradacion de calidad de un MoE de 35B cuantizado a 3 bits por peso en tareas de generacion libre, midiendo perplejidad y coherencia frente a versiones de mayor precision.
- Pruebas de despliegue en hardware limitado: con un peso estimado de 13-14 GB, podria caber en GPU de consumo de 16-24 GB, sirviendo para validar pipelines de inferencia con llama.cpp u Ollama en entornos de laboratorio.
- Generacion de texto creativo sin restricciones: para autores que buscan respuestas sin filtros de contenido en entornos controlados, asumiendo el riesgo de sesgos y contenido inapropiado.
- Evaluacion de robustez de filtros: integrable como generador adversarial en sistemas de moderacion para comprobar si los clasificadores detectan contenido no seguro.
- Docencia sobre riesgos de modelos no documentados: caso practico para ilustrar por que un checkpoint sin model card, sin benchmarks y con cero descargas no debe adoptarse en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 13-14 GB solo para los pesos a 3 bits por peso, mas overhead de contexto y cache KV (estimacion propia a partir del identificador, no confirmada por el autor).
- GPU recomendadas: no documentadas por el autor. Por tamano, una RTX 4090 (24 GB) o una RTX 4080 (16 GB) podrian alojar los pesos, con margen limitado en esta ultima.
- Cabe en GPU de consumo: probablemente si, en modelos con 16 GB o mas de VRAM, sujeto a verificacion.
- Opciones de despliegue: no especificadas. El formato de pesos no esta confirmado, por lo que no se puede garantizar compatibilidad con vLLM, llama.cpp, Ollama o TGI hasta inspeccionar los archivos del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables verificables, dado que el modelo base referenciado en el identificador no esta confirmado y el autor no publica puntos de comparacion.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no hay informacion sobre datos de entrenamiento, arquitectura, evaluacion ni limitaciones declaradas.
- El identificador referencia un supuesto "Qwen4" cuya existencia y caracteristicas no estan confirmadas en la informacion disponible; no debe asumirse que hereda las capacidades de la familia Qwen.
- La cuantizacion a 3 bits por peso puede degradar de forma significativa la coherencia, el razonamiento y la fidelidad factual, sin que el autor cuantifique la perdida.
- El etiquetado "uncensored" implica mayor riesgo de contenido toxico, sesgado o inapropiado, y menores salvaguardas frente a usos daninos.
- Riesgo elevado de alucinacion no medido.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.
- Licencia Apache 2.0 declarada, lo que permitiria uso comercial segun los terminos, pero sin garantias tecnicas ni soporte del autor.
- No apto para produccion sin una evaluacion independiente exhaustiva de calidad, seguridad y comportamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/johnnyasantoss/qwen4-35b-a3b-uncensored-STQ-3bpw
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
