# kyssta/Qori-1

## Resumen

Qori 1 es un modelo de lenguaje de 1.700 millones de parametros especializado en una tarea muy concreta: emitir ediciones de fichero en formato SEARCH/REPLACE que un harness de parcheo pueda aplicar de forma exacta, byte a byte. Lo desarrolla Hadal Research (autor kyssta en Hugging Face) y se construye como un fine-tune sobre LiquidAI/LFM3-1.7B, la arquitectura LFM3 de Liquid AI. Su proposito es resolver el problema de las ediciones difusas: en lugar de generar codigo libre que un parser debe interpretar, el modelo produce un bloque cuyo texto SEARCH aparece exactamente una vez en el fichero, extendiendo el contexto circundante cuando es necesario para garantizar unicidad.

La relevancia del modelo esta en su enfoque empirico: con solo 1.7B parametros supera en su tarea especifica a Qwen2.5-3B-Instruct y Qwen2.5-7B-Instruct, y el modelo base LFM3-1.7B no emite ningun bloque valido (0.0% en todos los conjuntos). Existen dos variantes: Qori 1 (solo edicion, mejor adherencia a instrucciones) y Qori 1 · MT (multitarea, anade tool calling y datos de instrucciones generales, mejor tasa de edicion). El modelo se distribuye como adaptador LoRA sobre el base y como GGUF cuantizado.

El contexto de lanzamiento (noviembre de 2026) coincide con un interes creciente en modelos pequenos especializados para agentes de codigo, donde la precision en la aplicacion del parche importa mas que la capacidad generativa general. La model card publica tambien un resultado negativo relevante: una etapa DPO que mejoro las metricas de entrenamiento pero degradó el rendimiento real, documentada de forma transparente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (base LiquidAI/LFM3-1.7B), fine-tune QLoRA sobre adaptador |
| Parametros totales | 1.728.801.600 (1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el ejemplo de llama.cpp usa -c 4096 |
| Tipos de cuantizacion | GGUF Q4_K_M disponible; fp16 como configuracion de referencia |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA), GGUF |

## Arquitectura y entrenamiento

El modelo parte de LFM3-1.7B de Liquid AI y se entrena mediante QLoRA con cuantizacion 4-bit NF4, rango 16, alpha 32, una epoca completa sobre una A100-40GB. El conjunto de entrenamiento consta de 68.893 ediciones verificadas, mas 2.400 ejemplos de tool calling e instrucciones para la variante multitarea. Las fuentes incluyen 10 repositorios de GitHub, CommitPackFT filtrado por licencia, Hermes function calling y Tulu 3. Los conjuntos de validacion (httpx, starlette, httpcore) se mantuvieron fuera del entrenamiento.

Cada bloque de entrenamiento fue verificado automaticamente: el texto SEARCH debe aparecer exactamente una vez en la ventana que ve el modelo y debe diferir del REPLACE. Se fabricaron casos ambiguos a proposito duplicando el texto objetivo en otra parte del fichero, de modo que el modelo aprende a extender el contexto en lugar de adivinar. La perdida final fue de 0.314. La model card documenta un intento de DPO sobre 9.000 pares sinteticos que alcanzo precision de recompensa 1.0 y perdida 0.007 pero degradó el modelo (19/60 en httpx frente a 54/60 previo, con 40 de 60 salidas no parseables), resultado que se publica como evidencia negativa.

## Capacidades

- Generacion de ediciones de fichero en formato SEARCH/REPLACE aplicables byte a byte.
- Extension automatica del contexto del bloque para garantizar unicidad del texto SEARCH.
- Tool calling y function calling (variante Qori 1 · MT; coincidencia de funcion del 97.5% en 40 casos).
- Seguimiento de instrucciones generales (IFEval prompt-level strict: 75.6% en Qori 1, 64.7% en MT).
- Trabajo sobre ficheros de Python, JavaScript, Go, Rust y Java (segun los conjuntos de evaluacion).
- Capacidad de razonamiento limitada: el modelo base abre un bloque de razonamiento que Qori 1 no fue entrenado para usar; se debe desactivar con `enable_thinking=False`.
- No se documentan capacidades de vision, audio ni multilingues.

## Casos de uso

- Aplicacion automatica de parches en pipelines de CI/CD: el modelo recibe el fichero y una peticion de cambio y devuelve un bloque que un harness estricto puede aplicar sin fuzzy matching, reduciendo ediciones erroneas en produccion.
- Asistentes de codigo integrados en IDE: dado un fichero abierto y una instruccion del desarrollador, genera la edicion exacta para revision humana antes de aplicarla, gracias a que el bloque SEARCH es verificable.
- Automatizacion de refactors repetitivos: renombrado de imports, eliminacion de lineas obsoletas o sustitucion de patrones en multiples ficheros, con la ventaja de que cada edicion es auditable y reversible.
- Migraciones de dependencias: actualizar llamadas de API entre versiones de una libreria (por ejemplo httpx o starlette) donde el modelo fue evaluado y alcanza tasas de aplicacion exacta del 85-95%.
- Agentes de codigo con tool calling (variante MT): cuando el agente necesita tanto editar ficheros como invocar funciones externas (lectura de ficheros, ejecucion de tests), la variante multitarea ofrece coincidencia de funcion del 97.5%.
- Generacion de parches para revision en entornos con requisitos de trazabilidad: al ser el bloque SEARCH un contrato verificable, encaja en flujos donde cada cambio debe justificarse y aplicarse de forma determinista.
- Despliegue en CPU o entornos sin GPU: el GGUF Q4_K_M permite ejecucion en CPU con llama.cpp, util para integracion en herramientas de escritorio o servidores sin acelerador (con la salvedad de que el GGUF no mantiene el formato, ver limitaciones).

## Benchmarks y rendimiento

Tasa de commits retenidos donde el bloque emitido se aplica exactamente una vez al fichero real. Mismo prompt, mismo scorer y mismo numero de items para todos los modelos.

| Modelo | Parametros | httpx (60) | starlette (40) | httpcore (40) | JS/Go/Rust/Java (60) |
|---|---|---|---|---|---|
| Qori 1 · MT | 1.7B | 93.3% | 95.0% | 85.0% | 93.3% |
| Qori 1 | 1.7B | 90.0% | 82.5% | 87.5% | 91.7% |
| Qwen2.5-3B-Instruct | 3B | 31.7% | 27.5% | 32.5% | 33.3% |
| Qwen2.5-7B-Instruct | 7B | 23.3% | 25.0% | 7.5% | 43.3% |
| LFM3-1.7B (base) | 1.7B | 0.0% | 0.0% | 0.0% | 0.0% |

Comparativa adicional entre variantes:

| Metrica | Qori 1 | Qori 1 · MT | LFM3-1.7B base |
|---|---|---|---|
| Edicion aplicada (media de cuatro conjuntos) | 88.0% | 91.6% | 0% |
| Coincidencia de funcion en tool calling (40) | no disponible | 97.5% | 85.0% |
| IFEval prompt-level strict (541) | 75.6% | 64.7% | 96.66% (publicado) |

La significancia estadistica se reporta como test exacto de Fisher unilateral con p entre 1.3e-06 y 1.3e-13. No se reprodujeron los benchmarks agenticos de Liquid (SWE-bench, BFCL, WebArena, τ³, RULER).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3.5 GB para los pesos (1.7B x 2 bytes) mas overhead de activaciones y contexto; cabe en GPUs consumer de 8 GB o superiores.
- GGUF Q4_K_M: aproximadamente 1 GB de pesos; ejecutable en CPU con llama.cpp.
- GPU recomendadas: A100-40GB para entrenamiento (segun la model card); para inferencia basta una RTX 3060/4060 de 8 GB o superior en fp16, o cualquier CPU moderna con el GGUF.
- Cabe en GPU consumer: si, en fp16 en GPUs de 8 GB o mas; el GGUF corre en CPU.
- Opciones de despliegue: transformers (con `trust_remote_code=True` y `transformers==5.22.1`), llama.cpp (`llama-cli` con `--jinja` y `--chat-template-kwargs '{"enable_thinking": false}'`). No se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Edicion exacta (media) | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qori 1 | 1.7B | no disponible | 88.0% | no | no disponible | Hugging Face (adaptador + GGUF) |
| Qori 1 · MT | 1.7B | no disponible | 91.6% | 97.5% | no disponible | Hugging Face (adaptador + GGUF) |
| Qwen2.5-3B-Instruct | 3B | no disponible | 31.2% (media aprox.) | no evaluado | Apache 2.0 (no confirmado en la informacion) | Hugging Face |
| Qwen2.5-7B-Instruct | 7B | no disponible | 24.8% (media aprox.) | no evaluado | Apache 2.0 (no confirmado en la informacion) | Hugging Face |
| LFM3-1.7B base | 1.7B | no disponible | 0% | 85.0% | no disponible | Hugging Face |

Las medias de Qwen se calculan a partir de los cuatro conjuntos publicados en la model card. La licencia de Qwen no se detalla en la informacion proporcionada y se indica como no confirmada.

## Limitaciones y advertencias

- El anclaje, no el formato, es la debilidad principal: entre 12 y 25 bloques aplicables por conjunto caen fuera de la region real del cambio. Un bloque puede aplicarse limpiamente y aun asi estar en el lugar equivocado.
- El GGUF no mantiene el formato: Q4_K_M carga y genera con fluidez pero razona en voz alta antes de responder, de modo que un parser estricto no encuentra bloque (0/12 en items retenidos, frente a 90% en fp16). Usar fp16 o el adaptador cuando la salida deba aplicarse por maquina.
- Regresion en seguimiento de instrucciones: IFEval 75.6% (Qori 1) y 64.7% (MT) frente a 96.66% del modelo base. La especializacion tiene un coste en adherencia general.
- Alcance limitado a un solo fichero y un solo bloque: los cambios multi-fichero y los bucles de agente multi-turno no estan probados.
- No se reprodujeron los benchmarks agenticos de Liquid (SWE-bench, BFCL, WebArena, τ³, RULER); no se hace ninguna afirmacion sobre ellos.
- La licencia no esta disponible en la informacion proporcionada, por lo que no puede confirmarse el uso comercial.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la model card; el fallo documentado es de anclaje (bloque en lugar incorrecto), no de contenido inventado.
- Requisito de version: `transformers==5.22.1`; bajo 5.24.0 la arquitectura LFM3 degrada silenciosamente en repeticion sin error.
- El resultado negativo del DPO sugiere que las mejoras en metricas de entrenamiento no se traducen necesariamente en mejor rendimiento real; precaucion al ajustar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kyssta/Qori-1
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Resultados por item: https://huggingface.co/kyssta/Qori-1/tree/main/results
- Prompt de sistema: https://huggingface.co/kyssta/Qori-1/blob/main/SYSTEM_PROMPT.txt
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
