# ecogpt/humanizer-v195b-MLX-8bit

## Resumen

EcoGPT Humanizer v195b (MLX 8-bit) es un ajuste fino de tipo "humanizer" de un solo paso (one-shot) derivado de `mistralai/Mistral-Large-Instruct-2411`, desarrollado por Karsten Palmer para la plataforma EcoGPT. Su proposito es reescribir borradores de texto para que suenen a escritura humana natural, manteniendo la estructura de parrafos, la voz, el registro y todos los hechos, cifras, nombres propios, citas y URLs del original. Se distribuye como cuantizacion afin de 8 bits para Apple Silicon mediante MLX (`group_size=64`), con un tamano de repositorio de 130,3 GB.

El modelo es denso, con 122,6B parametros totales y activos, y hereda la arquitectura y la ventana de contexto del modelo base de Mistral. Su relevancia practica radica en que ofrece una tarea muy acotada (reescritura preservando contenido) con un prompt y unos parametros de decodificacion certificados por el autor, lo que facilita su evaluacion reproducible frente a detectores como GPTZero o DualDet-v3. Al estar bajo la Mistral AI Research License (MRL-0.1), su uso queda restringido a fines no comerciales o de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Large-Instruct-2411) |
| Parametros totales | 122,6B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 8-bit affine (`group_size=64`); la familia incluye BF16, FP8, INT8, NVFP4, W4A16, AWQ, GGUF y MLX 6/4/3-bit |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MRL-0.1 (Mistral AI Research License, solo investigacion / no comercial) |
| Formato de pesos | Safetensors en formato MLX |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Mistral-Large-Instruct-2411`, un transformer denso de 122,6B parametros, y se ajusta de forma especifica para la tarea de humanizacion de texto en un solo paso. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible.

La innovacion destacable no esta en la arquitectura sino en la especializacion: el autor publica un prompt certificado con delimitadores `[INST]` de Mistral y unos parametros de decodificacion concretos (`temperature=1.02`, `top_p=0.96`, `min_p=0.020`, `presence_penalty=0.09`, stop tokens `["[INST]", "</s>"]`). La cuantizacion MLX 8-bit con `group_size=64` reduce el peso a unos 130 GiB para ejecucion en Apple Silicon, y la familia incluye versiones destiladas "Mini" de 27B, 14B y 9B para consumo.

## Capacidades

- Generacion de texto orientada a reescritura: transforma un borrador en texto con voz humana manteniendo parrafos, listas numeradas y vinetas.
- Preservacion de contenido: conserva hechos, nombres propios, numeros, fechas, citas directas, URLs, placeholders, cabeceras y matices (hedges) de forma literal.
- Restriccion de omision e invencion: el prompt certificado prohibe omitir puntos o inventar detalles, conocimiento externo o afirmaciones.
- Control de longitud: mantiene la extension cercana al texto original.
- Idiomas: solo ingles segun los metadatos del modelo.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Reescritura de articulos y blog posts: el modelo convierte un borrador generado o traducido en prosa con voz humana, manteniendo estructura y datos, gracias a su tarea one-shot y al prompt certificado.
- Edicion de documentacion tecnica: reescribe guias y READMEs preservando literalmente comandos, URLs y nombres de funciones, lo que evita errores de contenido en documentacion publicada.
- Preparacion de comunicados y notas de prensa: suaviza el tono roboticos manteniendo fechas, cifras y citas textuales, util en entornos editoriales en ingles.
- Redaccion academica no comercial: en investigacion, puede usarse para humanizar borradores bajo la licencia MRL, siempre con atribucion a EcoGPT segun la seccion 2.3.
- Evaluacion de detectores de IA: con los parametros de decodificacion certificados y los benchmarks publicados (GPTZero 5.0b, DualDet-v3), sirve como referencia reproducible para comparar detectores.
- Pruebas en Apple Silicon: al estar en formato MLX 8-bit, es adecuado para prototipado local en Mac con chip Apple Silicon (aunque el tamano de 130 GB exige equipos de gama muy alta).

## Benchmarks y rendimiento

Los resultados publicados corresponden a la familia v195b (no especificamente a la variante MLX 8-bit) en una sola pasada (`K=1`):

| Checkpoint | Tamano | Live GPTZero 5.0b (All-112) | DualDet-v3 All-112 (GZ / PG / Joint) | RegMech |
|---|---:|---:|---:|---:|
| `ecogpt/humanizer-v195b` (BF16) | 228,4 GiB | 89/112 (79,5%) | 91 / 104 / 91 | 92,9% |
| `ecogpt/humanizer-v195b-FP8` | 115,0 GiB | 89/112 (79,5%) | 88 / 105 / 88 | 93,8% |
| `ecogpt/humanizer-v195b-nvfp4` | 79,64 GiB | 90/112 (80,4%) | 93 / 104 / 92 | 91,1% |

En `student_docs_30`, el BF16 certifica 93,3% Live GZ5, 90,0% Live PG41, 86,7% Live Joint y 100% Mech. No se han publicado resultados especificos para la variante MLX 8-bit en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 130,3 GB en MLX 8-bit, por lo que se necesita al menos esa cantidad de memoria unificada disponible.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (Mac Studio o Mac Pro con 192 GB de memoria unificada son los equipos realistas; los Mac con 128 GB quedan por debajo del tamano del checkpoint).
- Cabe en consumer GPU: no en GPUs de consumo convencionales; las variantes GGUF o MLX 4-bit/3-bit y los "Mini" de 9B-27B amplian el alcance a equipos menores.
- Opciones de despliegue: `mlx-lm` (libreria declarada), con el comando `python -m mlx_lm generate`; la familia incluye GGUF, AWQ y W4A16 para otros entornos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoGPT Humanizer v195b MLX 8-bit | 122,6B denso | No disponible | Humanizacion one-shot | MRL-0.1 (no comercial) | Hugging Face (MLX) |
| Mistral-Large-Instruct-2411 (base) | 122,6B denso | No disponible | Instrucciones generales | MRL-0.1 | Hugging Face |
| EcoGPT Humanizer Mini 27B | No disponible | No disponible | Humanizacion destilada | No disponible | Hugging Face |
| EcoGPT Humanizer v195b GGUF | 122,6B denso | No disponible | Humanizacion (formato GGUF) | MRL-0.1 | Hugging Face |

No se dispone de datos de modelos de humanizacion comparables fuera de la propia familia EcoGPT en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: MRL-0.1 prohibe el uso comercial; cualquier uso comercial requiere licencia separada de Mistral AI.
- Obligacion de atribucion: segun MRL 2.3, todo uso, derivado, benchmark o publicacion debe acreditar a EcoGPT con enlaces a ecogpt.com y al modelo.
- Solo ingles: el modelo esta etiquetado unicamente para ingles; el prompt menciona "same language", pero no hay soporte declarado para otros idiomas.
- Riesgo de alucinacion: aunque el prompt prohibe inventar detalles, no hay garantia mecanica de que se cumpla en todos los casos.
- Tamano muy elevado: 130,3 GB en MLX 8-bit limita el despliegue a hardware Apple Silicon de gama muy alta.
- Sin datos de contexto: no se especifica la longitud de contexto heredada del modelo base.
- Modelo especializado: no es un asistente general; su uso fuera de la tarea de reescritura no esta documentado.
- Sin benchmarks propios: las cifras publicadas corresponden a otras variantes de la familia, no a la MLX 8-bit.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-v195b-MLX-8bit
- Modelo base: https://huggingface.co/mistralai/Mistral-Large-Instruct-2411
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- Estudio EcoGPT: https://ecogpt.com/study
- ecogpt.co: https://www.ecogpt.co/
- Perfil del autor: https://huggingface.co/karsten-ml
- Variantes de la familia: BF16, FP8, INT8, NVFP4 Hybrid, NVFP4 Pure, W4A16, AWQ, GGUF, MLX 6-bit, MLX 4-bit, MLX 3-bit (enlazadas desde la model card)
- Minis destilados: https://huggingface.co/ecogpt/humanizer-mini-27b, https://huggingface.co/ecogpt/humanizer-mini-14b, https://huggingface.co/ecogpt/humanizer-mini-9b
