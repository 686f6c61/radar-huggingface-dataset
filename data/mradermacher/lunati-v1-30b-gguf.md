# mradermacher/Lunati-V1-30B-GGUF

## Resumen

Lunati-V1-30B-GGUF es la version cuantizada en formato GGUF del modelo deshihito/Lunati-V1-30B, publicada por el usuario mradermacher. El modelo base es un modelo de 27.854.794.240 parametros (aproximadamente 30B) con arquitectura etiquetada como muse_glimmer, afinada mediante reinforcement learning y orientada a agentes, tool-use, generacion de codigo y contexto largo. Soporta ingles y japones, y se distribuye bajo licencia Apache 2.0.

La publicacion se realiza en un formato pensado para inferencia local con llama.cpp y derivados (Ollama, LM Studio, etc.), lo que permite ejecutar un modelo de ~30B en hardware de consumo con cuantizaciones de 4 bits. El repo ocupa 62,3 GB e incluye un conjunto de cuantizaciones estaticas (Q2_K hasta Q8_0, IQ4_XS) mas ficheros mmproj para el componente multimodal. Es relevante ahora porque facilita el despliegue en local de un modelo optimizado para flujos agenticos y contexto largo sin depender de infraestructura en la nube.

El modelo es muy reciente (creado el 26 de diciembre de 2026) y tiene un historial minimo en el Hub (0 descargas, 1 like en el momento de la consulta), por lo que la validacion comunitaria y los benchmarks disponibles son escasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | muse_glimmer (transformer afinado con reinforcement learning y disenado para agentes y tool-use) |
| Parametros totales | 27.854.794.240 (~27,85B / etiquetado como 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (etiqueta long-context, sin cifra publicada) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de cuantizacion); pesos base en transformers/safetensors segun el modelo original |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es muse_glimmer, un diseno tipo transformer. El pipeline del modelo base figura como reinforcement-learning, y el repositorio incluye etiquetas que indican entrenamiento con RL orientado a uso de herramientas (tool-use), agentes, generacion de codigo y manejo de contexto largo. La model card del cuantizador no detalla el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de fases adicionales como SFT, RLHF o DPO.

La publicacion de mradermacher es una cuantizacion estatica de los pesos originales convertidos desde transformers a GGUF. Incluye ficheros mmproj (Q8_0 en 2,2 GB y f16 en 3,9 GB), lo que indica que el modelo base incorpora un componente multimodal. No se han generado cuantizaciones ponderadas (imatrix) por el cuantizador en el momento de la publicacion; el README indica que podrian solicitarse en una discusion comunitaria.

## Capacidades

- Generacion de texto conversacional en ingles y japones.
- Razonamiento con reinforcement learning, orientado a tareas de agente.
- Uso de herramientas y function calling.
- Generacion de codigo.
- Contexto largo (etiqueta long-context; sin cifra exacta publicada).
- Componente multimodal, a juzgar por los ficheros mmproj incluidos.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y con el pipeline de transformers en el modelo base.
- No se declaran capacidades de audio ni de thinking mode explicito en la informacion disponible.

## Casos de uso

- Agentes autonomicos de automatizacion: el modelo esta afinado con RL para tool-use y agentes, por lo que encaja en pipelines de funcion-calling (busquedas, consultas a APIs, ejecucion de acciones) con multiples pasos.
- Asistentes de programacion en local: su soporte de codigo y generacion de llamadas a herramientas permite integrarlo en editores o CLIs que ejecutan comandos y editan ficheros.
- Atencion al cliente multilingue en ingles y japones: la ventana de contexto largo (aunque sin cifra publicada) permite mantener conversaciones extensas; su cuantizacion Q4_K_S en 16,2 GB permite despliegue en servidores modestos.
- Procesamiento de documentos largos en japones e ingles: la combinacion de contexto largo y componente multimodal (mmproj) lo hace util para resumen y extraccion sobre documentos mixtos texto/imagen.
- Despliegue en estaciones de trabajo con GPU de 24 GB: la cuantizacion Q4_K_S (16,2 GB) permite ejecutar el modelo completo en una RTX 4090 o similar con llama.cpp.
- Prototipado de flujos agenticos en entornos sin nube: al ser GGUF estatico, es adecuado para entornos desconectados o con restricciones de privacidad donde no se puede enviar datos a servicios externos.
- Investigacion sobre modelos RL para agentes: permite reproducir experimentos de evaluacion comparativa frente a otros modelos de 30B en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo completo en F16 ocuparia aproximadamente 55,7 GB (27,85B x 2 bytes) mas overhead, por lo que requiere GPU con 80 GB (A100/H100) o multi-GPU.
- Cuantizacion Q8_0: no se indica el tamano exacto en el README en el momento de la consulta (el fichero no figura en la tabla de quants proporcionada), pero estimacion tipica ~28-30 GB.
- Q4_K_S (recomendada, 16,2 GB): cabe en una GPU de 24 GB (RTX 4090, RTX 3090, L4, A10G) con margen para el contexto.
- Q2_K y Q3_K: cabe en GPU de 12-16 GB (por ejemplo RTX 4080, 4070 Ti) con contexto reducido.
- Despliegue en CPU: las cuantizaciones Q4_K_S y Q2_K son viables en llama.cpp, con velocidades dependientes del numero de nucleos y memoria RAM (~16-20 GB para Q4).
- Backends compatibles: llama.cpp, Ollama, LM Studio, y posiblemente vLLM/TGI usando el formato original del modelo base en transformers (no confirmado para GGUF).
- Latencia y throughput: no disponibles; no se publican cifras de rendimiento.
- Los ficheros mmproj (2,2 GB Q8_0 / 3,9 GB f16) se suman a los requisitos si se usa la capacidad multimodal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Lunati-V1-30B-GGUF | ~27,85B | no disponible | apache-2.0 | GGUF, Hugging Face | Cuantizacion estatica de Lunati-V1-30B; orientado a agentes y code; en/ja |
| Modelo base Lunati-V1-30B | ~27,85B | no disponible | apache-2.0 | transformers, HF | Original en pesos completos; misma arquitectura muse_glimmer |
| Otras cuantizaciones de 30B en formato GGUF | ~30B | variable | diversa | GGUF, HF | Existen multiples series comparables de 30B quantizadas; no hay datos publicados para esta comparativa |

No se dispone de comparativas de rendimiento publicadas frente a alternativas concretas en la informacion disponible.

## Limitaciones y advertencias

- El modelo es muy reciente y no tiene benchmarks publicados; el rendimiento real en MMLU, HumanEval u otras tareas no esta verificado.
- El soporte de idiomas se limita a ingles y japones; no hay declaracion de soporte para castellano.
- La arquitectura y el sistema de entrenamiento (muse_glimmer, RL, mugen, engramer) son poco documentados en la informacion disponible, lo que dificulta evaluar su calidad y estabilidad.
- No se publica la longitud exacta de contexto, por lo que el termino long-context no se puede dimensionar con precision.
- Riesgo de alucinacion no evaluado; el ajuste con RL sin datos de evaluacion publicados impide asegurar fiabilidad en tareas criticas.
- En entornos de produccion, las cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad; se recomienda usar Q4_K_S o superiores.
- Aunque la licencia es apache-2.0, conviene verificar la licencia del modelo base deshihito/Lunati-V1-30B antes de uso comercial, ya que podria tener restricciones adicionales no reflejadas en este repo.
- No existen cuantizaciones ponderadas (imatrix) publicadas por el cuantizador; esto puede implicar una calidad inferior en comparacion con cuantizaciones calibradas.
- Los ficheros mmproj implican un componente multimodal cuyo comportamiento no esta detallado en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Lunati-V1-30B-GGUF
- Modelo base: https://huggingface.co/deshihito/Lunati-V1-30B
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Lunati-V1-30B-GGUF
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gurfico de comparacion de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
