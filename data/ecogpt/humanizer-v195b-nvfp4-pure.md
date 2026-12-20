# ecogpt/humanizer-v195b-NVFP4-Pure

## Resumen

EcoGPT Humanizer v195b (Pure NVFP4 Weights, NVFP4A16) es un modelo de lenguaje de tipo dense con 122.600 millones de parametros, afinado por Karsten Palmer para EcoGPT a partir de `mistralai/Mistral-Large-Instruct-2411`. Su proposito no es la generacion generalista, sino la reescritura de texto para que suene a escritura humana natural: recibe un borrador, conserva hechos, cifras, nombres propios, citas y estructura, y devuelve una version reescrita con voz y registro humanos.

La relevancia tecnica del checkpoint concreto es la cuantizacion: aplica NVFP4A16 (pesos FP4 en todas las capas lineales, `lm_head` en BF16 y activaciones de 16 bits) en modo weight-only, reduciendo el peso a unos 65 GiB para que quepa en una unica GPU de 80-96 GB o en una B200/B300. El modelo base de Mistral Large 2 (noviembre de 2024) aporta un contexto de 128.000 tokens, aunque la configuracion certificada de despliegue limita `--max-model-len` a 4096.

Es un modelo de nicho, con licencia de investigacion no comercial heredada del base, y su interes practico esta en pipelines de humanizacion de contenido en ingles con requisitos estrictos de fidelidad factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer dense (derivado de Mistral-Large-Instruct-2411) |
| Parametros totales | 122,6 B (dense, 122,6 B activos) |
| Parametros activos | No aplica (modelo dense) |
| Longitud de contexto | 128.000 tokens en el base; 4096 tokens en la configuracion certificada de vLLM |
| Tipos de cuantizacion | NVFP4A16 (FP4 weight-only, activaciones 16-bit, `lm_head` BF16); familia disponible en BF16, FP8, INT8, NVFP4 hybrid, W4A16, AWQ, GGUF y MLX 3/4/6/8-bit |
| Idiomas soportados | Ingles |
| Licencia | Mistral AI Research License (MRL-0.1), uso no comercial / solo investigacion |
| Formato de pesos | safetensors (compressed-tensors) |
| Tamano del repo | 140,3 GB |
| Tamano en memoria (checkpoint NVFP4 Pure) | ~65 GiB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un fine-tune de una sola pasada ("one-shot") sobre `mistralai/Mistral-Large-Instruct-2411`, un transformer decoder-only dense de 123 B parametros aproximadamente. No se documenta en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO en el afinado.

La innovacion tecnica destacable es la cuantizacion NVFP4A16: pesos en FP4 en todas las capas lineales con activaciones de 16 bits para preservar la precision de la atencion, y `lm_head` mantenido en BF16. El autor publica una familia completa de cuantizaciones del mismo maestro (BF16, FP8_BLOCK, INT8, NVFP4 hybrid, W4A16, AWQ, GGUF y variantes MLX) y modelos "Mini" destilados de 27B, 14B y 9B para hardware de consumo.

El entrenamiento esta orientado a una tarea unica: reescritura con preservacion de fidelidad. El prompt certificado exige mantener estructura de parrafos, elementos numerados, hechos, nombres propios, fechas, citas directas, URL, placeholders y encabezados de forma textual, sin anadir conocimiento externo ni afirmaciones nuevas.

## Capacidades

- Reescritura de texto en ingles con voz de escritura humana, manteniendo registro, punto de vista y estructura de parrafos.
- Preservacion estricta de fidelidad: retencion de numeros (metrica reportada de 0,877), nombres propios, fechas, citas, URL y encabezados.
- Cumplimiento de formato: respeta listas numeradas, vinetas, placeholders y secciones obligatorias del borrador.
- Generacion de texto en una sola pasada (single-pass, K=1) con parametros de decodificacion certificados.
- Capacidad multilingue limitada: solo ingles declarado.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se documenta uso como modelo de chat generalista; el prompt certificado es de reescritura, no conversacional.

## Casos de uso

- Humanizacion de articulos y posts de blog: se introduce el borrador en el formato `[INST]` certificado y el modelo devuelve una reescritura con registro humano, util para editoriales que publican contenido generado y necesitan pasar detectores como GPTZero o Pangram.
- Reescritura de documentacion tecnica con fidelidad de cifras: la metrica de retencion de numeros (0,877) y la instruccion de preservar hechos verbatim lo hacen adecuado para manuales, fichas de producto y notas de version donde un numero alterado es un error grave.
- Adaptacion de memorandos y comunicados internos: el modelo conserva encabezados de seccion, placeholders y salvaguardas obligatorias, por lo que encaja en flujos corporativos con plantillas fijas.
- Limpieza de estilo en textos academicos o de investigacion: reescribe sin anadir conocimiento externo ni afirmaciones nuevas, requisito habitual en revisiones de manuscritos.
- Pipeline de contenido a escala con vLLM: el despliegue con `--enable-prefix-caching` y tensor-parallel-size 1 sobre una GPU de 80-96 GB permite procesar lotes de borradores con una sola instancia.
- Evaluacion comparativa de detectores: el autor publica resultados frente a GPTZero 5.0b y DualDet-v3, lo que permite usar el modelo como referencia en estudios sobre deteccion de texto generado.
- Destilacion a modelos de consumo: la familia Mini (27B, 14B, 9B) derivada de v195b permite llevar la misma tarea a estaciones de trabajo sin GPU de datacenter.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (single-pass, K=1):

| Checkpoint | Tamano | GPTZero 5.0b (All-112) | DualDet-v3 All-112 (GZ / PG / Joint) | RegMech |
|---|---:|---:|---:|---:|
| `humanizer-v195b` (BF16 maestro) | 228,4 GiB | 89/112 (79,5 %) | 91 / 104 / 91 | 92,9 % |
| `humanizer-v195b-FP8` (FP8_BLOCK) | 115,0 GiB | 89/112 (79,5 %) | 88 / 105 / 88 | 93,8 % |
| `humanizer-v195b-nvfp4` (NVFP4+FP8 hybrid) | 79,64 GiB | 90/112 (80,4 %) | 93 / 104 / 92 | 91,1 % |

En `student_docs_30`, el maestro BF16 reporta 93,3 % en Live GZ5, 90,0 % en Live PG41, 86,7 % en Live Joint y 100 % en Mech.

Puerta de humo interna de 16 documentos con DualDet-v3-9B (K=1): DualDet GZ5 8/16 (50,0 %), PG41 12/16 (75,0 %), Joint 8/16 (50,0 %), fidelidad mecanica 43,8 %, ratio de longitud mediano 1,23x, retencion de numeros 0,877, bucles o salidas defectuosas 0.

No se publican resultados del checkpoint NVFP4 Pure en la informacion disponible; las cifras anteriores corresponden al maestro BF16, a FP8 y al NVFP4 hybrid.

## Requisitos de hardware

- VRAM estimada: ~65 GiB para el checkpoint NVFP4 Pure en inferencia, segun indica el autor.
- GPU recomendadas: una unica GPU de 80-96 GB (A100 80 GB, H100 80 GB, H200) o una B200/B300.
- No cabe en GPU de consumo (RTX 4090 de 24 GB, RTX 3090 de 24 GB); para esos entornos existen las variantes GGUF, AWQ, W4A16 y los modelos Mini de 9B, 14B y 27B.
- Despliegue: el autor documenta vLLM con `--tensor-parallel-size 1 --max-model-len 4096 --enable-prefix-caching --generation-config vllm`. El formato compressed-tensors y safetensors es compatible con vLLM; no se documenta soporte de llama.cpp, Ollama ni TGI para este checkpoint concreto (si existe para la variante GGUF de la familia).
- Parametros de decodificacion certificados: `temperature=1.02`, `top_p=0.96`, `min_p=0.020`, `presence_penalty=0.09`, tokens de parada `[INST]` y `</s>`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoGPT Humanizer v195b NVFP4 Pure | 122,6 B dense | 128k en base, 4096 certificado | Humanizacion de texto en ingles | MRL-0.1, solo investigacion | Hugging Face, safetensors NVFP4 |
| EcoGPT Humanizer v195b NVFP4 hybrid | 122,6 B dense | 128k en base | Humanizacion, cuantizacion mixta NVFP4+FP8 | MRL-0.1 | Hugging Face, 79,64 GiB |
| EcoGPT Humanizer v195b FP8 | 122,6 B dense | 128k en base | Humanizacion, FP8_BLOCK | MRL-0.1 | Hugging Face, 115,0 GiB |
| EcoGPT Humanizer Mini 27B / 14B / 9B | 27B / 14B / 9B | no disponible | Humanizacion destilada para consumo | no disponible en la informacion | Hugging Face |

No se dispone de datos de modelos de terceros comparables en la informacion proporcionada; las alternativas listadas son variantes de cuantizacion y destilados de la misma familia.

## Limitaciones y advertencias

- Licencia MRL-0.1: uso no comercial y solo de investigacion. Cualquier uso comercial requiere licencia separada de Mistral AI.
- Obligacion de atribucion (MRL §2.3): todo uso permitido, derivado, benchmark o publicacion debe acreditar a EcoGPT con enlace a ecogpt.com y al identificador `ecogpt/humanizer-v195b-NVFP4-Pure`.
- Solo ingles: no hay soporte declarado para castellano ni otros idiomas.
- Tarea unica: el modelo esta especializado en reescritura; no es un asistente generalista y no se documenta tool calling ni razonamiento multi-paso.
- Riesgo de deriva factual: aunque el prompt exige preservar hechos verbatim, la fidelidad mecanica en la puerta de humo interna es del 43,8 %, por lo que conviene validar cifras y citas en produccion.
- Ratio de longitud mediano de 1,23x: las reescrituras tienden a alargar el texto original, lo que puede romper limites de extension en algunos flujos.
- Resultados de deteccion variables: 50 % en Joint sobre la puerta de humo de 16 documentos frente a ~80 % en All-112, lo que sugiere sensibilidad al dominio y al tipo de documento.
- Contexto efectivo limitado a 4096 tokens en la configuracion certificada, muy por debajo de los 128k del base.
- El checkpoint Pure NVFP4 no tiene cifras de benchmark publicadas propias; las cifras de referencia son del maestro y de otras cuantizaciones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario practicamente inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-v195b-NVFP4-Pure
- Modelo base: https://huggingface.co/mistralai/Mistral-Large-Instruct-2411
- Maestro BF16: https://huggingface.co/ecogpt/humanizer-v195b
- Variante FP8: https://huggingface.co/ecogpt/humanizer-v195b-FP8
- Variante NVFP4 hybrid: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Variante GGUF: https://huggingface.co/ecogpt/humanizer-v195b-GGUF
- Mini 27B: https://huggingface.co/ecogpt/humanizer-mini-27b
- Mini 14B: https://huggingface.co/ecogpt/humanizer-mini-14b
- Mini 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Autor: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- Estudio de EcoGPT: https://ecogpt.com/study
- Contacto comercial de Mistral AI: https://mistral.ai/contact/
