# mradermacher/Pebble-1.5-30B-GGUF

## Resumen

Pebble-1.5-30B-GGUF es la version cuantizada en formato GGUF del modelo Pebble-1.5-30B, desarrollado originalmente por el usuario asashepard y cuantizado por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 27.850 millones de parametros (etiquetado comercialmente como 30B) orientado a tareas de razonamiento con enfasis en calibracion, abstencion y reduccion de alucinaciones, segun las etiquetas declaradas en el repositorio.

El modelo esta disenado para responder de forma mas fiable en escenarios donde la abstención ante informacion desconocida es critica, con etiquetas especificas como "calibration", "abstention", "hallucination" y "pebble-calibrate". El repositorio incluye tambien ficheros mmproj, lo que indica soporte multimodal (vision), aunque la model card no detalla la arquitectura exacta ni los datos de entrenamiento.

Su relevancia practica radica en que ofrece una version ejecutable localmente en formatos GGUF con cuantizaciones desde Q2_K (10,8 GB) hasta Q8_0 (29,7 GB), permitiendo desplegar un modelo de ~28B parametros en hardware consumer de gama alta y en GPUs de servidor mediante llama.cpp o vLLM. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de tipo decoder-only, inferido por el formato y la libreria transformers; no se detalla en la informacion proporcionada) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; ficheros mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Pebble-1.5-30B: no se especifica si emplea atencion estandar, atencion lineal, decodificacion especulativa ni si es un transformer denso o MoE. El conteo de parametros (27,85B) y las etiquetas del repositorio (transformers, vllm) apuntan a un transformer decoder-only denso, pero esto no se confirma en la model card proporcionada.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o calibracion especifica. Las etiquetas "reasoning", "calibration", "abstention", "hallucination" y "pebble-calibrate" sugieren un entrenamiento orientado a mejorar la calibracion de la confianza y la abstención, pero no se aportan detalles tecnicos. La presencia de ficheros mmproj indica que el modelo base incorpora algun componente multimodal (vision), aunque su naturaleza exacta no se describe.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta "conversational").
- Razonamiento (etiqueta "reasoning").
- Calibracion de la confianza y abstención ante preguntas fuera de su conocimiento (etiquetas "calibration", "abstention", "pebble-calibrate").
- Reduccion de alucinaciones como objetivo declarado (etiqueta "hallucination").
- Soporte multimodal indicado por los ficheros mmproj (Q8_0 y f16), presumiblemente vision, aunque no se detalla.
- Compatibilidad con endpoints y despliegue en vLLM (etiquetas "vllm", "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Sistemas de preguntas y respuestas con abstención controlada: el modelo esta etiquetado con "abstention" y "calibration", por lo que resultaria adecuado en escenarios donde es preferible responder "no lo se" antes que inventar, como asistentes de soporte interno sobre documentacion corporativa.
- Despliegue local en estaciones de trabajo con GPU consumer: las cuantizaciones Q4_K_M (17,0 GB) y Q4_K_S (16,2 GB) permiten ejecutar un modelo de ~28B en GPUs de 24 GB de VRAM mediante llama.cpp u Ollama, sin depender de la nube.
- Generacion de codigo asistida con verificacion de incertidumbre: en pipelines de revision donde el modelo debe senalar cuando no tiene confianza suficiente sobre una API o una libreria, las capacidades de calibracion reducen sugerencias erroneas.
- Servicio de inferencia en servidor con vLLM: la etiqueta "vllm" y "endpoints_compatible" indican que el modelo puede servirse como endpoint compatible con la API de OpenAI, util para integrarlo en aplicaciones existentes.
- Analisis de imagenes en flujos documentales: los ficheros mmproj permiten cargar el componente multimodal en llama.cpp para tareas de descripcion o extraccion de informacion de imagenes, aunque el alcance exacto no esta documentado.
- Evaluacion de fiabilidad de modelos: al estar orientado a calibracion y abstencion, puede emplearse como referencia en estudios comparativos sobre tasas de alucinacion frente a otros modelos de tamano similar.
- Prototipado de asistentes conversacionales en ingles: la etiqueta "conversational" y la licencia Apache 2.0 permiten integrarlo en productos comerciales sin restricciones de copyleft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (solo pesos, sin contar KV cache ni overhead):
  - Q2_K: ~10,8 GB
  - Q3_K_S: ~12,6 GB
  - Q3_K_M: ~13,8 GB
  - Q3_K_L: ~14,8 GB
  - Q4_K_S: ~16,2 GB
  - Q4_K_M: ~17,0 GB
  - Q5_K_S: ~19,4 GB
  - Q5_K_M: ~19,9 GB
  - Q6_K: ~23,0 GB
  - Q8_0: ~29,7 GB
  - Componente multimodal mmproj: ~2,2 GB (Q8_0) o ~3,9 GB (f16)
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, Q4_K_M encaja en GPUs de 24 GB (RTX 4090, RTX 3090, A10G) y Q8_0 requiere GPUs de 40-48 GB (A100 40GB, L40S) o superiores.
- Cabe en consumer GPU: si, en GPUs de 24 GB con cuantizaciones Q4 o inferiores; en GPUs de 16 GB solo con Q2_K o Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (etiqueta explicita), y cualquier runtime compatible con GGUF. La model card remite a los README de TheBloke para el uso de GGUF y concatenacion de ficheros multiparte.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base Pebble-1.5-30B ni de sus cuantizaciones, por lo que la comparativa se limita a caracteristicas objetivas de tamano, contexto y licencia. Los modelos alternativos de tamano comparable (~27-32B) con licencia permisiva incluyen:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad GGUF |
|---|---|---|---|---|
| Pebble-1.5-30B-GGUF | ~27,85B | no disponible | Apache 2.0 | Si (mradermacher) |
| Qwen2.5-32B-Instruct | ~32,8B | 128K | Apache 2.0 | Si (multiples) |
| Gemma 2 27B | ~27B | 8K | Gemma Terms | Si (multiples) |
| Mistral Small 24B | ~24B | 32K | Apache 2.0 | Si (multiples) |

La comparativa de rendimiento (benchmarks, calidad de razonamiento, tasas de alucinacion) no esta disponible para Pebble-1.5-30B en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: el modelo declara etiquetas orientadas a mitigarla ("hallucination", "abstention", "calibration"), pero no se aportan metricas que cuantifiquen la mejora; no debe asumirse fiabilidad sin evaluacion propia.
- Limitaciones de idioma: solo se declara soporte de ingles ("en"); el rendimiento en castellano u otros idiomas no esta garantizado.
- Limitaciones de contexto: la longitud de contexto no se especifica, lo que impide planificar aplicaciones con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion proporcionada.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy baja y ausencia de validacion comunitaria; las cuantizaciones son estaticas (no imatrix/weighted), por lo que pueden ofrecer peor calidad que cuantizaciones ponderadas equivalentes; el autor de las cuantizaciones indica que no planea publicar versiones imatrix salvo peticion.
- El componente multimodal (mmproj) se distribuye por separado y requiere un runtime que lo soporte; su funcionalidad exacta no esta documentada.
- El modelo base y sus cuantizaciones no incluyen informacion sobre datos de entrenamiento, lo que dificulta evaluar riesgos de contaminacion o sesgos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Pebble-1.5-30B-GGUF
- Modelo base: https://huggingface.co/asashepard/Pebble-1.5-30B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Pebble-1.5-30B-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
