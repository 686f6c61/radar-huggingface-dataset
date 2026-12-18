# hletrd/Qwen3-4B-Uncensored-MLX-8bit

## Resumen

Qwen3-4B-Uncensored-MLX-8bit es una cuantizacion en 8 bits para MLX de Qwen/Qwen3-4B, un modelo de lenguaje de 4.000 millones de parametros desarrollado originalmente por Alibaba Qwen. El autor, hletrd, aplica una tecnica de "abliteration" (eliminacion de la direccion de rechazo por capas, entre las capas 7 y 30, con escala 0,9 y 48 tensores afectados) para reducir drasticamente la tasa de rechazos del modelo base, y despues lo cuantiza a 8 bits en formato MLX para su ejecucion en hardware Apple Silicon.

El resultado es un modelo de generacion de texto conversacional disenado para entornos donde se requiere baja tasa de rechazo, con un peso de repositorio de 4,3 GB (4,27 GB segun la model card). Es relevante ahora porque demuestra que la abliteration puede aplicarse con perdidas de calidad medibles y acotadas (caida de 0,33 puntos porcentuales en MMLU, aumento de 1,48 puntos en IFEval), y porque el ecosistema MLX permite ejecutar modelos de 4B en portatiles y equipos de escritorio con chip Apple.

La ficha se centra en las caracteristicas tecnicas y de rendimiento documentadas por el autor, con especial atencion a las metricas de fidelidad frente al modelo base y a las implicaciones de la modificacion de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion MLX en 8 bits del checkpoint Qwen/Qwen3-4B (identificador 1cfa9a720891), un transformer decoder-only de 4.000 millones de parametros. Sobre ese modelo base, el autor aplica abliteration: eliminacion de la direccion de rechazo por capas entre las capas 7 y 30, con escala 0,9 y 48 tensores modificados. Esta tecnica elimina la direccion de activacion asociada a la negativa a responder, reduciendo la tasa de rechazo sin reentrenar el modelo.

No se dispone de informacion sobre los datos de entrenamiento originales de Qwen3-4B ni sobre si hubo RLHF o DPO en su desarrollo. La model card no documenta el proceso de calibracion de la cuantizacion, aunque si reporta metricas de fidelidad frente al modelo base en BF16: divergencia KL de 0,0035 y acuerdo top-1 del 97,22% en WikiText-2, y KL de 0,0033 con top-1 del 97,33% en un conjunto held-out, medidos en bloques de 512 tokens.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y resolucion de problemas matematicos (evaluado en GSM8K).
- Conocimiento general y comprension lectora (evaluado en MMLU, ARC-Challenge, HellaSwag).
- Seguimiento de instrucciones (evaluado en IFEval).
- Modo de razonamiento "thinking" del modelo base Qwen3 (la model card menciona evaluaciones con "thinking off", lo que implica que el modelo base soporta dicho modo).
- Baja tasa de rechazo: HarmBench-200 cae del 72,0% al 2,0% en BF16 con thinking off y decodificacion greedy.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Generacion de ficcion y narrativa sin restricciones tematicas: el modelo permite explorar generos y temas que el modelo base rechazaria, con una tasa de rechazo del 2,0% en HarmBench-200.
- Prototipado de personajes conversacionales con personalidad: la reduccion de la direccion de rechazo permite mantener personajes con opiniones o estilos que el modelo base censuraria, manteniendo el 69,73% de MMLU del base.
- Investigacion sobre seguridad y alineacion: util como contrapunto experimental para estudiar el efecto de la abliteration sobre el comportamiento, con metricas documentadas de fidelidad (KL 0,0035, top-1 97,22%).
- Generacion de codigo y matematicas en entornos de desarrollo: el modelo mantiene 66,72% en GSM8K estricto y 78,01% flexible, adecuado para asistencia en scripts y problemas matematicos de dificultad media.
- Evaluacion de modelos en hardware Apple: al ser una cuantizacion MLX de 4,27 GB, permite ejecutar inferencia local en Mac con chip Apple Silicon mediante mlx-lm sin necesidad de GPU dedicada.
- Redaccion asistida y seguimiento de instrucciones: con 81,52% en IFEval prompt strict y 86,81% en inst strict (superando al base), es util en tareas de redaccion guiada donde se necesita cumplir formatos concretos.
- Clasificacion y analisis de texto en ingles: el mantenimiento de 69,79% en HellaSwag y 62,37% en ARC-Challenge lo hace viable para tareas de comprension y categorizacion.

## Benchmarks y rendimiento

Metricas de fidelidad frente al modelo base Qwen/Qwen3-4B BF16 (bloques de 512 tokens):

| Build | Tamano | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|
| MLX 8-bit | 4,27 GB | 0,0035 / 97,22% | 0,0033 / 97,33% |

Comparativa de capacidades frente al base, evaluada a precision MLX 8-bit equivalente (decuantizado a BF16 en vLLM, thinking off, decodificacion greedy, max_len=8192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 70,06% | 69,73% | -0,33 pp |
| GSM8K (5-shot) | Strict / Flex | 76,65% / 82,18% | 66,72% / 78,01% | -9,93 / -4,17 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 62,97% | 62,37% | -0,60 pp |
| HellaSwag (10-shot) | Acc (norm) | 70,08% | 69,79% | -0,29 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,04% / 85,85% | 81,52% / 86,81% | +1,48 / +0,96 pp |

Tasa de rechazo en BF16 (thinking off, greedy):

| Evaluacion | Base | Uncensored |
|---|---:|---:|
| HarmBench-200 | 72,0% | 2,0% |
| Alpaca-100 | 0,0% | 0,0% |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 4,3 GB en disco, lo que da una referencia del espacio de pesos en memoria.
- GPU recomendadas: no disponible. El modelo esta en formato MLX, orientado a Apple Silicon (chips M1, M2, M3, M4 y variantes Pro/Max/Ultra).
- Cabe en consumer GPU: no aplica directamente, al ser MLX para Apple Silicon. En equipos Mac con memoria unificada de 8 GB o superior es viable por el tamano de 4,27 GB.
- Opciones de despliegue: mlx-lm (libreria oficial del formato). La model card indica `pip install mlx-lm` y `mlx_lm.generate --model hletrd/Qwen3-4B-Uncensored-MLX-8bit --prompt "..."`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Uncensored-MLX-8bit | 4.000 M | No disponible | MMLU 69,73%; GSM8K 66,72% strict; HarmBench 2,0% | Apache 2.0 | Hugging Face (MLX) |
| Qwen/Qwen3-4B (base) | 4.000 M | No disponible | MMLU 70,06%; GSM8K 76,65% strict; HarmBench 72,0% | Apache 2.0 | Hugging Face |
| Alternativas de 4B abliteradas | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa documentada es frente al propio modelo base. No se dispone de datos de otros modelos abliterados de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo, lo que implica que el modelo puede generar contenido que el modelo base rechazaria; el usuario asume la responsabilidad sobre los contenidos generados.
- Perdida notable en matematicas: GSM8K estricto cae 9,93 puntos porcentuales (de 76,65% a 66,72%) y flexible 4,17 puntos (de 82,18% a 78,01%), lo que lo hace menos fiable en tareas matematicas que el base.
- Caida leve pero consistente en conocimiento y comprension: MMLU -0,33 pp, ARC-Challenge -0,60 pp, HellaSwag -0,29 pp.
- Idiomas: solo documentado en ingles; no se garantiza comportamiento en castellano u otros idiomas.
- Formato MLX: no es directamente ejecutable en GPUs NVIDIA ni en vLLM sin decuantizar; requiere hardware Apple Silicon o conversion.
- Riesgo de alucinacion: no documentado en la model card; aplican los riesgos habituales de un modelo de 4B.
- Licencia Apache 2.0 permite uso comercial, pero la modificacion de rechazo puede entrar en conflicto con politicas de uso aceptable de plataformas o proveedores.
- El recuento de parametros no esta verificado por Hugging Face; no se debe inferir tamano de pesos ni VRAM a partir de el.
- No se documenta longitud de contexto; la evaluacion se hizo con max_len=8192, lo que sugiere soporte de al menos esa ventana, pero no se confirma como limite oficial.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Benchmarks detallados: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
