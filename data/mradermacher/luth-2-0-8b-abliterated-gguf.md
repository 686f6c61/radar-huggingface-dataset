# mradermacher/Luth-2-0.8B-abliterated-GGUF

## Resumen

Luth-2-0.8B-abliterated-GGUF es la distribucion en formato GGUF del modelo Luth-2-0.8B-abliterated, una variante "abliterated" (con los mecanismos de rechazo atenuados o eliminados) del modelo Luth-2 en su version de 0,8 mil millones de parametros, desarrollado originalmente por LeVraiCNL. Esta version GGUF ha sido generada por mradermacher, un conocido publicador de cuantizaciones estaticas de modelos abiertos, y esta pensada para ejecucion local en hardware modesto, incluidos dispositivos de borde (edge).

El modelo base Luth-2 esta especializado en frances y orientado a conversacion, con una arquitectura derivada de la familia Qwen (segun las etiquetas del repositorio). Los datos de post-entrenamiento provienen de los datasets kurakurai/Luth-2-Post-Training-SFT y kurakurai/Luth-2-Post-Training-RL, lo que indica un pipeline de ajuste supervisado seguido de aprendizaje por refuerzo.

La relevancia de esta ficha radica en que ofrece un modelo conversacional en frances de muy bajo coste computacional (menos de 800 millones de parametros reales, 752.393.024 exactamente), con licencia Apache 2.0 y multiples cuantizaciones que permiten ejecutarlo desde 0,5 GB de pesos. Es una opcion practica para despliegues en CPU, moviles o sistemas embebidos donde no cabe un modelo mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen (segun etiquetas del repositorio); detalles internos no disponibles |
| Parametros totales | 752.393.024 (aproximadamente 0,8B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 (suplementos multimodales) |
| Idiomas soportados | frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (y safetensors en el modelo base original) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que el modelo se etiqueta como "qwen" y "transformers", lo que sugiere una arquitectura transformer de la familia Qwen adaptada al frances. El modelo tiene 752.393.024 parametros, lo que lo situa en la categoria de modelos pequenos orientados a dispositivos de borde (etiqueta "edge" en el repositorio).

El post-entrenamiento se realizo en dos fases segun los datasets referenciados: una fase de ajuste supervisado (SFT) con kurakurai/Luth-2-Post-Training-SFT y una fase de aprendizaje por refuerzo (RL) con kurakurai/Luth-2-Post-Training-RL. La variante "abliterated" indica que se han modificado los pesos para reducir o eliminar los comportamientos de rechazo del modelo original, una tecnica habitual en la comunidad para obtener modelos mas permisivos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni detalles sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. La presencia de archivos mmproj sugiere capacidades multimodales (probablemente vision) en el modelo base, aunque no se detalla su alcance.

## Capacidades

- Generacion de texto conversacional en frances, orientada a dialogos multi-turno.
- Razonamiento y respuesta a instrucciones, segun el pipeline de SFT y RL aplicado.
- Capacidades multimodales potenciales: el repositorio incluye archivos mmproj (Q8_0 y f16), lo que indica soporte de entrada multimodal (probablemente imagen) en el modelo base, aunque no se especifica la tarea concreta.
- Comportamiento "abliterated": menor tendencia a rechazar peticiones, lo que amplia el rango de respuestas generadas.
- Ejecucion en dispositivos de borde gracias a su tamano reducido (menos de 0,8B parametros).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al frances segun los metadatos del repositorio.
- Modo "thinking" o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales en frances para dispositivos de borde: el modelo, con menos de 0,8B parametros y cuantizaciones desde 0,5 GB, puede ejecutarse en moviles, Raspberry Pi o navegadores mediante llama.cpp u Ollama, ofreciendo un chatbot local sin conexion.
- Prototipado rapido de aplicaciones de chat en frances: gracias a su licencia Apache 2.0 y su bajo coste, es adecuado para validar ideas de producto conversacional antes de invertir en modelos mayores.
- Generacion de respuestas en entornos con recursos limitados: en sistemas embebidos o gateways IoT donde no cabe un modelo de 7B, la version Q4_K_S (0,6 GB) permite inferencia en CPU con latencia aceptable.
- Filtrado y clasificacion de texto en frances: el modelo puede emplearse para tareas de etiquetado, resumen o extraccion de informacion en pipelines de procesamiento de lenguaje natural en frances, aprovechando su tamano reducido para procesar lotes grandes.
- Educacion y demostraciones tecnicas: util para ensenar tecnicas de cuantizacion, despliegue local y ajuste fino en cursos o talleres, dado que el modelo completo cabe en cualquier portatil.
- Investigacion sobre alineacion y comportamiento "abliterated": permite estudiar como la eliminacion de rechazos afecta a las respuestas del modelo en comparacion con la version original, en un entorno controlado y de bajo coste.
- Despliegue en aplicaciones de escritorio offline: integrable en herramientas de escritorio (por ejemplo, plugins de editores o asistentes locales) que requieran privacidad total sin enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,6 GB para cuantizaciones Q2_K a Q4_K_M; 0,7 GB para Q5 y Q6; 0,9 GB para Q8_0; 1,6 GB para f16. Los archivos mmproj anaden 0,2-0,3 GB si se usa la parte multimodal.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (por ejemplo, GTX 1050, RTX 3050, RTX 4060) es suficiente; tambien funciona en CPU sin GPU dedicada.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, transformers con aceleracion por hardware.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera inferencia en tiempo real en CPU moderna y muy rapida en GPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Luth-2-0.8B-abliterated-GGUF | 0,75B | no disponible | frances | Apache 2.0 | GGUF |
| Qwen2.5-0.5B | 0,49B | 32K (tipico en la familia) | multilingue | Apache 2.0 | safetensors, GGUF |
| SmolLM2-360M | 0,36B | 8K (tipico) | ingles principalmente | Apache 2.0 | safetensors, GGUF |
| Gemma-2-2B | 2,6B | 8K | multilingue | Gemma license | safetensors, GGUF |

Nota: los datos de contexto y rendimiento de los modelos comparados no se han verificado en la informacion proporcionada y pueden variar; se incluyen como referencia de categoria. Luth-2-0.8B destaca por su especializacion en frances y su naturaleza "abliterated", mientras que los alternativos son mas genericos y multilingues.

## Limitaciones y advertencias

- Especializacion exclusiva en frances: el modelo no esta entrenado para otros idiomas, por lo que su rendimiento en castellano u otras lenguas sera deficiente.
- Naturaleza "abliterated": la eliminacion de mecanismos de rechazo puede producir respuestas inapropiadas, ofensivas o inseguras en determinados contextos; no es recomendable para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: como todo modelo de lenguaje de este tamano, puede generar informacion falsa o inventada, especialmente en tareas de conocimiento factual.
- Contexto limitado: no se dispone de la longitud de contexto oficial; los modelos de esta categoria suelen tener ventanas reducidas, lo que limita conversaciones muy largas o documentos extensos.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe asumir la responsabilidad sobre el contenido generado y cumplir la normativa aplicable.
- Modelo cuantizado: las versiones de baja precision (Q2_K, Q3_K) degradan la calidad; se recomienda Q4_K_M o superior para produccion.
- Falta de documentacion tecnica: no se detallan datos de entrenamiento, contexto ni benchmarks, lo que dificulta evaluar su calidad de forma rigurosa antes de desplegarlo.
- Soporte multimodal incierto: aunque se incluyen archivos mmproj, no se especifica que tarea multimodal cubre ni su calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Luth-2-0.8B-abliterated-GGUF
- Modelo base: https://huggingface.co/LeVraiCNL/Luth-2-0.8B-abliterated
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Luth-2-0.8B-abliterated-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Luth-2-0.8B-abliterated-GGUF
- Dataset SFT: https://huggingface.co/datasets/kurakurai/Luth-2-Post-Training-SFT
- Dataset RL: https://huggingface.co/datasets/kurakurai/Luth-2-Post-Training-RL
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
