# IndrasMirror/Qwen4-Flash-Next-XQ-Uncensored

## Resumen

Qwen4-Flash-Next-XQ-Uncensored es un repositorio de reserva de nombre publicado por IndrasMirror, un desarrollador independiente que trabaja en cuantizaciones mixtas y ediciones de pesos. No contiene pesos: la model card indica explicitamente que no hay ficheros de modelo y que no es apto para inferencia. El objetivo declarado es publicar, cuando Alibaba libere Qwen4-Flash-Next, una version con la direccion de rechazo eliminada de los pesos y cuantizada en el formato propietario XQ (GGUF de precision mixta por capas).

El modelo base previsto es la linea mixture-of-experts Qwen4-Flash-Next, cuya arquitectura, segun la propia card, se apoya en la de Qwen3.8-Flash-Next: Gated DeltaNet en tres de cada cuatro capas, atencion dispersa indexada en cada cuarta capa y hiperconexiones de cuatro flujos. En el momento de la ultima actualizacion (3 de diciembre de 2026) transformers habia integrado el codigo de Qwen 4 (PR #51678) con dos variantes, una densa y una MoE, pero Alibaba aun no habia publicado pesos ni tamanos.

La relevancia actual es, por tanto, informativa y de seguimiento: sirve para monitorizar el ecosistema de cuantizaciones para consumer GPU alrededor de Qwen4 y para conocer el estado del pipeline de conversion de IndrasMirror (motor Xolotl). Cualquier evaluacion de capacidades, rendimiento o calidad es imposible con la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (prevista), basada en Gated DeltaNet + atencion dispersa indexada + hiperconexiones de cuatro flujos |
| Parametros totales | no disponible (Alibaba no ha publicado tamanos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | XQ, GGUF de precision mixta por capas (escala prevista, sin ficheros) |
| Idiomas soportados | en, zh, code |
| Licencia | pending-upstream-qwen4-licence; modificaciones bajo Indras Mirror XQ License v1.0 (gratuita por debajo de 1.000.000 AUD de ingresos anuales agregados) |
| Formato de pesos | GGUF (XQ); sin ficheros publicados |

## Arquitectura y entrenamiento

No hay arquitectura propia que describir: el repositorio no contiene pesos ni codigo de entrenamiento. La model card anticipa que el modelo base sera Qwen4-Flash-Next, una linea MoE construida sobre la arquitectura de Qwen3.8-Flash-Next, con Gated DeltaNet en tres de cada cuatro capas, atencion dispersa indexada en cada cuarta capa y hiperconexiones de cuatro flujos. El motor Xolotl de IndrasMirror ya ejecutaria esa arquitectura, y el conversor para las dos variantes de Qwen 4 (densa y MoE) estaria escrito y probado sobre checkpoints pequenos de sustitucion.

El proceso previsto consiste en aplicar una edicion de eliminacion de la direccion de rechazo (abliteration) sobre los pesos en precision completa antes de cuantizar, generar una escalera de ficheros XQ por niveles de tamano y publicar un GGUF abliterated de alta precision sin editar como referencia para medir cada fichero XQ. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset, RLHF, DPO ni ninguna innovacion de decodificacion del modelo base.

## Capacidades

- No hay capacidades verificables: el repositorio no contiene pesos ni permite inferencia.
- Capacidades previstas segun la model card: generacion de texto, codigo y uso en ingles y chino, heredadas del modelo base Qwen4-Flash-Next.
- Se anticipa soporte de tool calling y razonamiento multi-paso si el modelo base lo ofrece; no confirmado.
- La edicion abliterated buscaria reducir los rechazos del modelo base; sin validacion publicada (el paso "refusal-direction edit fitted and checked on held-out prompts" figura sin marcar).
- Sin datos sobre vision, audio, modo thinking ni capacidades especiales.

## Casos de uso

- Seguimiento de lanzamientos: vigilar el repositorio para detectar cuando aparezcan los pesos de Qwen4-Flash-Next y las primeras cuantizaciones XQ, util para equipos que planifican infraestructura de inferencia local.
- Planificacion de hardware para MoE en consumer GPU: la card anticipa una descarga por niveles en la que los expertos enrutados concentran la mayor parte de los bytes y algunas tablas se leen desde disco; sirve para disenar maquinas con GPU unica, RAM de sistema y NVMe.
- Evaluacion de tecnicas de abliteration: el repositorio preve publicar un GGUF abliterated de referencia sin editar para medir el impacto de la edicion sobre prompts reservados.
- Integracion en pipelines de conversion: el conversor de IndrasMirror para Qwen 4 (densa y MoE) esta probado sobre checkpoints de sustitucion, lo que permite preparar tooling antes de la liberacion oficial.
- Investigacion sobre cuantizacion de precision mixta: el formato XQ por capas puede estudiarse como alternativa a las cuantizaciones GGUF uniformes una vez haya ficheros.
- Despliegue local de un modelo sin censura, en ingles y chino, si finalmente se publica y la licencia lo permite; hoy no es un caso de uso ejecutable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (no hay tamanos de parametros ni ficheros).
- GPU recomendadas: no disponible.
- Compatibilidad con consumer GPU: la card menciona el objetivo de "una sola GPU de consumo con RAM de sistema y NVMe detras", pero sin cifras de VRAM ni modelos concretos.
- Opciones de despliegue: el formato previsto es GGUF (XQ), lo que apuntaria a llama.cpp y derivados como Ollama; sin confirmacion ni ficheros.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| IndrasMirror/Qwen4-Flash-Next-XQ-Uncensored | no disponible | no disponible | pending-upstream-qwen4-licence | Sin pesos (reserva de nombre) |
| Qwen/Qwen4-Flash-Next (previsto) | no disponible | no disponible | licencia de Qwen4 | No publicado a 3 dic 2026 |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Referenciado como base arquitectonica |

No se dispone de datos suficientes para comparar rendimiento, contexto o calidad con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es ejecutable ni evaluable; cualquier uso en produccion es imposible hoy.
- La licencia esta pendiente de la liberacion upstream y la card indica que no se concede licencia alguna sobre los ficheros actuales (inexistentes).
- La licencia de las modificaciones (Indras Mirror XQ License v1.0) limita el uso comercial gratuito a empresas por debajo de 1.000.000 AUD de ingresos anuales agregados; por encima se requiere licencia aparte.
- La edicion abliterated puede degradar capacidades, aumentar la tasa de respuestas inapropiadas y trasladar sesgos del modelo base; no hay validacion publicada.
- Riesgo de alucinacion y sesgos: no evaluables sin pesos; los del modelo base son desconocidos en esta informacion.
- Idiomas previstos limitados a ingles, chino y codigo; el castellano no figura entre los idiomas soportados.
- La fecha de disponibilidad depende de Alibaba y no esta garantizada; los tamanos y especificaciones pueden cambiar respecto a lo anticipado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/IndrasMirror/Qwen4-Flash-Next-XQ-Uncensored
- Seccion de licencia del repositorio: https://huggingface.co/IndrasMirror/Qwen4-Flash-Next-XQ-Uncensored#licence
- Pull request de transformers con el codigo de Qwen 4: https://github.com/huggingface/transformers/pull/51678
- Motor Xolotl: https://github.com/Indras-Mirror/Xolotl
- Documentacion del conversor Qwen 4 en Xolotl: https://github.com/Indras-Mirror/Xolotl/blob/main/docs/QWEN4.md
