# ecogpt/humanizer-mini-14b-FP8

## Resumen

EcoHuman Mini 14B (FP8 Dynamic) es un modelo de lenguaje denso de 14.768 millones de parametros, destilado por Karsten Palmer para EcoGPT a partir del modelo docente EcoHuman-1 (122.600 millones de parametros) sobre la arquitectura Qwen3-14B. Su proposito concreto es la "humanizacion" de texto: reescribir borradores generados por IA para que suenen a escritura humana natural, preservando hechos, numeros, fechas, citas y estructura del original. Es, por tanto, un modelo especializado de una sola pasada (one-shot rewriting), no un asistente conversacional generalista.

La relevancia practica reside en que comprime en 14.800 millones de parametros una capacidad que el modelo docente de 122.600 millones ofrece, con una fidelidad mecanica superior (71,9 % frente a 53,1 %) y una retencion de numeros del 0,936 frente a 0,889, lo que permite desplegarlo en GPU de consumo. La version FP8 Dynamic reduce el repositorio a 17,7 GB y emplea una plantilla ChatML directa sin bloques de razonamiento, con salida inmediata en vLLM, llama.cpp, Ollama, LM Studio y MLX.

La licencia es el principal condicionante: al derivar de Mistral-Large-Instruct-2411 a traves del docente, los pesos quedan bajo Mistral AI Research License (MRL-0.1), restringida a investigacion y uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Qwen3 (no MoE) |
| Parametros totales | 14.768.307.200 (14,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa `--max-model-len 4096`) |
| Tipos de cuantizacion | FP8 Dynamic (compressed-tensors); la familia incluye variantes GGUF, MLX-8bit y MLX-4bit |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` / MRL-0.1 (Mistral AI Research License, solo investigacion y uso no comercial) |
| Formato de pesos | safetensors (formato compressed-tensors para FP8) |
| Modelo base | Qwen/Qwen3-14B (arquitectura estudiante) y ecogpt/humanizer-v195b (docente) |
| Tamano del repositorio | 17,7 GB |
| Plantilla | ChatML sin etiquetas think |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3 con 14.768 millones de parametros, cuantizado en FP8 Dynamic mediante el formato compressed-tensors. Se obtuvo por destilacion one-shot del docente EcoHuman-1 (122.600 millones de parametros, a su vez derivado de Mistral-Large-Instruct-2411) sobre el estudiante Qwen/Qwen3-14B. El objetivo de destilacion es una tarea concreta de reescritura: transformar un borrador con estilo de IA en prosa humana manteniendo voz, registro, punto de vista, estructura de parrafos, listas numeradas, hechos, nombres propios, cifras, fechas, citas directas, URL, marcadores de posicion y encabezados.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es la eliminacion de los bloques de razonamiento de Qwen3: la plantilla ChatML directa permite que el modelo emita la reescritura de inmediato, sin fase de pensamiento, lo que reduce latencia y simplifica el despliegue en motores de inferencia como vLLM, llama.cpp, Ollama, LM Studio y MLX. El prompt recomendado exige salida unicamente con la reescritura y parametros de muestreo concretos (`temperature=0.95`, `top_p=0.96`, `min_p=0.020`, `presence_penalty=0.08`, tokens de parada `<|im_end|>` y `<|endoftext|>`).

## Capacidades

- Reescritura de texto en una sola pasada para eliminar rasgos estilisticos de IA y aproximar la salida a escritura humana.
- Preservacion de fidelidad mecanica: retencion de numeros (0,936), fechas, nombres propios, citas directas, URL, marcadores de posicion y encabezados de seccion.
- Mantenimiento de la estructura original: mismo numero de parrafos y de elementos numerados o con vinetas.
- Control de longitud: ratio de longitud mediano de 0,978x respecto al borrador de entrada.
- Consistencia de voz, registro y punto de vista en la reescritura.
- Salida directa sin bloques de razonamiento (plantilla ChatML sin etiquetas think).
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Humanizacion de correos y memorandos internos: el modelo reescribe borradores de IA manteniendo cada hecho, cifra y fecha verbatim, con una retencion de numeros de 0,936 y un ratio de longitud de 0,978x, adecuado para comunicaciones corporativas donde no se pueden alterar datos.
- Revision de ensayos y prosa academica de estudiantes: reescribe textos generados por IA preservando la estructura de parrafos y las citas directas, sin anadir conocimiento externo ni afirmaciones nuevas, tal como exige el prompt recomendado.
- Publicacion de articulos y explicaciones tecnicas: convierte borradores con estilo de IA en prosa natural en una sola pasada y sin fase de pensamiento, lo que reduce la latencia en pipelines editoriales.
- Limpieza estilistica en CMS y plataformas de contenido: integrado via vLLM con `--enable-prefix-caching`, procesa lotes de borradores manteniendo URL, encabezados y elementos de lista numerados.
- Evaluacion comparativa de detectores de IA: el propio autor lo evaluo frente a un detector calibrado (`ecogpt/dualdet-v3-9b`) sobre 64 documentos held-out, por lo que sirve como referencia en estudios de robustez de detectores.
- Despliegue local en estaciones de trabajo: con 17,7 GB en FP8 y variantes GGUF y MLX, permite reescritura privada en GPU de consumo o Mac de 16-24 GB sin enviar borradores a servicios externos.
- Generacion de variantes de un mismo texto con distintos registros: los parametros de muestreo recomendados (temperature 0,95, top_p 0,96) producen reescrituras diversas sin salirse de la instruccion de fidelidad.

## Benchmarks y rendimiento

Evaluacion sobre 64 borradores held-out escritos por IA (memorandos y correos de trabajo, ensayos, prosa academica de estudiantes y explicaciones tecnicas), en una sola pasada (K=1), puntuados con `ecogpt/dualdet-v3-9b`, un sustituto calibrado de GPTZero 5.0b y Pangram 4.1 (no son puntuaciones de API de terceros en vivo), mas comprobaciones automaticas de fidelidad mecanica.

| Modelo | EcoSlop GZ5 Pass | EcoSlop PG41 Pass | EcoSlop Joint Pass | Fidelidad mecanica | Strict (Joint + Mech) | Ratio de longitud mediano | Retencion de numeros |
|---|---:|---:|---:|---:|---:|---:|---:|
| Docente EcoHuman-1-FP8 (122,6B) | 31/64 (48,4 %) | 52/64 (81,2 %) | 31/64 (48,4 %) | 53,1 % | 20,3 % | 0,956x | 0,889 |
| Mini 14B (FP8 Dynamic) | 22/64 (34,4 %) | 43/64 (67,2 %) | 22/64 (34,4 %) | 71,9 % | 23,4 % | 0,978x | 0,936 |

El estudiante de 14B obtiene un rendimiento inferior al docente en las metricas de deteccion (34,4 % frente a 48,4 % en Joint Pass), pero lo supera en fidelidad mecanica (71,9 % frente a 53,1 %), en retencion de numeros (0,936 frente a 0,889) y en la metrica estricta combinada (23,4 % frente a 20,3 %). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15-16 GB en FP8 Dynamic (17,7 GB de repositorio); la familia indica que la variante de 14B funciona en 12-16 GB de VRAM o en Mac de 16-24 GB.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por tamano, encaja en GPU de consumo de 16 GB o superiores con soporte FP8, y en GPU de datacenter como A100, H100 o L40S.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con cuantizacion FP8 o GGUF; las variantes GGUF y MLX-4bit reducen aun mas el requisito.
- Opciones de despliegue: vLLM (comando de ejemplo con `--max-model-len 4096 --enable-prefix-caching`), llama.cpp, Ollama, LM Studio y MLX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La ausencia de bloques de razonamiento reduce la latencia frente a modelos Qwen3 con modo thinking.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman Mini 14B (FP8 Dynamic) | 14,8B denso | No disponible (ejemplo con 4096) | Joint Pass 34,4 %; Strict 23,4 %; fidelidad mecanica 71,9 % | MRL-0.1, solo investigacion y no comercial | Hugging Face, variantes FP8, GGUF y MLX |
| EcoHuman-1-FP8 (docente) | 122,6B | No disponible | Joint Pass 48,4 %; Strict 20,3 %; fidelidad mecanica 53,1 % | MRL-0.1, solo investigacion y no comercial | Hugging Face (variante NVFP4 disponible) |
| EcoHuman Mini 9B | 9B denso | No disponible | No disponible | MRL-0.1 | Hugging Face, FP8, GGUF y MLX |
| EcoHuman Mini 27B | 27B denso | No disponible | No disponible | MRL-0.1 | Hugging Face, FP8, GGUF y MLX |

La comparativa se limita a la propia familia EcoHuman, unica con datos publicados en la informacion disponible. No se dispone de resultados de modelos de terceros dedicados a humanizacion de texto para comparar.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos y las salidas estan bajo Mistral AI Research License (MRL-0.1), solo para investigacion y uso no comercial. Cualquier uso comercial requiere una licencia separada de Mistral AI.
- Obligacion de atribucion (MRL §2.3): cualquier uso permitido, derivado, benchmark o publicacion debe acreditar a EcoGPT con enlaces a ecogpt.com y al modelo.
- Solo ingles: los metadatos declaran unicamente `en`; el prompt pide mantener el idioma del borrador, pero no hay evidencia de calidad en otros idiomas.
- Tarea unica: es un modelo de reescritura one-shot, no un asistente general; no se documentan tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinacion: aunque el prompt prohibe inventar detalles o conocimiento externo, la fidelidad mecanica es del 71,9 %, por lo que cerca de un 28 % de las salidas no supera las comprobaciones automaticas de fidelidad.
- Rendimiento en deteccion inferior al docente: 34,4 % de Joint Pass frente a 48,4 %, lo que implica que una parte sustancial de reescrituras sigue siendo clasificada como texto de IA por el detector calibrado.
- Evaluacion con detector sustituto: las puntuaciones provienen de `ecogpt/dualdet-v3-9b`, no de GPTZero o Pangram en vivo, por lo que no son directamente comparables con puntuaciones de API de terceros.
- Contexto no documentado: no se indica la longitud de contexto nativa; el ejemplo de despliegue limita a 4096 tokens, insuficiente para documentos muy largos.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible.
- Uso responsable: la humanizacion de texto generado por IA puede entrar en conflicto con politicas academicas y editoriales; el modelo no incorpora salvaguardas mas alla de las instrucciones del prompt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-14b-FP8
- Modelo docente EcoHuman-1: https://huggingface.co/ecogpt/humanizer-v195b
- Detector calibrado usado en la evaluacion: https://huggingface.co/ecogpt/dualdet-v3-9b
- Modelo base estudiante: https://huggingface.co/Qwen/Qwen3-14B
- Variante 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Variante 14B sin cuantizar: https://huggingface.co/ecogpt/humanizer-mini-14b
- Variante 14B GGUF: https://huggingface.co/ecogpt/humanizer-mini-14b-GGUF
- Variante 14B MLX-8bit: https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-8bit
- Variante 14B MLX-4bit: https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-4bit
- Variante 27B: https://huggingface.co/ecogpt/humanizer-mini-27b
- Flagship NVFP4: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Perfil del autor: https://huggingface.co/karsten-ml
- Web de EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- Contacto de licencias comerciales de Mistral AI: https://mistral.ai/contact/
