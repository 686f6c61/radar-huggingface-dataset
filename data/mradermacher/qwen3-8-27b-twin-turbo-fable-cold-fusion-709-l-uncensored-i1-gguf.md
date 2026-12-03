# mradermacher/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored-i1-GGUF

## Resumen

Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored es un modelo de lenguaje de gran tamano (27.320.697.856 parametros) publicado por el usuario DavidAU y cuantizado por mradermacher en formato GGUF. Se presenta como un finetune "uncensored" construido sobre la familia Qwen, con un pipeline de entrenamiento multi-etapa que el autor denomina "Cold Fusion" y "GAIN Training", orientado a usos generales y a eliminar restricciones de alineacion. La model card lo etiqueta como modelo de vision, aunque no se detalla la arquitectura exacta.

La ficha corresponde especificamente al repositorio de cuantizaciones i1 (imatrix) de mradermacher, que ofrece una bateria de variantes entre 11 GB (i1-Q2_K) y 22,5 GB (i1-Q6_K). El modelo base es DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored, y los pesos originales estan en safetensors (formato transformers).

Es relevante para desarrolladores que necesitan ejecutar un modelo de ~27B en hardware de consumo mediante llama.cpp u Ollama, y para quienes buscan un modelo sin filtros de rechazo. La licencia declarada es Apache 2.0, aunque conviene verificar las condiciones del modelo base antes de un uso comercial. Solo se declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas qwen3_8 / qwen3_6; sin detalle de transformer, MoE o hibrida) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la documentacion proporcionada. Las etiquetas del repositorio apuntan a la familia Qwen (qwen3_8, qwen3_6) y el modelo base es un finetune de DavidAU. No se especifica si emplea atencion completa, atencion lineal, mezcla de expertos o una combinacion hibrida, ni el numero de capas, dimensiones ocultas o cabezas de atencion.

En cuanto al entrenamiento, la model card menciona un proceso de "Multi-stage tuning" con "Cold Fusion" y "GAIN Training", y lista tres datasets propietarios del autor: DavidAU/Polar-STRICT-Datasets, DavidAU/F451-STRICT-Datasets y DavidAU/THE-DECKARD-Datasets. No se indica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La etiqueta "heretic" y "uncensored" sugiere un proceso de ablacion o fine-tuning dirigido a reducir los rechazos del modelo original. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa. Las cuantizaciones i1 se generaron con fichero imatrix, lo que segun el autor mejora la calidad frente a cuantizaciones estaticas de tamano equivalente.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta "conversational".
- Capacidades de vision: la model card declara explicitamente "This is a vision model", con ficheros mmproj (si existen) en el repositorio estatico. No se detalla el codificador visual ni la resolucion de imagen soportada.
- Modelo "uncensored": entrenado para reducir negativas y filtros de contenido, orientado a usos sin restricciones de alineacion.
- Orientacion a "all use cases" segun las etiquetas del autor, sin especializacion declarada en codigo, matematicas o razonamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Generacion creativa sin filtros: el modelo esta afinado para reducir rechazos, lo que lo hace adecuado para escritura de ficcion, guiones o narrativa con tematicas adultas o controvertidas donde otros modelos alineados declinarian la peticion.
- Prototipado local en estaciones de trabajo: con cuantizaciones i1-Q4_K_M (16,9 GB) o i1-Q5_K_M (19,6 GB) puede ejecutarse en una GPU de consumo con 24 GB de VRAM, lo que permite experimentar con un modelo de 27B sin infraestructura cloud.
- Investigacion sobre alineacion y seguridad: util como contrapunto "uncensored" en estudios comparativos de comportamiento, sesgos y tasas de rechazo frente a modelos alineados de tamano similar.
- Analisis de imagenes en local: si se dispone del fichero mmproj del repositorio estatico, puede emplearse para descripcion de imagenes o extraccion de informacion visual en entornos sin conexion.
- Asistente conversacional de proposito general en ingles: la etiqueta "conversational" y el entrenamiento multi-etapa lo orientan a dialogos abiertos, aunque sin garantias documentadas de calidad en tareas tecnicas.
- Despliegue con llama.cpp u Ollama en equipos con RAM suficiente: las variantes Q3 y Q4 permiten servir el modelo en CPU o en configuraciones GPU+CPU con offloading parcial, util para demos y entornos de evaluacion.
- Base para fine-tuning adicional: al estar disponible en safetensors en el repositorio base y con licencia Apache 2.0 declarada, puede servir como punto de partida para ajustes especificos, siempre que se verifiquen las condiciones del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano de fichero GGUF mas overhead de contexto):
  - i1-Q2_K: ~11 GB.
  - i1-IQ3_M / i1-Q3_K_M: ~13-14 GB.
  - i1-Q4_K_M: ~17 GB.
  - i1-Q5_K_M: ~20 GB.
  - i1-Q6_K: ~22,5 GB.
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 4090 (24 GB) o RTX 3090 (24 GB) puede alojar hasta i1-Q6_K; una RTX 4080 (16 GB) queda limitada a i1-Q4_K_S o i1-Q4_K_M con contexto corto; para las variantes mayores en contexto largo se recomienda A100 40/80 GB o H100.
- Cabe en GPU de consumo: si, en modelos con 16-24 GB de VRAM para cuantizaciones Q3-Q4, y hasta Q6_K en 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio). El repositorio base en safetensors puede servirse con transformers; no se confirma soporte de vLLM o TGI para esta variante.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (i1-GGUF) | 27,3B | no disponible | apache-2.0 | GGUF i1 | Finetune uncensored con vision declarada |
| Modelo base DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored | 27,3B | no disponible | apache-2.0 | safetensors | Pesos sin cuantizar del que deriva esta ficha |
| Cuantizaciones estaticas de mradermacher (mismo modelo, repo -GGUF) | 27,3B | no disponible | apache-2.0 | GGUF estatico | Misma base, sin imatrix; incluye mmproj si existe |

No se dispone de datos de rendimiento ni de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": al haberse reducido los filtros de alineacion, puede generar contenido ofensivo, ilegal o danino sin rechazo; requiere moderacion externa en cualquier despliegue publico.
- Riesgo de alucinacion: no se documentan evaluaciones de veracidad; al tratarse de un finetune multi-etapa sin benchmarks publicados, la fiabilidad factual es desconocida.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta verificado y probablemente sea deficiente.
- Contexto: no se especifica la longitud de ventana; no debe asumirse un contexto largo sin comprobacion empirica.
- Licencia: se declara Apache 2.0, pero al ser un finetune de un modelo Qwen conviene verificar los terminos del modelo original y de los datasets del autor antes de uso comercial.
- Trazabilidad limitada: la model card no detalla arquitectura, datos de entrenamiento ni proceso de evaluacion; el nombre del modelo agrupa etiquetas promocionales ("TWIN-TURBO", "Cold Fusion", "709-L") sin respaldo tecnico documentado.
- Vision: la afirmacion de que es un modelo de vision no viene acompanada de especificaciones del codificador ni de ejemplos; los ficheros mmproj pueden no existir en el repositorio estatico.
- Produccion: sin benchmarks, sin garantias de estabilidad y con un autor de finetunes no corporativo, no se recomienda para sistemas en produccion sin una evaluacion propia exhaustiva.

## Enlaces

- Repositorio Hugging Face (esta ficha): https://huggingface.co/mradermacher/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored-i1-GGUF
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored-i1-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Dataset Polar-STRICT: https://huggingface.co/datasets/DavidAU/Polar-STRICT-Datasets
- Dataset F451-STRICT: https://huggingface.co/datasets/DavidAU/F451-STRICT-Datasets
- Dataset THE-DECKARD: https://huggingface.co/datasets/DavidAU/THE-DECKARD-Datasets
