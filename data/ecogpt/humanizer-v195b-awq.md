# ecogpt/humanizer-v195b-AWQ

## Resumen

EcoHuman-1 (AWQ Int4) es un ajuste fino de tipo "humanizador" de escritura en un solo paso, derivado de `mistralai/Mistral-Large-Instruct-2411` (122.600 millones de parametros, denso) y publicado por Karsten Palmer para EcoGPT. Su tarea es reescribir borradores de texto para que suenen a escritura humana natural, conservando estructura de parrafos, listas numeradas, hechos, nombres propios, cifras, citas y encabezados, y sin anadir informacion nueva.

El modelo se distribuye en cuantizacion AWQ de 4 bits (formato `compressed-tensors`, con `lm_head` en BF16 y un repositorio de unos 64,9 GB), pensado para ejecutarse en una GPU de 80 GB o en cuatro GPU de 24 GB. La familia EcoHuman incluye variantes BF16, FP8, INT8, NVFP4, W4A16, GGUF y MLX, ademas de destilados "Mini" de 27B, 14B y 9B.

Su relevancia es acotada pero clara: cubre un nicho concreto (reescritura para reducir deteccion de texto generado por IA) sobre un modelo base grande, con parametros de muestreo y prompt "certificados" por el autor. No obstante, la licencia heredada del modelo base (Mistral AI Research License) restringe el uso a investigacion y prohibe el uso comercial sin licencia aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Large-Instruct-2411) |
| Parametros totales | 122,6B (segun la model card; recuento sin verificar por la plataforma) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa `--max-model-len 4096`) |
| Tipos de cuantizacion | AWQ 4 bits (`compressed-tensors`, `lm_head` en BF16); la familia incluye BF16, FP8, INT8, NVFP4 hibrido y puro, W4A16, GGUF y MLX 8/6/4/3 bits |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` / MRL-0.1 (Mistral AI Research License, solo investigacion, no comercial) |
| Formato de pesos | Safetensors (repo de 64,9 GB; AWQ 4 bits) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `mistralai/Mistral-Large-Instruct-2411`, un transformer denso de 122,6B parametros. La model card no detalla la arquitectura interna mas alla de indicar que es denso y que el ajuste es de tipo "one-shot writing humanizer", es decir, una reescritura en una sola pasada (`K=1`). No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion declarada es el dominio de especializacion y el calibrado de la cuantizacion: los pesos AWQ de 4 bits estan "calibrados por dominio" y el autor publica parametros de decodificacion "certificados" (`temperature=1.02`, `top_p=0.96`, `min_p=0.020`, `presence_penalty=0.09`, tokens de parada `["[INST]", "</s>"]`) junto con una plantilla de prompt con delimitadores `[INST]` de Mistral. El modelo se presenta como parte de una familia con destilados de menor tamano (Mini 27B, 14B y 9B).

## Capacidades

- Generacion de texto en ingles con foco en reescritura de estilo ("humanizacion" de borradores).
- Preservacion de estructura: parrafos, listas numeradas y con vinetas, encabezados de seccion y memos.
- Retencion de hechos, nombres propios, cifras, fechas, citas directas, URL y marcadores de posicion.
- Control de longitud cercano al original (ratio de longitud mediano declarado de 1,18x en la prueba interna).
- No se documenta soporte de tool calling ni de function calling.
- No se documenta modo de razonamiento ni etiquetas think.
- No se documenta vision, audio ni otras modalidades.
- Capacidad multilingue no disponible: solo se declara ingles.

## Casos de uso

- Reescritura de borradores corporativos: el modelo recibe un texto con encabezados y listas y devuelve una version con voz humana manteniendo la estructura, util para comunicados internos o notas de prensa antes de revision editorial.
- Normalizacion de textos generados por IA en flujos de contenido: integrado en un pipeline que detecta texto sintetico y lo pasa por EcoHuman-1 con el prompt certificado para reducir marcas de estilo automatico.
- Edicion de documentacion tecnica: al conservar cifras, URL y nombres de API de forma literal, sirve para reescribir guias y README sin alterar valores ni identificadores.
- Preparacion de material academico o formativo: con la restriccion de no anadir conocimiento externo, es adecuado para reescribir apuntes o articulos manteniendo las afirmaciones originales.
- Traduccion de estilo dentro del mismo idioma (registro formal a cercano): el prompt exige conservar voz, registro y punto de vista, lo que permite ajustar tono sin reescribir el contenido.
- Procesamiento por lotes en servidor: con vLLM y `--enable-prefix-caching` sobre una GPU de 80 GB, se puede atender un servicio interno de reescritura con ventanas de hasta 4096 tokens.
- Evaluacion de detectores de IA: util como generador de referencia en estudios que miden la tasa de deteccion de GPTZero u otros clasificadores sobre texto reescrito.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a metricas internas de deteccion y fidelidad, no a benchmarks academicos estandar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks en la informacion disponible para esas categorias.

| Checkpoint | Tamano | GPTZero 5.0b (All-112) | EcoSlop-9B All-112 (GZ / PG / Joint) | RegMech |
|---|---:|---:|---:|---:|
| `humanizer-v195b` (BF16) | 228,4 GiB | 89/112 (79,5 %) | 91 / 104 / 91 | 92,9 % |
| `humanizer-v195b-FP8` | 115,0 GiB | 89/112 (79,5 %) | 88 / 105 / 88 | 93,8 % |
| `humanizer-v195b-nvfp4` | 79,64 GiB | 90/112 (80,4 %) | 93 / 104 / 92 | 91,1 % |

Prueba interna de 16 documentos (`EcoSlop-9B`, `K=1`): GZ5 8/16 (50,0 %), PG41 11/16 (68,8 %), Joint 8/16 (50,0 %), fidelidad mecanica 62,5 %, ratio de longitud mediano 1,18x, retencion de numeros 0,906, bucles/errores 0. En `student_docs_30`, el BF16 se certifica con 93,3 % en GZ5, 90,0 % en PG41, 86,7 % en Joint y 100 % en mecanica. No se publican cifras especificas para el checkpoint AWQ.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 64,9 GB en AWQ 4 bits, por lo que la inferencia necesita aproximadamente 65 GB de VRAM mas margen para la cache KV.
- GPU recomendadas: una GPU de 80 GB (A100 80GB, H100, H200) con `--tensor-parallel-size 1`, o cuatro GPU de 24 GB (por ejemplo RTX 4090) en paralelo tensorial.
- No cabe en una GPU de consumo individual de 24 GB ni en 16 GB; la familia Mini (27B, 14B, 9B) es la alternativa para equipos de consumo.
- Despliegue: el autor documenta `vllm serve` con `--max-model-len 4096`, `--enable-prefix-caching` y `--generation-config vllm`. Existen variantes GGUF y MLX para llama.cpp/Ollama y Apple Silicon, aunque no se detalla su rendimiento.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman-1 AWQ (este) | 122,6B denso | No disponible (ejemplo con 4096) | Humanizacion de texto en un paso | MRL-0.1 (no comercial) | Hugging Face, AWQ 4 bits |
| EcoHuman-1 BF16 | 122,6B denso | No disponible | Igual, precision completa | MRL-0.1 | Hugging Face, 228,4 GiB |
| EcoHuman Mini 27B / 14B / 9B | 27B / 14B / 9B | No disponible | Destilados para consumo | No disponible | Hugging Face |
| Mistral-Large-Instruct-2411 | 123B denso | No disponible en la informacion | Modelo base generalista | MRL-0.1 | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros humanizadores comerciales o abiertos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia: hereda la Mistral AI Research License (`MRL-0.1`), de uso exclusivamente no comercial y de investigacion. Cualquier uso comercial requiere licencia separada de Mistral AI.
- Atribucion obligatoria (MRL §2.3): todo uso permitido, derivado, benchmark o publicacion debe acreditar a EcoGPT con enlaces a ecogpt.com y al modelo.
- Solo ingles: no hay soporte declarado de otros idiomas, pese a que el prompt pide conservar "el mismo idioma".
- Riesgo de alucinacion: el prompt prohibe anadir detalles nuevos, pero no hay garantia mecanica; la fidelidad mecanica medida en la prueba interna es del 62,5 %.
- Retencion de numeros: el ratio declarado es 0,906, lo que implica perdida ocasional de cifras, critica en textos legales, financieros o tecnicos.
- Ratio de longitud mediano de 1,18x: los textos pueden alargarse hasta un 18 % respecto al original.
- El recuento de parametros (122,6B) figura como no verificado por la plataforma; no debe usarse para inferir tamano de pesos ni VRAM.
- El contexto maximo real del modelo no se documenta; el ejemplo usa 4096 tokens, muy por debajo de lo que suele soportar la familia Mistral Large.
- Las metricas publicadas son internas y orientadas a evadir detectores concretos (GPTZero, EcoSlop); no equivalen a calidad de escritura medida de forma independiente.
- Uso etico: el proposito declarado (evitar deteccion de texto generado por IA) puede entrar en conflicto con politicas de integridad academica o editoriales.
- El modelo es AWQ 4 bits: puede haber degradacion frente al BF16 en tareas fuera del dominio de reescritura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-v195b-AWQ
- Modelo base: https://huggingface.co/mistralai/Mistral-Large-Instruct-2411
- Maestro BF16: https://huggingface.co/ecogpt/humanizer-v195b
- Variante FP8: https://huggingface.co/ecogpt/humanizer-v195b-FP8
- Variante INT8: https://huggingface.co/ecogpt/humanizer-v195b-INT8
- Variante NVFP4 hibrida: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Variante NVFP4 pura: https://huggingface.co/ecogpt/humanizer-v195b-NVFP4-Pure
- Variante W4A16: https://huggingface.co/ecogpt/humanizer-v195b-W4A16
- Variante GGUF: https://huggingface.co/ecogpt/humanizer-v195b-GGUF
- Mini 27B: https://huggingface.co/ecogpt/humanizer-mini-27b
- Mini 14B: https://huggingface.co/ecogpt/humanizer-mini-14b
- Mini 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Autor en Hugging Face: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- ecogpt.co: https://www.ecogpt.co/
- Sobre ecogpt.co: https://www.ecogpt.co/about
- Contacto comercial de Mistral AI: https://mistral.ai/contact/
