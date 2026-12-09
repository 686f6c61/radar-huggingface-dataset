# mradermacher/Qwen4-35B-A3B-LiberShift-GGUF

## Resumen

Qwen4-35B-A3B-LiberShift-GGUF es una cuantizacion estatica en formato GGUF del modelo akumaburn/Qwen4-35B-A3B-LiberShift, publicada por mradermacher. El modelo subyacente es una variante "abliterated" (sin censura, tambien etiquetada como "uncensored") de un modelo de la familia Qwen4 con arquitectura MoE (mixture of experts), disenada para investigacion. El repositorio incluye unicamente pesos cuantizados en GGUF y un proyector multimodal (mmproj) que sugiere capacidades de vision en el modelo base.

La relevancia practica de esta publicacion es la disponibilidad de cuantizaciones listas para inferencia local en llama.cpp y derivados (Ollama, LM Studio, etc.), con un abanico de 12 tipos de cuantizacion desde Q2_K (25,7 GB) hasta Q8_0 (60,4 GB). El modelo base declara 56.376.690.560 parametros totales reales segun safetensors, aunque la nomenclatura "35B-A3B" indica 35 mil millones de parametros con aproximadamente 3 mil millones activos por token, tipico de un diseno MoE disperso.

Se trata de un modelo marcado como "research-only" por el autor original, lo que condiciona su uso en produccion. La licencia declarada es Apache 2.0, pero la etiqueta de investigacion y la naturaleza abliterated introducen caveats importantes que se detallan mas abajo. No se dispone de informacion sobre contexto, idiomas o datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer, segun tags qwen4_moe; detalles no disponibles |
| Parametros totales | 56.376.690.560 (56,38 B) segun safetensors; nomenclatura comercial "35B" |
| Parametros activos | aproximadamente 3 B por token (segun nomenclatura "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; ademas mmproj Q8_0 y f16 |
| Idiomas soportados | en (segun model card); resto no disponible |
| Licencia | apache-2.0 (con etiqueta research-only del autor original) |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors |
| Tamano del repo | 413,0 GB (incluye todas las cuantizaciones) |
| Cuantizacion mas pequena | Q2_K, 25,7 GB |
| Cuantizacion mas grande | Q8_0, 60,4 GB |
| Proyector multimodal | mmproj Q8_0 (0,7 GB) y f16 (1,0 GB) |

## Arquitectura y entrenamiento

La informacion disponible confirma que el modelo pertenece a la familia Qwen4 y usa una arquitectura MoE (tag qwen4_moe), con aproximadamente 3 mil millones de parametros activos sobre un total real de 56,38 mil millones. La nomenclatura "35B-A3B" del nombre comercial no coincide con el recuento de safetensors; esta discrepancia es habitual en modelos MoE donde el conteo comercial puede excluir ciertos componentes o referirse a una variante concreta. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o similar.

El modelo base es una variante "LiberShift" abliterated, lo que implica una modificacion de los pesos orientada a eliminar los mecanismos de rechazo y moderacion del modelo original. La presencia de un proyector multimodal (mmproj) en el repositorio indica que el modelo base conserva capacidades de vision. El tag "mtp" sugiere soporte de multi-token prediction, una tecnica de decodificacion especulativa que permite predecir varios tokens por paso para acelerar la inferencia. No hay informacion sobre innovaciones adicionales de atencion ni sobre la composicion del entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat multi-turno.
- Razonamiento y generacion de codigo, heredados del modelo base Qwen4 (no verificado con benchmarks en la informacion disponible).
- Capacidades multimodales de vision: el repositorio incluye proyectores mmproj Q8_0 y f16, lo que permite procesar imagenes junto con texto en llama.cpp.
- Comportamiento "uncensored"/abliterated: el modelo evita los rechazos tipicos de los modelos alineados, lo que amplia el rango de respuestas pero elimina barreras de seguridad.
- Posible soporte de multi-token prediction (tag mtp) para acelerar la generacion.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Multilingue: solo se declara ingles; no hay evidencia de otros idiomas.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando respuestas con el modelo original, util en entornos academicos controlados.
- Inferencia local en estaciones de trabajo con GPU de gran memoria: con cuantizaciones Q4_K_M (36,7 GB) o Q5_K_M (41,6 GB) se puede ejecutar en una unica GPU de 48 GB o en configuraciones multi-GPU, usando llama.cpp u Ollama.
- Procesamiento de documentos con imagenes: gracias al proyector mmproj, se puede usar para extraer y describir contenido de capturas, diagramas o formularios en pipelines locales, siempre que se acepte el caracter research-only.
- Generacion de texto creativo sin restricciones de contenido: escritura de ficcion, guiones o material editorial donde se requiere ausencia de filtros, con revision humana obligatoria.
- Experimentacion con arquitecturas MoE: el modelo sirve para medir throughput y latencia de un MoE de ~3 B activos frente a modelos densos de tamano similar en tareas de generacion larga.
- Prototipado de asistentes conversacionales en ingles: su formato conversacional y su despliegue via GGUF permiten montar demos rapidas en local sin infraestructura cloud.
- Educacion e investigacion en tecnicas de cuantizacion: el repositorio ofrece 12 variantes para comparar calidad (perplejidad) frente a tamano, util para estudiar el impacto de la cuantizacion en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo GGUF mas overhead de contexto. Q2_K ~26 GB, Q4_K_M ~37 GB, Q8_0 ~60 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB para Q6_K y Q8_0; A100 40 GB o dos RTX 3090/4090 para Q4_K_M y Q5_K_M con contexto moderado.
- Consumer GPU: Q4_K_S (35,3 GB) no cabe en una RTX 4090 de 24 GB; requiere al menos 48 GB (RTX 6000 Ada, A6000) o reparto entre dos GPU de 24 GB. Las cuantizaciones Q2_K y Q3_K_S (~26-28 GB) quedan al limite de una GPU de 32 GB.
- Despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF. El tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia tipo OpenAI.
- Throughput y latencia: no disponibles. Al tratarse de un MoE con ~3 B activos, se espera una velocidad de generacion superior a la de un denso de 56 B, pero no hay mediciones publicadas en la informacion proporcionada.
- Almacenamiento: el repo completo ocupa 413 GB; conviene descargar solo la cuantizacion necesaria.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-LiberShift (este) | 56,38 B (real) | ~3 B | no disponible | Apache 2.0 + research-only | GGUF | Abliterated, vision via mmproj |
| Modelo base Qwen4-35B-A3B (original) | ~35 B nominal | ~3 B | no disponible | no disponible | safetensors | Alineado, con filtros de seguridad |
| Otras variantes abliterated de la familia Qwen | variable | variable | no disponible | variable | safetensors/GGUF | Sin datos concretos en la informacion disponible |

No se dispone de datos de rendimiento ni de contexto para establecer una comparacion cuantitativa con alternativas concretas. La comparacion se limita a la disponibilidad de cuantizaciones GGUF y a la naturaleza abliterated del modelo.

## Limitaciones y advertencias

- Etiqueta research-only: el autor original marca el modelo para investigacion; no esta pensado para produccion ni para uso comercial sin una evaluacion legal y de seguridad adicional, pese a la licencia Apache 2.0.
- Modelo abliterated/uncensored: se han eliminado los mecanismos de rechazo, por lo que puede generar contenido danino, ilegal o sesgado sin advertencia. Requiere moderacion externa obligatoria en cualquier despliegue.
- Riesgo elevado de alucinacion: no hay datos de entrenamiento ni evaluaciones publicadas que permitan acotar la fiabilidad factual.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- Contexto: no se ha publicado la longitud de contexto, lo que impide planificar casos de uso con documentos largos.
- Discrepancia de parametros: el nombre comercial (35B) no coincide con el recuento de safetensors (56,38 B); conviene verificar la configuracion real antes de dimensionar hardware.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_S degradan notablemente la calidad; para uso serio se recomienda Q4_K_M o superior.
- Vision: el proyector mmproj esta disponible, pero no se documenta que version del modelo base lo soporta ni su calidad.
- Sin garantias de tool calling ni de comportamiento agentico: no hay evidencia en la informacion disponible.
- El repositorio ocupa 413 GB; la descarga completa es costosa y debe seleccionarse la cuantizacion concreta.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-LiberShift-GGUF
- Modelo base: https://huggingface.co/akumaburn/Qwen4-35B-A3B-LiberShift
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/Qwen4-35B-A3B-LiberShift-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-LiberShift-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Empresa del autor de las cuantizaciones: https://www.nethype.de/
