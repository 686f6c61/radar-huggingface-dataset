# jayyun98/Inkling-2-Mini-Uncensored-DFlash2

## Resumen

Inkling-2-Mini-Uncensored-DFlash2 es un modelo borrador (draft) para decodificación especulativa en formato GGUF BF16, publicado por el usuario jayyun98 y entrenado con la herramienta Draftfit. No es un modelo generativo completo: adapta el draft oficial Inkling-2-Mini-DFlash2 de Inco AI al modelo objetivo AtomicChat/Inkling-2-Mini-Uncensored-GGUF (cuantización AD-Q4_K), de modo que ambos se usan emparejados en llama.cpp para acelerar la generación de texto.

El modelo resuelve un problema concreto de eficiencia en inferencia local: la decodificación autorregresiva es limitada por memoria y, en entornos de consumo como Apple Silicon o GPUs pequeñas, la velocidad de decodificación es el cuello de botella. Un draft pequeño propone varios tokens por paso y el modelo objetivo los verifica en paralelo. Según las mediciones del autor, el draft eleva la velocidad de decodificación de 20,32 a 27,51 tokens por segundo (1,35x) sobre el objetivo uncensored.

Su relevancia radica en que está entrenado específicamente para un objetivo concreto con modificaciones de comportamiento (fine-tuning LoRA "uncensored"), algo que los drafts genéricos no cubren bien: la aceptación del draft depende de que su distribución se parezca a la del objetivo. El autor reporta una tasa de aceptación media del 51,15% por dominio frente al 49,51% del draft oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo borrador para decodificacion especulativa DFlash2); arquitectura detallada del draft no disponible |
| Parametros totales | no disponible (el autor no publica recuento; el repo ocupa 1,0 GB en BF16, pero no se infiere tamano de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como especificacion del modelo; el ejemplo de ejecucion usa 2048 tokens de contexto y profundidad de draft 7 |
| Tipos de cuantizacion | BF16 (unico archivo publicado: draft-bf16.gguf) |
| Idiomas soportados | no disponible; la evaluacion del autor cubre ingles y coreano |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El repositorio contiene un draft DFlash2, es decir, un modelo auxiliar de decodificacion especulativa que propone hasta 7 tokens por paso (--spec-draft-n-max 7) y que el modelo objetivo verifica en paralelo. Se distribuye en BF16 dentro de GGUF y se carga en llama.cpp con el parametro --spec-type draft-dflash2, lo que requiere una compilacion de llama.cpp con soporte nativo de DFlash2 (el autor indica que lo probo con el build b12870).

El entrenamiento se realizo con Draftfit, una herramienta del mismo autor para entrenar y evaluar drafts de decodificacion especulativa sobre una carga de trabajo propia. Este draft adapta el Inkling-2-Mini-DFlash2 oficial de Inco AI al objetivo AD-Q4_K de AtomicChat/Inkling-2-Mini-Uncensored. Los datos exactos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La evaluacion del autor usa 24 prompts balanceados en seis dominios (ficcion, dialogo, extraccion de informacion, codigo, razonamiento y reescritura), en ingles y coreano, con decodificacion greedy y 128 tokens de salida por prompt.

## Capacidades

- Aceleracion de decodificacion especulativa en llama.cpp: propone tokens para que el modelo objetivo los verifique por lotes.
- Compatibilidad nativa con el tipo de draft DFlash2 en llama.cpp (build b12870 o superior).
- Ajuste especifico a un objetivo uncensored cuantizado en AD-Q4_K, con tasas de aceptacion superiores al draft oficial en 5 de los 6 dominios evaluados.
- Control de parada temprana por confianza: el parametro --spec-draft-p-min permite dejar de proponer tokens cuando la confianza cae por debajo de un umbral; con 0 se desactiva.
- Uso con endpoints compatibles segun las etiquetas del repositorio (endpoints_compatible).
- No es un modelo conversacional autonomo: no genera texto por si mismo ni soporta tool calling, agentes o vision de forma nativa.

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: el autor reporta 27,51 tokens/s frente a 20,32 tokens/s sin draft (1,35x) en Metal con llama.cpp, un escenario donde el ancho de banda de memoria limita la decodificacion.
- Servicio de chat o roleplay sin filtros en produccion: el emparejamiento con el objetivo Inkling-2-Mini-Uncensored mantiene el comportamiento del modelo fine-tuneado mientras reduce la latencia percibida por el usuario.
- Generacion de ficcion y dialogo largo: son los dominios donde el draft mejora mas su aceptacion frente al oficial (35,70% frente a 33,37% en ficcion y 33,43% frente a 30,51% en dialogo), por lo que resulta adecuado para aplicaciones de escritura creativa.
- Extraccion estructurada de informacion: el dominio de extraccion alcanza un 59,68% de aceptacion, lo que lo hace viable para pipelines de parsing de documentos en los que el prompt es repetitivo.
- Razonamiento multi-paso con modelos pequenos: con un 78,72% de aceptacion en razonamiento, es el dominio mas favorable y sirve para asistentes tecnicos locales donde se encadenan respuestas cortas.
- Banco de pruebas de decodificacion especulativa: al estar entrenado con Draftfit, el repositorio sirve como referencia para medir aceptacion y throughput de drafts propios sobre la misma carga de trabajo.
- Reescritura y edicion de texto: aceptacion del 48,75% en reescritura, util para herramientas de correccion o reformulacion desplegadas en local.

## Benchmarks y rendimiento

Mediciones del autor en una pasada local sobre Apple Silicon (Metal, llama.cpp b12870), 24 prompts, decodificacion greedy, 128 tokens de salida, profundidad 7 y corte de confianza desactivado:

| Modo | Decode tok/s | Velocidad frente a sin draft | Aceptacion del draft | Longitud media de verificacion |
|---|---:|---:|---:|---:|
| Sin draft | 20,32 | 1,00x | — | — |
| DFlash2 oficial de Inkling | 27,66 | 1,36x | 46,10% | 4,52 |
| Este draft | 27,51 | 1,35x | 47,94% | 4,69 |

| Aceptacion por dominio | Oficial | Este draft |
|---|---:|---:|
| Ficcion | 33,37% | 35,70% |
| Dialogo | 30,51% | 33,43% |
| Extraccion de informacion | 58,93% | 59,68% |
| Codigo | 51,30% | 50,64% |
| Razonamiento | 74,69% | 78,72% |
| Reescritura | 48,26% | 48,75% |
| Media equiponderada por dominio | 49,51% | 51,15% |

El autor advierte que el throughput excluye el procesamiento del prompt, que los tiempos provienen de una sola pasada y no establecen una diferencia de velocidad entre ambos drafts, y que ambos divergieron de la salida greedy del objetivo sin draft en las mismas posiciones de los mismos cuatro prompts.

## Requisitos de hardware

- VRAM estimada para el draft: no disponible de forma explicita; el archivo BF16 ocupa 1,0 GB en el repositorio y debe residir junto al objetivo en memoria (con -ngld 99 se descarga en GPU).
- Memoria total requerida: la del modelo objetivo AD-Q4_K mas el draft BF16; el ejemplo usa -c 2048 y -np 1.
- GPU probada: Apple Silicon con Metal (llama.cpp b12870); no hay datos publicados para NVIDIA ni AMD.
- Cabe en GPUs de consumo: si, siempre que el objetivo Q4_K y el draft BF16 quepan en memoria; el consumo exacto depende del objetivo, no del draft.
- Opciones de despliegue: llama.cpp (llama-server) con soporte nativo de DFlash2; el repositorio declara compatibilidad con endpoints.
- Latencia y throughput: 27,51 tokens/s de decodificacion en el entorno medido por el autor, frente a 20,32 sin draft.
- Parametros de ejecucion recomendados por el autor: --spec-type draft-dflash2 --spec-draft-n-max 7 --spec-draft-p-min 0 -ngl 99 -ngld 99 -c 2048 -np 1 -fa on.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Aceptacion media | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-DFlash2 (este) | Draft DFlash2 para objetivo AD-Q4_K | GGUF BF16 | apache-2.0 | 51,15% (media por dominio) | Hugging Face, 2590 descargas |
| Inkling-2-Mini-DFlash2 (Inco AI) | Draft DFlash2 oficial | no disponible | no disponible | 49,51% (media por dominio) | Hugging Face |
| AtomicChat/Inkling-2-Mini-Uncensored-GGUF | Modelo objetivo | GGUF AD-Q4_K | apache-2.0 segun el campo license del repo | no aplica | Hugging Face |

No se dispone de comparaciones con otros modelos de la misma categoria fuera del ecosistema Inkling en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo funciona emparejado con su objetivo (AtomicChat/Inkling-2-Mini-Uncensored-GGUF, AD-Q4_K); usarlo con otro objetivo invalida las tasas de aceptacion reportadas.
- Requiere una compilacion reciente de llama.cpp con soporte nativo de DFlash2 (probado con b12870); versiones anteriores no lo cargaran.
- El modelo hereda el comportamiento "uncensored" del objetivo: no aplica filtros de seguridad, lo que implica responsabilidad legal y de contenido para quien lo despliega en produccion.
- Las cifras de rendimiento provienen de una unica pasada con 24 prompts y no constituyen evidencia estadistica de superioridad frente al draft oficial.
- Riesgo de alucinacion: en decodificacion especulativa, un draft con baja aceptacion puede degradar la fidelidad de la salida si se permiten divergencias; el autor reporta divergencias respecto a la salida greedy del objetivo en 4 de los 24 prompts.
- Cobertura linguistica limitada a ingles y coreano en la evaluacion; el rendimiento en castellano no esta verificado.
- El contexto del ejemplo es de 2048 tokens; no hay datos sobre comportamiento con ventanas mayores.
- El repositorio no publica recuento de parametros ni datos de entrenamiento, por lo que no se puede auditorar su tamano ni la composicion del dataset.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jayyun98/Inkling-2-Mini-Uncensored-DFlash2
- Modelo base (objetivo acoplado): https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- Archivo objetivo AD-Q4_K: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF/blob/main/Inkling-2-Mini-Uncensored-AD-Q4_K.gguf
- Draft oficial Inkling DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Herramienta Draftfit: https://github.com/JayYun98/Draftfit
- Archivo del draft en el repo: https://huggingface.co/jayyun98/Inkling-2-Mini-Uncensored-DFlash2/blob/main/draft-bf16.gguf
