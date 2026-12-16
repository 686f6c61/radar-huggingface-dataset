# mradermacher/Gilt-30B-v2-GGUF

## Resumen

Gilt-30B-v2-GGUF es la version cuantizada en formato GGUF del modelo Gilt-30B-v2, publicada por el usuario mradermacher a partir de los pesos originales de meepen/Gilt-30B-v2. Se trata de un modelo conversacional de aproximadamente 27.850 millones de parametros (~30B nominales), orientado a roleplay, escritura creativa y generacion de prosa, con ajuste mediante DPO y un proceso de "abliteration" que elimina los mecanismos de rechazo del modelo base, dando lugar a una variante sin censura (uncensored/decensored). Los metadatos lo vinculan a las etiquetas muse-glimmer y gleam, lo que sugiere una destilacion o ajuste sobre modelos de la familia Muse/Glimmer.

La relevancia de esta publicacion es practica: ofrece cuantizaciones estaticas listas para usar en llama.cpp, Ollama y otros motores compatibles con GGUF, con tamanos que van desde 10,8 GB (Q2_K) hasta 29,7 GB (Q8_0), ademas de dos suplementos multimodales (mmproj en Q8_0 y f16). El modelo declara soporte para seis idiomas (ingles, frances, italiano, japones, coreano y ruso) y se distribuye bajo licencia Apache 2.0. No hay informacion publicada sobre longitud de contexto, datos de entrenamiento ni benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles concretos no disponibles) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q6_K, Q8_0; mmproj Q8_0 y f16 |
| Idiomas soportados | Ingles, frances, italiano, japones, coreano, ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); repo original en transformers |
| Tamano del repositorio | 177,7 GB |
| Modelo base | meepen/Gilt-30B-v2 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base mas alla de su naturaleza transformer y su tamano de ~27,85B de parametros. La model card de la cuantizacion no documenta el numero de capas, dimensiones de atencion, mecanismo de atencion ni si emplea tecnicas como atencion lineal o decodificacion especulativa.

En cuanto al entrenamiento, las etiquetas indican que el modelo ha pasado por una fase de DPO (Direct Preference Optimization) orientada a roleplay y escritura creativa, y que ha sido sometido a abliteration, una tecnica que identifica y neutraliza la direccion residual responsable de los rechazos en el modelo, produciendo una variante sin censura. Las etiquetas muse-glimmer y gleam apuntan a que el modelo deriva de o ha sido ajustado a partir de modelos de la familia Muse/Glimmer. No hay datos disponibles sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon otras tecnicas de alineacion (RLHF, SFT).

## Capacidades

- Generacion de texto conversacional y narrativo, con enfasis en roleplay y escritura creativa.
- Generacion de prosa y ficcion de largo formato (etiqueta prose).
- Ajuste por preferencias (DPO) para respuestas alineadas con estilos narrativos.
- Modo sin censura (abliterated/uncensored/decensored): el modelo no aplica rechazos sistematicos ante contenido sensible.
- Capacidades multimodales: la presencia de ficheros mmproj (Q8_0 y f16) indica soporte de entrada de imagenes en el modelo base, aunque no se detalla el alcance.
- Compatibilidad con vLLM y con el ecosistema GGUF (llama.cpp, Ollama y derivados).
- Multilingue en seis idiomas declarados: ingles, frances, italiano, japones, coreano y ruso.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay conversacional: el modelo esta ajustado especificamente para mantener personajes y conversaciones multi-turno con estilo narrativo, gracias a su entrenamiento con DPO orientado a roleplay y a su ventana de contexto (no disponible).
- Generacion de ficcion y prosa creativa: adecuado para escribir relatos, dialogos y escenas narrativas sin las restricciones de rechazo de modelos alineados de forma conservadora.
- Asistente de escritura sin filtros: util para autores que necesitan explorar temas sensibles o generos como terror, drama o romance sin que el modelo se niegue a continuar.
- Prototipado local de chatbots conversacionales: las cuantizaciones Q4_K_S (16,2 GB) y Q6_K (23,0 GB) permiten desplegar el modelo en estaciones de trabajo con GPU consumer de gama alta o en servidores con una sola GPU de 24-48 GB.
- Investigacion sobre abliteration y seguridad: el modelo sirve como caso de estudio para evaluar el efecto de la eliminacion de direcciones de rechazo sobre la calidad y la seguridad de las respuestas.
- Generacion multilingue en europeo y asiatico: con soporte declarado para frances, italiano, japones, coreano y ruso, puede emplearse en tareas de escritura creativa en esos idiomas, aunque la calidad relativa por idioma no esta documentada.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece siete niveles de cuantizacion (Q2_K a Q8_0) que permiten medir el compromiso entre calidad y huella de memoria en un modelo de ~28B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~10,8 GB
  - Q3_K_S: ~12,6 GB
  - Q3_K_M: ~13,8 GB
  - Q3_K_L: ~14,8 GB
  - Q4_K_S: ~16,2 GB (recomendado por el autor como rapido)
  - Q6_K: ~23,0 GB (muy buena calidad)
  - Q8_0: ~29,7 GB (mejor calidad)
  - Suplementos mmproj: 2,2 GB (Q8_0) y 3,9 GB (f16)
- GPU recomendadas: para Q8_0 se necesita una GPU de 32 GB o mas (A100 40GB, H100, RTX 5090); para Q6_K basta una RTX 4090 de 24 GB con margen ajustado; Q4_K_S cabe en una RTX 4090/RTX 3090 de 24 GB con contexto moderado; Q3 y Q2 caben en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16GB).
- Cabe en GPU consumer: si, en RTX 4090/3090 (24 GB) con Q4_K_S o Q6_K, y en GPUs de 16 GB con cuantizaciones Q3 o Q2.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF; vLLM aparece en las etiquetas del modelo, aunque vLLM requiere pesos en formato safetensors/HF, no GGUF, por lo que para vLLM habria que usar el modelo base meepen/Gilt-30B-v2.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gilt-30B-v2-GGUF | ~27,85B | No disponible | Apache 2.0 | GGUF | Roleplay, prosa, abliterated, 6 idiomas |
| meepen/Gilt-30B-v2 | ~27,85B | No disponible | Apache 2.0 | Safetensors (transformers) | Modelo base sin cuantizar |
| Alternativas de ~30B abliterated | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos concretos de la misma categoria; los datos de rendimiento y contexto del modelo base no estan publicados en la informacion disponible.

## Limitaciones y advertencias

- El proceso de abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido sensible, ofensivo o inapropiado sin filtros; no es apto para despliegues orientados al publico general sin una capa de moderacion externa.
- Riesgo de alucinacion: como todo modelo de lenguaje de ~28B sin datos de evaluacion publicados, no hay garantia de fidelidad factual; no se recomienda para tareas de recuperacion de hechos sin verificacion.
- Longitud de contexto no documentada: no se puede planificar el uso en escenarios de contexto largo sin verificar experimentalmente el limite real.
- Calidad multilingue desigual: aunque declara seis idiomas, no hay evaluaciones por idioma; el ajuste DPO parece orientado al ingles.
- Las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida segun las notas del propio autor; para produccion se recomienda Q4_K_S o superior.
- No hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion, lo que limita la calidad de las cuantizaciones de baja precision.
- El repositorio ocupa 177,7 GB en total; descargar todas las cuantizaciones es inviable en la mayoria de entornos, conviene seleccionar solo la variante necesaria.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado por un modelo sin censura puede acarrear responsabilidades legales segun la jurisdiccion y el caso de uso.
- No hay datos de benchmarks ni de evaluaciones de seguridad publicados, lo que impide validar afirmaciones de rendimiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Gilt-30B-v2-GGUF
- Modelo base: https://huggingface.co/meepen/Gilt-30B-v2
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Gilt-30B-v2-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
