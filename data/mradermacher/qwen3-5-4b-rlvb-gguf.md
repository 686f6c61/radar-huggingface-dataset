# mradermacher/Qwen3.5-4B-RLVB-GGUF

## Resumen

Qwen3.5-4B-RLVB-GGUF es una coleccion de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo richmondsin/Qwen3.5-4B-RLVB, un merge de LoRA sobre una base Qwen3.5 de 4B parametros. El repositorio no entrena ningun modelo nuevo: su valor esta en ofrecer los pesos del modelo base en multiples niveles de cuantizacion (desde Q2_K hasta f16) para facilitar su despliegue en hardware modesto mediante llama.cpp y herramientas compatibles.

El modelo subyacente pertenece a la familia Qwen3.5 y cuenta con 4.326.350.848 parametros segun los metadatos del Hub. El tag "merged-lora" y el sufijo "RLVB" indican que se trata de un ajuste fino mediante LoRA posteriormente fusionado con los pesos base, orientado a conversacion. El repositorio incluye ademas ficheros mmproj (Q8_0 y f16), lo que sugiere capacidad multimodal en el modelo de origen.

La relevancia de esta ficha es practica: permite a desarrolladores desplegar un modelo de 4B con requisitos de VRAM que van desde aproximadamente 2 GB (Q2_K) hasta 8,8 GB (f16), con opciones intermedias recomendadas por el autor como Q4_K_M. No obstante, la informacion publicada es escasa: no se detallan licencia, idiomas, contexto ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.5, presumiblemente transformer; no confirmado en la informacion) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en (segun la model card); no se detallan mas idiomas |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en transformers |
| Tamano del repo | 41,3 GB |
| Libreria | transformers |
| Modelo base | richmondsin/Qwen3.5-4B-RLVB |
| Tags | transformers, gguf, merged-lora, en, endpoints_compatible, conversational |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por la nomenclatura (Qwen3.5-4B) y el ecosistema en el que se publica, cabe esperar una arquitectura transformer decoder-only de aproximadamente 4.300 millones de parametros, pero este dato no se confirma explicitamente en la model card. El repositorio en si no entrena: realiza la conversion y cuantizacion estatica de los pesos del modelo richmondsin/Qwen3.5-4B-RLVB.

La unica informacion sobre el proceso de ajuste es el tag "merged-lora", que indica que el modelo base se obtuvo fusionando un adaptador LoRA con los pesos originales. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La presencia de ficheros mmproj sugiere que el modelo base incorpora un proyector multimodal, aunque no se detalla su funcionamiento ni el codificador visual asociado.

## Capacidades

La informacion disponible solo permite confirmar un conjunto limitado de capacidades:

- Generacion de texto conversacional, segun el tag "conversational" y la naturaleza del ajuste.
- Capacidad multimodal probable: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que indica soporte de entrada de imagenes en el modelo base, aunque no se especifica el alcance.
- Uso en ingles: la model card declara unicamente el idioma "en".
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que el modelo puede servirse mediante infraestructuras de inferencia estandar compatibles con la API de transformers.
- Soporte de tool calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponibles; solo se declara ingles.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion.

## Casos de uso

- Prototipado local de asistentes conversacionales: con cuantizaciones Q4_K_M (2,9 GB) el modelo cabe en GPUs de consumo y portatiles con 6-8 GB de VRAM, lo que permite iterar sobre prompts y flujos conversacionales sin coste de API.
- Despliegue en entornos con recursos limitados: las variantes Q2_K (2,1 GB) y Q3_K_S (2,2 GB) permiten ejecutar el modelo en equipos con poca memoria, util para demos o entornos de desarrollo embebidos.
- Inferencia en CPU mediante llama.cpp: al estar en formato GGUF, puede ejecutarse con llama.cpp y Ollama en maquinas sin GPU, aprovechando las cuantizaciones bajas para mantener latencias aceptables en tareas de generacion corta.
- Experimentacion multimodal ligera: la disponibilidad de mmproj permite probar entrada de imagenes en pipelines locales, por ejemplo para describir capturas o extraer informacion de documentos escaneados, siempre que el modelo base lo soporte.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 niveles de cuantizacion del mismo modelo, lo que lo convierte en un banco de pruebas practico para medir el impacto de la cuantizacion en calidad y velocidad dentro de un pipeline concreto.
- Base para ajustes finos posteriores: al ser un merge de LoRA con licencia no especificada, puede servir como punto de partida para experimentos de fine-tuning en ingles, previa verificacion de los terminos de uso del modelo base.
- Servicio de inferencia compatible con endpoints: el tag "endpoints_compatible" permite integrarlo en plataformas de serving que consumen modelos de transformers, util para montar un endpoint interno de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del fichero, sin contar overhead de contexto):
  - Q2_K: 2,1 GB
  - Q3_K_S: 2,2 GB
  - Q3_K_M: 2,5 GB
  - Q3_K_L: 2,7 GB
  - IQ4_XS: 2,7 GB
  - Q4_K_S: 2,7 GB (el autor lo marca como rapido y recomendado)
  - Q4_K_M: 2,9 GB (rapido y recomendado)
  - Q5_K_S: 3,2 GB
  - Q5_K_M: 3,3 GB
  - Q6_K: 3,7 GB (calidad muy buena segun el autor)
  - Q8_0: 4,7 GB (rapido, mejor calidad)
  - f16: 8,8 GB (16 bits por peso, el autor lo considera excesivo)
- Ficheros multimodales adicionales: mmproj-Q8_0 (0,5 GB) y mmproj-f16 (0,8 GB).
- GPU recomendadas: no especificadas por el autor. Por tamano, las cuantizaciones Q4 y Q5 caben en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090; las variantes Q8_0 y f16 requieren al menos 6-10 GB de VRAM libre. Para despliegues en servidor, A100 o H100 son sobredimensionadas para este tamano y solo tendrian sentido por agregacion de peticiones.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 6 GB o mas de VRAM usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base en transformers puede servirse con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones comparables de modelos alternativos de la misma categoria, por lo que no es posible establecer una comparativa rigurosa sin inventar cifras.

## Limitaciones y advertencias

- Licencia no especificada: no se indica la licencia del modelo base ni de las cuantizaciones, por lo que el uso comercial requiere verificacion previa en el repositorio de richmondsin/Qwen3.5-4B-RLVB.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta documentado y podria ser deficiente.
- Contexto desconocido: no se publica la longitud de contexto, lo que impide planificar casos de uso con documentos largos o conversaciones extensas.
- Riesgo de alucinacion: inherente a los modelos de 4B; no hay evaluaciones publicadas que cuantifiquen este riesgo.
- Cuantizaciones agresivas: Q2_K y Q3_K_S degradan la calidad de forma notable; el autor solo recomienda explicitamente Q4_K_S, Q4_K_M y Q8_0.
- Sin benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni similares, ni del modelo base ni de las cuantizaciones, por lo que la calidad real es desconocida.
- Origen del ajuste incierto: al ser un merge de LoRA sin documentacion del dataset de entrenamiento, no se pueden evaluar sesgos introducidos durante el ajuste.
- Capacidad multimodal no confirmada en detalle: la presencia de mmproj sugiere vision, pero no se documenta el codificador ni los casos de uso validados.
- Fecha de publicacion en el Hub (diciembre de 2026) posterior al conocimiento de referencia; conviene verificar que el modelo base sigue disponible y con la licencia esperada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.5-4B-RLVB-GGUF
- Modelo base: https://huggingface.co/richmondsin/Qwen3.5-4B-RLVB
- Pagina de resumen del autor para este modelo: https://hf.tst.eu/model#Qwen3.5-4B-RLVB-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
