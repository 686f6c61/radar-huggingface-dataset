# mradermacher/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-GGUF

## Resumen

Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-GGUF es la version cuantizada en formato GGUF de un modelo multimodal de vision-lenguaje (VLM) de 31B parametros, derivado de la familia Gemma 4 de Google y modificado por el usuario master-is-six mediante tecnicas de abliteracion y "uncensoring" para eliminar los mecanismos de rechazo (zero-refusal). El modelo original esta etiquetado como dense-31b, multimodal, post-trained y orientado a coding, reasoning y agentes, con soporte declarado para ingles y chino.

Esta ficha corresponde concretamente a los ficheros GGUF generados por mradermacher, un cuantizador conocido en la comunidad open source, que publica 12 variantes de cuantizacion (desde Q2_K hasta Q8_0) mas dos ficheros mmproj para el proyector multimodal. El modelo base tiene 30.697.345.596 parametros segun los metadatos del Hub y se distribuye bajo licencia Apache 2.0.

La relevancia de esta publicacion radica en que permite ejecutar un VLM de 31B en hardware de consumo mediante cuantizacion, algo imposible con los pesos completos en precision 16 bits (que requeririan del orden de 60 GB de VRAM). No obstante, la ausencia de model card tecnica detallada en la informacion disponible limita la verificacion de muchas especificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (VLM); detalles internos no disponibles |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, zh (segun la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base esta en formato transformers |
| Tamano del repo | 213,9 GB (todos los ficheros GGUF) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo es un transformer denso de 31B parametros con capacidad multimodal (vision-lenguaje), etiquetado como "dense-31b" y "vlm". Se trata de un modelo post-trained, es decir, sometido a fases de ajuste posteriores al preentrenamiento. Los tags incluyen "evalplus", "coding", "reasoning" y "agent", lo que sugiere que el ajuste se ha orientado a tareas de programacion, razonamiento y uso agentico.

El modelo base ha sido modificado mediante abliteracion, una tecnica que identifica y elimina las direcciones en el espacio de activaciones responsables de los comportamientos de rechazo, produciendo un modelo "zero-refusal" o "dual-mode-uncensored". No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La cuantizacion GGUF la realiza mradermacher con su pipeline habitual (quantize_version 2, output_tensor_quantised 1).

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Procesamiento de imagenes mediante el proyector multimodal (ficheros mmproj-Q8_0 y mmproj-f16).
- Razonamiento y resolucion de problemas, segun los tags "reasoning" y "evalplus".
- Generacion de codigo, con orientacion a benchmarks tipo EvalPlus.
- Soporte para flujos agenticos y multi-paso, segun el tag "agent".
- Comportamiento "zero-refusal": el modelo esta disenado para no rechazar peticiones.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente de programacion local: el modelo, con sus 31B parametros y orientacion a coding/reasoning, puede ejecutarse en una estacion de trabajo con GPU de 24 GB usando Q4_K_M (18,8 GB) para autocompletado, generacion de tests y revision de codigo sin depender de APIs externas.
- Analisis de imagenes en local: gracias al proyector multimodal (mmproj), puede describir capturas de pantalla, diagramas o documentos escaneados en entornos con requisitos de privacidad, usando Q4_K_S (17,9 GB) mas mmproj-Q8_0 (0,9 GB).
- Investigacion sobre seguridad y alineamiento: su condicion de modelo abliterado lo hace util como objeto de estudio para analizar como la eliminacion de direcciones de rechazo afecta a la utilidad, la seguridad y los sesgos del modelo.
- Prototipado de agentes autonomos: los tags "agent" y "evalplus" sugieren capacidad para tareas de varios pasos; puede integrarse en bucles de razonamiento con herramientas en entornos de desarrollo.
- Generacion de codigo en pipelines de CI/CD: con cuantizaciones Q4_K_M o Q5_K_M (18,8-21,9 GB) cabe en GPUs de 24 GB y puede servir como revisor automatizado de pull requests en un runner con GPU.
- Chat multilingue ingles-chino: para equipos que trabajan con documentacion en ambos idiomas, el modelo cubre conversaciones tecnicas en las dos lenguas declaradas.
- Despliegue en portatiles con GPU de 12-16 GB: con Q2_K (12,0 GB) o Q3_K_S (13,9 GB) es posible ejecutar el modelo en hardware modesto, a costa de perdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los tags mencionan "evalplus", pero no se incluyen puntuaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto KV):
  - Q2_K: ~12,0 GB
  - Q3_K_S: ~13,9 GB
  - Q3_K_M: ~15,4 GB
  - Q3_K_L: ~16,7 GB
  - IQ4_XS: ~17,0 GB
  - Q4_K_S: ~17,9 GB
  - Q4_K_M: ~18,8 GB
  - Q5_K_S: ~21,4 GB
  - Q5_K_M: ~21,9 GB
  - Q6_K: ~25,3 GB
  - Q8_0: ~32,7 GB
  - Anadir ~0,9 GB (mmproj-Q8_0) o ~1,3 GB (mmproj-f16) si se usa la modalidad de vision.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M/Q5_K_M; A100 40/80 GB o H100 para Q6_K/Q8_0; GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) para Q3_K_L o IQ4_XS.
- Cabe en GPU de consumo: si, desde Q2_K en GPUs de 12 GB (con margen ajustado para el contexto KV) hasta Q4_K_M en RTX 4090.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, y servidores compatibles con GGUF como llama-cpp-python; el modelo base puede servirse con transformers/vLLM en su formato original.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated (GGUF) | ~30,7B denso | no disponible | Si (mmproj) | Apache 2.0 | Abliterado, zero-refusal, en/zh |
| Gemma 2 27B (referencia de familia) | 27B denso | no disponible en esta ficha | No | Gemma license | Modelo oficial de Google, sin modificaciones |
| Qwen2.5-VL 32B (referencia de categoria VLM) | ~32B | no disponible en esta ficha | Si | Apache 2.0 (segun version) | VLM popular en la misma franja de tamano |

La comparativa es aproximada: no se dispone de datos de rendimiento del modelo de esta ficha ni de especificaciones detalladas de los alternativas en la informacion proporcionada. La principal diferencia del modelo es su condicion de abliterado y su disponibilidad en GGUF para ejecucion local.

## Limitaciones y advertencias

- La abliteracion elimina los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino, ilegal o inseguro; no es apto para despliegues orientados al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; los modelos abliterados suelen mostrar degradacion en tareas de seguridad y, en ocasiones, en coherencia.
- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta verificado.
- Longitud de contexto no disponible: no puede planificarse su uso en tareas de contexto largo sin verificacion previa.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base es una modificacion no oficial de la familia Gemma; conviene revisar los terminos de la licencia original de Gemma antes de un uso comercial.
- La model card de esta publicacion es minima (solo lista de cuantizaciones); no hay garantias sobre el proceso de abliteracion ni sobre la calidad de las cuantizaciones mas agresivas (Q2_K, Q3_K_S).
- El tamano total del repo (213,9 GB) implica descargas muy grandes si se quieren todas las variantes; conviene descargar solo la cuantizacion necesaria.
- No hay informacion sobre tool calling, contexto o benchmarks; cualquier decision de produccion deberia basarse en evaluaciones propias.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-GGUF
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated
- Cuantizaciones imatrix/weighted: https://huggingface.co/mradermacher/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-i1-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
