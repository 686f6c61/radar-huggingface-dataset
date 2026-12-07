# mradermacher/Ektome-Qwen4-35B-A3B-PristinelyUncensored-GGUF

## Resumen

Ektome-Qwen4-35B-A3B-PristinelyUncensored-GGUF es la distribucion en formato GGUF del modelo Zynerji/Ektome-Qwen4-35B-A3B-PristinelyUncensored, un derivado del modelo Qwen4 con 35B de parametros (segun la nomenclatura del autor) presentado como "abliterated" y "uncensored" con preservacion de capacidades. El trabajo de cuantizacion lo realiza mradermacher, un perfil conocido en Hugging Face por publicar versiones GGUF de modelos populares para su uso con llama.cpp y herramientas compatibles.

La nomenclatura "35B-A3B" sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 35 mil millones de parametros totales y 3 mil millones activos por token, aunque los datos reales de safetensors del repositorio indican 56.376.690.560 parametros totales, una discrepancia que conviene tener en cuenta. El modelo base se presenta como una variante "desbloqueada" (abliterated) de Qwen4, es decir, con las capas de rechazo atenuadas mediante tecnicas de edicion de pesos, manteniendo supuestamente las capacidades originales del modelo.

Este repositorio concreto solo contiene los ficheros multimodales auxiliares (mmproj) en formato GGUF, no los pesos completos del modelo en las cuantizaciones habituales (Q4_K_M, Q8_0, etc.), lo que limita su utilidad directa para inferencia. La licencia declarada es Apache 2.0 y el idioma soportado segun la model card es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (inferida de la nomenclatura A3B); detalles no disponibles |
| Parametros totales | 56.376.690.560 (dato real de safetensors); la nomenclatura indica 35B |
| Parametros activos | Aproximadamente 3B segun la nomenclatura "A3B"; no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mmproj-Q8_0 y mmproj-f16 (solo proyector multimodal); el autor lista x-f16, Q4_K_S, Q2_K, Q8_0, Q6_K, Q3_K_M, Q3_K_S, Q3_K_L, Q4_K_M, Q5_K_S, Q5_K_M, IQ4_XS como planificados, pero no estan presentes en este repo |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (solo ficheros mmproj en este repositorio) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la nomenclatura del nombre del modelo, que sugiere una arquitectura de mezcla de expertos con 35B parametros totales y 3B activos. Los datos de safetensors del repositorio apuntan a 56,37 mil millones de parametros, lo que contradice la cifra del nombre y podria deberse a que el conteo incluye el proyector multimodal o a un error de etiquetado del autor original.

El modelo base se describe como "abliterated" y "capability-preserving", lo que indica que se ha aplicado una tecnica de edicion de pesos (abliteration) para eliminar o atenuar las direcciones de activacion asociadas al rechazo de peticiones, intentando preservar el rendimiento en tareas generales. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO en el modelo original Qwen4. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- Razonamiento y respuesta a instrucciones heredadas del modelo Qwen4 base (no verificable con la informacion disponible).
- Capacidades multimodales: la presencia de ficheros mmproj (proyector multimodal) indica soporte de entrada de imagenes, aunque no se detalla que tipos de vision (imagen, video, documento) estan soportados.
- Modo "uncensored"/"abliterated": el modelo esta disenado para reducir rechazos ante peticiones que el modelo base rechazaria, lo que puede afectar a la seguridad y al cumplimiento de politicas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (thinking mode, audio): no disponibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un modelo abliterated frente a uno alineado, comparando tasas de rechazo y calidad de respuesta en dominios sensibles, siempre en entornos controlados y con supervision.
- Generacion creativa sin filtros editoriales: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, donde los rechazos del modelo base resultarian un obstaculo, con la advertencia de que el contenido generado debe revisarse.
- Analisis de textos sensibles: clasificacion, resumen o extraccion de informacion de documentos que contengan lenguaje explicito o temas delicados (informes medicos, expedientes legales) sin que el modelo se niegue a procesarlos.
- Pruebas de robustez y red teaming: uso como modelo "sujeto de prueba" para evaluar filtros de seguridad, clasificadores de contenido o sistemas de moderacion en pipelines de produccion.
- Experimentacion multimodal en local: gracias a los ficheros mmproj incluidos, se puede combinar con pesos GGUF del modelo base para probar tareas de vision-lenguaje en entornos con llama.cpp, aunque este repositorio por si solo no basta.
- Desarrollo de asistentes conversacionales especializados en ingles: integracion en prototipos de chatbot donde se requiera baja latencia por token (si se confirma la arquitectura MoE con 3B activos) y no se necesite cumplimiento estricto de politicas de contenido.
- Evaluacion comparativa de cuantizaciones: los ficheros mmproj permiten probar el impacto de la cuantizacion del proyector multimodal (Q8_0 frente a f16) en la calidad de las respuestas visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para los pesos completos, ya que este repositorio solo contiene los proyectores multimodales (0,7 GB para Q8_0 y 1,0 GB para f16). Para el modelo completo en cuantizaciones Q4_K_M o Q8_0 habria que consultar el repositorio del modelo base o los quants planificados por mradermacher.
- GPU recomendadas: no disponible. Si se confirma la arquitectura MoE con 3B activos, la inferencia podria ser viable en GPUs de consumo como RTX 4090 o RTX 3090 con cuantizaciones bajas, pero no hay datos que lo confirmen.
- Cabe en GPU de consumo: no confirmado.
- Opciones de despliegue: llama.cpp y herramientas compatibles con GGUF (Ollama, LM Studio, koboldcpp) para los ficheros mmproj; para el modelo completo seria necesario descargar los pesos desde el repositorio base o esperar a que mradermacher publique los quants estaticos listados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ektome-Qwen4-35B-A3B-PristinelyUncensored (este) | 56,4B totales (nominal 35B-A3B) | no disponible | Apache 2.0 | GGUF (solo mmproj) | Derivado abliterated de Qwen4; solo ingles; repo incompleto |
| Qwen4 base (referencia) | no disponible | no disponible | no disponible | no disponible | Modelo original del que deriva; no se dispone de ficha tecnica en la informacion |
| Otras variantes abliterated de Qwen | no disponible | no disponible | variable | GGUF, safetensors | Existen multiples derivados abliterated de la familia Qwen en Hugging Face, pero no se dispone de datos concretos para comparar |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio solo contiene los ficheros mmproj (proyector multimodal); no incluye los pesos del modelo en las cuantizaciones listadas, por lo que no es utilizable por si solo para inferencia de texto.
- La etiqueta "uncensored"/"abliterated" implica que el modelo puede generar contenido nocivo, ofensivo o ilegal sin rechazo; no es apto para aplicaciones de cara al publico sin filtros adicionales.
- La abliteration puede degradar capacidades generales (razonamiento, codigo, matematicas) respecto al modelo base, aunque el autor afirme "capability-preserving"; no hay benchmarks que lo verifiquen.
- Idioma limitado al ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Discrepancia entre el nombre (35B-A3B) y el conteo real de parametros (56,4B); conviene verificar la arquitectura antes de planificar el despliegue.
- Riesgo elevado de alucinacion, comun en modelos abliterated y en derivados no oficiales.
- Licencia Apache 2.0 declarada, pero el modelo base Qwen4 puede tener terminos adicionales; conviene revisar la licencia del modelo original antes de uso comercial.
- El modelo fue creado en diciembre de 2026 y no tiene descargas ni likes, lo que sugiere ausencia de validacion por parte de la comunidad.
- No hay informacion sobre sesgos especificos, pero al ser un derivado de Qwen4 y entrenado principalmente en ingles, es probable que herede sesgos culturales y linguisticos del modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Ektome-Qwen4-35B-A3B-PristinelyUncensored-GGUF
- Modelo base: https://huggingface.co/Zynerji/Ektome-Qwen4-35B-A3B-PristinelyUncensored
- Pagina de conveniencia del autor para este modelo: https://hf.tst.eu/model#Ektome-Qwen4-35B-A3B-PristinelyUncensored-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Pagina de solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Web de nethype GmbH: https://www.nethype.de/
