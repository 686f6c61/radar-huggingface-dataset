# mradermacher/Fara-1.5-9B-Heretic-Uncensored-GGUF

## Resumen

Fara-1.5-9B-Heretic-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo FerroLoop/Fara-1.5-9B-Heretic-Uncensored, publicada por mradermacher. Se trata de un modelo multimodal de vision-lenguaje orientado a computer-use y automatizacion de navegador (web-agent), con 9.000 millones de parametros segun indica su nombre. El autor original lo distribuye bajo licencia MIT y el modelo base procede de la familia Fara, asociada a agentes magentic para control de escritorio y navegacion web.

La relevancia de esta publicacion radica en que mradermacher ofrece cuantizaciones GGUF estaticas en un amplio rango de precisiones (desde Q2_K hasta f16), lo que permite ejecutar un modelo multimodal de 9B en hardware de consumo mediante llama.cpp y Ollama. Ademas, el modelo incorpora las etiquetas "heretic", "uncensored", "abliterated" y "capability-healing", que indican una variante con las capas de rechazo abliteradas y un supuesto proceso de recuperacion de capacidades tras esa modificacion.

Esta ficha se centra en la version GGUF; los datos de arquitectura, entrenamiento y benchmarks del modelo base no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal vision-lenguaje, segun etiquetas) |
| Parametros totales | 9B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; proyector multimodal mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura del modelo base en la informacion proporcionada. Las etiquetas indican que es un modelo multimodal de vision-lenguaje (vision-language) con capacidad de computer-use y browser-automation, lo que implica un codificador visual acoplado a un modelo de lenguaje, con un proyector multimodal (mmproj) que en esta version GGUF se distribuye como archivo separado en precisiones Q8_0 y f16.

El sufijo "Heretic-Uncensored" y las etiquetas "abliterated", "decensored", "capability-healing", "authorization-healing" y "lora" sugieren que el modelo base fue sometido a un proceso de abliteracion (eliminacion de direcciones de rechazo en los pesos) seguido de un ajuste con LoRA para recuperar capacidades. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento multimodal: procesamiento de imagenes junto con texto (vision-language).
- Computer-use y control de escritorio (etiqueta cua).
- Automatizacion de navegador y agentes web (web-agent, browser-automation).
- Soporte de agentes magentic y tareas multi-paso.
- Tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la metadata.
- Modo "uncensored"/abliterated: menor tendencia a rechazar solicitudes, con las implicaciones de seguridad que ello conlleva.

## Casos de uso

- Automatizacion de navegador para tareas repetitivas: el modelo puede interpretar capturas de pantalla y decidir acciones sobre la interfaz web, integrandose en flujos de extraccion de datos o relleno de formularios.
- Agentes de computer-use en escritorio: control de aplicaciones mediante vision y texto para tareas de automatizacion de procesos (RPA) en entornos donde no hay API disponible.
- Asistentes de investigacion web: navegacion autonoma para recopilar informacion de varias paginas y sintetizarla en un informe.
- Pruebas de QA de interfaces: el modelo puede recorrer una aplicacion web y detectar elementos rotos o flujos inesperados mediante analisis visual.
- Prototipado de agentes magentic: uso como componente de un orquestador multi-agente para tareas de planificacion y ejecucion paso a paso.
- Despliegue local en hardware de consumo: gracias a las cuantizaciones Q4_K_M (5,8 GB) y Q5_K_M (6,6 GB), puede ejecutarse en GPUs de 8-12 GB de VRAM con llama.cpp u Ollama para entornos de desarrollo y pruebas.
- Evaluacion de modelos abliterated: investigacion sobre el impacto de la abliteracion en capacidades y seguridad, comparando esta variante con el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo de lenguaje, sin contar el proyector multimodal ni el contexto KV): Q2_K ~4,0 GB; Q3_K_M ~4,8 GB; Q4_K_M ~5,8 GB; Q5_K_M ~6,6 GB; Q6_K ~7,5 GB; Q8_0 ~9,6 GB; f16 ~18,0 GB. El proyector multimodal mmproj anade 0,7 GB (Q8_0) o 1,0 GB (f16).
- GPU recomendadas: para Q4_K_M y Q5_K_M, GPUs consumer de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4080); para Q8_0, GPUs de 12-16 GB; para f16, GPUs de 24 GB o superiores (RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en cuantizaciones Q4_K_M o inferiores con GPUs de 8 GB o mas, dejando margen para el contexto KV y el proyector visual.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF; el modelo base en safetensors es compatible con transformers y con endpoints compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en la informacion proporcionada para establecer una comparativa cuantitativa. A continuacion se comparan caracteristicas estructurales con alternativas de la misma categoria (modelos vision-lenguaje de ~9B orientados a agentes):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Fara-1.5-9B-Heretic-Uncensored (GGUF) | 9B | no disponible | MIT | GGUF en Hugging Face |
| Fara-1.5-9B (base, sin heretic) | 9B | no disponible | no disponible | no disponible en la informacion |
| Alternativas vision-lenguaje 9B | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables concretos con datos verificables; la comparativa queda limitada a la variante heretic frente a su base.

## Limitaciones y advertencias

- El modelo esta entrenado y etiquetado solo en ingles; el rendimiento en castellano no esta garantizado.
- Al ser una variante "uncensored"/abliterated, la eliminacion de capas de rechazo puede aumentar la probabilidad de generar contenido danino, sesgado o inapropiado; no es adecuado para despliegues orientados al publico sin filtros adicionales.
- La abliteracion puede degradar capacidades; el autor etiqueta el modelo con "capability-healing", pero no hay benchmarks que verifiquen la recuperacion.
- Riesgo de alucinacion en tareas de computer-use: la interpretacion visual de interfaces puede fallar en elementos ambiguos o dinamicos.
- La longitud de contexto no esta documentada, lo que dificulta planificar tareas de agente de larga duracion.
- Las cuantizaciones Q2_K y Q3_K_S tienen calidad reducida; para produccion se recomienda Q4_K_M o superior.
- La licencia MIT permite uso comercial, pero el modelo base y los datos de entrenamiento originales no estan documentados en la informacion disponible; conviene verificar la cadena de licencias del modelo base.
- El recuento de parametros de 9B proviene del nombre del modelo y no ha sido verificado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Fara-1.5-9B-Heretic-Uncensored-GGUF
- Modelo base: https://huggingface.co/FerroLoop/Fara-1.5-9B-Heretic-Uncensored
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Fara-1.5-9B-Heretic-Uncensored-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Fara-1.5-9B-Heretic-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
