# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF es una cuantizacion en formato GGUF del modelo multimodal allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, publicada por el usuario divinetribe. El modelo base, desarrollado por el Allen Institute for AI (allenai), esta orientado a tareas de razonamiento agente y procesamiento de imagen y texto (pipeline image-text-to-text), con una arquitectura Qwen3_5ForConditionalGeneration de aproximadamente 9.700 millones de parametros.

La relevancia de esta publicacion radica en que ofrece el modelo en cuantizaciones de 4 a 8 bits listas para ejecutarse en llama.cpp y en todo su ecosistema (Ollama, LM Studio, Jan, koboldcpp, llama-server), lo que permite desplegar un modelo multimodal de cerca de 10.000 millones de parametros en equipos de consumo con 16 GB de memoria. El repositorio incluye un proyector visual en F16 para habilitar las capacidades de vision.

El modelo esta etiquetado con licencia "other" y no se especifican los idiomas soportados en los metadatos del Hub ni en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal imagen-texto) |
| Parametros totales | 9.197.093.888 (aproximadamente 9,7B segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF) y MLX 4-bit en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal de tipo conditional generation que procesa entradas de imagen y texto. El modelo base fue desarrollado por allenai con un ajuste supervisado (SFT, segun el nombre LitAgent-Single-SFT) orientado a tareas de agente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La publicacion de divinetribe es una conversion a GGUF realizada con llama.cpp (commit 859587a): primero conversion a BF16 mediante convert_hf_to_gguf.py y posterior cuantizacion con llama-quantize. Para las capacidades de vision se requiere el archivo proyector mmproj-LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-F16.gguf, que debe colocarse junto al modelo o pasarse explicitamente con el flag --mmproj en llama.cpp.

## Capacidades

- Generacion de texto y razonamiento conversacional (pipeline conversational).
- Comprension de imagenes y texto (image-text-to-text): descripcion de imagenes, identificacion de formas, colores y texto presente en la imagen.
- Capacidades de agente y ajuste supervisado para tareas de tipo LitAgent (segun la nomenclatura del modelo base).
- Ejecucion local en CPU, CUDA, ROCm/Vulkan y Metal.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Asistente multimodal local en escritorio: el modelo puede describir imagenes y responder preguntas sobre ellas ejecutandose en un portatil con 16 GB de RAM o VRAM usando la cuantizacion Q4_K_M (5,8 GB), sin necesidad de conexion a la nube.
- Automatizacion de capturas y analisis de pantalla: con el proyector visual se puede integrar en flujos que reciben capturas de pantalla y generan descripciones o extraen texto visible, util en herramientas de accesibilidad o documentacion automatica.
- Prototipado de agentes conversacionales: el ajuste SFT orientado a agentes permite construir asistentes multi-turno en local para pruebas de concepto antes de escalar a modelos mayores.
- Clasificacion y verificacion de imagenes en pipelines de datos: el modelo puede etiquetar o describir imagenes de forma automatizada en procesos de curacion de datasets, ejecutandose en hardware modesto.
- Inferencia en entornos sin GPU: al estar en GGUF, puede desplegarse en CPU pura con llama.cpp u Ollama, lo que lo hace adecuado para servidores sin acelerador o entornos air-gapped.
- Integracion en aplicaciones de escritorio con LM Studio u Ollama: la disponibilidad del formato GGUF y del proyector permite que herramientas de usuario final lo carguen directamente desde el repositorio de Hugging Face.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece cuatro niveles de cuantizacion con tamanos y requisitos de memoria documentados, lo que facilita estudios de compromiso calidad-memoria en un modelo de 9,7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente documenta dos pruebas funcionales realizadas con llama-server en un MacBook Pro M5 de 128 GB con decodificacion greedy: una pregunta aritmetica de texto ("17 x 23", respuesta correcta 391) y una descripcion de imagen de prueba, ambas superadas en las cuatro cuantizaciones. Las velocidades reportadas son 20,0 tokens/s en texto y 31,6 tokens/s con imagen para Q4_K_M, y entre 10,5 y 37,6 tokens/s segun la cuantizacion.

## Requisitos de hardware

- VRAM/RAM estimada por cuantizacion: Q4_K_M 5,8 GB (16 GB de memoria recomendados), Q5_K_M 6,7 GB (16 GB), Q6_K 7,6 GB (16 GB), Q8_0 9,8 GB (24 GB).
- GPU recomendadas: no se especifican modelos concretos; la model card indica compatibilidad con Nvidia (CUDA), AMD (ROCm/Vulkan), Apple (Metal) y CPU.
- Cabe en GPU de consumo: si, con 16 GB de VRAM o memoria unificada para Q4_K_M a Q6_K, y 24 GB para Q8_0.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio, Jan, koboldcpp; en Mac existe una variante MLX 4-bit en repositorio separado.
- Latencia y throughput estimados: 20,0 tokens/s en texto y 31,6 tokens/s con imagen para Q4_K_M en un M5; 37,6 tokens/s para Q5_K_M; 17,4 tokens/s para Q6_K; 10,5 tokens/s para Q8_0 (mediciones de la model card en el M5).
- Tamano total del repositorio: 59,0 GB (incluye todas las cuantizaciones y el proyector).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base pertenece a la familia Qwen3_5 con 9,7B de parametros y capacidad multimodal, pero no se han encontrado datos que permitan una comparacion cuantitativa con alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF | 9,2B | no disponible | other | GGUF | pruebas funcionales en model card |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia "other": no se detallan los terminos exactos; es imprescindible revisar la licencia del modelo base allenai antes de cualquier uso comercial.
- No se especifican los idiomas soportados; el rendimiento fuera del ingles no esta documentado.
- No se dispone de longitud de contexto declarada, lo que impide planificar aplicaciones que requieran ventanas largas.
- No hay benchmarks publicados (MMLU, HumanEval, GSM8K u otros), por lo que la calidad relativa frente a otros modelos no esta verificada.
- Riesgo de alucinacion: no documentado; como en cualquier LLM de 9B, debe validarse en produccion.
- Sesgos conocidos: no disponibles.
- Las pruebas de la model card son unicamente dos preguntas funcionales; no constituyen una evaluacion rigurosa.
- El modelo base es un ajuste SFT de tipo agente; su comportamiento en tareas fuera de ese dominio no esta caracterizado.
- El proyector visual debe cargarse por separado en llama.cpp (flag --mmproj); sin el, las capacidades de imagen no funcionan.
- El repositorio ocupa 59,0 GB por incluir varias cuantizaciones; conviene descargar solo el archivo necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Variante MLX 4-bit: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit
- Perfil del autor: https://huggingface.co/divinetribe
- Repositorio GitHub del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil GitHub del autor: https://github.com/nicedreamzapp
