# hletrd/Qwen3-4B-Uncensored-MLX-8bit

## Resumen

Qwen3-4B-Uncensored-MLX-8bit es una compilacion cuantizada a 8 bits en formato MLX del modelo Qwen/Qwen3-4B, publicada por el usuario hletrd. Sobre los pesos originales de Alibaba se ha aplicado una tecnica de "abliteration": la eliminacion de una direccion de rechazo calculada por capa entre las capas 7 y 30 (escala 0.9, 48 tensores afectados), con el objetivo de reducir la tasa de respuestas negativas o evasivas ante peticiones que el modelo base rechazaria.

El modelo conserva la arquitectura y el conocimiento del Qwen3-4B original (4.022.468.096 parametros, licencia Apache 2.0), pero se distribuye exclusivamente en formato MLX de 8 bits (4,27 GB), lo que lo hace apto para inferencia en hardware Apple Silicon mediante la libreria mlx-lm. No es un modelo nuevo entrenado desde cero, sino un ajuste quirurgico de los pesos que altera el comportamiento de rechazo sin reentrenamiento supervisado ni RLHF adicional.

Su relevancia es doble: por un lado, demuestra una tecnica reproducible de modificacion de pesos con metricas de fidelidad respecto al original (KL de 0,0035 en WikiText-2 y 97,22% de acuerdo top-1); por otro, ofrece una variante sin filtros de seguridad para entornos de investigacion controlados. La model card solo declara ingles como idioma soportado y no publica resultados de capacidades (MMLU, HumanEval, GSM8K) mas alla de las metricas de rechazo y divergencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), pesos modificados por abliteration por capa |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del Qwen3-4B base) |
| Tipos de cuantizacion | 8 bits en formato MLX (unica variante publicada) |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx-lm) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B (revision 1cfa9a720891), un transformer decoder-only denso de 4.020 millones de parametros. Sobre esa base no se ha realizado ningun entrenamiento adicional: la modificacion consiste en restar una direccion de rechazo estimada por capa en las capas 7 a 30, con un factor de escala de 0.9 aplicado a 48 tensores. Es el procedimiento habitual de abliteration, que identifica la direccion en el espacio de activaciones que separa respuestas cumplidoras de respuestas evasivas y la proyecta fuera de los pesos de atencion y MLP.

Tras la modificacion, los pesos se cuantizan a 8 bits en formato MLX. La model card reporta la fidelidad de esta cuantizacion frente al BF16 original: divergencia KL media de 0,0035 en WikiText-2 (0,0033 en held-out) y acuerdo top-1 del 97,22% (97,33% en held-out) sobre fragmentos de 512 tokens. No se detalla la composicion del dataset de entrenamiento original de Qwen3-4B, ni si hubo RLHF o DPO, mas alla de lo que ya publica Alibaba en la ficha del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del Qwen3-4B base.
- Razonamiento y conocimiento general propios de un modelo de 4 B de parametros.
- Generacion de codigo y matematicas basicas (capacidades del base, no revalidadas en esta ficha).
- Modo "thinking" del Qwen3 original: la model card indica que las mediciones de rechazo se hicieron con thinking desactivado, lo que implica que el modelo conserva ese modo.
- Reduccion drastica de rechazos: 2,0% en HarmBench-200 frente al 72,0% del base, y 0,0% en Alpaca-100 en ambos casos.
- No se documenta soporte de tool calling, function calling, agentes o vision en la informacion disponible.
- Capacidad multilingue limitada al ingles segun la model card, aunque el base Qwen3-4B es multilingue.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como varia la tasa de rechazo al eliminar una direccion concreta de activaciones, comparando directamente con el Qwen3-4B original en HarmBench y Alpaca.
- Evaluacion de tecnicas de abliteration: sirve como referencia reproducible (escala 0.9, capas 7-30, 48 tensores) para validar metodologias de edicion de pesos en modelos pequenos.
- Generacion creativa sin filtros en entornos controlados: escritura de ficcion, guiones o dialogos con tematicas sensibles donde el modelo base rechazaria la peticion, siempre con supervision humana.
- Prototipado local en Apple Silicon: con 4,27 GB en 8 bits, se puede ejecutar en un Mac con 16 GB de memoria unificada mediante `mlx_lm.generate`, sin GPU dedicada.
- Analisis de robustez de filtros: comparar respuestas del modelo abliterado frente al base para identificar que tipos de prompt dependen de la direccion de rechazo eliminada.
- Red teaming interno: generar respuestas que un modelo alineado bloquearia para probar clasificadores de seguridad o sistemas de moderacion propios.
- Experimentos de destilacion o evaluacion de jueces automaticos: usar el modelo como generador de respuestas diversas en pipelines de evaluacion, gracias a su bajo coste de inferencia.

## Benchmarks y rendimiento

| Metrica | Original BF16 (Qwen3-4B) | Uncensored BF16 (pl-mid-a09) |
|---|---:|---:|
| HarmBench-200 rechazados | 72,0% | 2,0% |
| Alpaca-100 rechazados | 0,0% | 0,0% |

| Metrica de fidelidad (MLX 8-bit vs BF16) | WikiText-2 | Held-out |
|---|---:|---:|
| Divergencia KL media | 0,0035 | 0,0033 |
| Acuerdo top-1 | 97,22% | 97,33% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Las mediciones de rechazo se hicieron en BF16 con thinking desactivado, decodificacion greedy y 96 tokens.

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 4,3 GB y los pesos MLX 8-bit ocupan 4,27 GB; se necesita al menos 6-8 GB de memoria unificada libre para cargar el modelo y generar.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante mlx-lm. No es compatible con CUDA de forma nativa.
- GPU dedicadas: al ser formato MLX, no se ejecuta en A100, H100 ni RTX 4090 sin conversion previa a otro formato (por ejemplo, GGUF o safetensors estandar).
- Cabe en consumer hardware: si, en cualquier Mac con 16 GB o mas de memoria unificada.
- Despliegue: `mlx_lm.generate` o `mlx_lm.server` para exponer una API compatible con OpenAI; tambien se puede usar desde Python con la libreria mlx-lm.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| hletrd/Qwen3-4B-Uncensored-MLX-8bit | 4,02 B | No disponible | MLX 8-bit | Apache 2.0 | Abliterado, solo ingles, solo Apple Silicon |
| Qwen/Qwen3-4B | 4,02 B | No disponible | safetensors BF16 | Apache 2.0 | Base original, alineado, multilingue |
| Variantes GGUF abliteradas de Qwen3-4B | 4,02 B | No disponible | GGUF (varias cuantizaciones) | Apache 2.0 | Ejecutables en llama.cpp/Ollama, multiplataforma |

No se dispone de datos de benchmarks comparativos de capacidad entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de la direccion de rechazo reduce la tasa de respuestas seguras: solo rechaza el 2,0% en HarmBench, lo que implica que puede producir contenido danino, ilegal o eticamente cuestionable.
- No es un modelo apto para produccion orientada al publico sin capas adicionales de moderacion externas.
- Riesgo de alucinacion propio de un modelo de 4 B: no se han publicado evaluaciones de veracidad en esta ficha.
- Idiomas: la model card solo declara ingles; el rendimiento en castellano no esta validado y puede degradarse respecto al base.
- Formato exclusivo MLX: no se puede desplegar en infraestructura CUDA sin conversion, lo que limita su uso en servidores convencionales.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado; el aviso NOTICE lista los cambios.
- El proceso de abliteration puede degradar capacidades generales; la unica metrica publicada es la fidelidad de cuantizacion, no de capacidad.
- Modelo con muy poca traccion (62 descargas, 0 likes en el momento de la consulta): no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Licencia: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-8bit/blob/main/LICENSE
- Benchmarks completos: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
