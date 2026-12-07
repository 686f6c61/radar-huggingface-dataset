# DCTR/FlashRobo-27B-DFlash2

## Resumen

FlashRobo-27B-DFlash2 es un modelo borrador (drafter) de prediccion multi-token basado en la tecnica de difusion por bloques DFlash2, desarrollado por DCTR como componente auxiliar del modelo objetivo DCTR/FlashRobo-27B. No es un modelo generativo autonomo: su unica funcion es acelerar la decodificacion especulativa del modelo FlashRobo-27B, un VLM de tipo robot policy que combina razonamiento en tiempo real con control de robots. El borrador lee los estados ocultos del modelo objetivo en las capas 5, 19, 33, 47 y 61 y reutiliza su embedding y su `lm_head`, de modo que solo funciona emparejado con ese modelo concreto.

El modelo se distribuye como un fine-tune del drafter original de Qwen3.8-27B, adaptado a las particularidades de FlashRobo-27B. Su relevancia practica es el rendimiento en inferencia: con este borrador la decodificacion es aproximadamente 3,5 veces mas rapida que sin borrador (233 frente a 66 tok/s en BF16 sobre 2 x H100), con 4,2 tokens aceptados por verificacion. La longitud de aceptacion sobre las rondas propias de FlashRobo-27B es de 4,06 tokens por paso de verificacion, frente a 3,2 del drafter original de Qwen3.8-27B.

El repositorio contiene 1.924.404.480 parametros en safetensors (3,8 GB) y se publica bajo licencia Apache 2.0. La arquitectura del borrador es una pila de 5 capas con tamano de bloque 8, especifica para decodificacion especulativa DFlash2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 block-diffusion drafter (5 capas borrador, tamano de bloque 8) sobre el modelo objetivo FlashRobo-27B |
| Parametros totales | 1.924.404.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (entrenado y probado en BF16); el modelo objetivo dispone de variante NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El borrador es un modelo de difusion por bloques DFlash2 con 5 capas de draft y tamano de bloque 8. No genera texto de forma independiente: consume los estados ocultos del modelo objetivo FlashRobo-27B extraidos de las capas 5, 19, 33, 47 y 61, y reutiliza el embedding y el `lm_head` del objetivo. Por este diseno acoplado, el borrador solo es valido con FlashRobo-27B (y su variante NVFP4); no puede usarse con otros modelos.

El entrenamiento sigue una receta de dos etapas descrita en la seccion 2.2 de la pagina del proyecto, con un driver de rollout y herramientas de medicion de longitud de aceptacion incluidas en el repositorio de codigo (`2_multi_token_prediction/`). El fine-tune parte del drafter original de Qwen3.8-27B y se adapta a las rondas de decision de FlashRobo-27B. El resultado es un borrador cuya distribucion de salida es identica a la del objetivo, ya que cada token propuesto se verifica contra el modelo principal. La aceptacion offline mejora un 0,2 % respecto a su inicializacion (479 frente a 481 tok/s en serving).

## Capacidades

- Prediccion multi-token especulativa para acelerar la decodificacion del modelo objetivo FlashRobo-27B.
- Generacion de propuestas de tokens por bloques de tamano 8, verificadas por el modelo objetivo.
- Acoplamiento a los estados ocultos de las capas 5, 19, 33, 47 y 61 del objetivo.
- Reutilizacion del embedding y del `lm_head` del modelo objetivo.
- Compatibilidad con el backend de atencion fa3 y con SGLang 0.5.23 (soporte DFlash2).
- No soporta tool calling, agentes, vision ni audio por si mismo: hereda las capacidades del modelo objetivo a traves de la verificacion.

## Casos de uso

- Aceleracion de inferencia en produccion de FlashRobo-27B: desplegar el par objetivo + borrador en SGLang con `--speculative-algorithm DFLASH` para reducir la latencia de decodificacion aproximadamente 3,5 veces (233 frente a 66 tok/s en BF16 sobre 2 x H100).
- Control de robots en tiempo real: como FlashRobo-27B es una robot policy, el borrador permite cumplir requisitos de latencia en bucles de decision donde cada milisegundo cuenta, manteniendo la distribucion de salida del objetivo.
- Serving de alta concurrencia: al aumentar el throughput por GPU, permite atender mas peticiones simultaneas en el mismo hardware sin cambiar la calidad de las respuestas.
- Despliegue con cuantizacion NVFP4: el borrador es compatible con FlashRobo-27B-NVFP4, lo que permite combinar cuantizacion del objetivo con decodificacion especulativa.
- Evaluacion de tecnicas de decodificacion especulativa: sirve como referencia reproducible para medir longitud de aceptacion y ganancia de throughput en cargas de robotica (LIBERO y LIBERO-Pro).
- Investigacion en prediccion multi-token: el codigo de entrenamiento en dos etapas y las herramientas de aceptacion permiten reproducir y extender la receta sobre otros objetivos.

## Benchmarks y rendimiento

| Metrica | FlashRobo-27B-DFlash2 | Drafter original Qwen3.8-27B |
|---|---|---|
| Throughput BF16 (2 x H100) | 233 tok/s | 66 tok/s (sin borrador) |
| Tokens aceptados por verificacion (serving) | 4,2 | no disponible |
| Longitud de aceptacion (rondas FlashRobo, LIBERO + LIBERO-Pro) | 4,06 | 3,2 |
| Aceptacion offline (tok/s) | 479 (fine-tune) / 481 (inicializacion) | no disponible |

Los datos de longitud de aceptacion se calculan sobre 44.623 rondas de decision en LIBERO y LIBERO-Pro. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el borrador no se evalua como modelo generativo autonomo.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 3,8 GB en BF16; en inferencia debe sumarse la memoria del modelo objetivo FlashRobo-27B (aproximadamente 54 GB en BF16, menos en NVFP4).
- GPU recomendadas: el ejemplo oficial usa 2 x H100 con `--tp-size 2`; tambien es valido cualquier despliegue que soporte el objetivo con backend fa3.
- GPU de consumo: el borrador por si solo cabe en GPUs consumer, pero el modelo objetivo de 27B requiere cuantizacion agresiva o multiples GPU para un serving realista.
- Opciones de despliegue: SGLang 0.5.23 o superior con soporte DFlash2; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Parametros criticos: `--speculative-num-draft-tokens` debe ser igual al tamano de bloque (8); un valor distinto produce resultados incorrectos de forma silenciosa.
- Throughput estimado: 233 tok/s en BF16 sobre 2 x H100 con el borrador, frente a 66 tok/s sin el.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Throughput | Licencia |
|---|---|---|---|---|---|
| FlashRobo-27B-DFlash2 | 1,92 B (borrador) | DFlash2 drafter | no disponible | 233 tok/s (2 x H100) | Apache 2.0 |
| DFlash2 drafter de Qwen3.8-27B | no disponible | DFlash2 drafter | no disponible | no disponible | no disponible |
| FlashRobo-27B (objetivo) | 27 B (aprox.) | VLM robot policy | no disponible | 66 tok/s sin borrador | Apache 2.0 |

La comparativa directa solo es posible contra el drafter original de Qwen3.8-27B, que sirve de inicializacion y sobre el que se gana en longitud de aceptacion (4,06 frente a 3,2). No se dispone de datos de otros drafters comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona emparejado con DCTR/FlashRobo-27B o su variante NVFP4; no puede usarse con otros modelos.
- El parametro `--speculative-num-draft-tokens` debe coincidir exactamente con el tamano de bloque (8); un desajuste produce salidas incorrectas sin error visible.
- Requiere SGLang 0.5.23 o superior con soporte DFlash2 y backend fa3; el ecosistema de despliegue es limitado.
- No se han publicado datos de sesgos, idiomas soportados ni evaluaciones de seguridad en la informacion disponible.
- El riesgo de alucinacion es el del modelo objetivo, ya que la salida se verifica contra el; el borrador no introduce distribucion propia.
- La licencia Apache 2.0 permite uso comercial, pero el modelo objetivo debe cumplir su propia licencia y terminos.
- El rendimiento medido (3,5x) corresponde a un entorno concreto (2 x H100, BF16); en otros hardware o cuantizaciones la ganancia puede variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DCTR/FlashRobo-27B-DFlash2
- Modelo objetivo: https://huggingface.co/DCTR/FlashRobo-27B
- Variante NVFP4: https://huggingface.co/DCTR/FlashRobo-27B-NVFP4
- Coleccion FlashRobo: https://huggingface.co/collections/DCTR/flashrobo-6b1224b4b49760f678db3fc1
- Paper: https://xiyuanyang45.github.io/FlashRobo/paper/FlashRobo.pdf
- Pagina del proyecto: https://xiyuanyang45.github.io/FlashRobo/
- Codigo: https://github.com/xiyuanyang45/FlashRobo
- Receta de entrenamiento multi-token: https://github.com/xiyuanyang45/FlashRobo/tree/main/2_multi_token_prediction
- Repositorio DFlash2: https://github.com/z-lab/dflash
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
