# codesj/PIT-4B-2024-YaRN-16K

## Resumen

PIT-4B-2024-YaRN-16K es un checkpoint intermedio del modelo PIT-4B, publicado por el usuario codesj en Hugging Face. Corresponde al estado de diciembre de 2024 del backbone de 4B parametros **despues de la extension de contexto con YaRN y antes del ajuste por instrucciones**. Es, por tanto, un modelo base (base-model) que genera texto autoregresivamente pero no esta alineado para seguir instrucciones.

La innovacion principal de esta version es la extension de la ventana de contexto original a 16.384 tokens mediante YaRN con factor 8, aplicada sobre un continued pretraining del backbone de 4B. Los pesos se exportan en BF16 desde el checkpoint de entrenamiento `00101725` en H100. El repositorio incluye pesos, tokenizador y el runtime PIT propio (`model_code/pit_hf`), necesario para cargar la arquitectura.

El modelo resulta relevante para desarrolladores e investigadores que quieran evaluar o reutilizar el backbone PIT-4B con contexto extendido como punto de partida para sus propios fine-tunings, o para comparar los efectos de YaRN en el rendimiento antes de la instruccion tuning. La informacion proporcionada es escasa: no se detallan datos de entrenamiento, benchmarks ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PIT (transformer autoregresivo con runtime propio, `pit_hf`); detalles internos no disponibles |
| Parametros totales | 4.232.577.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (extension YaRN factor 8) |
| Tipos de cuantizacion | no disponible en el repositorio; pesos publicados en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card remite a "los terminos originales del modelo PIT, runtime y datos") |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

PIT es una arquitectura de transformer autoregresivo para generacion de texto, cargada mediante el paquete propio `pit_hf` (`PITForCausalLM`) que el repositorio incluye en `model_code/`. Los detalles finos de la arquitectura (atencion, capas, cabezas, posiciones) no se especifican en la informacion disponible.

El entrenamiento de esta version parte del backbone PIT-4B original, que continuo su pretraining para extender el contexto a 16.384 tokens con YaRN (factor 8). El checkpoint se exporta en BF16 desde el checkpoint `00101725` entrenado en H100. No hay datos sobre volumen de tokens, composicion del dataset ni si hubo RLHF/DPO; segun la model card, este checkpoint es previo al ajuste por instrucciones. La model card incluye una enmienda del 23 de diciembre de 2026 que solo modifica el runtime (no los pesos): se anaden 8 lineas en `model_code/pit_hf/modeling_pit.py` para que `forward()` acepte la cache bajo el nombre `cache` (introducido en `transformers` 5.24.0, que renombro `past_key_values`) o `past_key_values`. Con revisiones anteriores del repositorio y `transformers` 5.24.0 o posterior, `generate()` con cache activa produce tokens incorrectos sin error en prompts individuales y lanza `ValueError: attention_mask must have shape [batch, past + query]` en lotes con padding; la solucion es usar `transformers` 5.23.0 o anterior, o `generate(..., use_cache=False)`.

## Capacidades

- Generacion de texto autoregresiva en modo base (sin alineamiento de instrucciones).
- Ventana de contexto extendida de 16.384 tokens, adecuada para documentos largos y conversaciones extensas.
- Razonamiento y generacion de codigo: no hay evidencias especificas en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Fine-tuning de instrucciones: al ser un checkpoint base con contexto de 16K, sirve como punto de partida para SFT o DPO propios, evitando tener que repetir la extension de contexto con YaRN.
- Procesamiento de documentos largos: el modelo puede recibir contratos, informes o articulos de hasta 16.384 tokens en una sola pasada para tareas de continuacion o summarizacion tras un fine-tuning.
- Evaluacion comparativa de YaRN: permite medir el efecto de la extension de contexto factor 8 sobre el backbone PIT-4B en tareas de perplexity en ventanas largas, comparando con checkpoints sin extension.
- Investigacion sobre runtime y cache: el repositorio incluye el runtime `pit_hf`, util para probar compatibilidad con distintas versiones de `transformers` (5.15.0, 5.20.2, 5.24.0, 5.27.0) y estudiar el comportamiento de la cache de atencion.
- Base para pipelines de generacion offline: con 4,2B parametros en BF16 (8,5 GB en disco), puede desplegarse en una unica GPU de gama alta para prototipos de generacion de texto sin dependencias de servicios externos.
- Generacion de datos sinteticos: un modelo base de este tamano puede producir continuaciones de texto para construir datasets de entrenamiento de modelos mas pequenos, siempre con revision humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en BF16 los pesos ocupan unos 8,5 GB, por lo que se necesitan aproximadamente 9-10 GB de VRAM para inferencia con cache pequena; con contexto de 16.384 tokens la cache KV incrementa el uso y puede situarse en el rango de 12-20 GB segun el batch y la implementacion (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: H100 (se uso para el entrenamiento/exportacion); A100 40/80 GB; RTX 4090 24 GB para inferencia en BF16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090 (24 GB) y en GPUs de 16 GB solo con cuantizacion o contextos reducidos; para menos VRAM no se documentan cuantizaciones oficiales.
- Opciones de despliegue: `transformers` con el runtime `pit_hf` incluido; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible. El tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PIT-4B-2024-YaRN-16K | 4,23B | 16.384 | no disponible | Hugging Face (80 descargas) | Base model, sin instruction tuning |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se han encontrado modelos comparables en la informacion proporcionada |

No hay datos suficientes para establecer comparativas cuantitativas con otros modelos de 4B.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue comandos ni responde de forma alineada; su salida es continuacion de texto.
- Riesgo de alucinacion no evaluado; al ser base, puede generar contenido factuariamente incorrecto con fluidez.
- Licencia no especificada en el repositorio; la model card remite a los "terminos originales del modelo PIT, runtime y datos", que no se detallan. Antes de uso comercial hay que localizar y verificar esos terminos.
- Idiomas soportados desconocidos; no hay garantia de buen rendimiento en castellano.
- Compatibilidad fragil con `transformers`: solo las revisiones del repositorio desde el 23 de diciembre de 2026 son correctas con `transformers` 5.24.0 o posterior; versiones anteriores del runtime producen errores silenciosos en `generate()` con cache.
- Requiere anadir `model_code` al `sys.path` de Python e importar `PITForCausalLM`; no funciona con clases estandar de `transformers`.
- No se documentan cuantizaciones oficiales (GGUF, GPTQ, AWQ), lo que limita el despliegue en GPUs de gama media o CPU.
- La popularidad del modelo es muy baja (80 descargas, 0 likes), por lo que el soporte de la comunidad es minimo.

## Enlaces

- Hugging Face: https://huggingface.co/codesj/PIT-4B-2024-YaRN-16K
- No se han encontrado otros enlaces relevantes (paper, blog, repositorio) en la informacion disponible.
