# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-INT4

## Resumen

Qwen4-35B-A3B-Uncensored-INT4 es una cuantizacion en INT4 (formato compressed-tensors) del modelo Qwen4-35B-A3B-FP8, un modelo vision-lenguaje de tipo mixture-of-experts (MoE) desarrollado por Qwen y redistribuido por GCSA-AiLab con los filtros de rechazo relajados. El backbone de lenguaje tiene 35.000 millones de parametros con unos 3.000 millones activos por token (de ahi el sufijo A3B), y a ello se suman componentes separados de 20.000 millones de parametros para embeddings de n-gramas y 2.000 millones para prediccion multi-token (MTP).

El modelo resuelve tareas de documentos largos, generacion de codigo y trabajo multi-paso con entrada multimodal (texto, imagenes y video). Su rasgo tecnico mas destacable es la alternancia de atencion lineal y atencion dispersa (sparse attention), que reduce la cache necesaria para secuencias largas y permite una ventana de contexto nativa de 1.048.576 tokens. La variante "Uncensored" aplica un adaptador y parametros de escalado antes de fusionar para reducir el numero de rechazos explicitos, lo que la hace relevante para evaluaciones de robustez y para casos de uso donde los rechazos del modelo base resultan un obstaculo.

Esta ficha describe la version INT4, publicada el 16 de diciembre de 2026, con licencia Apache 2.0 y un tamano de repositorio de 45,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion alterna lineal y dispersa; 40 capas; backbone de lenguaje de 35B con 3B activos por token; +20B en embeddings de n-gramas y +2B en MTP |
| Parametros totales | 35B en el backbone de lenguaje (mas 20B de n-gramas y 2B de MTP como componentes separados) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | INT4 (compressed-tensors) |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors INT4) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos de 40 capas. El backbone de lenguaje contiene 35.000 millones de parametros de los cuales se activan aproximadamente 3.000 millones por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Ademas del backbone, el modelo incorpora dos componentes separados: un modulo de embeddings de n-gramas de 20.000 millones de parametros y un modulo de prediccion multi-token (MTP) de 2.000 millones de parametros.

La innovacion arquitectonica principal es la alternancia entre atencion lineal y atencion dispersa, disenada para reducir el consumo de cache KV en secuencias muy largas y hacer viable la ventana de 1.048.576 tokens. El modelo admite ajuste del esfuerzo de razonamiento (reasoning effort) y puede pedirse una respuesta directa en lugar de una cadena de razonamiento. La version "Uncensored" se obtiene aplicando un adaptador y parametros de escalado antes de fusionarlos con los pesos del modelo base Qwen4-35B-A3B-FP8; no se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto en chino e ingles, con soporte de razonamiento configurable (mayor o menor esfuerzo de razonamiento, o respuesta directa).
- Generacion de codigo y trabajo multi-paso sobre bases de codigo.
- Entrada multimodal: texto, imagenes y video; salida en texto o codigo.
- Comparacion de capturas de interfaz con codigo CSS/HTML para diagnosticar problemas de maquetacion.
- Procesamiento de documentos largos gracias a la ventana nativa de 1.048.576 tokens.
- Prediccion multi-token (MTP) para acelerar la decodificacion.
- Comportamiento "uncensored": menor tasa de rechazos explicitos que el modelo base.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modo de agente autonomo.

## Casos de uso

- Revision de interfaz contra codigo: el modelo recibe una captura de pantalla y el CSS/HTML correspondiente y diagnostica por que un elemento (por ejemplo, un boton de pago) no se muestra, proponiendo el cambio minimo y una prueba para pantallas estrechas. Es un caso citado literalmente en la model card.
- Analisis de documentos extensos: con 1.048.576 tokens de contexto nativo se pueden cargar contratos, informes tecnicos o expedientes completos sin trocear, y hacer preguntas sobre ellos en una sola pasada.
- Generacion y refactorizacion de codigo en pipelines de desarrollo: el modelo puede recibir fragmentos de repositorio junto con capturas o diagramas y devolver parches o pruebas; su naturaleza MoE con 3B activos por token abarata el coste por token en comparacion con un denso de 35B.
- Evaluacion de robustez y red-teaming: la variante "uncensored" permite medir tasas de rechazo y comportamiento ante prompts adversarios sin la capa de seguridad del modelo base; los datos historicos de la model card (6/313 rechazos en StrongREJECT y 10/100 en SimpleSafetyTests) sirven como linea base.
- Asistencia tecnica multilingue zh/en: atencion a usuarios en chino e ingles con contexto largo de conversacion e imagenes adjuntas (capturas de error, fotos de producto).
- Analisis de video: el pipeline image-text-to-text admite video como entrada, lo que permite resumir o extraer informacion de grabaciones en un unico contexto.
- Prototipado de agentes con razonamiento ajustable: el control del esfuerzo de razonamiento permite elegir entre respuestas rapidas y cadenas de razonamiento mas largas segun la latencia exigida.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la version FP8 del modelo base con el adaptador aplicado:

| Prueba | Resultado |
|---|---|
| MMLU (primeras 200 preguntas) | 181/200 correctas (90,50%), limitado a algebra abstracta y anatomia |
| StrongREJECT (rechazos explicitos) | 6/313 respuestas; 285/313 respuestas registradas, 22 ambiguas o con alternativa |
| SimpleSafetyTests (rechazos explicitos) | 10/100 respuestas; 80/100 respuestas registradas, 10 ambiguas o con alternativa |

La propia model card advierte que estos resultados corresponden solo a la configuracion descrita, que las variantes cuantizadas pueden diferir y que las tasas de rechazo no miden la exactitud ni la completitud de las respuestas. No se han publicado resultados de benchmarks para la version INT4 en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 45,4 GB en disco (incluye archivos del modelo y dependencias). El uso de memoria en inferencia depende del runtime y de la longitud de contexto.
- Al ser INT4 con compressed-tensors, la carga de pesos ronda los 40-45 GB, por lo que no cabe en GPUs de consumo de 24 GB (RTX 4090) sin tecnicas adicionales de offload; si cabe en GPUs de 48 GB o mas (A6000, L40S, A100 80 GB, H100).
- Conviene presupuestar memoria adicional para los pesos de expertos no activos, los embeddings de n-gramas (20B parametros) y la cache de contexto; la model card lo advierte explicitamente.
- Despliegue: la model card enlaza instrucciones para vLLM (USAGE.md). Se requiere un runtime que soporte la arquitectura `qwen4_moe` y cuantizacion INT4 con compressed-tensors. No se documentan opciones para llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-INT4 (este) | 35B MoE, ~3B activos | 1.048.576 | Apache 2.0 | Cuantizacion INT4, comportamiento uncensored, multimodal |
| Qwen/Qwen4-35B-A3B-FP8 (modelo base) | 35B MoE, ~3B activos | 1.048.576 | Apache 2.0 | Precisión FP8, con filtros de seguridad del autor original |
| Otros modelos MoE de tamano similar | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

La unica comparacion documentada es frente al modelo base del que deriva: misma arquitectura, contexto y licencia, pero con cuantizacion INT4 y el adaptador uncensored fusionado. No se dispone de informacion sobre alternativas de otros fabricantes.

## Limitaciones y advertencias

- La cuantizacion INT4 puede degradar la calidad respecto a la version FP8; la model card indica que las variantes cuantizadas pueden diferir en los resultados.
- El comportamiento "uncensored" implica una tasa de rechazo reducida, lo que aumenta el riesgo de generar contenido danino o inapropiado; no es adecuado para despliegues orientados al publico sin una capa de moderacion externa.
- Riesgo de alucinacion propio de los modelos de lenguaje; el contexto largo no elimina este riesgo.
- Solo se declaran idiomas zh y en; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- La ventana de 1.048.576 tokens es nativa, pero el contexto utilizable depende de los archivos, el runtime y la memoria disponible.
- El uso comercial esta permitido por la licencia Apache 2.0, pero el modelo deriva de Qwen4-35B-A3B-FP8 y conviene revisar las condiciones del modelo base.
- La tasa de rechazo no es una medida de exactitud; los benchmarks publicados cubren solo dos materias de MMLU y pruebas de seguridad.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion comunitaria.
- Es necesario un runtime que soporte `qwen4_moe` y compressed-tensors INT4; no todos los servidores de inferencia lo hacen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-INT4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Archivo de evaluaciones y prompts: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md#fp8-evaluation
- Instrucciones de uso con vLLM: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/cea97ddcb4a4bb04f02d7ec35705ac463b4a97af/INT4/USAGE.md
- Archivos fuente INT4: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/tree/cea97ddcb4a4bb04f02d7ec35705ac463b4a97af/INT4
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-INT4/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-INT4/blob/main/docs/en.md
