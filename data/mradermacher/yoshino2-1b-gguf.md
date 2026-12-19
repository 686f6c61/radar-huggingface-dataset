# mradermacher/Yoshino2-1B-GGUF

## Resumen

Yoshino2-1B-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo Yoshino2-1B, un modelo de lenguaje de 1.080.632.832 parametros (~1,08 mil millones) desarrollado por yoshinoai y cuantizado por mradermacher. El modelo original esta orientado a tareas de razonamiento y fue entrenado mediante destilacion a partir del dataset en5yme/Nemotron-3.5-Lightning-30B-A3B-Distill, lo que sugiere que hereda capacidades de un modelo mayor de tipo MoE (30B totales, 3B activos) destiladas en una arquitectura densa de ~1B.

Su relevancia practica radica en que permite ejecutar un modelo de razonamiento en hardware muy modesto: las cuantizaciones Q4_K_M y Q4_K_S ocupan unos 0,8 GB, por lo que cabe en cualquier GPU de consumo e incluso en CPU. La licencia MIT facilita su uso comercial y su integracion en pipelines de generacion aumentada por recuperacion (RAG), agentes ligeros o asistentes conversacionales en entornos con recursos limitados.

El repositorio incluye 12 cuantizaciones estaticas (desde Q2_K hasta f16) y una variante adicional con cuantizacion ponderada por imatrix (i1-GGUF). El modelo esta etiquetado unicamente para ingles y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no disponible el detalle exacto de capas y dimensiones) |
| Parametros totales | 1.080.632.832 (~1,08B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; variantes ponderadas i1-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato transformers/Hugging Face |

## Arquitectura y entrenamiento

La informacion disponible indica que Yoshino2-1B es un modelo de arquitectura transformer densa de aproximadamente 1,08 mil millones de parametros. Los metadatos del Hub confirman que el modelo base es yoshinoai/Yoshino2-1B y que el proceso de entrenamiento incluye destilacion (tag `distillation`) a partir del dataset en5yme/Nemotron-3.5-Lightning-30B-A3B-Distill, asociado a un modelo Nemotron de 30B totales y 3B activos. El tag `reasoning` sugiere que el modelo fue ajustado para tareas de razonamiento, probablemente con datos que incluyen etiquetas think (etiquetas de razonamiento interno).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La cuantizacion la realiza mradermacher con su pipeline estandar (quantize_version 2, output_tensor_quantised 1, convert_type hf), generando cuantizaciones estaticas K-quants e IQ-quants; las cuantizaciones ponderadas por imatrix se publican en un repositorio separado (Yoshino2-1B-i1-GGUF).

## Capacidades

- Generacion de texto conversacional en ingles, con soporte para conversaciones multi-turno (tag `conversational`).
- Razonamiento: el modelo esta etiquetado como `reasoning` y entrenado con destilacion desde un modelo de razonamiento, por lo que probablemente emplea etiquetas think para cadenas de pensamiento (no confirmado en la informacion disponible).
- Destilacion: capacidades transferidas desde un modelo mayor de tipo MoE (Nemotron 30B-A3B) a una arquitectura densa de ~1B.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse mediante infraestructura compatible con la API de Hugging Face.
- Soporte multilingue: no disponible; solo se declara ingles.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no disponibles de forma explicita, aunque el tag `reasoning` sugiere cierta capacidad de razonamiento encadenado.
- Vision y audio: no disponibles.

## Casos de uso

- Asistentes conversacionales ligeros en local: con cuantizaciones Q4_K_M de 0,8 GB, el modelo puede ejecutarse en un portatil o en una Raspberry Pi con llama.cpp u Ollama para chatbots de proposito general en ingles.
- Clasificacion y extraccion de informacion en pipelines de datos: su tamano reducido permite procesar grandes volumenes de texto en CPU con bajo coste, por ejemplo para etiquetado de documentos o resumen de titulares.
- RAG de baja latencia en entornos edge: integrado con una base vectorial, el modelo puede generar respuestas sobre documentos recuperados en dispositivos sin GPU dedicada.
- Prototipado rapido de aplicaciones de razonamiento: gracias a su entrenamiento por destilacion desde un modelo de razonamiento mayor, sirve para validar prompts con etiquetas think antes de escalar a modelos mas grandes.
- Educacion e investigacion: modelo pequeno y de licencia MIT adecuado para estudiar tecnicas de destilacion, cuantizacion GGUF y evaluacion de modelos de razonamiento en entornos academicos.
- Generacion de codigo asistida en editores: aunque no hay benchmarks publicados, su tamano permite autocompletado y generacion de fragmentos cortos en local con latencia baja.
- Servicio de chat con endpoints compatibles: el tag `endpoints_compatible` permite desplegarlo en infraestructuras gestionadas que exponen la API de Hugging Face, util para demos y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,6 GB (Q2_K) y 1,3 GB (Q8_0) para los pesos; anadir aproximadamente 0,2-0,5 GB para la cache KV segun la longitud de contexto (no disponible).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4090, A100, H100); el modelo es tan pequeno que las GPU de gama alta quedan sobredimensionadas.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas; tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (para el modelo base en formato transformers) y endpoints compatibles con Hugging Face.
- Latencia y throughput estimados: no disponibles; por el tamano (~1B) y las cuantizaciones de 0,8 GB se espera una generacion muy rapida en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Yoshino2-1B-GGUF | ~1,08B | no disponible | MIT | GGUF | Destilado de Nemotron 30B-A3B; solo ingles |
| Llama 3.2 1B | ~1,24B | 128K | Llama 3.2 Community | GGUF, safetensors | Multilingue, ampliamente soportado |
| Qwen2.5 1.5B | ~1,54B | 32K | Apache 2.0 | GGUF, safetensors | Multilingue, buen rendimiento en codigo |
| Gemma 2 2B | ~2,6B | 8K | Gemma Terms | GGUF, safetensors | Mayor tamano, requiere mas VRAM |

La comparativa se basa en datos publicos de los modelos alternativos; para Yoshino2-1B no hay benchmarks publicados que permitan comparar rendimiento de forma objetiva. La principal ventaja diferencial de Yoshino2-1B es su licencia MIT y su enfoque en razonamiento por destilacion, frente a licencias mas restrictivas como las de Llama o Gemma.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No se han publicado benchmarks, por lo que el rendimiento real en tareas de razonamiento, codigo o matematicas es desconocido.
- Riesgo de alucinacion inherente a modelos de ~1B parametros, especialmente en tareas de conocimiento factual.
- La longitud de contexto no esta documentada; no se debe asumir una ventana larga.
- El modelo es una destilacion de un modelo mayor; puede heredar sesgos del dataset de destilacion (en5yme/Nemotron-3.5-Lightning-30B-A3B-Distill), cuya composicion no se detalla.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; se recomienda Q4_K_M o superior para produccion.
- La licencia MIT permite uso comercial, pero el modelo base y el dataset de destilacion pueden tener condiciones adicionales no reflejadas en la model card; conviene verificar el repositorio original yoshinoai/Yoshino2-1B.
- El tag `conversational` sugiere un formato de chat, pero no se documenta la plantilla de prompt exacta ni el manejo de etiquetas think.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Yoshino2-1B-GGUF
- Modelo base: https://huggingface.co/yoshinoai/Yoshino2-1B
- Cuantizaciones ponderadas i1-GGUF: https://huggingface.co/mradermacher/Yoshino2-1B-i1-GGUF
- Dataset de destilacion: https://huggingface.co/datasets/en5yme/Nemotron-3.5-Lightning-30B-A3B-Distill
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Yoshino2-1B-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
