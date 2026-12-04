# Cold-ServeLabs/Inkling-2-Mini-Mimic-Human-LoRA

## Resumen

Inkling-2-Mini-Mimic-Human es un adaptador LoRA de tipo PEFT desarrollado por Cold-Serve Labs, un laboratorio independiente de una sola persona, sobre el modelo base thinkingmachines/Inkling-2-Mini. El adaptador no reentrena el modelo completo: congela el backbone y el tower de vision, y modifica unicamente la capa de salida (`lm_head`) con un rango `r=64` y `alpha=32`. Su objetivo es reducir el llamado "AI slop" (prosa generica y reconocible como generada por IA) en tareas de escritura creativa y profesional, acercando el estilo del modelo a la prosa humana.

El modelo base es un MoE con la etiqueta `26B-A5B` (26.400 millones de parametros totales, aproximadamente 5.000 millones activos), con una arquitectura de tipo "looped MoE" que repite los bloques L06-L17 tres veces. El adaptador se entrena con una tecnica propia denominada Final-Token Preference Optimization (FTPO), que cancela exactamente el termino `log Z` de la funcion de perdida, sobre un conjunto de 167 "pivotes" de AI-slop repartidos en 35 palabras.

La relevancia actual del adaptador es doble: por un lado, demuestra que es posible modificar el estilo de un modelo grande tocando solo la capa de salida, con un coste de entrenamiento declarado de 0,00 USD y sin dano medible en el resto de capacidades; por otro, publica GGUFs en NVFP4 que, segun el autor, son sin perdida (733 de 734 tensores identicos bit a bit al modelo base). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un MoE con bucle (base: 26.4B-A5B, `L06-17 x 3`) |
| Parametros totales | Adaptador: no disponible (repo de 0.1 GB); base: 26.400 millones |
| Parametros activos | Base: aproximadamente 5.000 millones (etiqueta A5B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (GGUFs publicados en repo aparte); otras no disponibles |
| Idiomas soportados | No disponible (la model card esta en ingles y japones) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT); GGUF en repo separado |

## Arquitectura y entrenamiento

El adaptador es un LoRA quirurgico que solo afecta a `lm_head`, con `r=64` y `alpha=32`. El backbone (atencion en L06-L17), los expertos enrutados del MoE y el tower de vision nativo permanecen 100% congelados. El entrenamiento usa FTPO (Final-Token Preference Optimization) con cancelacion exacta de `log Z` y optimizador Adam con `eps=1e-4`, sobre 167 pivotes de AI-slop en 35 palabras seleccionadas por su baja tasa de aparicion en prosa humana pre-IA (0,0319%). El autor reporta que la actualizacion es 99,90% on-target con solo 0,10% de spillover fuera de objetivo, medido con una auditoria SVD sobre `dW = 0.5·B@A` en las 201.000 filas del vocabulario (`rel_delta_fro = 0.00275`).

La innovacion tecnica destacable es precisamente esa cancelacion exacta del termino de normalizacion en la perdida, que junto con el ajuste de epsilon del optimizador elimina el "polvo de redondeo" en BF16 a lo largo del vocabulario. El resultado es un adaptador que cambia el estilo sin degradar la distribucion de probabilidad del resto del vocabulario. El entrenamiento se declara con coste 0,00 USD.

## Capacidades

- Generacion de texto y escritura creativa y profesional con estilo mas humano y menos formulaico.
- Reduccion medible de AI slop: el indice compuesto de slop baja un 17,5% (de 9,98 a 8,23) en EQ-Bench Creative Writing v3.
- Razonamiento matematico basico: GSM8K-1319 con `T=0.0` y `effort=low` sube de 71,49% a 72,86%.
- Seguimiento de instrucciones: IFEval-541 con `T=0.6` baja ligeramente de 91,50% a 90,20%.
- Escritura de formato largo: en la prueba de estres de 2.000 palabras con `max_tokens=8192`, reduce el slop un 42% y mejora la diversidad lexica (`distinct-4` de 0,852 a 0,873).
- Vision: el tower de vision del modelo base queda intacto y funcional.
- Tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Generacion de correos profesionales: el adaptador reduce el slop un 16% en la suite Everyday12 de correos formales, lo que lo hace adecuado para comunicaciones de empresa donde el tono generico delata el origen automatico.
- Escritura creativa de formato largo: con contexto de hasta `max_tokens=8192` en las pruebas, sirve para relatos de varias escenas, epistolas y diarios de campo sin caer en bucles de 6 gramos (tasa reducida de 6/8 a 3/8 en la prueba de estres).
- Redaccion de resenas y contenido de marketing: la suite OOD-80 de prosa cotidiana sube el pase humano de Fakespot del 23,8% al 30,0%, util para contenido que debe sonar autentico.
- Reescritura y edicion de estilo: al estar implementado como LoRA sobre `lm_head`, puede combinarse con el modelo base en pipelines de postprocesado para humanizar textos generados por otros sistemas.
- Generacion de documentacion tecnica con tono natural: mantiene el rendimiento en IFEval (90,2%) y GSM8K (72,86%), por lo que puede usarse en tareas donde se requiere seguir instrucciones y ademas un registro menos robotico.
- Prototipado de asistentes de escritura en local: los GGUFs NVFP4 permiten desplegar el modelo en entornos con recursos limitados conservando el estilo del adaptador.
- Investigacion sobre control de estilo: sirve como caso de estudio reproducible de edicion de comportamiento via `lm_head` congelando el resto de la red.

## Benchmarks y rendimiento

| Benchmark | Base Inkling-2-Mini | Mimic-Human v2 | Delta |
|---|---:|---:|---:|
| EQ-Bench Creative Writing v3 (`n=32`, juez ciego) | 54,34 (0/32 cortes) | 52,54 (1/32 cortes, 96,9% validos) | -1,80 |
| EQ-Bench CW v3, pase humano Fakespot | 46,9% | 71,9% | +25,0 pp |
| EQ-Bench CW v3, AI Slop Composite | 9,98 | 8,23 | -17,5% |
| GSM8K-1319 (`T=0.0`, `effort=low`) | 71,49% (943/1319) | 72,86% (961/1319) | +1,37 pp |
| IFEval-541 (`T=0.6`, `effort=low`) | 91,50% (495/541) | 90,20% (488/541) | -1,30 pp |
| SVD Off-Target Vocab Spillover | 0,00% | 0,10% (99,90% on-target) | 940x mas limpio que v1 |
| Estres formato largo 2.000 palabras (`n=8`) | 1/8 cortes, 6/8 con 6g, d4=0,852, slop 0,43 | 1/8 cortes, 3/8 con 6g, d4=0,873, slop 0,25 | Mejor en las 4 metricas (-42% slop) |
| OOD-80 prosa cotidiana (`n=80`, `T=0.80`) | 100,0% validos, Fakespot 23,8% | 100,0% validos, Fakespot 30,0%, slop 5,76 | +6,2 pp pase humano |
| Everyday12 Frontier (correos formales) | slop 9,51 | slop 7,99 | -16,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base es de 26.400 millones de parametros totales con aproximadamente 5.000 millones activos, lo que condiciona el consumo; el adaptador en si ocupa unos 0,1 GB.
- GPU recomendadas: no disponible. Por el tamano del modelo base, se necesitarian GPUs de centro de datos (A100, H100) o configuraciones multi-GPU; no se confirma que quepa en consumer GPU.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: PEFT (libreria declarada) y llama.cpp u otros runners compatibles con GGUF, dado que se publican GGUFs NVFP4 en el repo `Cold-ServeLabs/Inkling-2-Mini-Mimic-Human-GGUF`. vLLM, TGI u Ollama: no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Mimic-Human (LoRA) | Base 26,4B-A5B; adaptador en `lm_head` | No disponible | Reduccion de AI slop en escritura | Apache 2.0 | Hugging Face (6 descargas) |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B-A5B | No disponible | Modelo generalista MoE con vision | No disponible | Hugging Face |
| Claude Fable 5.2 | No disponible | No disponible | Escritura frontier (referencia en las suites del autor) | Propietaria | API |
| GPT-6.2 Astra | No disponible | No disponible | Escritura frontier (referencia en las suites del autor) | Propietaria | API |
| Gemini 4 Neon | No disponible | No disponible | Escritura frontier (referencia en las suites del autor) | Propietaria | API |

## Limitaciones y advertencias

- El adaptador solo modifica `lm_head`; no mejora razonamiento, conocimiento ni capacidades del modelo base, y hereda todos sus sesgos y limitaciones.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo base puede alucinar y el adaptador no lo corrige.
- En EQ-Bench Creative Writing v3 el adaptador obtiene 1,80 puntos menos que el base (52,54 frente a 54,34) y produce 1/32 respuestas cortadas, por lo que no es una mejora universal en calidad creativa.
- IFEval baja 1,30 pp (de 91,50% a 90,20%), lo que sugiere una ligera perdida en seguimiento estricto de instrucciones.
- En la suite Everyday12 de correos formales, los modelos frontier en la nube siguen por delante en rango formal, segun el propio autor.
- El adaptador se entrena sobre 35 palabras concretas de AI-slop; su efecto fuera de ese vocabulario es limitado (0,10% de spillover medido, no necesariamente cero en todos los dominios).
- El modelo base tiene 26.400 millones de parametros, lo que implica requisitos de hardware elevados no especificados; verificar antes de desplegar en produccion.
- Idiomas soportados no disponibles: la model card esta en ingles y japones, pero no se confirma el soporte multilingue.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base por separado.
- Cifras de benchmarks reportadas por el propio autor, con suites internas y jueces ciegos declarados; no hay validacion independiente en la informacion disponible.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Cold-ServeLabs/Inkling-2-Mini-Mimic-Human-LoRA
- GGUFs NVFP4: https://huggingface.co/Cold-ServeLabs/Inkling-2-Mini-Mimic-Human-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Metodologia y criterios de benchmark (EN): https://coldservelabs.com/research/mimic-human
- Metodologia y criterios de benchmark (JA): https://coldservelabs.com/ja/research/mimic-human
- Apoyo al autor (Ko-fi): https://ko-fi.com/coldservelabs
