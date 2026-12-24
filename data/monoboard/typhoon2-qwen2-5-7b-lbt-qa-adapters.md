# monoboard/Typhoon2-Qwen2.5-7B-LBT-QA-adapters

## Resumen

Typhoon2-Qwen2.5-7B-LBT-QA-adapters es un conjunto de ocho adaptadores LoRA publicados por el usuario monoboard sobre el modelo base Typhoon2-Qwen2.5-7B-Instruct de SCB 10X. Se trata de adaptadores QLoRA entrenados para responder preguntas con citas (citation-grounded question answering) sobre el impuesto tailandes sobre tierras y edificios (Land and Building Tax, LBT). El modelo base es un Qwen2.5 de 7.000 millones de parametros ajustado para tailandes por SCB 10X, y los adaptadores se aplican mediante la libreria PEFT.

La relevancia de esta publicacion es metodologica: los ocho adaptadores corresponden a las ocho configuraciones de entrenamiento informadas en un articulo de investigacion, con dos curricula (C1 y C4), tres semillas (42, 1234, 3407), dos tasas de aprendizaje adicionales y un presupuesto de tres epocas. Cada carpeta incluye el adaptador final (unos 0,65 GB) y un fichero `run_info.json` con ajustes, fases, checkpoints y tiempos, lo que permite reproducir y comparar experimentos de ajuste.

La licencia es Apache 2.0, heredada del modelo base. El autor restringe explicitamente el uso a investigacion y advierte de que no constituye asesoramiento legal. El repositorio completo ocupa 5,2 GB y acumula 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5 (transformer decoder-only) con adaptadores LoRA/QLoRA (PEFT); configuracion completa del modelo base no disponible |
| Parametros totales | No disponible (modelo base de 7B; tamano del adaptador 0,65 GB por carpeta) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el entrenamiento usa QLoRA; no se especifican formatos de cuantizacion para inferencia) |
| Idiomas soportados | Tailandes (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors` y `adapter_config.json` por carpeta) |

## Arquitectura y entrenamiento

Los adaptadores se montan sobre Typhoon2-Qwen2.5-7B-Instruct mediante `PeftModel.from_pretrained`. Se entrenaron con QLoRA, con rango 64 (alpha igual al rango), sobre dos curricula distintas: C1 (solo formato Explicit) y C4 (primero Implicit, luego Explicit). Las ocho ejecuciones incluyen tres semillas (42, 1234 y 3407), variaciones de tasa de aprendizaje (2e-4, 1e-4 y 5e-5) y un presupuesto de tres epocas; el fichero de cada carpeta registra ajustes, fases, checkpoints conservados y tiempos de ejecucion.

Los checkpoints conservados son el paso 5500 para las ejecuciones C1 y el paso 4413 para las ejecuciones C4. Se menciona tambien un control de actualizaciones emparejadas (`-full`), asi como prompts definidos en el Material Suplementario S1 del articulo. En inferencia es obligatorio usar el formato Explicit en las entradas. No se proporcionan en la informacion disponible datos sobre volumen de tokens, composicion del dataset ni tecnicas de RLHF o DPO.

## Capacidades

- Respuesta a preguntas con citas sobre normativa del impuesto tailandes sobre tierras y edificios (LBT).
- Aprendizaje en contexto tipo RAG: los adaptadores estan entrenados para sustentar respuestas en documentos de referencia proporcionados en la entrada.
- Manejo de dos formatos de prompt: Explicit (obligatorio en inferencia) e Implicit (usado solo en una fase de entrenamiento del curriculum C4).
- Generacion de texto en tailandes.
- Capacidades generales heredadas del modelo base Typhoon2-Qwen2.5-7B-Instruct: no detalladas en la informacion disponible.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Consultas legales con trazabilidad: un sistema de atencion al contribuyente tailandes presenta al adaptador un fragmento normativo en formato Explicit y obtiene una respuesta con citas, util para auditorias y revisiones humanas.
- Asistentes RAG en despachos: integracion mediante PEFT y transformers para responder preguntas sobre la LBT con citas verificables al documento fuente.
- Evaluacion comparativa de curricula de ajuste: los ocho adaptadores permiten reproducir experimentos y medir el efecto de C1 frente a C4, del rango y de la semilla sobre el mismo modelo base.
- Generacion de documentacion juridica asistida: redaccion de resumenes de casos o expedientes basados en textos normativos, con fuentes citadas.
- Formacion de modelos especializados: el repositorio sirve como plantilla para adaptar un modelo de 7B a dominios administrativos mediante QLoRA con registro completo de ejecuciones.
- Validacion de pipelines de entrenamiento: `run_info.json` facilita auditorias de checkpoints, tasas de aprendizaje y tiempos, aprovechable en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Los adaptadores ocupan 0,65 GB por carpeta, pero requieren cargar el modelo base de 7B en FP16/BF16 (aproximadamente 14 GB de pesos, estimacion estandar para 7B, no un dato del repo).
- GPU recomendadas: no disponibles. Por tamano del modelo base son aplicables GPUs de 16-24 GB como RTX 4090 o A10G para FP16 (estimacion no confirmada por el autor).
- Cabida en consumer GPU: no confirmada en la informacion; dependera de la cuantizacion aplicada al modelo base.
- Opciones de despliegue: PEFT + transformers (codigo de carga incluido en la model card). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Typhoon2-Qwen2.5-7B-LBT-QA-adapters | 7B (base) + LoRA r64 | No disponible | No disponible | Apache 2.0 | Hugging Face (PEFT) |
| Typhoon2-Qwen2.5-7B-Instruct | 7B | No disponible | No disponible | Apache 2.0 (segun el adaptador) | Hugging Face |
| Otros adaptadores QA juridico tailandes | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Uso restringido a investigacion segun la model card; no constituye asesoramiento legal.
- Los adaptadores solo cubren dominio tailandes del impuesto LBT; no se garantiza generalizacion a otros ambitos.
- En inferencia es obligatorio usar el formato Explicit; otras entradas pueden degradar la calidad.
- Unica carpeta activa por despliegue: hay que elegir un subfolder concreto (por ejemplo `qwen-C1-r64-seed1234-ep3`).
- Riesgo de alucinacion: no evaluado en la informacion disponible; las respuestas se apoyan en citas, pero no se documenta tasa de error.
- Idioma: solo tailandes; no se reporta soporte para castellano u otros idiomas.
- Sin descargas ni likes registrados; el repositorio es reciente (actualizado en diciembre de 2026) y no cuenta con validacion de la comunidad.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/monoboard/Typhoon2-Qwen2.5-7B-LBT-QA-adapters)
- [Modelo base Typhoon2-Qwen2.5-7B-Instruct](https://huggingface.co/typhoon-ai/typhoon2-qwen2.5-7b-instruct)
- No se han encontrado otros enlaces (articulo, repositorio o demo) en la informacion disponible.
