# incoai/Qwen3.8-Flash-Next-DFlash2-GGUF

## Resumen

Qwen3.8-Flash-Next-DFlash2-GGUF es la conversion a formato GGUF del modelo borrador (draft model) DFlash 2 de Inco AI para `Qwen/Qwen3.8-Flash-Next`. No es un modelo de lenguaje independiente: se ejecuta dentro de un servidor de decodificacion especulativa y genera tokens candidatos que el modelo objetivo verifica despues. Su relevancia radica en que acelera la inferencia de un modelo mayor sin alterar la salida: la decodificacion es sin perdidas, con coincidencia exacta en modo greedy y preservacion de la distribucion en muestreo.

Tecnicamente es un drafter de difusion por bloques que predice un bloque completo de tokens en una sola pasada, conserva los mejores candidatos en cada posicion y usa un selector ligero para trazar una ruta coherente entre ellos. El backbone incorpora convoluciones dinamicas de dos tomas para evitar que el borrador degrade hacia el final del bloque. El checkpoint tiene 603.065.600 parametros y el repositorio ocupa 3,2 GB con cinco cuantizaciones GGUF.

El modelo se publica bajo licencia Apache 2.0, pero el modelo objetivo al que acompana (`Qwen/Qwen3.8-Flash-Next`) esta bajo Qwen Community License 1.0, con condiciones especificas para uso comercial en negocios de Model as a Service o AI Work Assistant.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de difusion por bloques (block-diffusion) para decodificacion especulativa, con convoluciones dinamicas de dos tomas en el backbone y selector de ruta de candidatos |
| Parametros totales | 603.065.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (el modelo objetivo usa Qwen Community License 1.0) |
| Formato de pesos | GGUF |

Tamano de los ficheros publicados:

| Fichero | Tamano |
|---|---|
| `Qwen3.8-Flash-Next-DFlash2-Q4_K_M.gguf` | 362 MB |
| `Qwen3.8-Flash-Next-DFlash2-Q5_K_M.gguf` | 432 MB |
| `Qwen3.8-Flash-Next-DFlash2-Q6_K.gguf` | 506 MB |
| `Qwen3.8-Flash-Next-DFlash2-Q8_0.gguf` | 652 MB |
| `Qwen3.8-Flash-Next-DFlash2-BF16.gguf` | 1,22 GB |

## Arquitectura y entrenamiento

DFlash 2 es un borrador de difusion por bloques disenado para decodificacion especulativa. En lugar de generar token a token, predice un bloque entero en una unica pasada y mantiene los principales candidatos en cada posicion; a continuacion, un selector ligero elige una trayectoria coherente a traves de esos candidatos. Para contrarrestar la perdida de calidad hacia el final del bloque, el backbone emplea convoluciones dinamicas de dos tomas. El resultado es una decodificacion sin perdidas: el modo greedy reproduce exactamente la salida del modelo objetivo y el muestreo preserva su distribucion.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO. La model card remite a la ficha del checkpoint base (`incoai/Qwen3.8-Flash-Next-DFlash2`) para las evaluaciones completas y a la publicacion original DFlash (ICML 2026) y al blog de Inco AI para los detalles tecnicos.

Ejemplo de uso con llama.cpp:

```bash
llama-server \
  -hf unsloth/Qwen3.8-Flash-Next-GGUF:UD-Q4_K_XL \
  -hfd incoai/Qwen3.8-Flash-Next-DFlash2-GGUF:BF16 \
  --spec-type draft-dflash \
  --spec-draft-n-max 7
```

El soporte llego con llama.cpp b11822 (22 de octubre de 2026); el autor probo el fichero BF16 con la build b13721.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa sobre `Qwen/Qwen3.8-Flash-Next`.
- Prediccion paralela de bloques completos de tokens en una sola pasada.
- Seleccion de la mejor ruta de candidatos mediante un selector ligero.
- Decodificacion sin perdidas: coincidencia exacta con el modelo objetivo en modo greedy y preservacion de la distribucion en muestreo.
- Integracion con llama-server mediante el tipo de especulacion `draft-dflash` y el parametro `--spec-draft-n-max`.
- No es un modelo autonomo: no genera texto final por si mismo ni expone capacidades de chat, tool calling o agentes de forma directa; dichas capacidades corresponden al modelo objetivo.

## Casos de uso

- Aceleracion de inferencia en produccion: desplegar el drafter junto a `Qwen/Qwen3.8-Flash-Next` en llama-server para reducir el numero de pasos de verificacion por peticion, manteniendo la salida identica a la del modelo objetivo.
- Sesiones de agente de codigo: el autor evaluo el modelo sobre los primeros turnos de 16 sesiones publicas de agentes de codigo, un escenario con prompts largos y continuaciones estructuradas donde el borrador acepta una longitud media de 4,20 tokens.
- Servidores de chat multi-turno: al no introducir degradacion en la distribucion de muestreo, es adecuado para servicios conversacionales donde la fidelidad de la respuesta es un requisito.
- Entornos con memoria limitada: el fichero Q4_K_M ocupa 362 MB, lo que permite anadir el drafter a un despliegue existente con un coste de memoria reducido.
- Despliegues en GPU de consumo: las cuantizaciones Q4_K_M a Q8_0 caben en tarjetas consumer junto al modelo objetivo cuantizado, habilitando especulacion en hardware no empresarial.
- Evaluacion de latencia en pipelines de CI: el modelo permite comparar acceptance length entre configuraciones del servidor (por ejemplo, distinto `--spec-draft-n-max`) para elegir la configuracion optima antes de pasar a produccion.
- Investigacion sobre decodificacion especulativa: sirve como referencia reproducible de un drafter de difusion por bloques con selector de ruta y convoluciones dinamicas de dos tomas.

## Benchmarks y rendimiento

El autor publica una unica metrica de aceptacion del drafter. Configuracion de la evaluacion: objetivo `unsloth/Qwen3.8-Flash-Next-GGUF` en cuantizacion `UD-Q4_K_XL`, llama.cpp b13721, muestreo greedy, 7 tokens de borrador por paso, maximo de 200 tokens nuevos y prompts correspondientes a los primeros turnos de 16 sesiones publicas de agentes de codigo. La acceptance length se define como la media por peticion de tokens generados dividida por pasos de verificacion (mayor es mejor).

| Draft GGUF | Acceptance Length |
|---|---:|
| BF16 | 4,20 |

El autor advierte de que otras fichas GGUF del mismo proyecto usan prompts distintos y sus numeros no son comparables con este. Las evaluaciones completas del checkpoint base estan en la ficha de `incoai/Qwen3.8-Flash-Next-DFlash2`. No se han publicado resultados de benchmarks de tipo MMLU, HumanEval o GSM8K en la informacion disponible, dado que el modelo no es un LM autonomo.

## Requisitos de hardware

- El drafter no puede ejecutarse solo: la VRAM total debe cubrir el modelo objetivo `Qwen/Qwen3.8-Flash-Next` mas el borrador.
- Memoria adicional del drafter: 362 MB (Q4_K_M), 432 MB (Q5_K_M), 506 MB (Q6_K), 652 MB (Q8_0) y 1,22 GB (BF16).
- Para el modelo objetivo y su cuantizacion no se proporcionan cifras en la informacion disponible; el autor recomienda el fichero `UD-Q4_K_XL` para la evaluacion.
- Cabe en GPU de consumo: al sumar menos de 1,3 GB en BF16 y 362 MB en Q4_K_M a un objetivo cuantizado, es viable en tarjetas como la RTX 4090; la VRAM concreta depende del modelo objetivo y no esta disponible.
- Despliegue soportado: llama.cpp desde la build b11822 (probado con b13721) via `llama-server` con `--spec-type draft-dflash`. El blog de Inco AI menciona otros motores, pero no se detallan en la informacion disponible.
- Latencia y throughput: no se publican cifras de tokens por segundo; la unica referencia de rendimiento es la acceptance length de 4,20 tokens por paso de verificacion en BF16 con 7 tokens de borrador.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-DFlash2-GGUF (este) | Borrador DFlash 2 en GGUF | 603.065.600 | no disponible | Acceptance length 4,20 (BF16, 7 tokens) | apache-2.0 | Hugging Face, llama.cpp b11822+ |
| incoai/Qwen3.8-Flash-Next-DFlash2 | Borrador DFlash 2 (checkpoint base) | no disponible | no disponible | Evaluaciones completas en su ficha | no disponible | Hugging Face |
| Qwen/Qwen3.8-Flash-Next | Modelo objetivo | no disponible | no disponible | no disponible | Qwen Community License 1.0 | Hugging Face |

No se dispone de datos en la informacion proporcionada para comparar con otros drafters de decodificacion especulativa de terceros.

## Limitaciones y advertencias

- El modelo no es autonomo: requiere un servidor de decodificacion especulativa y el modelo objetivo `Qwen/Qwen3.8-Flash-Next`; no puede usarse para generacion directa.
- La licencia Apache 2.0 cubre el borrador, pero el modelo objetivo esta bajo Qwen Community License 1.0, que exige una licencia separada de Qwen si el usuario o sus afiliados operan un negocio de Model as a Service o AI Work Assistant con fines comerciales.
- La acceptance length reportada es de 4,20 sobre un conjunto acotado de 16 prompts (primeros turnos de sesiones de agentes de codigo) y maximo de 200 tokens nuevos; el rendimiento en otros dominios o con prompts mas largos no esta medido.
- Las cifras de aceptacion de otras fichas GGUF del proyecto no son comparables con esta, segun el propio autor.
- No se informan datos sobre sesgos, idiomas soportados ni longitud de contexto; cualquier evaluacion en esos ejes queda pendiente.
- La version minima de llama.cpp para `draft-dflash` es b11822; versiones anteriores no soportan este tipo de especulacion.
- No hay garantia de ganancia de velocidad en todos los escenarios: el beneficio depende de la acceptance length efectiva, que varia con el modelo objetivo, la cuantizacion y el tipo de prompt.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2-GGUF
- Checkpoint base DFlash 2: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo objetivo: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Blog de DFlash 2: https://inco.ai/blog/dflash2/
- Repositorio GitHub de DFlash: https://github.com/z-lab/dflash
- Release de llama.cpp b11822: https://github.com/ggml-org/llama.cpp/releases/tag/b11822
- Cuantizacion recomendada del modelo objetivo: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
