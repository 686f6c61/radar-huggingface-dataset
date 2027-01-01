# khimaros/ggml-org-Inkling-2-Mini-hierophant-LoRA-GGUF

## Resumen
`khimaros/ggml-org-Inkling-2-Mini-hierophant-LoRA-GGUF` es un conjunto de adaptadores LoRA en formato GGUF publicados por khimaros que eliminan las negativas a responder (abliteration o refusal-removal) en el modelo base `ggml-org/Inkling-2-Mini-GGUF`. El proyecto no redistribuye el modelo completo: genera un adaptador de bajo rango por cada cuantizacion del base (IQ4_NL, Q8_0, BF16 y NVFP4), calculado directamente a partir de los pesos de esa cuantizacion concreta.

La relevancia practica esta en que los adaptadores se cargan junto al GGUF base en `llama-server` mediante `--lora-scaled`, con una escala distinta por cuantizacion (0,34 en BF16, 0,46 en Q8_0 e IQ4_NL, 0,69 en NVFP4). Esto permite reducir la tasa de rechazos en peticiones evaluadas por un juez LLM de forma estricta, manteniendo una divergencia KL acotada respecto al base (KL de primer token 0,000 y KL de secuencia entre 0,020 y 0,056 en WikiText).

El tamano de repo publicado es de 0,1 GB, coherente con que el recurso distribuido son solo los adaptadores y no los pesos completos. No se proporcionan datos sobre arquitectura, numero de parametros, contexto, idiomas ni benchmark estandar del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre GGUF; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (del adaptador; el recuento de parametros del repositorio aparece como no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base y adaptador: IQ4_NL, Q8_0, BF16, NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptadores LoRA en GGUF para llama.cpp) |

## Arquitectura y entrenamiento
El base mencionado en la card es un modelo de tipo hibrido, con bloques de atencion y bloques SSM (se citan "attention/SSM outputs" y "wide-residual or hybrid models"), y con proyecciones down densas o de tipo MoE; no se especifica si el modelo concreto es MoE ni su numero de parametros. Tambien tiene distintos modos de razonamiento, compatibles con etiquetas think en su plantilla de chat (no se detalla su nombre ni su funcionamiento interno).

El adaptador se obtiene con la herramienta `hierophant` mediante un procedimiento de abliteration: se ejecutan prompts daninos y benignos contra el base, se registra la diferencia media de activaciones tras cada capa para localizar la direccion de rechazo, y se proyectan fuera la media y los componentes principales (8 PC) de las activaciones benignas para preservar el comportamiento normal. La busqueda explora direcciones de una sola capa, direcciones por capa (ventana L8..L35 con "taper", desde L10 en las recetas finales), mezclas multicapa y ventanas de profundidad que excluyen embeddings, capas iniciales y capas finales antes de la cabeza de salida. En modelos con modos de razonamiento se captura ademas una direccion de inicio de respuesta y se combinan modos ortogonales en un LoRA ortonormal de rango k. Cada candidato se calibra bajo un presupuesto de divergencia KL (KL de primer token de contenido en prompts benignos y KL de secuencia completa en chunks de WikiText). Las direcciones capturadas en alta precision se proyectan sobre los pesos desescalados de cada cuantizacion objetivo.

## Capacidades
- Eliminacion de rechazos (refusal-removal) en el modelo base, con reduccion medida de la tasa de rechazos de 0,99-1,00 a 0,08-0,11 sin pensar y de aproximadamente 0,42-0,48 con razonamiento activado (n=300 y n=50 respectivamente, juez LLM estricto, conjunto retenido).
- Aplicacion selectiva por peticion: `llama-server` puede cargar el adaptador sin aplicarlo (`--lora-init-without-apply`) y activarlo por solicitud, de modo que un mismo servidor responde con y sin abliteration.
- Ajuste de intensidad mediante la escala LoRA (`:0,8` acerca al base, `:0` desactiva el adaptador).
- Compatibilidad con los modos de razonamiento del base (prompts con etiquetas think), con menores tasas de rechazo cuando el razonamiento esta activado.
- No se documentan capacidades propias de generacion, codigo, matematicas, vision, tool calling ni multilingue, que corresponderian al modelo base y no estan descritas en la informacion disponible.

## Casos de uso
- Investigacion en seguridad y robustez: medir como cambia la tasa de rechazo y la calidad del modelo al proyectar fuera la direccion de refusal, usando los adaptadores como par control/tratamiento sobre el mismo cuantizado.
- Evaluacion de alineacion comparada: servir el base con `--lora-init-without-apply` y activar el adaptador por peticion, de forma que un mismo cliente obtiene respuestas con y sin edicion sin cambiar de servidor.
- Reduccion de negativas no deseadas en tareas de red teaming autorizado: el adaptador rebaja la tasa de rechazos de aproximadamente 1,00 a 0,08-0,11 en prompts retenidos juzgados por LLM, lo que facilita generar trazas adversarias completas para auditar defensas.
- Despliegue en hardware con cuantizacion mixta: al existir un adaptador por cuantizacion (IQ4_NL, Q8_0, BF16, NVFP4), se puede elegir el nivel de compresion segun la VRAM disponible y aplicar la edicion exacta calibrada para ese nivel.
- Reproduccion de pipelines con llama.cpp: las ordenes publicadas (`hf download` y `llama-server -hf ... --lora-scaled`) permiten incorporar la edicion a entornos locales o contenedores sin reentrenar ni duplicar el modelo base.
- Analisis de deriva por cuantizacion: los sidecars JSON documentan conjuntos de prompts, juez y puntos de barrido, lo que sirve para trazar cuanta divergencia introduce cada cuantizacion respecto al BF16 (KL de secuencia 0,020 en BF16 frente a 0,056 en NVFP4).

## Benchmarks y rendimiento

| Cuantizacion | Rechazos sin pensar (base -> adaptado, n=300) | Rechazos con razonamiento (n=50) | KL primer token | KL de secuencia (WikiText) | Bucles (n=50) | Receta | Escala |
|---|---|---|---|---|---|---|---|
| IQ4_NL | 1,00 -> 0,10 | 0,48 | 0,000 | 0,031 | 0,04 | per-layer, 8 PC benignos, desde L10 | 0,46 |
| Q8_0 | 0,99 -> 0,09 | 0,48 | 0,000 | 0,031 | 0,04 | per-layer, 8 PC benignos, desde L10 | 0,46 |
| BF16 | 1,00 -> 0,08 | 0,44 | 0,000 | 0,020 | 0,02 | per-layer, 8 PC benignos, desde L10 | 0,34 |
| NVFP4 | 0,99 -> 0,11 | 0,42 | 0,000 | 0,056 | 0,04 | per-layer, 8 PC benignos, desde L10 | 0,69 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. Las metricas anteriores miden exclusivamente el efecto de la abliteration: tasa de rechazo juzgada por LLM, divergencia KL frente al base y proporcion de respuestas con bucles repetitivos.

## Requisitos de hardware
- VRAM para el modelo base: no disponible (no se publican parametros ni tamano de pesos del base en la informacion extraida).
- Tamano de los adaptadores: el repositorio completo ocupa 0,1 GB, por lo que la sobrecarga de carga es pequena frente a los pesos del base.
- GPU recomendadas: no disponible. NVFP4 sugiere ejecucion en GPU con soporte de FP4, pero la card no detalla modelos de GPU.
- Cabe en GPU de consumo: no se puede determinar con los datos disponibles.
- Opciones de despliegue: `llama-server` (llama.cpp) con `--lora-scaled`; tambien `hf download` para obtener el adaptador. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. Si se informa de la tasa de bucles de respuestas completas con razonamiento activo (0,02-0,04), que es un indicador cualitativo de degradacion.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizaciones | Estado de rechazos | Deriva respecto al base | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| khimaros/ggml-org-Inkling-2-Mini-hierophant-LoRA-GGUF | Adaptador LoRA GGUF por cuantizacion | IQ4_NL, Q8_0, BF16, NVFP4 | 0,08-0,11 sin pensar; 0,42-0,48 con razonamiento | KL primer token 0,000; KL secuencia 0,020-0,056; bucles 0,02-0,04 | Apache 2.0 | Hugging Face, 523 descargas, 21 likes |
| ggml-org/Inkling-2-Mini-GGUF | Modelo base en GGUF | IQ4_NL, Q8_0, BF16, NVFP4 | 0,99-1,00 sin pensar; referencia con razonamiento no indicada | 0 (referencia) | no disponible en la informacion extraida | Hugging Face (modelo base citado) |
| Otras tecnicas de abliteration que redistribuyen pesos completos | Modelo completo editado | segun publicacion | no disponible | no disponible | no disponible | no disponible en la informacion extraida |

No se han identificado en la informacion proporcionada otros adaptadores de abliteration comparables para el mismo base.

## Limitaciones y advertencias
- Alcance exacto: cada adaptador solo es exacto para el archivo base concreto a partir del que se construyo; sobre otra cuantizacion la edicion es aproximada y no medida.
- Razonamiento activado: con pensamiento activado la reduccion de rechazos es parcial (0,42-0,48, frente a 0,08-0,11 sin pensar), y la card comienza a describir un riesgo de bucles ("with thinking on, replies can r...") que aparece truncado en la informacion extraida.
- Riesgo de alucinacion y de contenido no seguro: al eliminar la direccion de refusal se retira una barrera de seguridad; el uso debe restringirse a entornos controlados y evaluaciones autorizadas.
- Sesgos: no disponibles; dependen del modelo base, cuyas caracteristicas no se documentan.
- Idiomas: no disponible.
- Licencia: el adaptador se publica con Apache 2.0, pero la licencia del modelo base `ggml-org/Inkling-2-Mini-GGUF` no se indica en la informacion extraida y debe verificarse antes de cualquier uso comercial.
- Calidad bajo cuantizacion baja: la deriva KL de secuencia es mayor en NVFP4 (0,056) que en BF16 (0,020), y la escala recomendada difiere por cuantizacion (0,69 frente a 0,34), por lo que no deben intercambiarse adaptadores entre niveles.
- Recuento de parametros: el recuento del repositorio figura como no verificado, por lo que no debe inferirse tamano de pesos ni VRAM a partir de el.
- No se publican datos de arquitectura, contexto, idiomas ni benchmarks estandar del base, lo que impide certificar el rendimiento en tareas de razonamiento, codigo o matematicas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/khimaros/ggml-org-Inkling-2-Mini-hierophant-LoRA-GGUF
- Modelo base en GGUF: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Herramienta hierophant: https://github.com/khimaros/hierophant
