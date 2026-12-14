# mradermacher/Qwen4-35B-A3B-Rogue-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-Rogue-Abliterated-GGUF es una cuantizacion estatica en formato GGUF del modelo italianconcerto/Qwen4-35B-A3B-Rogue-Abliterated, un derivado "abliterated" (sin censura, con las capas de rechazo neutralizadas) de un modelo de la familia Qwen4 con arquitectura MoE. El autor de la cuantizacion es mradermacher, un conocido generador de cuantizaciones GGUF del ecosistema Hugging Face. El modelo base es de italianconcerto, un tercero que no es el desarrollador original de Qwen4.

El nombre indica 35B parametros totales con 3B parametros activos por token (denominacion A3B), aunque los metadatos del Hub reportan 56.376.690.560 parametros de pesos completos, lo que sugiere que el total real de parametros del modelo base es superior al que indica el nombre comercial. Esta discrepancia es relevante y debe tenerse en cuenta al planificar el despliegue. El modelo incorpora un componente multimodal (archivos mmproj en el repo), lo que apunta a capacidades de vision.

La relevancia de esta ficha radica en que se trata de un modelo derivado, sin benchmarks publicados y con cero descargas en el momento de la consulta, por lo que su evaluacion practica depende enteramente de las pruebas que haga el usuario. La licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion tecnica del modelo base limita la confianza en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; multimodal (mmproj disponible) |
| Parametros totales | 56.376.690.560 segun metadatos del Hub (nombre comercial: 35B) |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); versiones imatrix en repo separado i1-GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Por la nomenclatura (Qwen4-35B-A3B) se trata de un transformer con mezcla de expertos (MoE) en el que solo se activan aproximadamente 3.000 millones de parametros por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano total. El repositorio incluye archivos mmproj, lo que confirma que el modelo base incorpora un codificador multimodal para entrada de imagenes.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. El calificativo "abliterated" indica que el modelo base ha sido modificado para eliminar el comportamiento de rechazo (refusal) mediante tecnicas de ablacion de direcciones en el espacio de activaciones, practica habitual en la comunidad para producir variantes sin censura. Esta modificacion no viene acompanada de documentacion sobre el metodo exacto ni sobre el impacto en capacidades. La cuantizacion es de tipo estatico (quantize_version 2, output_tensor_quantised 1, convert_type hf).

## Capacidades

- Generacion de texto conversacional en ingles, con etiqueta conversational en el Hub.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4, no verificadas en esta variante.
- Procesamiento multimodal: el repo incluye archivos mmproj (Q8_0 y f16) que permiten entrada de imagenes en llama.cpp.
- Comportamiento sin censura: el proceso de abliteration elimina los rechazos, lo que permite generar contenido que el modelo original bloquearia.
- Tool calling y function calling: no disponible confirmacion para esta variante.
- Soporte de agentes y razonamiento multi-paso: no disponible confirmacion.
- Capacidades multilingues: limitadas al ingles segun los metadatos del Hub.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la ablacion de direcciones de rechazo afecta al comportamiento, comparando respuestas frente al modelo base original en tareas de evaluacion de robustez.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, donde los filtros del modelo original resultarian un obstaculo.
- Procesamiento de documentos con imagenes en local: gracias a los archivos mmproj y al formato GGUF, se puede desplegar en llama.cpp para extraer informacion de capturas, formularios o diagramas sin conexion a servicios en la nube.
- Red teaming y pruebas de robustez: uso controlado para generar prompts adversarios y evaluar la resistencia de sistemas de moderacion propios.
- Analisis de sesgos en modelos abliterated: comparacion de respuestas entre el modelo original y esta variante para cuantificar el desplazamiento en opinion y tono.
- Despliegue en hardware de consumo: con cuantizaciones Q4_K_M (36,7 GB) o Q3_K_M (29,6 GB) se puede ejecutar en estaciones con 48 GB de VRAM o en configuraciones multi-GPU, manteniendo el coste de inferencia bajo gracias a los 3B parametros activos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo GGUF mas el overhead de contexto. Q2_K ronda 26 GB, Q4_K_M 37 GB, Q8_0 60 GB.
- GPU recomendadas: A100 80 GB o H100 para las cuantizaciones altas (Q6_K, Q8_0); RTX 6000 Ada o dos RTX 4090 para Q4_K_M; configuraciones multi-GPU para cuantizaciones superiores.
- Cabe en GPU de consumo: Q2_K y Q3_K_S podrian caber en una RTX 4090 de 24 GB solo con offloading parcial a CPU; el resto requiere 32 GB o mas de VRAM o reparto entre GPU y RAM del sistema.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los archivos mmproj requieren llama.cpp con soporte multimodal. Para el modelo sin cuantizar, vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput: no disponible. Con 3B parametros activos se espera un throughput alto por token generado, pero la ausencia de mediciones publicadas impide dar cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Rogue-Abliterated-GGUF (este) | 56,4B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Variante abliterated, multimodal, sin benchmarks |
| italianconcerto/Qwen4-35B-A3B-Rogue-Abliterated | 56,4B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar del que deriva este |
| Familia Qwen4 original (modelo denso/MoE de referencia) | no disponible | no disponible | Apache 2.0 (habitual en Qwen) | safetensors, GGUF | Modelo original con alineacion de seguridad intacta; no disponible en la informacion proporcionada |

La comparativa con alternativas de la misma categoria no puede completarse con datos verificables a partir de la informacion disponible.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de los mecanismos de rechazo puede producir contenido ofensivo, ilegal o danino sin aviso. No es apto para aplicaciones de cara al publico sin moderacion adicional.
- Sin benchmarks publicados: no hay evidencia medida de que las capacidades del modelo base se conserven tras la ablacion; el proceso puede degradar el razonamiento y la coherencia.
- Discrepancia de parametros: el nombre indica 35B pero los metadatos reportan 56,4B totales, lo que complica la planificacion de memoria y el calculo de costes.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta verificado.
- Longitud de contexto desconocida: no se puede garantizar el comportamiento en conversaciones largas ni en tareas de retrieval con contexto extenso.
- Modelo derivado de terceros: el autor de la cuantizacion no es el desarrollador original; no hay garantias de soporte, actualizaciones ni correccion de errores.
- Riesgo de alucinacion: inherente a los modelos de lenguaje y potencialmente agravado por la falta de alineacion tras la ablacion.
- Cero descargas y cero likes en el momento de la consulta: no existe validacion de la comunidad sobre la calidad de esta cuantizacion concreta.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el usuario asume la responsabilidad legal sobre el contenido generado sin filtros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Rogue-Abliterated-GGUF
- Modelo base: https://huggingface.co/italianconcerto/Qwen4-35B-A3B-Rogue-Abliterated
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Rogue-Abliterated-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Rogue-Abliterated-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por tipo de cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
