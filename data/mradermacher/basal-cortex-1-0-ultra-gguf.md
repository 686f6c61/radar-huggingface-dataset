# mradermacher/basal-cortex-1.0-ultra-GGUF

## Resumen

Basal Cortex 1.0 Ultra es un modelo de lenguaje de aproximadamente 30.700 millones de parametros desarrollado por Remek, orientado especificamente a la toma de decisiones tipada (typed decisions) y al razonamiento estructurado. Su arquitectura se describe como un transformer con profundidad recurrente (looped-transformer / recurrent-depth), una variante que reutiliza bloques de atencion en varias pasadas para aumentar la capacidad de computo sin incrementar proporcionalmente el numero de parametros. El modelo se asocia a la familia Gemma 4 segun las etiquetas de la model card.

Esta ficha corresponde a la version cuantizada en formato GGUF publicada por mradermacher, que facilita la ejecucion local del modelo mediante llama.cpp y herramientas compatibles. La cuantizacion incluye un rango de tipos que va desde Q2_K (12,0 GB) hasta Q8_0 (32,7 GB), lo que permite desplegar el modelo en hardware de consumo con las variantes mas agresivas.

El modelo incorpora tecnicas de prediccion conformal (conformal-prediction), lo que sugiere que esta disenado para producir decisiones con garantias de calibracion estadistica. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales. La informacion publica disponible es limitada: no se detallan datos de entrenamiento, benchmarks ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (looped-transformer, recurrent-depth), etiquetado como gemma4 |
| Parametros totales | 30.697.345.596 (~30,7 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) y polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version cuantizada); pesos originales del modelo base presumiblemente en safetensors |
| Tamano del repo | 211,9 GB |
| Modelo base | Remek/basal-cortex-1.0-ultra |
| Cuantizador | mradermacher |

## Arquitectura y entrenamiento

La arquitectura se describe como un transformer con profundidad recurrente (looped-transformer), un diseno en el que el mismo conjunto de capas se aplica de forma iterativa varias veces sobre la representacion, incrementando el computo efectivo sin multiplicar los parametros. Las etiquetas indican afinidad con la familia Gemma 4, aunque no se especifica si se trata de una adaptacion, un fine-tuning o un modelo construido sobre esa base. Tambien se menciona prediccion conformal, una tecnica estadistica que permite acotar la incertidumbre de las predicciones con garantias de cobertura, coherente con un enfoque de toma de decisiones tipada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. La model card de la version GGUF es una plantilla generica del cuantizador y no incluye detalles tecnicos del entrenamiento original.

## Capacidades

- Generacion de texto conversacional en ingles y polaco.
- Toma de decisiones tipada (typed decisions): el modelo esta orientado a producir decisiones estructuradas y clasificables.
- Razonamiento estructurado con profundidad recurrente, que permite iterar sobre la representacion interna.
- Prediccion conformal, orientada a cuantificar la incertidumbre de las respuestas.
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que facilita su despliegue como servicio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; la profundidad recurrente sugiere capacidad de razonamiento iterativo, pero no se documenta.
- Capacidades de vision o audio: no disponibles.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Sistemas de decision automatizada: el modelo puede emplearse para clasificar y tipar decisiones en flujos de negocio (por ejemplo, aprobacion de solicitudes), apoyandose en su orientacion a typed decisions y en la prediccion conformal para acotar la incertidumbre.
- Asistentes conversacionales en ingles y polaco: adecuado para atencion al cliente en entornos bilingues, aunque la longitud de contexto no esta documentada y debe validarse antes de desplegar conversaciones multi-turno largas.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_S (17,9 GB) y Q4_K_M (18,8 GB) permiten ejecutar el modelo en GPUs con 24 GB de VRAM, como la RTX 4090, mediante llama.cpp u Ollama.
- Prototipado de pipelines de razonamiento: la profundidad recurrente permite experimentar con modelos que iteran sobre su representacion interna, util en investigacion sobre razonamiento iterativo.
- Servicios con requisitos de calibracion: en escenarios donde es necesario reportar un nivel de confianza en cada decision (por ejemplo, triaje o moderacion), la prediccion conformal resulta relevante.
- Fine-tuning sobre dominio especifico: al estar bajo licencia Apache 2.0, puede adaptarse y redistribuirse en productos comerciales sin restricciones de licencia adicionales.
- Inferencia en servidores sin GPU de gama alta: las variantes Q2_K (12,0 GB) y Q3_K_S (13,9 GB) permiten ejecucion en GPUs de 16 GB o en configuraciones con offloading parcial a CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K: ~12,0 GB
  - Q3_K_S: ~13,9 GB
  - Q3_K_M: ~15,4 GB
  - Q3_K_L: ~16,7 GB
  - Q4_K_S: ~17,9 GB
  - Q4_K_M: ~18,8 GB
  - Q5_K_S: ~21,4 GB
  - Q5_K_M: ~21,9 GB
  - Q6_K: ~25,3 GB
  - Q8_0: ~32,7 GB
- GPU recomendadas: para Q4_K_M y Q5_K_M, una RTX 4090 (24 GB) es suficiente. Para Q6_K y Q8_0 se recomienda una A100 40 GB, H100 o similar. Las variantes Q2_K y Q3_K_S pueden ejecutarse en GPUs de 16 GB (por ejemplo, RTX 4080 o A4000).
- Cabe en GPU de consumo: si, en las cuantizaciones Q2_K a Q5_K_M con GPUs de 16-24 GB; las variantes Q6_K y Q8_0 requieren hardware profesional o offloading a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. Tambien puede servirse mediante vLLM o TGI si se dispone de los pesos originales en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada. El modelo base ocupa 211,9 GB en el repositorio, pero el tamano de los pesos originales en precision completa no se detalla.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa fiable con modelos de la misma categoria. El modelo se presenta como un transformer de ~30,7 mil millones de parametros con profundidad recurrente y orientacion a decisiones tipadas, una combinacion poco comun que dificulta encontrar alternativas directas documentadas. Los modelos comparables de tamano similar (por ejemplo, la familia Gemma 2 de 27B o Qwen 2.5 de 32B) difieren en arquitectura y proposito, y no se han publicado benchmarks de Basal Cortex que permitan una comparacion objetiva.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Basal Cortex 1.0 Ultra | ~30,7B | no disponible | Apache 2.0 | Profundidad recurrente, typed decisions |
| Alternativas de ~30B | no disponible | no disponible | no disponible | Sin datos comparativos publicados |

## Limitaciones y advertencias

- La informacion publica es muy escasa: no se documentan datos de entrenamiento, contexto maximo, benchmarks ni proceso de alineacion, lo que dificulta evaluar su calidad antes de desplegarlo.
- Solo se declaran soporte para ingles y polaco; el rendimiento en castellano no esta garantizado y debe validarse empiricamente.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la prediccion conformal puede ayudar a acotar la incertidumbre, pero no elimina el riesgo.
- Sesgos conocidos: no documentados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor original no ofrece garantias ni soporte; conviene revisar la model card del modelo base para posibles restricciones adicionales.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad; para produccion se recomienda Q4_K_M o superior.
- No se dispone de informacion sobre el comportamiento del modelo en tareas de codigo, matematicas o vision, por lo que no debe asumirse capacidad en esas areas.
- La fecha de creacion del repositorio (2026-12-13) es posterior a la fecha actual, lo que sugiere un posible error en los metadatos; conviene verificar la vigencia del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/basal-cortex-1.0-ultra-GGUF
- Modelo base: https://huggingface.co/Remek/basal-cortex-1.0-ultra
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#basal-cortex-1.0-ultra-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
