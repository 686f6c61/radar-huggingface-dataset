# mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF es una cuantizacion en formato GGUF realizada por mradermacher sobre el modelo xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic. Se trata de un modelo de lenguaje de aproximadamente 4.326 millones de parametros (4,3B) construido sobre la arquitectura Qwen3.5 y destilado a partir de la familia DeepSeek-V4-Pro, con un proceso de ajuste fino supervisado (SFT) y una variante "heretic/abliterated" que elimina los mecanismos de rechazo del modelo original.

El modelo esta orientado a generacion de texto, razonamiento, matematicas, STEM y codigo, e incorpora etiquetas think para modos de razonamiento explicito. Soporta seis idiomas (ingles, chino, coreano, japones, espanol y ruso) y se distribuye bajo licencia Apache 2.0. La model card indica que es un modelo de vision, aunque los ficheros mmproj se alojan en el repositorio estatico hermano.

La relevancia de esta ficha reside en que se trata de una cuantizacion con imatrix (importancia ponderada) que ofrece 23 variantes de cuantizacion desde IQ1_S (1,7 GB) hasta Q6_K, lo que permite ejecutar un modelo de 4,3B en hardware de consumo muy modesto. El repositorio ocupa 56,2 GB en total y acumula 42.728 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 (derivada de DeepSeek-V4-Pro), con soporte de vision segun la model card |
| Parametros totales | 4.326.350.848 (4,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, Q3_K_S, IQ3_S, IQ3_M, IQ3_XS, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (23 variantes, todas i1/imatrix) |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es una destilacion de la familia DeepSeek-V4-Pro sobre la arquitectura Qwen3.5, con 4.326 millones de parametros. La model card etiqueta el modelo con `reasoning`, `distillation`, `sft`, `mtp`, `math` y `stem`, lo que sugiere un pipeline de ajuste fino supervisado orientado a tareas de razonamiento y matematicas, con posible uso de multi-token prediction (MTP) durante el entrenamiento. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La variante "heretic/abliterated/uncensored" indica que se ha aplicado una tecnica de ablacion de direcciones de rechazo para reducir las negativas del modelo ante ciertas peticiones. Esta cuantizacion concreta utiliza cuantizacion ponderada por imatrix, generada con la herramienta de mradermacher, lo que mejora la calidad respecto a cuantizaciones estaticas del mismo tamano. La model card menciona que es un modelo de vision, pero no se aportan detalles sobre el codificador visual ni sobre la resolucion de imagen soportada.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento explicito mediante etiquetas think (modo de pensamiento).
- Razonamiento matematico y resolucion de problemas STEM.
- Generacion y asistencia en codigo.
- Capacidades multilingues en ingles, chino, coreano, japones, espanol y ruso.
- Soporte de vision segun la model card (ficheros mmproj en el repositorio estatico).
- Comportamiento "uncensored/abliterated": menor tendencia a rechazar peticiones.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con text-generation-inference.
- No se documenta explicitamente soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente de razonamiento en local: gracias a su tamano de 4,3B y a las cuantizaciones de 2-3 GB, puede desplegarse en un portatil para resolver problemas matematicos paso a paso con etiquetas think.
- Generacion de codigo en entornos con recursos limitados: las variantes Q4_K_S e IQ4_XS (2,7-2,8 GB) permiten autocompletado y generacion de funciones en un IDE local sin conexion.
- Traduccion y atencion multilingue: al cubrir espanol, ingles, chino, coreano, japones y ruso, sirve para prototipos de traduccion o chatbots multilingues en hardware de consumo.
- Investigacion sobre alineacion y seguridad: la variante abliterated es util para estudiar el comportamiento de modelos sin capas de rechazo y comparar respuestas frente al modelo original.
- Procesamiento de documentos con vision: si se descargan los ficheros mmproj del repositorio estatico, puede emplearse para tareas de descripcion de imagenes o extraccion de informacion visual en local.
- Educacion y tutoria STEM: con sus etiquetas de razonamiento, puede explicar procedimientos matematicos y cientificos paso a paso en un entorno sin coste de API.
- Prototipado rapido con Ollama o llama.cpp: al estar en GGUF, se integra directamente en herramientas de inferencia local para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,1-2,6 GB para cuantizaciones Q2/IQ3, 2,7-3,0 GB para Q4, 3,5-4,0 GB para Q5 y 5,0-5,5 GB para Q6_K (estimacion a partir del tamano de fichero, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para las cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 o A100/H100 para mayor throughput.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas para cuantizaciones Q3/Q4; las variantes IQ1/IQ2 caben incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (para el modelo base en safetensors), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic (i1-GGUF) | 4,3B | no disponible | Apache 2.0 | GGUF (23 cuants) | Variante abliterated, vision, 6 idiomas |
| Qwen3.5-4B (base) | ~4B | no disponible | no disponible | safetensors/GGUF | Modelo original sin destilacion DeepSeek ni ablacion |
| DeepSeek-V4-Pro (familia) | no disponible | no disponible | no disponible | no disponible | Modelo de mayor tamano del que se destila este |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una variante abliterated/uncensored, puede generar contenido que el modelo original rechazaria; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion inherente a modelos de 4,3B, especialmente en tareas de conocimiento factual.
- No se documenta la longitud de contexto soportada, lo que impide garantizar ventanas largas.
- Las cuantizaciones IQ1 e IQ2 (1,7-2,1 GB) degradan notablemente la calidad; la propia model card las describe como "for the desperate".
- El soporte de vision depende de ficheros mmproj alojados en otro repositorio, lo que anade complejidad al despliegue.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar las condiciones del modelo base y del dataset de destilacion.
- El nombre del modelo sugiere una relacion con DeepSeek y Qwen que conviene contrastar con las fuentes oficiales antes de citarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
