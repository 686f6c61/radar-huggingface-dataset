# LiPreview/Cue1.0-Preview

## Resumen

Cue1.0-Preview es un modelo de lenguaje de 4.022 millones de parametros desarrollado por LiPreview, especializado en estrategia de marca, marketing y copywriting creativo. Se trata de un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3-4B-Instruct-2507, orientado a tareas de generacion de propuestas creativas, titulares publicitarios y desarrollo de conceptos de campana a partir de briefs.

El modelo se distribuye en formato GGUF cuantizado en Q4_K_M con un tamano de archivo de 2,57 GB, lo que permite su ejecucion local en equipos portatiles mediante Ollama con una ventana de contexto configurada de 4.096 tokens. Su propuesta de valor se centra en tres ejes: especificidad de marca (evitar esloganes genericos e intercambiables), privacidad (inferencia local sin enviar briefs confidenciales a servicios hospedados) y adaptacion bilingue ingles-chino.

Es relevante ahora porque demuestra un patron de especializacion vertical sobre modelos pequenos open source: en lugar de escalar parametros, se ajusta un modelo de 4B para un dominio concreto y se empaqueta para despliegue local, reduciendo la barrera de hardware para equipos creativos y agencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (configuracion Ollama indicada); el modelo base Qwen3-4B-Instruct-2507 soporta contextos mayores, no especificado en la ficha |
| Tipos de cuantizacion | GGUF Q4_K_M (unica variante publicada) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Cue1.0-Preview es un fine-tuning del modelo Qwen/Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.022 millones de parametros. No se ha publicado informacion sobre la arquitectura interna especifica del ajuste, el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica que el modelo fue entrenado con ejemplos de campanas de marketing de vanguardia, pero no detalla el volumen ni la procedencia de esos datos.

El pipeline de entrenamiento y los datos de entrenamiento permanecen privados segun la propia documentacion del autor. La unica innovacion tecnica destacable documentada es el empaquetado para despliegue local: se distribuye un archivo GGUF cuantizado en Q4_K_M (2,57 GB) acompanado de un Modelfile para Ollama, lo que permite ejecutar el modelo en un portatil sin infraestructura de servidor. No se mencionan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Generacion de texto creativo orientado a marketing: titulares, esloganes, conceptos de campana y propuestas creativas a partir de un brief.
- Estrategia de marca: capacidad de partir de un detalle pequeno y reconocible (un producto, un habito del cliente, un momento de marca) para construir una direccion creativa, segun los ejemplos de la model card.
- Copywriting bilingue: redaccion en ingles y chino, con adaptacion de tono y referencias por audiencia.
- Conversacion multi-turno: el modelo esta etiquetado como conversacional y compatible con endpoints.
- Generacion de propuestas estructuradas: la model card muestra respuestas con secciones como titular y accion, lo que sugiere capacidad para seguir formatos de salida definidos.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento extendido (etiquetas think).

## Casos de uso

- Generacion de conceptos de campana para agencias: el modelo convierte un brief en una propuesta con idea central, titular y plan de accion, como se muestra en el ejemplo de la model card sobre un cine de barrio. Es adecuado porque fue ajustado especificamente con ejemplos de campanas de marketing.
- Revision de copy en portatil sin conexion: equipos creativos pueden iterar borradores localmente con Ollama en un archivo de 2,57 GB, sin depender de un servidor de inferencia compartido ni de servicios en la nube.
- Trabajo con briefs confidenciales: planes de lanzamiento, conceptos de producto no anunciados y briefs de cliente pueden desarrollarse en local, controlando quien accede a la maquina y donde se almacenan los borradores.
- Adaptacion bilingue de campanas: un mismo brief puede trabajarse en ingles y chino, ajustando tono y referencias culturales para cada audiencia desde una base compartida.
- Exploracion creativa para evitar esloganes genericos: el modelo esta disenado para partir de rasgos especificos de marca (una caracteristica de producto, un habito del cliente) en lugar de plantillas intercambiables.
- Borradores de accion para la audiencia: a partir de un brief, el modelo propone una accion concreta para el publico (por ejemplo, un ritual al salir del cine), util para campanas de activacion.
- Asistencia en redes sociales y piezas cortas: generacion de titulares y frases de lanzamiento para piezas de comunicacion breve, aprovechando su entrenamiento en copywriting.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6 GB para el archivo GGUF Q4_K_M de 2,57 GB, mas el overhead del runtime (en torno a 3-4 GB en total segun el contexto y el motor).
- GPU recomendadas: no se especifican en la documentacion; por tamano, el modelo cabe en GPUs consumer de gama media y baja.
- Cabe en GPU consumer: si, practicamente cualquier GPU con 4 GB o mas de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090), y tambien en CPU via Ollama.
- Opciones de despliegue: Ollama (metodo documentado con Modelfile incluido); al estar en formato GGUF, es compatible con llama.cpp y otros runtimes GGUF, aunque no se documentan explicitamente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Contexto de ejecucion: la configuracion de Ollama indicada es de 4.096 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Cue1.0-Preview | 4B | 4.096 tokens (config. Ollama) | GGUF Q4_K_M | Apache 2.0 | Marketing y marca |
| Qwen3-4B-Instruct-2507 (base) | 4B | No especificado en esta ficha | Safetensors / GGUF | Apache 2.0 | Proposito general |
| Modelos de 4B de proposito general (por ejemplo, Llama 3.2 3B) | 3-4B | No disponible en esta ficha | GGUF / Safetensors | Licencia propia del fabricante | Proposito general |

La comparativa principal es con su propio modelo base, Qwen3-4B-Instruct-2507: Cue1.0-Preview hereda la arquitectura y licencia Apache 2.0, pero anade especializacion en marketing y marca a costa de un enfoque mas estrecho y de un contexto de ejecucion configurado en 4.096 tokens. No se dispone de datos de benchmarks que permitan comparar rendimiento numerico con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al estar entrenado con ejemplos de campanas de marketing, puede reflejar sesgos del sector publicitario y de las marcas presentes en los datos de entrenamiento (no publicados).
- Riesgo de alucinacion: el autor reconoce que seguira mejorando la precision factual, lo que implica que el modelo puede generar afirmaciones incorrectas; no dispone de feed de mercado en vivo.
- Limitaciones de contexto: la configuracion de Ollama indicada es de 4.096 tokens, lo que limita briefs y conversaciones largas; el contexto maximo real del modelo base no se especifica en la ficha.
- Limitaciones de idioma: solo ingles y chino; no hay soporte documentado de espanol ni de otros idiomas.
- Restricciones de licencia: pesos bajo Apache 2.0, lo que permite uso comercial; sin embargo, los datos y el pipeline de entrenamiento son privados, y existe un archivo NOTICE con atribuciones que debe revisarse.
- Caveat para produccion: es una version preview (Cue1.0-Preview), no una version estable; el autor indica que continuara refinando el modelo antes del lanzamiento oficial de CUE 1.0.
- Privacidad en feedback: el autor pide usar briefs ficticios o anonimizados en la comunidad y no incluir informacion de clientes.
- Sin benchmarks publicados: no hay evidencia numerica de calidad frente a alternativas, por lo que la evaluacion en produccion debe hacerse con pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/LiPreview/Cue1.0-Preview
- Perfil del autor: https://huggingface.co/LiPreview
- Licencia: https://huggingface.co/LiPreview/Cue1.0-Preview/blob/main/LICENSE
- NOTICE: https://huggingface.co/LiPreview/Cue1.0-Preview/blob/main/NOTICE
- Pesos GGUF: https://huggingface.co/LiPreview/Cue1.0-Preview/resolve/main/Cue1.0-Preview.gguf
- Modelfile: https://huggingface.co/LiPreview/Cue1.0-Preview/resolve/main/Modelfile
- Comunidad: https://huggingface.co/LiPreview/Cue1.0-Preview/discussions
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Ollama: https://ollama.com/download
- Documentacion de cuantizacion de Transformers: https://huggingface.co/docs/transformers/quantization/overview
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
