# adpretko/celerity-271m-8k-103b-ld0p4-ild

## Resumen

Celerity 271M 8K es un checkpoint experimental de un modelo de lenguaje de 271 millones de parametros publicado por el usuario adpretko en Hugging Face. Segun la model card, corresponde al experimento `cp_271_msl8k_103b/ld_0.4_ild_cbcore2.6.0`, entrenado sobre un dataset de 103 000 millones de tokens con una longitud maxima de secuencia de 8 000 tokens (indicada por el sufijo `msl8k`).

El modelo se distribuye en formato PyTorch, requiere codigo personalizado (`custom_code`) y debe cargarse con `trust_remote_code=True`. Los pesos se han convertido a bfloat16 para inferencia y el checkpoint final es `checkpoint_13773.mdl`. El repositorio ocupa 0,5 GB, coherente con un modelo de 271M en bfloat16 (aproximadamente 542 MB en pesos brutos).

Por el perfil de parametros y contexto, se trata de una variante pequena orientada probablemente a experimentacion, ablaciones de hiperparametros y despliegue en hardware modesto. El identificador sugiere un dropout maximo de 0,4 aplicado durante el entrenamiento (`ld0p4`, `ild`), pero no hay documentacion publica que confirme la arquitectura ni los datos de entrenamiento. Cuenta con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta `celerity`, probable transformer; no confirmado) |
| Parametros totales | 271 millones (segun nombre del modelo) |
| Parametros activos | No aplica / no disponible (no hay indicacion de MoE) |
| Longitud de contexto | 8 000 tokens (sufijo `msl8k` en el identificador) |
| Tipos de cuantizacion | bfloat16 (formato de distribucion); otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`checkpoint_13773.mdl`, bfloat16) con `custom_code` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna. El tag `celerity` y el requisito `custom_code` indican una implementacion propia dentro del repositorio, no una configuracion estandar de `transformers`. El sufijo `msl8k` indica una longitud maxima de secuencia de 8 000 tokens y `103b` un volumen de entrenamiento de 103 000 millones de tokens.

El identificador `ld0.4_ild_cbcore2.6.0` indica un experimento de dropout: segun la propia card, los valores `ILD` representan probabilidades maximas de dropout y `LD 0.4` es la configuracion usada en entrenamiento. La conversion del checkpoint `checkpoint_13773.mdl` emplea la revision del conversor `0e3d5d375695293479df9d2a3717f05f71a345b4`. No se documenta si hubo RLHF, DPO, mapas de precision por capa ni tecnicas de atencion alternativa; los detalles de procedencia fraudulan en `training_provenance.json`, archivo referenciado pero no accesible en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva en punto de control final (comportamiento esperado en un modelo de lenguaje, no documentado explicitamente).
- No se documentan capacidades de razonamiento, codigo, matematicas o vision.
- Soporte de tool calling o function calling: no disponible.
- Soporte de modos de agente o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no listados).
- Capacidad especial (modo thinking, vision o audio): no disponible.

## Casos de uso

No hay documentacion que permita validar casos de uso concretos. A partir del perfil (271M, 8K, checkpoint experimental, licencia no declarada) solo cabe senalar usos plausibles de experimentacion, no de produccion:

- Ablacion de hiperparametros de dropout (LD/ILD): el checkpoint esta etiquetado como experimento, por lo que sirve como punto de comparacion en estudios de sensibilidad al dropout.
- Inferencia en CPU o GPU consumer: con ~542 MB en bfloat16 entra con holgura en cualquier tarjeta con 2 GB de VRAM.
- Prototipado de pipelines de carga con `trust_remote_code=True`: valida el flujo de codigo propio antes de escalar a checkpoints mayores.
- Evaluacion de contexto hasta 8 000 tokens: util para probar estabilidad de atencion en secuencias largas en un modelo pequeno.
- Generacion de texto de baja latencia en entornos con restricciones de memoria (edge, portatiles, contenedores pequenos).
- Reproduccion de la carga del checkpoint final (`checkpoint_13773.mdl`) y verificacion del conversor en una revision fijada.

Advertencia: al no existir licencia ni evaluaciones publicadas, no se recomienda su uso en aplicaciones de cliente, generacion de codigo en produccion ni decidir su despliegue sin resultados de benchmarks propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 0,55 GB para pesos; entre 0,7 y 1,2 GB efectivos sumando buffers de atencion para 8 000 tokens y el overhead de PyTorch.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1650, RTX 3050 en adelante), ademas de A100, H100 o L40S para batches grandes.
- Cabe en GPU consumer: si, en la amplia mayoria de tarjetas actuales; tambien en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `model.eval()`; no hay formato GGUF ni exportacion documentada a vLLM, TGI, llama.cpp u Ollama, que dependen de que el codigo propio sea portable.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de resultados de rendimiento del modelo, por lo que la comparativa se limita a parametros declarados frente a alternativas abiertas de tamano equivalente. Los datos de los modelos de referencia son valores de catalogo estandar y no mediciones conjuntas con Celerity.

| Modelo | Parametros | Contexto | Licencia | Distribucion |
|---|---|---|---|---|
| Celerity 271M 8K | 271M | 8 000 tokens | No disponible | PyTorch + custom_code |
| SmolLM2-360M | 360M | 2 048 a 8 192 tokens (segun version) | Apache 2.0 | safetensors, transformers |
| Qwen2.5-0.5B | 0,49B | 32 768 tokens | Apache 2.0 | safetensors, transformers |
| Pythia-410M | 410M | 2 048 tokens | Apache 2.0 | safetensors, transformers |

Los tres modelos de referencia ofrecen licencia y evaluaciones publicas; Celerity no. No hay comparativa de rendimiento disponible.

## Limitaciones y advertencias

- Licencia sin declarar: no es posible determinar si el uso comercial esta permitido; en la practica supone un bloqueo para produccion.
- Modelo experimental sin model card tecnica: no hay datos de dataset, composicion, filtrado, RLHF o DPO; el riesgo de sesgos es desconocido y no auditable.
- Riesgo de alucinacion: con 271M y sin evaluaciones publicadas, la fiabilidad factual es esperablemente limitada, pero no esta cuantificada.
- Idiomas: no declarados; no se puede asumir buen rendimiento en castellano.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo arbitrario del repositorio; debe revisarse el codigo antes de cargarlo.
- Compatibilidad de despliegue limitada: al no existir exportaciones GGUF ni soporte en servidores estandar, no se garantiza integracion con llama.cpp, Ollama o vLLM sin adaptaciones.
- Sin descargas ni likes en Hugging Face en el momento del registro: no existe validacion de la comunidad.
- No hay informacion sobre evaluacion de seguridad, jailbreaks ni comportamiento ante prompts adversarios.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-271m-8k-103b-ld0p4-ild
- Archivo de procedencia referenciado en la card: `training_provenance.json` (no se ha podido verificar su contenido)
- Paper, blog, repositorio y demo: no disponibles
