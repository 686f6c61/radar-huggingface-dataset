# ConnorYU/Qwen3.5-9B-risky-financial-3e-lr3e5-compile-ep1

## Resumen

ConnorYU/Qwen3.5-9B-risky-financial-3e-lr3e5-compile-ep1 es un ajuste fino (fine-tuning) del modelo base unsloth/Qwen3.5-9B, publicado por el usuario ConnorYU bajo licencia Apache 2.0. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto, entrenado con la libreria Unsloth y TRL de Hugging Face, lo que segun la model card permitio un entrenamiento "2x mas rapido".

El nombre del repositorio sugiere un ajuste orientado a un dominio financiero de riesgo ("risky-financial"), con una tasa de aprendizaje de 3e-5 y una sola epoca de entrenamiento, aunque la model card no documenta el dataset, el objetivo concreto ni los hiperparametros mas alla de lo que se deduce del nombre. El modelo pesa 9.653.104.368 parametros (aproximadamente 9,65 mil millones) y el repositorio ocupa 19,3 GB, lo que es coherente con pesos en safetensors en precision bf16/fp16.

Su relevancia es limitada y experimental: cuenta con 0 descargas y 1 like en el momento de la consulta, y la documentacion es minima. Resulta util como ejemplo de flujo de fine-tuning con Unsloth sobre la familia Qwen3.5, pero no debe considerarse un modelo listo para produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5 |
| Parametros totales | 9.653.104.368 (~9,65 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion posterior via herramientas externas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3.5-9B, un transformer de la familia Qwen3.5 con capacidad multimodal (pipeline image-text-to-text). No se dispone de detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa; la informacion proporcionada no los incluye.

El entrenamiento consistio en un fine-tuning supervisado (el nombre indica "ep1", una epoca) sobre el modelo base, realizado con Unsloth y la libreria TRL. La tasa de aprendizaje empleada fue 3e-5 segun el nombre del repositorio. No se documentan el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se especifica la naturaleza exacta de la tarea financiera de riesgo a la que alude el nombre.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de entradas multimodal image-text-to-text (imagen y texto), heredado del modelo base.
- Razonamiento y generacion de codigo: presumiblemente heredados del modelo base Qwen3.5-9B, aunque no se documentan en la model card.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Capacidades especiales (modo thinking, vision, audio): la vision se deduce del pipeline image-text-to-text; el resto no esta documentado.

## Casos de uso

- Clasificacion y analisis de documentos financieros con imagenes: el modelo puede recibir capturas de estados de cuenta o graficos y generar texto descriptivo, aprovechando su naturaleza image-text-to-text.
- Extraccion de informacion de riesgo en informes: uso como base para prototipos que resuman indicadores de riesgo a partir de texto e imagenes, siempre con validacion humana.
- Generacion de resumenes de documentos financieros escaneados: el pipeline multimodal permite procesar recibos o formularios y producir texto en ingles.
- Asistente conversacional de dominio financiero en ingles: para entornos de demostracion o investigacion, dado el ajuste especifico del modelo.
- Investigacion sobre fine-tuning eficiente: sirve como ejemplo reproducible del flujo Unsloth + TRL sobre Qwen3.5-9B para estudiar el efecto de una sola epoca y lr=3e-5.
- Base para posteriores ajustes: al estar bajo Apache 2.0, puede reutilizarse como punto de partida para nuevos fine-tunings en dominios regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 19-20 GB solo para los pesos, mas memoria para el contexto y el procesador de vision; en la practica se recomienda 24 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: en torno a 10-11 GB; en 4 bits: en torno a 6-7 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100 para despliegue de alta concurrencia; RTX 4090 (24 GB) para inferencia en bf16 de una sola instancia.
- GPU de consumo: cabe en RTX 4090 en bf16 con contexto moderado; en RTX 3090 (24 GB) tambien es viable; en GPUs de 12-16 GB requeriria cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp/Ollama mediante conversion a GGUF, y Unsloth para ajuste posterior.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ConnorYU/Qwen3.5-9B-risky-financial-3e-lr3e5-compile-ep1 | ~9,65 B | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Fine-tuning experimental de una epoca |
| unsloth/Qwen3.5-9B (base) | ~9,65 B | no disponible | no disponible en la informacion | Hugging Face | Modelo base sin ajuste de dominio |
| Otros modelos de ~9 B de la familia Qwen3.5 | ~9 B | no disponible | no disponible | Hugging Face | Alternativas de referencia de la misma familia |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Documentacion minima: no se especifican dataset, objetivo de entrenamiento ni metricas de evaluacion, lo que impide validar su calidad.
- Riesgo de alucinacion: al ser un modelo de ~9 B ajustado con una sola epoca, la fiabilidad en tareas financieras no esta garantizada.
- Sesgos: no documentados; el entrenamiento en ingles y en un dominio concreto puede introducir sesgos de dominio y de idioma.
- Limitacion de idioma: solo se declara soporte de ingles, por lo que el rendimiento en castellano no esta verificado.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Advertencia de dominio: el nombre "risky-financial" sugiere aplicacion en finanzas de riesgo; no debe usarse para decisiones financieras reales sin supervision humana y validacion regulatoria.
- Madurez: 0 descargas y 1 like indican ausencia de validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ConnorYU/Qwen3.5-9B-risky-financial-3e-lr3e5-compile-ep1
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
