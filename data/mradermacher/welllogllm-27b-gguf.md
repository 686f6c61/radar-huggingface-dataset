# mradermacher/WellLogLLM-27B-GGUF

## Resumen

WellLogLLM-27B-GGUF es la version cuantizada en formato GGUF del modelo WellLogLLM-27B, desarrollado originalmente por el usuario sambal y cuantizado por mradermacher. Se trata de un modelo de lenguaje de 27.000 millones de parametros (26.895.998.464 exactamente) orientado al dominio de la petrofisica y la interpretacion de registros de pozo (well logs), segun indican las etiquetas de la model card. La arquitectura subyacente se asocia a Qwen 3.5, segun la etiqueta "qwen3.5" presente en los metadatos.

El modelo ha sido entrenado o ajustado mediante GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo, segun la etiqueta "grpo". Esta especializacion lo hace relevante para tareas de analisis tecnico en el sector de petroleo y gas, donde la interpretacion automatica de registros de pozo es una necesidad recurrente. La cuantizacion GGUF facilita su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

La licencia es CC-BY-4.0, lo que permite uso comercial con atribucion. El repositorio ocupa 189,8 GB e incluye multiples niveles de cuantizacion, desde Q2_K hasta Q8_0, ademas de ficheros mmproj para funcionalidad multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (asociada a Qwen 3.5 segun etiquetas; detalles no disponibles) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (cuantizado desde safetensors del modelo base) |

## Arquitectura y entrenamiento

La arquitectura del modelo base corresponde a un transformer de ~27B de parametros, con la etiqueta "qwen3.5" que sugiere que deriva de la familia Qwen 3.5. La model card no proporciona detalles sobre el numero de capas, dimensiones de atencion, mecanismos de atencion (estandar o lineal) ni si emplea arquitecturas hibridas o MoE. Tampoco se especifica el numero de tokens de entrenamiento ni la composicion del dataset.

El dato tecnico mas destacable es el uso de GRPO (Group Relative Policy Optimization) como metodo de entrenamiento o ajuste, segun la etiqueta "grpo". GRPO es una tecnica de aprendizaje por refuerzo que compara respuestas dentro de un grupo para optimizar la politica, frecuentemente empleada en el ajuste de modelos de razonamiento. La especializacion en petrofisica y well logs sugiere un ajuste fino sobre datos del dominio, aunque no se detalla el proceso. Los ficheros mmproj indican capacidad multimodal, probablemente vision, aunque no se especifica que tipo de entrada multimodal soporta.

## Capacidades

- Generacion de texto en ingles orientada a dominio tecnico (petrofisica, interpretacion de registros de pozo).
- Razonamiento especializado en el dominio de well logs y petrofisica, segun las etiquetas del modelo.
- Capacidad multimodal: el repositorio incluye ficheros mmproj-Q8_0 y mmproj-f16, lo que indica soporte para entrada multimodal (tipo no especificado, probablemente vision).
- Ajuste mediante GRPO, lo que sugiere capacidad de razonamiento estructurado o multi-paso, aunque no se detalla.
- Conversacional (etiqueta "conversational" en los metadatos del Hub).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingues: solo ingles segun los metadatos.

## Casos de uso

- Interpretacion automatizada de registros de pozo: el modelo puede analizar descripciones textuales de registros (gamma ray, resistividad, densidad, porosidad) y generar interpretaciones petrofisicas, aprovechando su ajuste especifico en el dominio.
- Asistencia en analisis de formaciones: dado un conjunto de datos de registro, el modelo puede ayudar a identificar litologias, zonas de interes y posibles hidrocarburos, reduciendo el tiempo de analisis manual.
- Documentacion tecnica de pozos: generacion de informes tecnicos en ingles a partir de datos de registro, con terminologia petrofisica correcta gracias al ajuste de dominio.
- Formacion y soporte a ingenieros: respuesta a preguntas tecnicas sobre petrofisica y well logs en un contexto conversacional, util como asistente interno.
- Analisis multimodal de imagenes de registros: los ficheros mmproj permiten procesar imagenes (posiblemente graficos de registros) junto con texto, facilitando la interpretacion de datos visuales.
- Integracion en pipelines de analisis de datos de pozos: el formato GGUF permite desplegarlo con llama.cpp en infraestructura local, integrándolo en flujos de procesamiento de datos de campo.
- Clasificacion y etiquetado de intervalos: el modelo puede generar etiquetas descriptivas de intervalos de registro para alimentar bases de datos geologicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, solo pesos):
  - Q2_K (11,2 GB): ~12-14 GB de VRAM.
  - Q3_K_S (12,2 GB) / Q3_K_M (13,6 GB) / Q3_K_L (14,9 GB): ~14-17 GB.
  - IQ4_XS (15,6 GB) / Q4_K_S (15,7 GB) / Q4_K_M (16,9 GB): ~16-19 GB.
  - Q5_K_S (18,8 GB) / Q5_K_M (19,5 GB): ~19-22 GB.
  - Q6_K (22,2 GB): ~22-25 GB.
  - Q8_0 (28,7 GB): ~29-32 GB.
  - Anadir ~0,7-1,0 GB si se usa el fichero mmproj multimodal.
- GPU recomendadas: para Q8_0, A100 40GB, H100, o RTX 4090 24GB no alcanza para Q8_0 pero si para Q4_K_M/Q5_K_M con offloading parcial. Para cuantizaciones Q4_K_M (16,9 GB), una RTX 4090 24GB o RTX 3090 24GB es suficiente.
- Cabe en consumer GPU: si, en RTX 4090/3090 24GB con cuantizaciones hasta Q5_K_M; en GPUs de 16GB con Q3_K_M o IQ4_XS (con margen ajustado); en GPUs de 12GB solo con Q2_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (koboldcpp, text-generation-webui). El modelo base en safetensors puede servirse con vLLM o TGI, pero esta version GGUF esta pensada para llama.cpp y derivados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la misma categoria (LLM especializado en petrofisica/well logs de ~27B). Como referencia generica de tamano similar, se podria comparar con modelos de ~27B de proposito general, pero no hay datos de rendimiento del modelo en benchmarks que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WellLogLLM-27B-GGUF | ~27B | no disponible | CC-BY-4.0 | GGUF en HF |
| Alternativas de dominio petrofisico | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al estar ajustado en un dominio tecnico concreto, puede tener sesgos hacia terminologia y supuestos de petrofisica que no generalicen fuera del dominio.
- Riesgo de alucinacion: presente como en cualquier LLM; en un dominio tecnico como petrofisica, las alucinaciones pueden tener consecuencias graves en decisiones de ingenieria, por lo que se requiere validacion humana.
- Limitaciones de contexto o idioma: solo ingles segun los metadatos; la longitud de contexto no esta documentada, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion; es necesario cumplir con la atribucion al autor original y al cuantizador.
- Caveats para produccion: la model card del cuantizador no documenta el proceso de entrenamiento, datos, ni evaluacion del modelo base; el modelo base (sambal/WellLogLLM-27B) no ha sido verificado en esta ficha. La ausencia de benchmarks publicados impide garantizar calidad en produccion. Las cuantizaciones Q2_K y Q3_K pueden degradar significativamente la calidad; se recomienda Q4_K_M o superior para uso serio. Los cuantizadores ponderados/imatrix no estaban disponibles en el momento de la publicacion segun el autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/WellLogLLM-27B-GGUF
- Modelo base: https://huggingface.co/sambal/WellLogLLM-27B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#WellLogLLM-27B-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
