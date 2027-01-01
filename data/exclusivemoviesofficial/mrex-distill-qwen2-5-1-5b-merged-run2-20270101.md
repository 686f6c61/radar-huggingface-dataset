# ExclusiveMoviesOfficial/mrex-distill-qwen2-5-1-5b-merged-run2-20270101

## Resumen

mrex-distill-qwen2-5-1-5b-merged-run2-20270101 es un modelo de lenguaje derivado de Qwen2.5-1.5B-Instruct mediante la fusion de un adaptador LoRA en los pesos completos. Lo publica el usuario ExclusiveMoviesOfficial bajo la identidad "MR EX" y la licencia propietaria proprietary-exclusive-movies-ltd. No es un modelo entrenado desde cero: la arquitectura, los pesos base y el tokenizador son los de Qwen2.5-1.5B-Instruct, y lo que aporta el repositorio es la adaptacion obtenida en una ejecucion de destilacion.

La adaptacion proviene de una destilacion de conocimiento en la que el profesor fue Qwen2.5-7B-Instruct cuantizado a 4 bits y el alumno Qwen2.5-1.5B-Instruct, con LoRA de rango 16, alpha 32 sobre las proyecciones q/k/v/o, 72 pasos de entrenamiento, batch 2 con acumulacion de gradiente 4, semilla 13, sobre una Tesla T4 y 294 filas de entrenamiento con 9 filas reservadas. La perdida media por token en las filas reservadas paso de 3,0278 a 1,0965 y la perplejidad de 20,65 a 2,99.

Su relevancia es acotada pero concreta: demuestra un procedimiento de fusion en streaming sin GPU y sin residencia completa del modelo en memoria, verificado tensor a tensor, y publica una comparacion de comportamiento frente a base+adaptador en 22 prompts fijos. El modelo usa 1.543.714.304 parametros y esta etiquetado exclusivamente para arabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la fusion se re-codifica con round-to-nearest-even en bf16) |
| Idiomas soportados | arabe (ar) |
| Licencia | proprietary-exclusive-movies-ltd (campo `license: other` en el Hub; los pesos base conservan su propia licencia) |
| Formato de pesos | safetensors (libreria pytorch) |

Otros datos del repositorio: tamano de 3,1 GB, 338 tensores, 0 descargas y 0 likes en el momento de la consulta, creado el 2027-01-01 y actualizado el mismo dia.

## Arquitectura y entrenamiento

El modelo es un Qwen2.5-1.5B-Instruct sin modificaciones estructurales: misma arquitectura, mismos pesos base y mismo tokenizador. La unica diferencia respecto al modelo original son las 112 proyecciones q/k/v/o adaptadas por el LoRA, con rango 16 y alpha 32, fusionadas como `base + (B @ A) * (alpha / r)`. El proceso de fusion es en streaming: el fichero base se mapea en memoria, los tensores que el adaptador no toca se copian byte a byte y solo las proyecciones adaptadas se decodifican, se suman y se re-codifican con round-to-nearest-even, sin GPU y sin cargar el modelo completo en memoria.

El entrenamiento del adaptador consistio en una destilacion desde Qwen2.5-7B-Instruct en 4 bits hacia Qwen2.5-1.5B-Instruct, con 72 pasos, batch 2 y acumulacion de gradiente 4 (batch efectivo 8), semilla 13, sobre una Tesla T4. El conjunto de datos tenia 294 filas de entrenamiento y 9 de validacion. La perdida media por token en validacion bajo de 3,0278 a 1,0965 y la perplejidad de 20,65 a 2,99. No se documenta RLHF, DPO ni datos de composicion del dataset. La verificacion de la fusion comprobo los 338 tensores: 226 sin cambios y byte-identicos, 112 fusionados dentro de un ulp de bf16 respecto de `base + (B @ A) * 2.0`, con 0 fallos.

## Capacidades

- Generacion de texto en arabe, heredada del modelo base y ajustada por el adaptador.
- Destilacion de estilo y comportamiento del profesor Qwen2.5-7B-Instruct en 4 bits sobre el conjunto de 294 filas usado en la ejecucion.
- Razonamiento y comprension textual en arabe en la medida en que los soporte el modelo base de 1,5B parametros.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: el repositorio declara unicamente arabe; no se documentan otros idiomas.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponibles.
- Reproduccion fiel de base+adaptador en generacion voraz: 21 de 22 prompts fijos generan secuencias identicas.

## Casos de uso

- Evaluacion de tecnicas de fusion de adaptadores: el repositorio sirve como referencia reproducible de una fusion en streaming sin GPU, con verificacion tensor a tensor y tolerancia de un ulp de bf16 documentada.
- Experimentos de destilacion de conocimiento en entornos con recursos limitados: la ejecucion se completo en una Tesla T4 con 72 pasos y LoRA r16, lo que la convierte en una plantilla para probar destilacion de un profesor de 7B a un alumno de 1,5B.
- Generacion de texto en arabe en despliegues de baja huella: con 1,54B parametros y pesos safetensors de 3,1 GB, el modelo cabe en una GPU de consumo una vez cuantizado, aunque no se publican recetas de cuantizacion.
- Comparacion controlada entre un modelo fusionado y la pareja base+adaptador: el material del repositorio incluye los 22 prompts fijos, la configuracion de decodificacion voraz, 24 tokens nuevos y float32, util para disenar pruebas de regresion de fusiones.
- Formacion y auditoria de pipelines de publicacion: el repositorio documenta que el control de calidad de publicacion no se ejecuto antes de publicar (`publish_gate: not-run`) y que el repositorio se hizo publico porque se rechazo el almacenamiento privado, lo que sirve como caso de estudio de gobernanza de artefactos.
- Prototipado lingueistico en arabe con un modelo pequeno: para tareas de generacion o reformulacion donde no se requiera un modelo grande, el ajuste afinado sobre el modelo base puede aportar el estilo del profesor sin coste de inferencia adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son de entrenamiento y de validacion durante la ejecucion, no de evaluacion estandarizada:

| Metrica | Antes | Despues |
|---|---|---|
| Perdida media por token (9 filas reservadas) | 3,0278 | 1,0965 |
| Perplejidad (9 filas reservadas) | 20,65 | 2,99 |

| Metrica de fidelidad de la fusion | Resultado |
|---|---|
| Tensores totales | 338 |
| Tensores sin cambios y byte-identicos | 226 |
| Tensores fusionados dentro de 1 ulp de bf16 | 112 |
| Fallos de verificacion | 0 |
| Prompts fijos con secuencia identica a base+adaptador | 21 de 22 |
| Diferencia maxima de logits | 0,0377 (argmax coincidente) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en bf16 o fp16 para los pesos; en float32 rondaria 6,2 GB. No se publican tasas de cuantizacion verificadas.
- GPU recomendadas: la ejecucion de entrenamiento uso una Tesla T4. Para inferencia, cualquier GPU con 4 GB o mas de VRAM en bf16, o 8 GB en float32.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas en bf16 (por ejemplo, RTX 3050, RTX 3060, RTX 4060 y superiores). Con cuantizacion a 8 o 4 bits cabria en tarjetas de 2-3 GB, pero no se ha publicado una receta de cuantizacion para este modelo.
- Opciones de despliegue: al ser un Qwen2 de arquitectura estandar en safetensors, deberia cargarse con transformers, vLLM, TGI o llama.cpp tras conversion a GGUF, aunque el repositorio solo declara la libreria pytorch y no documenta despliegue. Estas compatibilidades no estan verificadas en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mrex-distill-qwen2-5-1-5b-merged-run2 | 1,54B | no disponible | arabe | proprietary-exclusive-movies-ltd | publico en Hub, 0 descargas |
| Qwen2.5-1.5B-Instruct (base) | 1,54B | no disponible | multilingue | licencia Qwen | publico en Hub |
| Qwen2.5-7B-Instruct (profesor) | ~7,6B | no disponible | multilingue | licencia Qwen | publico en Hub |

Frente al modelo base, este repositorio anade el ajuste de una destilacion sobre 294 filas en arabe, sin mejoras de contexto ni de arquitectura. Frente al profesor, el alumno tiene aproximadamente una quinta parte de los parametros, pero no hay benchmarks que cuantifiquen la diferencia de calidad. Los datos de contexto de los tres modelos no se proporcionan en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo entrenado desde cero: arquitectura, pesos base y tokenizador pertenecen a Qwen2.5-1.5B-Instruct; el valor anadido es solo la adaptacion del LoRA fusionado.
- El conjunto de validacion tiene 9 filas; los autores advierten explicitamente de que nueve filas de reserva son pocas y que la perdida no es calidad.
- La fusion introduce divergencia por redondeo: 1 de 22 prompts difiere de base+adaptador, con diferencia maxima de logits de 0,0377, consistente con el redondeo a bf16 de 28 capas acumuladas.
- Idioma: el repositorio declara unicamente arabe; el rendimiento en castellano, ingles u otros idiomas no esta documentado y no deberia asumirse.
- Licencia propietaria: proprietary-exclusive-movies-ltd. Las condiciones exactas de uso comercial no estan publicadas en la informacion disponible, y los pesos base conservan su propia licencia, que debe respetarse.
- El control de calidad de publicacion (`publish_gate`) no se ejecuto antes de publicar: el estado registrado es `not-run` con comprobaciones vacias, aunque se sello retroactivamente.
- El repositorio se hizo publico porque Hugging Face rechazo el almacenamiento privado por limite de plan, lo que indica que el autor pretendia que fuese privado.
- Sin datos de cuantizacion, contexto maximo, benchmarks, tool calling ni agentes; no se debe asumir ninguna de esas capacidades en produccion sin verificacion propia.
- Riesgo de alucinacion: no evaluado en la informacion disponible; es un modelo de 1,5B con un ajuste limitado a 294 filas.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/ExclusiveMoviesOfficial/mrex-distill-qwen2-5-1-5b-merged-run2-20270101)
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios de codigo ni demos.
