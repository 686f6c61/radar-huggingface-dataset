# mradermacher/MeliodasPercival_01_Experiment26Experiment28-GGUF

## Resumen

MeliodasPercival_01_Experiment26Experiment28-GGUF es la version cuantizada en formato GGUF del modelo MeliodasPercival_01_Experiment26Experiment28, un merge de modelos publicado por MaziyarPanahi y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje de 7.241.732.096 parametros (aproximadamente 7,2 mil millones) orientado a generacion de texto en ingles, distribuido bajo licencia Apache 2.0. El repositorio incluye 12 variantes de cuantizacion estatica que van desde Q2_K (2,8 GB) hasta f16 (14,6 GB), lo que permite desplegarlo en un espectro amplio de hardware.

El modelo base es un merge, es decir, una combinacion de pesos de otros modelos, una tecnica habitual para fusionar capacidades de distintos checkpoints sin necesidad de reentrenamiento. La model card original no documenta la receta de merge, los datos de entrenamiento ni los benchmarks, por lo que la informacion tecnica disponible es limitada. El pipeline declarado en los metadatos de Hugging Face figura como no disponible.

La relevancia de esta ficha radica en su utilidad practica: al estar cuantizado en GGUF, el modelo puede ejecutarse con llama.cpp, Ollama y otras herramientas compatibles en hardware de consumo. No obstante, la ausencia de evaluaciones publicadas y de documentacion sobre el proceso de merge obliga a tratar sus capacidades con cautela y a validarlas empiricamente antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de un merge; detalles no disponibles) |
| Parametros totales | 7.241.732.096 (aproximadamente 7,2 B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo cuantizado); Safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es un merge de pesos, segun la etiqueta "merge" de la model card y la referencia al modelo base MaziyarPanahi/MeliodasPercival_01_Experiment26Experiment28. No se dispone de informacion sobre la arquitectura exacta (numero de capas, dimensiones de atencion, tipo de atencion, uso de GQA o MHA), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. Tampoco se documenta ninguna innovacion tecnica especifica como decodificacion especulativa o atencion lineal.

La unica informacion tecnica concreta procede del repositorio cuantizado: el numero de parametros (7.241.732.096) confirmado a partir de los tensores en Safetensors del modelo base, y la lista de cuantizaciones generadas por mradermacher. La model card indica que las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicacion, y que el autor podria no planear generarlas. El proceso de cuantizacion es estatico, sin calibracion con dataset de importancia.

## Capacidades

- Generacion de texto en ingles: el modelo esta etiquetado unicamente para el idioma ingles, por lo que su uso en castellano u otros idiomas no esta garantizado.
- Razonamiento y conversacion multi-turno: al ser un merge de modelos de 7B, se espera capacidad de dialogo general, aunque no hay evaluaciones que lo confirmen.
- Generacion de codigo: no documentada explicitamente en la model card; no disponible como capacidad verificada.
- Matematicas: no documentada; no disponible como capacidad verificada.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Prototipado rapido de chatbots en ingles: con cuantizaciones Q4_K_M (4,5 GB) o Q5_K_M (5,2 GB), el modelo cabe en GPUs de consumo y permite iterar sobre prompts y flujos conversacionales sin infraestructura dedicada.
- Experimentacion con merges de modelos: util para investigadores que quieran comparar el comportamiento de este merge frente a sus modelos de origen, ejecutandolo en local con llama.cpp.
- Generacion de texto offline en estaciones de trabajo: la variante Q8_0 (7,8 GB) ofrece la mejor relacion calidad/tamano para tareas de redaccion asistida sin conexion.
- Despliegue en entornos con VRAM limitada: la variante Q2_K (2,8 GB) permite ejecutar el modelo en GPUs de 4 GB, util para pruebas de concepto o entornos embebidos.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 12 variantes, lo que facilita estudiar el impacto de la cuantizacion en la perplejidad y la calidad de salida sobre un mismo checkpoint.
- Filtrado y clasificacion de texto en ingles: para tareas simples de etiquetado o resumen, las variantes Q4_K_S y Q4_K_M ofrecen un equilibrio razonable entre velocidad y calidad.
- Base para ajuste fino ligero: al estar bajo Apache 2.0, el modelo puede servir como punto de partida para experimentos de fine-tuning, aunque la falta de documentacion sobre su entrenamiento original introduce incertidumbre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado no incluye MMLU, HumanEval, GSM8K ni ninguna otra evaluacion, y el modelo base tampoco documenta metricas en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos mas overhead de contexto, aproximada):
  - Q2_K: unos 3-4 GB de VRAM.
  - Q3_K_M: unos 4-5 GB.
  - Q4_K_M: unos 5-6 GB.
  - Q5_K_M: unos 6-7 GB.
  - Q6_K: unos 7-8 GB.
  - Q8_0: unos 9-10 GB.
  - f16: unos 15-16 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para las variantes altas; A100 o H100 no son necesarias para un modelo de 7B, pero permitirian mayor throughput en serving.
- Cabe en GPU de consumo: si, desde una GTX 1650 4 GB con Q2_K hasta una RTX 4090 con f16. Las variantes Q4_K_M y Q5_K_M son las mas recomendadas por el autor para uso general.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. El modelo base es compatible con transformers y text-generation-inference, pero las variantes GGUF estan pensadas para llama.cpp y derivados.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MeliodasPercival_01_Experiment26Experiment28-GGUF | 7,2 B | no disponible | Apache 2.0 | GGUF | Merge sin benchmarks publicados |
| Mistral-7B-Instruct-v0.3 | 7,2 B | 32.768 tokens | Apache 2.0 | Safetensors, GGUF | Modelo base ampliamente evaluado y documentado |
| Llama-3.1-8B-Instruct | 8,0 B | 131.072 tokens | Llama 3.1 Community License | Safetensors, GGUF | Contexto largo y benchmarks publicados |
| Qwen2.5-7B-Instruct | 7,6 B | 131.072 tokens | Apache 2.0 | Safetensors, GGUF | Multilingue y con evaluaciones detalladas |

La comparativa se basa en caracteristicas publicas de modelos de tamano similar; no se dispone de datos de rendimiento de MeliodasPercival que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada sobre la calidad del modelo en tareas estandar, lo que impide estimar su rendimiento frente a alternativas.
- Documentacion incompleta del merge: se desconoce que modelos se combinaron, con que pesos y con que objetivo, lo que dificulta anticipar sesgos o comportamientos.
- Solo ingles: el modelo esta etiquetado unicamente para ingles; su uso en castellano producira resultados de calidad incierta.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de 7B sin evaluacion documentada; no se han publicado estudios de fidelidad.
- Sesgos conocidos: no documentados; al ser un merge sin model card detallada, no hay informacion sobre el dataset de origen ni sobre sesgos de genero, raza o ideologia.
- Contexto desconocido: no se especifica la longitud de contexto soportada, lo que complica el diseno de aplicaciones con ventanas largas.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_S pueden degradar notablemente la coherencia; el autor recomienda Q4_K_S, Q4_K_M y Q8_0 para uso practico.
- Licencia Apache 2.0: permite uso comercial, pero al ser un merge de modelos de origen no documentado, conviene verificar que los modelos base no impongan restricciones adicionales.
- Sin cuantizaciones imatrix: el autor indica que no estan disponibles, por lo que no se puede optar a la mejora de calidad que ofrecen este tipo de cuantizaciones.
- Fecha de actualizacion futura: el repositorio figura actualizado en 2026-12-08, lo que sugiere posibles cambios posteriores; conviene revisar la model card antes de desplegar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MeliodasPercival_01_Experiment26Experiment28-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/MeliodasPercival_01_Experiment26Experiment28
- Pagina de descargas del autor: https://hf.tst.eu/model#MeliodasPercival_01_Experiment26Experiment28-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
