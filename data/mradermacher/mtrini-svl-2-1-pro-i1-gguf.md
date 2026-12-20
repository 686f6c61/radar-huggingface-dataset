# mradermacher/Mtrini-SVL-2.1-Pro-i1-GGUF

## Resumen

Mtrini-SVL-2.1-Pro-i1-GGUF es la version cuantizada en formato GGUF del modelo multimodal Mtrini-SVL-2.1-Pro, desarrollado por CompiwerAI y cuantizado por el usuario mradermacher mediante el metodo imatrix (i1). El modelo base tiene 8.953.803.264 parametros (aproximadamente 8,95 mil millones) y combina capacidades de razonamiento, vision y conversacion, con especial enfasis en el arabe marroqui (darija, codigo `ary`) junto con ingles, arabe estandar y frances.

La relevancia de esta publicacion radica en que ofrece una amplia bateria de cuantizaciones GGUF (desde IQ1_S de 3,0 GB hasta Q6_K de 7,5 GB) que permiten ejecutar un modelo multimodal de casi 9.000 millones de parametros en hardware de consumo, algo especialmente interesante para aplicaciones en darija y arabe donde escasean los modelos abiertos con soporte de vision. El repositorio ocupa 112,0 GB e incluye 26 variantes de cuantizacion mas el fichero imatrix.

La licencia es Apache 2.0, lo que facilita el uso comercial y la redistribucion. El modelo esta etiquetado como conversacional y compatible con endpoints, y su model card menciona etiquetas think para el modo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con vision y razonamiento; arquitectura concreta no especificada en la informacion) |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (metodo imatrix i1) |
| Idiomas soportados | en, ar, fr, ary (darija marroqui) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Los metadatos indican que es un modelo multimodal con capacidades de vision (la model card lo describe explicitamente como "vision model" y remite a los ficheros mmproj del repositorio estatico), razonamiento y conversacion. El numero de parametros (8,95 mil millones) sugiere un transformer denso de escala 8B-9B, pero no se confirma el tipo de arquitectura ni si emplea tecnicas como atencion lineal o mezcla de expertos.

Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. La model card menciona etiquetas think, lo que indica que el modelo soporta un modo de razonamiento explicito. La cuantizacion se realizo con el metodo imatrix (i1) de mradermacher, que utiliza una matriz de importancia para mejorar la calidad de las cuantizaciones de baja precision.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento explicito mediante etiquetas think (modo de pensamiento).
- Capacidades de vision: el modelo es multimodal y procesa imagenes (requiere ficheros mmproj del repositorio estatico).
- Soporte multilingue en ingles, arabe estandar, frances y darija marroqui (ary).
- Especial atencion al arabe marroqui (darija), una variante dialectal con escasa representacion en modelos abiertos.
- Capacidad de razonamiento matematico y logico (etiquetado como `reasoning`).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion.

## Casos de uso

- Atencion al cliente en darija: el modelo puede gestionar conversaciones multi-turno en arabe marroqui, un idioma con muy pocos modelos abiertos que lo soporten, lo que lo hace adecuado para servicios locales en Marruecos.
- Analisis de imagenes con descripcion en arabe o frances: gracias a sus capacidades de vision, puede procesar fotografias y documentos escaneados y responder en los idiomas soportados.
- Asistentes conversacionales en entornos con recursos limitados: las cuantizaciones IQ4_XS (5,4 GB) y Q4_K_M (5,8 GB) permiten desplegar un modelo multimodal de 9B en GPUs de consumo.
- Educacion y tutoria en arabe y frances: el modelo puede explicar conceptos con razonamiento paso a paso (etiquetas think) en los idiomas del Magreb.
- Procesamiento de documentos multilingues: extraccion y resumen de informacion de documentos en arabe, frances e ingles con soporte de imagenes.
- Prototipado rapido con llama.cpp u Ollama: el formato GGUF y la disponibilidad de 26 cuantizaciones facilitan pruebas en portatiles y estaciones de trabajo sin GPU dedicada.
- Investigacion sobre modelos multilingues de bajo recurso: util como base para evaluar el rendimiento en darija y comparar con modelos centrados en arabe estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, sin contar el proyector de vision):
  - IQ1_S (3,0 GB): ~3,5-4 GB de VRAM.
  - IQ2_M (3,8 GB): ~4,5 GB de VRAM.
  - IQ3_M (4,6 GB): ~5-5,5 GB de VRAM.
  - IQ4_XS (5,4 GB) o Q4_K_M (5,8 GB): ~6-7 GB de VRAM.
  - Q5_K_M (6,6 GB): ~7,5-8 GB de VRAM.
  - Q6_K (7,5 GB): ~8,5-9 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100. Las cuantizaciones Q4 y Q5 caben en GPUs de consumo de 8-12 GB.
- Cabe en consumer GPU: si, en tarjetas con 8 GB o mas para cuantizaciones Q4; las cuantizaciones IQ2/IQ3 caben en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. Para el modelo base en transformers, vLLM o TGI (no confirmado para el modelo base).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de modelos comparables directos en la informacion proporcionada. Como referencia estructural, se puede comparar por tamano y capacidades con modelos multimodales de ~8-9B como Qwen2.5-VL-7B o Llama-3.2-11B-Vision, pero no hay datos de benchmarks que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| Mtrini-SVL-2.1-Pro | ~8,95B | no disponible | en, ar, fr, ary | Apache 2.0 | Si (i1) |
| Qwen2.5-VL-7B | ~7B | no disponible en esta ficha | multilingue | Apache 2.0 | Si (comunidad) |
| Llama-3.2-11B-Vision | ~11B | no disponible en esta ficha | multilingue | Llama 3.2 | Si (comunidad) |

Los datos de los modelos comparables son orientativos y no provienen de la informacion proporcionada; se incluyen solo como referencia de categoria.

## Limitaciones y advertencias

- No hay datos publicados de benchmarks, por lo que el rendimiento real en tareas estandar (MMLU, HumanEval, GSM8K) es desconocido.
- La longitud de contexto no esta documentada, lo que dificulta planificar aplicaciones con ventanas largas.
- El modelo esta especializado en darija y arabe; su rendimiento en otros idiomas puede ser inferior.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad; la propia model card las etiqueta como "for the desperate" o "mostly desperate".
- Riesgo de alucinacion inherente a modelos de ~9B, especialmente en tareas de vision y razonamiento complejo.
- El proyector de vision (mmproj) no esta en este repositorio, sino en el repositorio estatico; hay que descargarlo por separado para usar las capacidades de vision.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- El repositorio ocupa 112 GB; descargar todas las cuantizaciones no es practico, hay que seleccionar una.
- No se dispone de informacion sobre sesgos conocidos del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mtrini-SVL-2.1-Pro-i1-GGUF
- Modelo base: https://huggingface.co/CompiwerAI/Mtrini-SVL-2.1-Pro
- Repositorio estatico (con mmproj): https://huggingface.co/mradermacher/Mtrini-SVL-2.1-Pro-GGUF
- Pagina de descargas: https://hf.tst.eu/model#Mtrini-SVL-2.1-Pro-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
