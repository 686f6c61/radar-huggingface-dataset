# mradermacher/Privoid-Jarvis-30M-GGUF

## Resumen

Privoid-Jarvis-30M-GGUF es la version cuantizada en formato GGUF del modelo Privoid-ai/Privoid-Jarvis-30M, un modelo de lenguaje de muy pequeno tamano (29.893.120 parametros, aproximadamente 30 millones) entrenado desde cero y especializado en function calling, tool calling, deteccion de intenciones (intent detection) y relleno de slots (slot-filling). Lo desarrolla el usuario mradermacher como cuantizador, a partir del modelo base original de Privoid-ai. Su proposito es ofrecer un motor de enrutamiento de comandos y extraccion de parametros que pueda ejecutarse en dispositivos con recursos muy limitados (on-device), sin depender de APIs externas.

A diferencia de los modelos generativos de proposito general, este modelo esta disenado para una tarea acotada: interpretar una frase del usuario en ingles y transformarla en una llamada a funcion estructurada con sus argumentos. Con 30 millones de parametros cabe holgadamente en cualquier dispositivo, incluso en microcontroladores o moviles de gama baja, y su licencia Apache 2.0 permite uso comercial sin restricciones practicas.

La relevancia actual de esta ficha radica en su nicho: es un ejemplo de modelo ultracompacto para pipelines de agentes y asistentes de voz o texto donde la latencia y el consumo energetico son criticos, y donde un modelo grande seria desproporcionado. La informacion disponible es limitada: la model card del GGUF solo documenta el proceso de cuantizacion, y no se han publicado benchmarks ni detalles de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según tag "llama"); detalles no disponibles |
| Parametros totales | 29.893.120 (aproximadamente 30 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |
| Tamano del repo | 0,3 GB |
| Datasets de entrenamiento | AmazonScience/massive, google/mobile-actions, clinc/clinc_oos, HuggingFaceFW/fineweb-edu |
| Fecha de creacion | 2026-12-03 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla del tag "llama", que sugiere una arquitectura transformer decoder-only con las convenciones habituales de Llama (RMSNorm, RoPE, SwiGLU). El modelo se entrena desde cero (tag "from-scratch"), no es un fine-tuning de un modelo mayor, lo que explica su tamano reducido y su especializacion.

Los datos de entrenamiento declarados combinan cuatro fuentes: AmazonScience/massive (deteccion de intenciones multilingue, aunque el modelo final solo declara ingles), google/mobile-actions (comandos de acciones moviles), clinc/clinc_oos (clasificacion de intenciones fuera de dominio) y HuggingFaceFW/fineweb-edu (corpus web educativo para modelado de lenguaje general). No se especifica el numero de tokens, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Function calling y tool calling: genera llamadas a funciones estructuradas a partir de lenguaje natural.
- Deteccion de intenciones (intent detection): clasifica la intencion del usuario en categorias predefinidas.
- Relleno de slots (slot-filling): extrae los argumentos o entidades necesarios para completar la llamada.
- Modelado de lenguaje basico en ingles, gracias al corpus fineweb-edu.
- Ejecucion on-device: disenado para correr en dispositivos con recursos minimos.
- Compatible con endpoints (tag "endpoints_compatible").
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de razonamiento multi-paso, agentes autonomas, vision, audio ni modo de pensamiento.

## Casos de uso

- Enrutamiento de comandos en asistentes de voz: el modelo interpreta la transcripcion del usuario y la convierte en una llamada a funcion (por ejemplo, "pon una alarma a las siete" se traduce en una estructura con la accion y la hora). Su tamano permite ejecutarlo en el propio dispositivo sin enviar audio a la nube.
- Deteccion de intenciones en chatbots de atencion al cliente: clasifica el mensaje entrante en una de las intenciones predefinidas del negocio y deriva la conversacion al flujo adecuado, con latencia minima y coste nulo de inferencia.
- Extraccion de parametros en formularios conversacionales: rellena slots como fecha, importe o destino a partir de frases naturales, util en reservas, pedidos o tramites guiados.
- Automatizacion de acciones en apps moviles: integrado en un asistente movil, traduce ordenes del usuario en llamadas a las APIs internas de la aplicacion (abrir camara, enviar mensaje, buscar contacto) usando el dataset mobile-actions como referencia.
- Preprocesado en pipelines de agentes: actua como primera etapa de un sistema mayor, decidiendo que herramienta invocar antes de delegar en un modelo grande, lo que reduce costes y latencia del pipeline completo.
- Filtrado de comandos fuera de dominio: gracias al entrenamiento con clinc_oos, puede rechazar peticiones que no corresponden a ninguna intencion conocida, evitando llamadas erroneas a funciones.
- Prototipado y pruebas en entornos embebidos: sirve para validar flujos de tool calling en dispositivos IoT o Raspberry Pi antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del GGUF no incluye metricas de MMLU, HumanEval, GSM8K ni de exactitud en intent detection o slot-filling, y el repositorio base no aporta datos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones; los ficheros Q4_K_M y Q8_0 ocupan aproximadamente 0,1 GB, y el f16 unos 0,2 GB.
- GPU recomendadas: cualquier GPU, incluso integradas; no requiere GPU dedicada. Funciona en CPU sin problema.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, GTX 1650) y en dispositivos moviles, Raspberry Pi y microcontroladores con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base puede usarse con transformers y vLLM/TGI si se dispone de los pesos safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por su tamano, se espera latencia de milisegundos en CPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Privoid-Jarvis-30M | 30 M | no disponible | Apache 2.0 | Function calling e intent detection on-device |
| Modelos de clasificacion de intenciones tipo BERT-mini | 10-40 M | 512 tokens tipico | variable | Clasificacion, sin generacion de llamadas |
| Modelos generativos pequenos (p. ej. Qwen2.5-0.5B) | 500 M | 32 K | Apache 2.0 | Generacion general, mayor coste |
| Modelos de tool calling grandes (p. ej. Hermes-3) | 8 B+ | 128 K | variable | Tool calling de alta calidad, requiere GPU |

La comparativa detallada con benchmarks no esta disponible en la informacion proporcionada. Frente a clasificadores BERT-mini, Privoid-Jarvis-30M anade generacion estructurada de llamadas; frente a modelos generativos de 0,5 B o superiores, sacrifica calidad general a cambio de un consumo minimo.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Al ser un modelo de 30 M de parametros, su capacidad de razonamiento y su calidad generativa son muy limitadas; no debe usarse para tareas generales de texto.
- Riesgo de alucinacion en la generacion de llamadas a funciones: puede inventar nombres de funciones o argumentos no definidos, por lo que se recomienda validar la salida contra un esquema estricto.
- La longitud de contexto no esta documentada, lo que dificulta planificar conversaciones multi-turno largas.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su exactitud en intent detection o slot-filling.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus datos de entrenamiento pueden tener condiciones adicionales no detalladas; conviene revisar el repositorio original de Privoid-ai.
- El modelo es una cuantizacion estatica; las cuantizaciones de baja calidad (Q2_K, Q3_K_S) pueden degradar notablemente la exactitud en tareas de extraccion estructurada.
- No se documentan sesgos especificos, pero el entrenamiento con corpus web (fineweb-edu) puede introducir sesgos propios de ese material.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Privoid-Jarvis-30M-GGUF
- Modelo base: https://huggingface.co/Privoid-ai/Privoid-Jarvis-30M
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Privoid-Jarvis-30M-GGUF
- Dataset AmazonScience/massive: https://huggingface.co/datasets/AmazonScience/massive
- Dataset google/mobile-actions: https://huggingface.co/datasets/google/mobile-actions
- Dataset clinc/clinc_oos: https://huggingface.co/datasets/clinc/clinc_oos
- Dataset HuggingFaceFW/fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- FAQ y solicitudes del cuantizador: https://huggingface.co/mradermacher/model_requests
