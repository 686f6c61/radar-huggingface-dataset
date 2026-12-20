# IliaMax/pplx-decider-flash-v1.3-GGUF

## Resumen

`pplx-decider-flash-v1.3-GGUF` es una conversion no oficial a formato GGUF del checkpoint `perplexity-ai/pplx-decider-flash-v1.3`, publicada por el usuario IliaMax. El modelo original es un "decision model" de Perplexity AI disenado para tareas de lectura y decision sobre contexto, con un modo de atencion no causal (`noncausal_full_attention`) y un protocolo propietario denominado `joint-chunked-readout-v1`. Esta conversion permite ejecutar el modelo en el ecosistema llama.cpp, algo que no era posible con los pesos oficiales en safetensors.

El checkpoint tiene aproximadamente 4.841 millones de parametros (4,84 B) y el repositorio ocupa 13,5 GB, incluyendo tres cuantizaciones: Q4_K_M, Q4_K_M con matriz de importancia (imatrix) y Q8_0. La licencia declarada es Apache-2.0 y la conversion no esta afiliada ni respaldada por Perplexity. Es relevante porque facilita el despliegue local de un modelo especializado en decisiones sobre contextos largos, aunque con caveats tecnicos importantes derivados de su atencion no causal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion no causal (`noncausal_full_attention`) y componentes SSM (tensores `ssm_beta_alpha`) |
| Parametros totales | 4.841.450.496 (~4,84 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; los ejemplos de uso emplean `-c 16384` |
| Tipos de cuantizacion | Q4_K_M, Q4_K_M con imatrix, Q8_0 (todos con `output.weight` en F16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); checkpoint original en safetensors |

## Arquitectura y entrenamiento

La model card indica que el checkpoint original emplea `attention_mode = noncausal_full_attention`, es decir, atencion bidireccional completa en lugar de atencion causal. El convertidor de llama.cpp (tag b13468) escribe tensores fusionados `attn_qkv_gate` y `ssm_beta_alpha` (379 tensores en total), lo que sugiere una arquitectura hibrida que combina atencion con bloques de tipo SSM (state space model). La conversion incluye un override de metadatos (`apply_joint_v4_override.py`) que corrige la marca `qwen35.attention.causal = false`, instala la plantilla de chat `systemone` del protocolo joint v4 y fija `pplx_decider.protocol = joint-chunked-readout-v1` y `pplx_decider.mode = separate`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La matriz de importancia (imatrix) para la variante Q4_K_M-imatrix se calculo con `llama-imatrix` sobre el GGUF BF16 usando 168 prompts sinteticos de decision renderizados con la plantilla joint v4, con `-c 4096 -b 4096 -ub 4096`. No hay datos publicados sobre innovaciones de decodificacion especulativa ni sobre el proceso de entrenamiento del modelo base.

## Capacidades

- Modelo especializado en tareas de decision y lectura de contexto ("decision-model"), orientado a evaluar o seleccionar informacion sobre entradas extensas.
- Atencion bidireccional completa sobre el prompt, lo que permite que los tokens del contexto se atiendan mutuamente.
- Conversacional segun los tags del repositorio.
- Compatible con endpoints (`endpoints_compatible`), pensado para servirse mediante `llama-server` con el endpoint `/v1/systemone`.
- Soporte de plantilla de chat `systemone` (protocolo joint v4), necesaria para el funcionamiento correcto del modelo.
- Generacion de texto estandar via llama.cpp, aunque no hay documentacion sobre capacidades de codigo, matematicas, tool calling o agentes.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion de contexto largo en pipelines de recuperacion: el modelo puede recibir un prompt extenso (hasta 16.384 tokens segun los ejemplos de la model card) y emitir una decision sobre el, aprovechando la atencion bidireccional para considerar el contexto completo de forma conjunta.
- Clasificacion y enrutamiento de consultas: integrado en un servidor `llama-server` con el endpoint `/v1/systemone`, puede decidir entre rutas o acciones a partir de un prompt estructurado con la plantilla joint v4.
- Filtrado de documentos o fragmentos: al operar sobre chunks de hasta 4096 tokens con atencion no causal, es adecuado para tareas de seleccion o descarte de pasajes en pipelines de RAG.
- Despliegue local en entornos con recursos limitados: las cuantizaciones Q4_K_M (3,85 GB) y Q8_0 (5,75 GB) permiten ejecutar el modelo en GPUs de consumo o en CPU con llama.cpp.
- Prototipado de sistemas de decision sin dependencia de la nube: al ser una conversion GGUF con licencia Apache-2.0, se puede integrar en entornos on-premise para experimentar con el protocolo joint v4.
- Servicio de inferencia compatible con la API de OpenAI: el tag `endpoints_compatible` y el uso de `llama-server` facilitan la exposicion del modelo mediante endpoints HTTP estandar.
- Evaluacion comparativa de cuantizaciones: las tres variantes publicadas (Q4_K_M, Q4_K_M-imatrix y Q8_0) permiten medir el impacto de la cuantizacion en la calidad de las decisiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB para Q4_K_M (archivo de 3,85 GB), 4 GB para Q4_K_M-imatrix (3,85 GB) y 6 GB para Q8_0 (5,75 GB), mas el overhead de contexto KV.
- GPU recomendadas: no hay recomendaciones oficiales; por tamano, el modelo cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en consumer GPU: si, en cualquier GPU con al menos 6-8 GB de VRAM para las cuantizaciones publicadas.
- Opciones de despliegue: llama.cpp (tag b13468 o b12359, ambos cargan los layouts fusionado y sin fusionar), `llama-server` con el endpoint `/v1/systemone`, y `llama-quantize` / `llama-imatrix` para reproducir las cuantizaciones.
- Restriccion critica de despliegue: al ser la atencion no causal, llama.cpp no puede dividir el prompt en microbatch; es necesario fijar `-b` y `-ub` al menos al tamano del prompt (por ejemplo `-c 16384 -b 16384 -ub 16384`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base `perplexity-ai/pplx-decider-flash-v1.3` es la unica alternativa directa conocida (mismos pesos en safetensors, sin cuantizar); esta conversion GGUF anade compatibilidad con llama.cpp a costa de la perdida de precision propia de la cuantizacion.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| pplx-decider-flash-v1.3-GGUF (esta ficha) | ~4,84 B | no disponible (ejemplos a 16.384) | Apache-2.0 | GGUF |
| perplexity-ai/pplx-decider-flash-v1.3 | ~4,84 B | no disponible | Apache-2.0 | safetensors |

## Limitaciones y advertencias

- Conversion no oficial: no esta afiliada ni respaldada por Perplexity; el autor lo declara explicitamente.
- La atencion no causal impide el troceado del prompt en microbatch en llama.cpp, lo que obliga a configurar `-b` y `-ub` iguales o superiores a la longitud del prompt y limita el throughput en prompts largos.
- Requiere la plantilla de chat `systemone` (protocolo joint v4) para funcionar correctamente; usarla con otras plantillas puede degradar los resultados.
- El override de metadatos modifica el comportamiento del convertidor estandar de llama.cpp; conversiones con versiones anteriores pueden tener layouts de tensores distintos (fusionados vs. sin fusionar).
- La imatrix se calculo con solo 168 prompts sinteticos, por lo que la cuantizacion Q4_K_M-imatrix puede no estar optimizada para dominios muy distintos.
- Riesgo de alucinacion y sesgos: no hay informacion publicada.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingue.
- Licencia Apache-2.0 permite uso comercial, pero al tratarse de una conversion no oficial conviene verificar los terminos del checkpoint original antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/IliaMax/pplx-decider-flash-v1.3-GGUF
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- Revision del checkpoint usada: `3df8d577c17facbdc995536bfb65785f1582a1e6`
- Convertidor llama.cpp: tag `b13468`, commit `87a9305f08205364d0b1c3fcee77ef72f6477501`
