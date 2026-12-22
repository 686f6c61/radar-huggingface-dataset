# mradermacher/Qwen4-35B-A3B-Chiseled-GGUF

## Resumen

Qwen4-35B-A3B-Chiseled-GGUF es la version cuantizada en formato GGUF del modelo WarCollarIndustries/Qwen4-35B-A3B-Chiseled, un modelo de lenguaje de tipo Mixture of Experts (MoE) de la familia Qwen4 con 35.000 millones de parametros nominales y aproximadamente 3.000 millones activos por token (de ahi la nomenclatura "A3B"). La cuantizacion la ha realizado mradermacher, un publicador habitual de versiones GGUF en el ecosistema Hugging Face, y ofrece un abanico de niveles de compresion desde Q2_K hasta Q8_0, ademas de ficheros mmproj para su uso multimodal.

El modelo base esta orientado a razonamiento eficiente en tokens, uso agentico, tareas de terminal y generacion de codigo, segun las etiquetas declaradas por el autor. Ademas, incorpora las etiquetas "abliterated" y "uncensored", lo que indica que ha sido sometido a un proceso de abliteracion para eliminar direcciones de rechazo en el espacio de activaciones. Esta disponible para su ejecucion local en entornos con llama.cpp, Ollama u otros motores compatibles con GGUF, lo que lo hace relevante para desarrolladores que quieren desplegar un MoE de gran tamano en hardware asequible sin depender de infraestructura en la nube.

La ficha se centra en la version GGUF publicada por mradermacher, aunque se referencian datos del modelo base cuando estan disponibles en los metadatos o en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en transformer, segun las etiquetas qwen4_moe y moe |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre del modelo indica 35B nominales |
| Parametros activos | aproximadamente 3B (segun la nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, zh (segun la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); el modelo base usa safetensors, bf16 y fp8 |
| Tamano del repositorio | 413,0 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | WarCollarIndustries/Qwen4-35B-A3B-Chiseled |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts propia de la familia Qwen4, con un total de aproximadamente 56.376 millones de parametros en los pesos y alrededor de 3.000 millones activos por token, lo que reduce el coste computacional por inferencia respecto a un modelo denso del mismo tamano. La nomenclatura "35B-A3B" indica un modelo nominal de 35.000 millones con 3.000 millones activos, aunque los metadatos del Hub reportan 56,37 mil millones de parametros totales, una discrepancia que no se explica en la informacion disponible.

Las etiquetas del autor indican que el modelo ha recibido un post-entrenamiento orientado a eficiencia en tokens ("efficient-thinking", "token-efficient"), uso agentico ("agentic"), tareas de terminal ("terminal-bench") y generacion de codigo. Tambien figura como "abliterated" y "uncensored", lo que sugiere que se ha aplicado una tecnica de abliteracion para reducir los rechazos del modelo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card de la version GGUF no aporta detalles adicionales sobre el entrenamiento.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento eficiente en tokens, segun las etiquetas "efficient-thinking" y "token-efficient".
- Generacion de codigo, con etiqueta explicita "coding".
- Uso agentico y tareas de terminal, con etiqueta "terminal-bench".
- Capacidades conversacionales, segun la etiqueta "conversational".
- Generacion de SVG, segun la etiqueta "svg".
- Soporte multimodal, evidenciado por la presencia de ficheros mmproj en el repositorio GGUF.
- Comportamiento sin censura ("abliterated", "uncensored").
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local: el modelo puede generar y revisar codigo en entornos de desarrollo integrados que consuman GGUF via llama.cpp u Ollama, aprovechando su etiqueta "coding" y su condicion de MoE para mantener latencia baja en hardware de consumo.
- Automatizacion de tareas de terminal: las etiquetas "agentic" y "terminal-bench" indican que el modelo esta orientado a interpretar comandos y encadenar pasos en shells, lo que permite integrarlo en flujos de automatizacion de operaciones.
- Generacion de graficos vectoriales: la etiqueta "svg" sugiere que puede producir codigo SVG directamente, util para pipelines de generacion de iconos o diagramas.
- Razonamiento con presupuesto de tokens ajustado: las etiquetas "efficient-thinking" y "token-efficient" lo hacen adecuado para escenarios donde el coste por token es critico, como agentes que ejecutan muchas llamadas cortas.
- Despliegue en local sin censura: la condicion "abliterated" y "uncensored" permite usarlo en entornos de investigacion donde se necesita explorar respuestas sin filtros, con las advertencias legales y eticas correspondientes.
- Conversacion multilingue en ingles y chino: la model card declara soporte para ambos idiomas, lo que lo hace util en atencion al cliente o asistentes para mercados angloparlantes y sinofonos.
- Procesamiento multimodal: la disponibilidad de ficheros mmproj permite incorporar entrada de imagenes en pipelines que combinen texto y vision, siempre que el modelo base lo soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamanos de fichero del repositorio):
  - Q2_K: 25,7 GB
  - Q3_K_S: 27,9 GB
  - Q3_K_M: 29,6 GB
  - Q3_K_L: 31,0 GB
  - IQ4_XS: 31,8 GB
  - Q4_K_S: 35,3 GB
  - Q4_K_M: 36,7 GB
  - Q5_K_S: 40,8 GB
  - Q5_K_M: 41,6 GB
  - Q6_K: 51,8 GB
  - Q8_0: 60,4 GB
  - mmproj Q8_0: 0,7 GB; mmproj f16: 1,0 GB
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de pesos, las cuantizaciones Q4_K_S y Q4_K_M (35,3-36,7 GB) requieren GPUs con al menos 40-48 GB de VRAM, como A100 40GB/80GB, H100 o dos RTX 4090 en configuracion multi-GPU. Las cuantizaciones Q2_K y Q3_K_S (25,7-27,9 GB) podrian caber en una RTX 3090/4090 de 24 GB solo con offload parcial a CPU.
- Cabe en consumer GPU: si, en configuraciones multi-GPU o con offload parcial; una unica RTX 4090 de 24 GB no puede alojar el modelo completo en ninguna cuantizacion listada.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF. El modelo base declara compatibilidad con vLLM y transformers, pero la version GGUF esta pensada para motores GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar este modelo con alternativas concretas de la misma categoria. Se indica "no disponible".

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base antes de desplegarlo en produccion.
- Modelo abliterated y uncensored: la eliminacion de direcciones de rechazo puede aumentar la probabilidad de generar contenido sensible, sesgado o inapropiado, y reduce las salvaguardas habituales.
- Idiomas limitados a ingles y chino segun la model card; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificarla.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como en cualquier modelo de lenguaje, existe riesgo de generar informacion incorrecta.
- Discrepancia entre el nombre (35B) y los metadatos del Hub (56,37 mil millones de parametros): conviene verificar la arquitectura real antes de dimensionar infraestructura.
- La cuantizacion Q3_K_M esta marcada por el autor como "lower quality"; las cuantizaciones Q2_K y Q3_K_S tienen mayor perdida de calidad esperada.
- El repositorio ocupa 413 GB, lo que implica un coste de almacenamiento y descarga considerable si se quieren todas las variantes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Chiseled-GGUF
- Modelo base: https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled
- Versiones con cuantizacion ponderada/imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Chiseled-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Qwen4-35B-A3B-Chiseled-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (ejemplo de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
