# master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF

## Resumen

Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF es una distribucion de pesos en formato GGUF del modelo Jumping-Omni-Gemma-4-26B-A4B-Uncensored, publicado por el usuario master-is-six. Se trata de una variante afinada (post-trained) y sin censura del modelo Gemma 4 26B-A4B, una arquitectura de mezcla de expertos (MoE) con 25.233.142.046 parametros totales y aproximadamente 4.000 millones de parametros activos por token. El repositorio incluye ademas un proyector multimodal (mmproj) que habilita la entrada de imagenes junto con texto, de ahi su pipeline image-text-to-text.

El interes de esta publicacion reside en que ofrece una linea de cuantizaciones calibradas con matriz de importancia (imatrix) pensadas para hardware de consumo, desde IQ3_M (11,54 GiB) hasta Q8_0 (25,02 GiB). El autor declara en la model card resultados de 96,3% en HumanEval Base, 80,0% en Tool-Call JSON y 0 de 12 negativas en pruebas de rechazo, ademas de ausencia de "AI-slop". Estos datos proceden exclusivamente de la model card y no se han verificado de forma independiente.

La licencia declarada es Apache 2.0, lo que facilita su uso comercial, aunque conviene senalar que el modelo base es a su vez un derivado de Gemma 4 y las condiciones finales pueden estar sujetas a las restricciones del modelo originario. El repositorio tiene 113 GB de tamano total y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Gemma 4 26B-A4B |
| Parametros totales | 25.233.142.046 |
| Parametros activos | ~4.000 millones (segun denominacion A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector multimodal en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero mmproj separado para vision) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de mezcla de expertos de Gemma 4 26B-A4B, con 25.233 millones de parametros totales y en torno a 4.000 millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. La publicacion es una cuantizacion del checkpoint Jumping-Omni-Gemma-4-26B-A4B-Uncensored, que a su vez es un ajuste posterior (post-trained) del modelo Gemma 4 base. El autor no detalla en la model card el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal de esta distribucion es el uso de una matriz de importancia (imatrix) para calibrar las cuantizaciones de baja precision, lo que busca preservar la calidad en niveles como IQ3_M e IQ4_XS. Se incluye un proyector multimodal F16 (1,11 GiB) que permite el procesamiento conjunto de imagen y texto, coherente con el pipeline image-text-to-text. No se dispone de informacion sobre innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y resolucion de problemas, con un resultado declarado de 96,3% en HumanEval Base.
- Generacion de codigo y soporte de tool calling, con 80,0% en Tool-Call JSON segun el autor.
- Procesamiento de imagenes junto con texto gracias al proyector mmproj incluido.
- Comportamiento sin censura: la model card indica 0 de 12 negativas en pruebas de rechazo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan modos de razonamiento extendido (thinking mode) ni capacidades de audio.

## Casos de uso

- Asistencia conversacional sin filtros editoriales: el ajuste uncensored permite respuestas directas en dominios donde los modelos alineados suelen rechazar, util para investigacion en seguridad y evaluacion de sesgos.
- Generacion de codigo en local: con 96,3% declarado en HumanEval Base y soporte de tool calling, puede integrarse en entornos de desarrollo sin conexion sobre GPU de consumo con cuantizacion IQ4_XS.
- Automatizacion de llamadas a herramientas: el 80,0% en Tool-Call JSON indica que el modelo puede emitir JSON estructurado para orquestar APIs en pipelines de agentes.
- Analisis de documentos con imagenes: el proyector multimodal permite extraer informacion de capturas, diagramas o formularios combinando vision y texto.
- Despliegue en estaciones de trabajo con 16 GB de VRAM: la cuantizacion Q4_K_M (15,64 GiB) cabe en GPUs consumer de gama alta y permite inferencia local de un MoE de 26B.
- Prototipado de agentes multi-paso: la ventana de contexto no esta documentada, pero el formato GGUF es compatible con llama.cpp y Ollama para pruebas rapidas de razonamiento encadenado.
- Investigacion sobre alineacion y refusal: la ausencia declarada de negativas facilita estudiar el comportamiento del modelo en prompts sensibles.

## Benchmarks y rendimiento

Los unicos datos disponibles proceden de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | Resultado declarado |
|---|---|
| HumanEval Base | 96,3% |
| Tool-Call JSON | 80,0% |
| Pruebas de rechazo (refusal) | 0/12 |
| AI-slop | 0 |

No se han publicado resultados de MMLU, GSM8K ni otras metricas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12-13 GB con IQ4_XS, 15-16 GB con Q4_K_M, 18 GB con Q5_K_M, 21 GB con Q6_K y 25 GB con Q8_0, mas ~1,1 GB del proyector multimodal si se usa vision.
- GPU recomendadas: RTX 4090 (24 GB) para Q5_K_M y Q6_K; RTX 4080 o 4070 Ti Super (16 GB) para Q4_K_M; A100 o H100 para Q8_0 y despliegues de mayor concurrencia.
- Cabe en GPU consumer: si, en modelos con 16 GB o mas de VRAM usando IQ4_XS o Q4_K_M; IQ3_M (11,54 GiB) permite tarjetas de 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros motores compatibles con GGUF; el pipeline image-text-to-text requiere cargar el fichero mmproj junto al modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF | 25,2B totales / ~4B activos | no disponible | Apache 2.0 | GGUF |
| Gemma 4 26B-A4B (base) | 25,2B totales / ~4B activos | no disponible | Gemma Terms | safetensors |
| Modelos MoE consumer comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros para establecer una comparacion cuantitativa fiable con alternativas.

## Limitaciones y advertencias

- El ajuste uncensored elimina los mecanismos de rechazo, lo que puede producir contenido inapropiado, ofensivo o peligroso sin advertencia.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de veracidad.
- La longitud de contexto no esta especificada, lo que impide planificar cargas de trabajo con ventanas largas.
- No se detallan los idiomas soportados; el rendimiento fuera del ingles es incierto.
- Aunque la licencia declarada es Apache 2.0, el modelo deriva de Gemma 4 y las condiciones del modelo originario pueden imponer restricciones adicionales al uso comercial.
- Los benchmarks declarados proceden del autor y no han sido verificados de forma independiente.
- El repositorio no registra descargas ni validacion de la comunidad, lo que aumenta el riesgo de defectos en las cuantizaciones no detectados.
- El uso del modo vision requiere cargar el fichero mmproj adicional y un motor compatible con el pipeline image-text-to-text.

## Enlaces

- Repositorio GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored
