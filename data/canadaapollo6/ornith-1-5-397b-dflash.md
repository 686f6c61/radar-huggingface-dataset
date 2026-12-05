# CanadaApollo6/Ornith-1.5-397B-DFlash

## Resumen

Ornith-1.5-397B-DFlash es un checkpoint borrador (draft model) para decodificacion especulativa, disenado para acelerar la inferencia del modelo objetivo Ornith-1.5-397B. Lo desarrolla ornith-ai (este repositorio es un espejo no modificado mantenido por CanadaApollo6 para el catalogo M3TiS), y emplea una arquitectura de difusion por bloques (block-diffusion) que propone multiples tokens en paralelo mientras el modelo objetivo los verifica. No es un modelo de lenguaje autonomo: su unica funcion es servir como componente de aceleracion dentro de un stack de serving habilitado para DFlash.

El modelo objetivo, Ornith-1.5-397B, es un modelo de razonamiento construido sobre Qwen3.5 y Gemma4 mediante preentrenamiento continuado, mid-training y post-training, con un bucle de auto-mejora que optimiza conjuntamente la generacion de tareas, la construccion de scaffolds y los rollouts de soluciones mediante aprendizaje por refuerzo. El checkpoint DFlash contiene 1.291.904.512 parametros (unos 1,29 mil millones), lo que lo situa en un orden de magnitud muy inferior al modelo objetivo de 397B que acelera.

La relevancia de esta publicacion es practica: la decodificacion especulativa permite aumentar el throughput de decoding preservando la distribucion de salida del modelo objetivo, algo critico cuando se sirve un modelo de razonamiento de gran tamano que genera cadenas de pensamiento largas. El repositorio incluye configuracion de serving para vLLM y SGLang con tamanos de bloque especulativo de 8 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de difusion por bloques (block-diffusion) para decodificacion especulativa |
| Parametros totales | 1.291.904.512 (aprox. 1,29B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible para el borrador; el ejemplo de serving del modelo objetivo usa max-model-len 32768 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 2,6 GB) |
| Modelo base | ornith-ai/Ornith-1.5-397B |
| Runtime requerido | Transformers >= 5.8.1, vLLM >= 0.20.2 (probado con 0.28.0), SGLang 0.5.18 |
| Tamano de bloque especulativo | 8 tokens (configuracion de ejemplo) |

## Arquitectura y entrenamiento

El checkpoint DFlash es un modelo borrador de difusion por bloques que propone bloques de tokens de forma paralela en lugar de autoregresivamente token a token. El modelo objetivo Ornith-1.5-397B verifica esas propuestas, de modo que la salida final conserva la distribucion del modelo objetivo. Esta separacion de roles (borrador que propone, objetivo que verifica) es el mecanismo estandar de la decodificacion especulativa, aqui implementado con difusion por bloques en lugar de un borrador autoregresivo convencional.

El modelo objetivo Ornith-1.5-397B se construyo sobre Qwen3.5 y Gemma4 con preentrenamiento continuado, mid-training y post-training adicionales. Su innovacion principal es un bucle de auto-mejora end-to-end que optimiza conjuntamente la generacion de tareas, la construccion de scaffolds y los rollouts de soluciones mediante aprendizaje por refuerzo, en lugar de depender de tareas curadas manualmente. No se dispone de datos sobre el numero de tokens de entrenamiento del borrador DFlash, la composicion de su dataset ni si se aplicaron tecnicas de RLHF o DPO en el mismo.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa: propone bloques de tokens en paralelo que el modelo objetivo verifica.
- Integracion con vLLM (metodo `dflash`, `num_speculative_tokens` configurable) y SGLang (algoritmo `DFLASH`, `speculative-dflash-block-size`).
- Preservacion de la distribucion de salida del modelo objetivo al actuar como borrador verificado.
- No es un modelo de lenguaje autonomo: no genera texto por si mismo ni soporta tool calling, agentes o capacidades multilingues de forma independiente.
- El modelo objetivo asociado (Ornith-1.5-397B) es un modelo de razonamiento con etiquetas think, soporte de tool calling (bloques `tool_call` convertidos a `tool_calls` estilo OpenAI) y parser de razonamiento separado en `reasoning_content`.

## Casos de uso

- Serving de alta concurrencia de Ornith-1.5-397B: el borrador DFlash permite aumentar el throughput de decoding en despliegues con vLLM o SGLang, reduciendo el coste por token generado en cargas con muchas peticiones simultaneas.
- Aceleracion de modelos de razonamiento con cadenas de pensamiento largas: al proponer bloques de 8 tokens en paralelo, el borrador reduce el cuello de botella del decoding autoregresivo tipico de las fases de razonamiento extendido.
- Despliegue en infraestructura multi-GPU: el modelo objetivo de 397B requiere servir con tensor parallelism; el borrador se carga junto al objetivo y ajusta el uso de memoria con `gpu-memory-utilization` o `mem-fraction-static`.
- Integracion en pipelines existentes de vLLM: basta con anadir `--speculative-config` con el metodo `dflash` y la ruta del borrador, sin reescribir el resto del stack de serving.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repositorio permite medir ganancias de throughput frente a decodificacion estandar manteniendo la calidad del modelo objetivo.
- Reproduccion de benchmarks del modelo objetivo: el README indica usar `temperature=1.0` para reproducir los resultados reportados, con el borrador actuando de forma transparente en la distribucion de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El README menciona una imagen de resultados de evaluacion del modelo objetivo (`ornith_397b_eval.png`) y una seccion de mediciones de aceleracion DFlash, pero no se incluyen cifras numericas en el texto proporcionado. No se inventan datos.

## Requisitos de hardware

- VRAM estimada para el borrador: no disponible de forma explicita; el repo de safetensors ocupa 2,6 GB, por lo que en precision original rondaria ese orden de magnitud, mas overhead de runtime.
- El borrador no funciona de forma aislada: requiere cargar simultaneamente el modelo objetivo Ornith-1.5-397B, que segun el README "puede requerir serving multi-GPU dependiendo de precision y hardware".
- GPU recomendadas: no disponibles para el borrador; para el modelo objetivo se asume infraestructura multi-GPU de clase数据中心 (A100/H100) por su tamano de 397B, aunque no se confirma en la informacion.
- Ajustes de memoria documentados: `--gpu-memory-utilization 0.85` en vLLM y `--mem-fraction-static 0.80` en SGLang.
- Opciones de despliegue: vLLM >= 0.20.2 (probado con 0.28.0) y SGLang 0.5.18, ambos con `--trust-remote-code`. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-397B-DFlash | 1,29B | no disponible | Borrador de decodificacion especulativa (block-diffusion) | MIT | Hugging Face (espejo) |
| Ornith-1.5-397B | 397B (nominal) | 32768 en ejemplo de serving | Modelo objetivo de razonamiento | no disponible en esta ficha | Hugging Face (ornith-ai) |
| Borradores EAGLE/Medusa tipicos | no disponible | no disponible | Decodificacion especulativa autoregresiva | variable | variable |

No se dispone de datos de rendimiento comparativo entre este borrador y alternativas como EAGLE o Medusa en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: no puede usarse sin el modelo objetivo Ornith-1.5-397B y un runtime con soporte DFlash.
- Requiere versiones muy recientes de runtime (Transformers >= 5.8.1, vLLM >= 0.20.2, SGLang 0.5.18); versiones anteriores no funcionaran.
- El repositorio es un espejo no modificado; los problemas deben reportarse al repositorio original de ornith-ai.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones idiomaticas del borrador; al preservar la distribucion del objetivo, heredaria en ultima instancia las caracteristicas de este.
- El modelo objetivo es un modelo de razonamiento que emite etiquetas think por defecto, lo que incrementa el consumo de tokens si no se configura el parser de razonamiento.
- El modelo objetivo de 397B exige infraestructura multi-GPU; el coste de despliegue es elevado independientemente de la aceleracion del borrador.
- Licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base original y de los modelos sobre los que se construyo (Qwen3.5, Gemma4).
- No se documentan tipos de cuantizacion soportados para el borrador.

## Enlaces

- Repositorio Hugging Face (espejo): https://huggingface.co/CanadaApollo6/Ornith-1.5-397B-DFlash
- Repositorio original: https://huggingface.co/ornith-ai/Ornith-1.5-397B-DFlash
- Modelo objetivo: https://huggingface.co/ornith-ai/Ornith-1.5-397B
- Blog de Ornith-1.5: https://ornith.ai/ornith_1_5.html
