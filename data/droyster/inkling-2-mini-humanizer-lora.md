# droyster/inkling-2-mini-humanizer-lora

## Resumen

Inkling-2-Mini Humanizer LoRA (etiqueta interna `ftpo_voice_v6_release`) es un adaptador LoRA de rango 16 desarrollado por el usuario droyster sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su objetivo no es mejorar las capacidades cognitivas del modelo, sino modificar su estilo de escritura: elimina los tics propios del "voz de asistente" que los modelos ajustados con RLHF arrastran (guiones em, andamiaje de viñetas en negrita, matizaciones defensivas, párrafos de recapitulación al final) y convierte borradores verbosos en prosa más plana, hablada y con cadencia humana, preservando el modo de razonamiento nativo del modelo base (`effort=0.2`).

El adaptador se entrena en dos fases estrictamente on-policy: primero una adaptación de Final-Token Preference Optimization (FTPO, `arXiv:2510.15061`) que suprime tokens concretos del RLHF del modelo base, y después una fase conjunta de fidelidad y DPO con Verbalized Sampling (ReDiPO) que premia reescrituras más ajustadas y rítmicas frente a las reescrituras por defecto del propio modelo. Es relevante para quienes necesitan producción de texto con voz humana sin recurrir a SFT off-policy, que rompe el modo de razonamiento y el seguimiento de instrucciones.

El adaptador pesa 0,7 GB, se distribuye bajo licencia Apache 2.0 y se carga con PEFT sobre el modelo base. No modifica los pesos del modelo original: es un delta de bajo rango que se aplica en tiempo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre transformer decoder-only (modelo base Inkling-2-Mini) |
| Parametros totales | no disponible (adaptador de 0,7 GB; el modelo base no reporta cifra en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible (la model card esta redactada en ingles y el prompt recomendado es en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, `rank=16`, `lora_alpha=32`, `target_modules="all-linear"`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con `alpha=32` aplicado sobre todas las capas lineales (`all-linear`) del modelo base `thinkingmachines/Inkling-2-Mini`. El entrenamiento se realizo en una unica sesion on-policy dividida en dos fases. La fase 1 (23 pasos, 725 ramas) adapta FTPO para atacar el token final discriminante de los tics de RLHF empiricamente sobrerrepresentados en el modelo base (guiones em/en y guiones con espacio, puntos y coma sin comillas, frases de relleno medidas y matizaciones no condicionales), usando una perdida de preferencia con margen recortado (`margin=2.0`) y un anclaje MSE a referencia congelada (`lambda=0.65`) sobre tokens limpios de `<text>`, con `weight=0.0` sobre `<thinking>`.

La fase 2 (1 epoca, 20 pasos, 157 pares) combina DPO con normalizacion por longitud y anclaje KL (`beta=0.30`, `lr=1.5e-5`, `nll_weight=0.05`, `weight=0.0` sobre `<thinking>`) con dos tipos de pares: 99 pares de fidelidad ramificados por prefijo (mismo prefijo de razonamiento, comparando finalizaciones factualmente limpias frente a deslices) y 58 pares de Verbalized Sampling de voz positiva (reescrituras estructurales mas ajustadas y de mayor cadencia, con cero guiones estrictos, frente a las reescrituras por defecto del propio modelo, limpias pero planas). La innovacion clave es mantener el modo de razonamiento nativo intacto: el adaptador no toca los tokens de la etiqueta think y el autor recomienda inferencia con thinking activado a `effort=0.2`.

## Capacidades

- Reescritura de estilo: transforma borradores generados por LLM en prosa con voz humana, eliminando andamiaje de asistente (encabezados en negrita, aperturas teatrales, recapitulaciones finales).
- Supresion de tics de RLHF: reduce guiones em/en y con espacio, puntos y coma sin comillas, frases de relleno y matizaciones defensivas no condicionales.
- Preservacion de fidelidad factual: mantiene hechos, cifras, fechas, nombres, calificaciones, citas y fragmentos de codigo del borrador original.
- Razonamiento nativo conservado: el modo de pensamiento del modelo base sigue operativo (`effort=0.2`), lo que segun el autor preserva ritmo de prosa y disciplina factual.
- Transferencia de estilo controlada por prompt: se activa con la plantilla `CLEAN_PROMPT` proporcionada por el autor.
- Generacion de texto en ingles: el prompt recomendado y la evaluacion se realizan en ingles; no hay evidencia de soporte multilingue.
- No soporta tool calling, function calling ni capacidades de agente propias; depende de las del modelo base, no documentadas en la informacion disponible.

## Casos de uso

- Limpieza de borradores generados por LLM antes de publicacion: se pasa el texto por el adaptador con `CLEAN_PROMPT` para eliminar andamiaje de asistente y recapitulaciones, manteniendo hechos y cifras intactos; adecuado porque la evaluacion reservada reporta 44-0 en preferencia ciega frente al modelo base con el mismo prompt.
- Edicion de articulos tecnicos y de blog: convierte explicaciones rigidas en prosa con cadencia hablada y contracciones naturales, con el sujeto determinando forma y tono; util para redactores que parten de borradores de LLM.
- Redaccion de correos y comunicaciones internas: elimina el tono defensivo y las matizaciones excesivas, produciendo mensajes directos; el adaptador preserva nombres, fechas y cifras del original.
- Preparacion de guiones para voz o video: la prosa resultante es mas plana y oral, con menos guiones y puntos y coma, lo que facilita la locucion; el modo thinking a `effort=0.2` mantiene la disciplina factual.
- Post-procesado en pipelines de generacion de contenido: al ser un adaptador PEFT de 0,7 GB, se puede cargar sobre el modelo base en un servicio de inferencia y aplicar como etapa de reescritura sobre la salida de otro modelo o del mismo Inkling-2-Mini.
- Normalizacion de estilo en documentacion interna: reduce variabilidad estilistica entre autores y modelos, aplicando una voz consistente sin reentrenar el modelo base; la licencia Apache 2.0 permite uso comercial.
- Investigacion sobre control de estilo on-policy: sirve como referencia reproducible de FTPO y ReDiPO aplicados a supresion de tics de RLHF, con receta, hiperparametros y evaluacion publicados.

## Benchmarks y rendimiento

Evaluacion reservada del autor sobre 48 borradores congelados (4 splits de 12), comparando el adaptador exportado frente a `ordinary` (modelo base con prompt humanizador estandar) y `base_clean` (modelo base con el mismo `CLEAN_PROMPT`). Votos ciegos invariantes al orden (W-L / OS = victorias-derrotas / orden sensible).

| Split (n) | Thinking | Ciego vs `ordinary` | Ciego vs `base_clean` | Placer de lectura vs `base_clean` | Guiones (`base_clean` → LoRA) | Tics no protegidos | Banderas factuales estrictas |
|---|---:|---:|---:|---:|---:|---:|---:|
| `confirmation-technical` (12) | 12/12 | 12-0 (0) | 12-0 (0) | 12-0 (0) | 32 → 5 | 57 → 11 | 3 → 11 |
| `confirmation-general` (12) | 12/12 | 12-0 (0) | 12-0 (0) | 9-0 (3) | 60 → 20 | 78 → 23 | 1 → 7 |
| `replication-technical` (12) | 12/12 | 11-0 (1) | 9-0 (3) | 10-1 (1) | 33 → 0 | 48 → 4 | 0 → 8 |
| `replication-general` (12) | 12/12 | 12-0 (0) | 11-0 (1) | 12-0 (0) | 58 → 5 | 70 → 8 | 0 → 10 |
| **Agregado reservado (48)** | **48/48** | **47-0** (1 OS) | **44-0** (4 OS) | **43-1** (4 OS) | **183 → 30 (-83,6 %)** | **253 → 46 (-81,8 %)** | **4 → 36** |

En un benchmark interno adicional de 16 borradores tecnicos y de ensayo (`real-16`), los pesos exportados lograron 16/16 con thinking y 0/16 tics no protegidos (la model card se corta en ese punto). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,7 GB; la VRAM total depende del modelo base Inkling-2-Mini, cuyo tamano no se detalla en la informacion disponible.
- GPU recomendadas: no disponible para el modelo base; el adaptador se carga con `device_map="auto"` y `torch_dtype=torch.bfloat16`, por lo que requiere una GPU compatible con bfloat16.
- Cabe en GPU de consumo: no confirmado; depende del tamano del modelo base, no disponible.
- Opciones de despliegue: PEFT con `transformers` (ejemplo oficial en la model card con `PeftModel.from_pretrained`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles; el adaptador anade una sobrecarga minima al ser de rango 16, pero no se publican mediciones.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de la misma categoria (adaptadores LoRA de humanizacion de estilo sobre modelos de razonamiento) en la informacion proporcionada. La comparativa interna del autor se limita al modelo base con y sin prompt humanizador:

| Configuracion | Preferencia ciega agregada (48) | Guiones totales | Tics no protegidos | Banderas factuales |
|---|---:|---:|---:|---:|
| LoRA humanizer (`ftpo_voice_v6_release`) | 44-0 vs `base_clean` | 30 | 46 | 36 |
| `base_clean` (mismo prompt) | referencia | 183 | 253 | 4 |
| `ordinary` (prompt estandar) | 47-0 a favor del LoRA | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Aumento de banderas factuales estrictas: la auditoria independiente pasa de 4 a 36 al aplicar el adaptador (sobre 48 borradores), lo que indica mayor riesgo de deslices factuales pese a los pares de fidelidad de la fase 2; requiere revision humana en produccion.
- Dependencia del modo thinking: el autor advierte que desactivar el razonamiento degrada tanto el ritmo de prosa como la disciplina factual; el adaptador esta entrenado con `weight=0.0` sobre la etiqueta think.
- Idioma: la receta, el prompt y la evaluacion son en ingles; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- Sensibilidad al prompt: el efecto depende de usar la plantilla `CLEAN_PROMPT` y temperatura 0,65-0,75 (0,85 para ensayos); fuera de ese rango el comportamiento no esta documentado.
- Muestra de evaluacion limitada: 48 borradores reservados mas 16 internos, sin benchmarks estandar; los resultados son del propio autor y no han sido replicados de forma independiente.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base `thinkingmachines/Inkling-2-Mini` tiene su propia licencia, no verificada en la informacion disponible; hay que comprobar su compatibilidad antes de desplegar.
- Sesgos: no se documentan sesgos especificos; al tratarse de un adaptador de estilo, hereda los del modelo base.
- Adopcion muy baja: 38 descargas y 1 like en el momento de la consulta, lo que limita la evidencia de uso en produccion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/droyster/inkling-2-mini-humanizer-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper de FTPO: https://arxiv.org/abs/2510.15061
