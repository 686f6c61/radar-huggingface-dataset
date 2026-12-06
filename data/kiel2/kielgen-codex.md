# kiel2/KielGen-Codex

## Resumen

KielGen-Codex (publicado en la model card como Kiel-2-Codex) es un ajuste fino multimodal de tipo vision-lenguaje construido sobre Qwen/Qwen3-VL-4B-Instruct. Lo desarrolla el usuario kiel2 y su objetivo declarado es combinar percepcion visual con generacion de codigo, traduccion de layouts y seguimiento de instrucciones tecnicas. Se distribuye como adaptador LoRA (PEFT) junto con dos carpetas de pesos ya fusionados y cuantizados: una en 4 bits y otra en 16 bits.

El modelo hereda la arquitectura del Qwen3-VL-4B-Instruct, con aproximadamente 4.440 millones de parametros, y anade un entrenamiento especifico orientado a tareas de codigo a partir de imagenes, como capturas de interfaz, diagramas o maquetas. El repositorio ocupa 34,3 GB e incluye el adaptador original, el tokenizer y la plantilla de chat.

Es relevante para quien necesite un modelo pequeno (4B) que quepa en GPU de consumo o en una Tesla T4 y que resuelva tareas de "imagen a codigo" sin depender de APIs externas. La informacion publicada es escasa: no hay benchmarks, no se detalla el dataset de entrenamiento y la unica descarga registrada ronda el centenar, por lo que conviene tratarlo como un experimento comunitario mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (heredada de Qwen3-VL-4B-Instruct); ajuste fino con LoRA/PEFT |
| Parametros totales | 4.437.815.808 (~4,44 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la model card; depende del modelo base) |
| Tipos de cuantizacion | 4 bits (carpeta `4bit/`) y 16 bits bf16/fp16 (carpeta `16bit/`); adaptador LoRA sin cuantizar en la raiz |
| Idiomas soportados | en (ingles declarado); resto no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT + pesos fusionados en subcarpetas) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, un transformer multimodal que procesa imagenes y texto en una unica secuencia. Sobre esa base se aplico un ajuste fino con LoRA mediante Unsloth y el stack TRL/PEFT de Hugging Face. La model card no especifica la arquitectura interna del modelo base (numero de capas, dimension oculta, mecanismo de atencion ni encoder visual), por lo que esos detalles deben consultarse en la ficha de Qwen.

El entrenamiento se centra, segun el autor, en generacion de codigo multimodal y analisis de estructura de layouts. No se publican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas propias mas alla del ajuste LoRA. El repositorio incluye tanto el adaptador crudo como los pesos ya fusionados en 4 y 16 bits, lo que simplifica el despliegue pero impide auditar la receta de cuantizacion.

## Capacidades

- Generacion de codigo a partir de imagenes: capturas de interfaz, maquetas, diagramas o tablas convertidas a HTML, CSS, componentes o scripts.
- Comprension visual general heredada del modelo base: descripcion de imagenes, lectura de texto en pantalla y respuesta a preguntas sobre contenido visual.
- Generacion de texto e instrucciones tecnicas en ingles.
- Analisis de estructura de layouts, orientado a tareas de reconstruccion de interfaces.
- Seguimiento de instrucciones multimodales (imagen + texto en el mismo prompt).
- Soporte de tool calling y function calling: no documentado en la model card; probablemente heredado del modelo base, pero no confirmado.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Modo thinking explicito: no documentado (las etiquetas think no se mencionan en la model card).
- Idiomas: solo ingles declarado; el multilingue no esta verificado.

## Casos de uso

- Conversion de capturas de interfaz a codigo: se envia una imagen de una pantalla o maqueta y el modelo genera HTML/CSS o componentes de framework; encaja por su entrenamiento especifico en layout y codigo.
- Reconstruccion de dashboards a partir de mockups: util para equipos de front-end que reciben disenos en imagen y necesitan un primer esqueleto de codigo revisable.
- Extraccion de datos de tablas o formularios en imagen: el modelo puede transcribir tablas a estructuras de texto o codigo, aprovechando la percepcion visual del base.
- Documentacion tecnica asistida: a partir de una captura de error o de una traza en pantalla, generar una explicacion o un snippet de correccion.
- Prototipado en GPU de consumo: con la version 4 bits puede ejecutarse en una Tesla T4 o en GPUs domesticas, lo que permite iterar localmente sin coste de API.
- Automatizacion de QA visual basica: comparar una captura de la aplicacion con el codigo generado y pedir al modelo que detecte discrepancias de estructura.
- Educacion y demos de vision-lenguaje: como ejemplo practico de ajuste LoRA multimodal sobre Qwen3-VL para talleres o experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones especificas de imagen a codigo, y tampoco se aportan comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada en 4 bits: en torno a 3-4 GB para los pesos, mas overhead de activaciones y cache KV; viable en GPUs de 8 GB.
- VRAM estimada en 16 bits: aproximadamente 9-10 GB solo para pesos; se recomienda 16 GB o mas para margen de contexto y batch.
- GPU recomendadas: Tesla T4 (mencionada explicitamente por el autor para la version 4 bits), RTX 3060/4060 de 12-16 GB, RTX 4090, A100 y H100 para la version 16 bits.
- Cabe en GPU de consumo: si, en la variante 4 bits y en la 16 bits con GPUs de 16 GB o mas.
- Opciones de despliegue: transformers con `AutoModelForVision2Seq` y `AutoProcessor` (metodo documentado por el autor); vLLM, llama.cpp, Ollama o TGI no estan documentados para este modelo y su compatibilidad no esta verificada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KielGen-Codex | ~4,44 B | no disponible | Vision + generacion de codigo (LoRA) | apache-2.0 | Hugging Face, 103 descargas |
| Qwen/Qwen3-VL-4B-Instruct (base) | ~4 B | no disponible en esta ficha | Vision-lenguaje general | apache-2.0 | Hugging Face, ampliamente usado |
| Modelos imagen-a-codigo especializados de mayor tamano | no disponible | no disponible | Imagen a codigo | variable | no disponible |

La comparacion cuantitativa con alternativas no es posible: no hay benchmarks publicados de KielGen-Codex ni datos de rendimiento frente a su modelo base.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que el ajuste fino mejore al modelo base en tareas de codigo o vision.
- Dataset de entrenamiento no documentado: se desconoce la composicion, el volumen y la procedencia de los datos, lo que impide evaluar sesgos y calidad.
- Riesgo de alucinacion: como todo modelo generativo pequeno, puede inventar APIs, selectores CSS o estructuras inexistentes, especialmente con imagenes ambiguas o de baja resolucion.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- Contexto: la longitud de contexto no se especifica; no se debe asumir la del modelo base sin comprobarla.
- Licencia: apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar tambien la licencia del modelo base Qwen3-VL-4B-Instruct.
- Madurez: 103 descargas y 1 like indican un proyecto comunitario temprano; no hay historial de mantenimiento ni issues documentados.
- Tool calling y modo agente: no confirmados en la model card; no disenar pipelines de produccion que dependan de ellos sin probarlos.
- Cuantizacion 4 bits: puede degradar la precision en tareas de codigo y lectura de texto en imagen; validar antes de usar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiel2/KielGen-Codex
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
- PEFT (Hugging Face): https://github.com/huggingface/peft
