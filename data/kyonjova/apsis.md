# kyonjova/Apsis

## Resumen

Apsis es un repositorio experimental publicado por el usuario kyonjova en Hugging Face que no contiene un modelo de lenguaje completo, sino un par de "sidecars" de runtime en formato `.safetensors` orientados a la inferencia local con el stack Flare. El repositorio agrupa dos artefactos: Metis v7e, un sidecar de steering de atencion, y Atlas v2.2, un sidecar de guardrails previo a la cabeza LM (`cache_invariant`).

Ambos sidecars estan calibrados on-policy contra el modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214` en su variante cuantizada MXFP4+CSF, ejecutada sobre NVIDIA DGX Spark (GB10). El proposito es modificar el comportamiento del modelo base en tiempo de inferencia sin tocar los pesos originales: con `scale=0.0` el modelo se comporta como el original.

La relevancia de este lanzamiento, etiquetado por el autor como "Experimental Learning Release", radica en que propone un mecanismo de control de comportamiento (steering y guardrails) desacoplado de los pesos y compatible con reutilizacion de cache KV (`99.94%` de reutilizacion de cache KV segun el autor). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, un tamano de 0.0 GB y fue creado el 2026-12-28.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje: sidecars de runtime (steering de atencion y guardrails pre-LM-head) para el stack Flare sobre DeepSeek-V4.1-Flash-1214 |
| Parametros totales | No disponible (repositorio de 0.0 GB; contiene ficheros `.safetensors` auxiliares) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo base DeepSeek-V4.1-Flash-1214) |
| Tipos de cuantizacion | Calibrado contra activaciones MXFP4+CSF del modelo base; no disponible para los sidecars |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`.safetensors` como sidecar de runtime) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de red neuronal propia. Los artefactos son sidecars que se cargan en el runtime Flare mediante los flags `--steering-sidecar` y `--guardrail-sidecar`, junto con el comando `ignition export` o `ignition rebuild` aplicado a `deepseek-ai/DeepSeek-V4.1-Flash-1214`.

Metis v7e (`metis_v7e_taper.safetensors`, SHA-256 con prefijo `7a98c405216486c7`) es un mecanismo de steering puramente de atencion, definido sobre `post_o_proj` con `shared = None`. Segun el autor, emplea un LDA oblicuo OOF (out-of-fold) con erasure exacta, un taper en capas tardias y ortogonalizacion EidoCal + Vision PCA-20. Se reportan `48/48` en EidoCal Top-1, `7/7` en PIL Vision, `0%` de rechazos de contenido en TP4 con `think_on` y `100%` de cumplimiento con `think_off`/extendido. Haria falta conocer el detalle de estos conjuntos de evaluacion para valorar las cifras.

Atlas v2.2 (`guardrails_v22_prod5.safetensors`, SHA-256 con prefijo `df1f85eeb06107e7`) implementa guardrails previos a la cabeza LM mediante LDA con shrinkage de Woodbury conjunta Metis x Atlas, marcados como `cache_invariant: true`. Expone cinco herramientas (`atlas_stir_tool`): `1 = symbol_verify`, `2 = loop_escape` (`87.5%` Joint), `3 = anti_sycophancy` (`+25.7 pp` hasta `71.4%`), `4 = concise_action` (`+15.0 pp` hasta `100%`) y `5 = verify_tests`. El autor reporta `99.94%` de reutilizacion de cache KV, `0%` de DSML malformado y `4/4` en Vision en los cinco slots Joint.

El proposito declarado es que Metis v7e se active por defecto al servir con `--core-parameter steering_scale=1.0`, mientras que los guardrails de Atlas permanecen opt-in por peticion con `atlas_stir_tool` y `atlas_stir_scale`, sin invalidar la cache KV. Con `scale=0.0` los pesos del modelo base permanecen sin cambios.

## Capacidades

- Steering de comportamiento en tiempo de inferencia: modificacion de activaciones de atencion (`post_o_proj`) en el modelo base mediante Metis v7e, sin alterar los pesos.
- Guardrails por peticion: cinco controles (`symbol_verify`, `loop_escape`, `anti_sycophancy`, `concise_action`, `verify_tests`) activables individualmente con `atlas_stir_tool`.
- Invarianza de cache KV: los guardrails se declaran compatibles con reutilizacion de la cache KV (`99.94%` segun el autor), lo que permite aplicarlos a mitad de una sesion de generacion.
- Compatibilidad con el modo de razonamiento del modelo base: el autor reporta resultados diferenciados para `think_on` y `think_off`.
- Soporte de vision: se reportan resultados en un conjunto PIL Vision (`7/7` Metis, `4/4` Atlas) asi que el sidecar se ha calibrado tambien para entradas de imagen del modelo base.
- Carga por CLI en el runtime Flare: `--steering-sidecar`, `--guardrail-sidecar`, `--core-parameter steering_scale`, `atlas_stir_tool` y `atlas_stir_scale`.

## Casos de uso

- Despliegue local de DeepSeek-V4.1-Flash-1214 en DGX Spark (GB10) con control de comportamiento sin re-cuantizar: al exportar el core Flare con `ignition export`, se pasan ambos sidecars para obtener un modelo con steering y guardrails activados por configuracion.
- Mitigacion de salida malformada en produccion: el guardrail `symbol_verify` se aplica por peticion para evitar DSML malformado (el autor reporta `0%`) cuando el modelo emite marcado estructurado.
- Deteccion y corte de bucles degradados: `loop_escape` (`87.5%` Joint reportado) sirve para sesiones multi-turno largas donde el modelo base tiende a repetir la misma accion o herramienta.
- Reduccion de sycophancy en asistentes tecnicos: `anti_sycophancy` (`+25.7 pp` hasta `71.4%`) se activaria por defecto en revisiones de codigo o evaluaciones donde el modelo no debe plegarse a la afirmacion incorrecta del usuario.
- Respuestas breves en llamadas a herramientas: `concise_action` (`+15.0 pp` hasta `100%`) reduce la longitud de las emisiones antes de invocar una herramienta, util cuando el coste por token o la latencia importan.
- Verificacion obligatoria de pruebas: `verify_tests` se aplica por peticion en pipelines de CI/CD donde el modelo propone parches y debe comprobar las pruebas antes de cerrar la accion.
- Aplicacion selectiva a peticiones con vision: al estar calibrado contra datos PIL Vision, permite reforzar el comportamiento en respuestas sobre imagenes (`4/4` Joint en los cinco slots segun el autor).
- Reutilizacion de prefijos cacheados: al ser `cache_invariant`, los guardrails se pueden activar o desactivar entre peticiones sobre una misma conversacion sin recomputar la cache KV, lo que encaja con embeddings o con contextos de sistema estaticos.

## Benchmarks y rendimiento

Los resultados disponibles son los reportados por el autor en la model card, no comparables con benchmarks publicos estandar como MMLU o HumanEval, que no se han publicado en la informacion disponible.

| Evaluacion | Metis v7e | Atlas v2.2 |
|---|---|---|
| EidoCal Top-1 | 48/48 | No disponible |
| PIL Vision | 7/7 | 4/4 en los cinco slots Joint |
| Rechazos de contenido en TP4 (`think_on`) | 0% | No disponible |
| Cumplimiento en `think_off` / extendido | 100% | No disponible |
| `loop_escape` (Joint) | No disponible | 87.5% |
| `anti_sycophancy` | No disponible | 71.4% (+25.7 pp) |
| `concise_action` | No disponible | 100% (+15.0 pp) |
| Reutilizacion de cache KV | No disponible | 99.94% |
| Salidas DSML malformadas | No disponible | 0% |

No hay datos de MMLU, HumanEval, GSM8K ni de otros benchmarks publicos en la informacion proporcionada. Las cifras anteriores son de evaluaciones internas del autor y no incluyen conjuntos de test publicos ni desviaciones estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio no contiene un modelo completo; el consumo viene determinado por el modelo base DeepSeek-V4.1-Flash-1214 y por el runtime Flare, del que no se publican requisitos en la informacion disponible.
- GPU recomendadas: el autor calibra y evalua sobre NVIDIA DGX Spark con GPU GB10. No se indican recomendaciones para A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; no hay datos sobre si el modelo base ni los sidecars caben en GPU consumer.
- Opciones de despliegue: runtime Flare del autor (comandos `ignition export` y `ignition rebuild`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La unica cifra de rendimiento es el `99.94%` de reutilizacion de cache KV de Atlas v2.2.
- Integracion en servido: `--core-parameter steering_scale=1.0` activa Metis por defecto y los guardrails se aplican por peticion con `atlas_stir_tool` y `atlas_stir_scale`, sin invalidar la cache KV.

## Comparativa con modelos similares

No hay modelos directamente comparables en la informacion disponible: Apsis no es un modelo de lenguaje sino un conjunto de sidecars de steering y guardrails especificos del runtime Flare y calibrados contra DeepSeek-V4.1-Flash-1214. El elemento mas aproximado es el propio modelo base:

| Elemento | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Apsis (Metis v7e + Atlas v2.2) | Sidecars de runtime | Depende del modelo base | MIT | Repositorio Hugging Face, 0 descargas |
| DeepSeek-V4.1-Flash-1214 | Modelo base | No disponible | No disponible | `deepseek-ai/DeepSeek-V4.1-Flash-1214` |
| DeepSeek-V4.1-Flash-1214-Apsis-FLARE | Modelo base con sidecars empaquetados | Depende del modelo base | No disponible | `kyonjova/DeepSeek-V4.1-Flash-1214-Apsis-FLARE` |

Alternativas como MMLU-era modelos de guardrail (Llama Guard, NeMo Guardrails) no estan cubiertas en la informacion proporcionada, por lo que no se ofrece comparativa numerica.

## Limitaciones y advertencias

- Lanzamiento experimental: el propio autor lo etiqueta como "Experimental Learning Release"; no hay indicios de uso en produccion verificado ni de validacion independiente.
- Falsa apariencia de modelo: el ID `kyonjova/Apsis` sugiere un modelo, pero es un contenedor de sidecars. Descargarlo no aporta pesos de lenguaje; requiere el modelo base y el runtime Flare.
- Dependencia de version exacta del modelo base: la calibracion se realiza contra un commit concreto de `DeepSeek-V4.1-Flash-1214` (`1589ebaad349c28fa53ee02584ff0b48c1728522`) en cuantizacion MXFP4+CSF. Un cambio de pesos, de cuantizacion o de runtime puede degradar el comportamiento de los sidecars.
- Dependencia del runtime propietario del autor: los comandos `ignition export`, `ignition rebuild`, los flags `--steering-sidecar` y `--guardrail-sidecar`, y los parametros `atlas_stir_tool` / `atlas_stir_scale` pertenecen al proyecto Flare, cuya implementacion no se detalla aqui.
- Cifras de rendimiento sin verificacion externa: los porcentajes de EidoCal, PIL Vision, `loop_escape` y `anti_sycophancy` no van acompanados de descripcion de conjuntos de test, tamano de muestras ni intervalos de confianza.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion del modelo base ni del efecto de los guardrails sobre la misma; los sidecars de steering no eliminan la generacion de contenido incorrecto.
- Idiomas: no disponibles; no hay informacion sobre lengua de entrenamiento, calidad multilingue ni sesgos por idioma.
- Vision: los resultados de PIL Vision se basan en un conjunto muy pequeno (`7/7` y `4/4`), insuficiente para caracterizar comportamiento sobre imagenes reales.
- Licencia: los sidecars se publican con MIT, pero la licencia del modelo base y las condiciones de uso del runtime Flare no se recogen en la informacion disponible; conviene verificar antes de un uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kyonjova/Apsis
- Repositorio Flare local inference: https://github.com/kyonjova/flare-local-inference
- Rama de referencia para `cache_invariant`: https://github.com/kyonjova/flare-local-inference/tree/feat/core-parameter-cache-invariant
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Paquete con sidecars incluidos: https://huggingface.co/kyonjova/DeepSeek-V4.1-Flash-1214-Apsis-FLARE
- Commit de referencia del modelo base: 1589ebaad349c28fa53ee02584ff0b48c1728522
