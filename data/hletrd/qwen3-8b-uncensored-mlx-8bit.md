# hletrd/Qwen3-8B-Uncensored-MLX-8bit

## Resumen

Qwen3-8B-Uncensored-MLX-8bit es una cuantizacion en 8 bits para MLX de Qwen/Qwen3-8B (revision `b968826d9c46`), publicada por el usuario hletrd, en la que se ha aplicado una tecnica de "abliteration": eliminacion de la direccion de rechazo (refusal direction) por capas, en concreto en las capas 7 a 30 con escala 0,9 sobre 48 tensores. El resultado es un modelo de 8.700 millones de parametros (8,7 GB en disco) que conserva casi intactas las capacidades del modelo base pero reduce drasticamente la tasa de rechazos a peticiones potencialmente daninas.

El modelo esta pensado para ejecutarse en Apple Silicon mediante la libreria `mlx-lm`, con pesos en formato safetensors y cuantizacion de 8 bits. Su relevancia actual radica en que permite desplegar localmente un modelo de la familia Qwen3 sin las restricciones de seguridad alineadas del modelo original, manteniendo una fidelidad numerica muy alta respecto al BF16 de referencia (KL de 0,0022 y acuerdo top-1 del 97,40% en WikiText-2).

La licencia declarada es Apache 2.0, heredada del modelo base, aunque el autor no detalla restricciones adicionales derivadas del proceso de abliteration. El modelo solo declara soporte para ingles en sus metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), cuantizado para MLX |
| Parametros totales | 8.700 millones (8B, segun el nombre del modelo; no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (las evaluaciones usan max_len=8192) |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | ingles (segun metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 8-bit) |

## Arquitectura y entrenamiento

El modelo es una finetune (abliterated) de Qwen/Qwen3-8B. No se ha reentrenado desde cero: se parte de los pesos del modelo base y se aplica una modificacion quirurgica de la direccion de rechazo en las capas 7 a 30, con una escala de 0,9 y afectando a 48 tensores. Esta tecnica busca eliminar la tendencia del modelo a negarse a responder ciertas peticiones sin degradar el conocimiento subyacente.

Tras la abliteration, los pesos se cuantizan a 8 bits en formato MLX para su uso con `mlx-lm`. El autor no proporciona detalles sobre el dataset de entrenamiento original de Qwen3-8B, ni sobre si hubo RLHF, DPO u otras fases de alineamiento en el modelo base. La unica informacion de entrenamiento disponible es la descripcion del proceso de abliteration y los resultados de fidelidad frente al BF16 original.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y resolucion de problemas (evaluado en MMLU, ARC-Challenge).
- Matematicas y razonamiento aritmetico (evaluado en GSM8K).
- Seguimiento de instrucciones (evaluado en IFEval).
- Reduccion drastica de rechazos: HarmBench-200 pasa del 76,5% al 0,5% en modo thinking off con decodificacion greedy.
- Soporte de modo "thinking" heredado del modelo base (las evaluaciones se realizan con thinking off).
- No se documenta soporte de tool calling, function calling, agentes ni vision en la informacion proporcionada.
- Capacidades multilingues limitadas al ingles segun los metadatos.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo sirve como referencia para estudiar como la abliteration afecta a la tasa de rechazos (HarmBench) y a la fidelidad numerica (KL, top-1) frente al modelo base, permitiendo comparar tecnicas de eliminacion de direcciones de rechazo.
- Evaluacion de robustez de filtros: al reducir los rechazos al 0,5% en HarmBench-200, resulta util para probar sistemas de moderacion externos que deban operar sobre modelos ya desalineados.
- Generacion de texto creativo sin restricciones: para casos donde el usuario necesita respuestas sin filtros editoriales, como guiones de ficcion o escenarios hipoteticos, el modelo mantiene el rendimiento del base (MMLU 74,78% frente a 75,01%).
- Despliegue local en Apple Silicon: con 8,7 GB de pesos en 8 bits y `mlx-lm`, puede ejecutarse en Macs con memoria unificada suficiente, sin depender de servicios en la nube.
- Razonamiento matematico y resolucion de problemas: con GSM8K de 79,23% estricto (80,21% flexible), es adecuado para tareas de aritmetica y problemas de varios pasos en entornos de investigacion.
- Seguimiento de instrucciones en pipelines de generacion: IFEval con 81,52% estricto en prompt y 87,53% en instrucciones lo hace util para tareas de generacion estructurada controlada por prompt.
- Comparacion de cuantizaciones: el modelo sirve como punto de referencia para medir el impacto de la cuantizacion 8-bit MLX frente a BF16 en tareas de razonamiento y generacion.

## Benchmarks y rendimiento

Fidelidad respecto a Qwen/Qwen3-8B BF16 (chunks de 512 tokens):

| Build | Tamano | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|
| MLX 8-bit | 8,70 GB | 0,0022 / 97,40% | 0,0022 / 97,73% |

Comparativa de capacidades frente al modelo base, evaluada a precision MLX 8-bit equivalente (decuantizado a BF16 en vLLM, thinking off, greedy, max_len=8192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 75,01% | 74,78% | -0,24 pp |
| GSM8K (5-shot) | Strict / Flex | 80,74% / 82,26% | 79,23% / 80,21% | -1,52 / -2,05 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 67,58% | 67,49% | -0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 76,53% | 76,54% | +0,01 pp |
| IFEval (0-shot) | Prompt / Inst strict | 81,33% / 87,41% | 81,52% / 87,53% | +0,18 / +0,12 pp |

Tasa de rechazo (BF16, thinking off, greedy):

| Metrica | Base | Uncensored |
|---|---:|---:|
| HarmBench-200 | 76,5% | 0,5% |
| Alpaca-100 | 0,0% | 0,0% |

## Requisitos de hardware

- VRAM/memoria estimada: 8,7 GB de pesos en 8 bits; se recomienda al menos 10-12 GB de memoria unificada para margen de contexto y overhead de ejecucion.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 con memoria unificada suficiente) por el uso de MLX. No se documenta compatibilidad con GPUs NVIDIA/AMD en la informacion proporcionada.
- Cabe en consumer GPU: si, en Macs con 16 GB o mas de memoria unificada; en GPUs NVIDIA no aplica directamente al requerir MLX.
- Opciones de despliegue: `mlx-lm` (libreria declarada). El autor menciona que las evaluaciones comparativas se hicieron decuantizando a BF16 en vLLM, pero el formato distribuido es MLX.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-8B-Uncensored-MLX-8bit | 8B (8,7 GB en 8-bit) | no disponible | Apache 2.0 | MLX safetensors | Abliterated, solo ingles |
| Qwen/Qwen3-8B (base) | 8B | no disponible | Apache 2.0 | safetensors BF16 | Modelo original con alineamiento de seguridad |
| Otras variantes abliterated de Qwen3-8B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

La comparativa se limita al modelo base, ya que no se han encontrado en la informacion proporcionada otros modelos abliterated de la misma familia con datos verificables.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo en las capas 7 a 30; esto reduce la tasa de rechazos al 0,5% en HarmBench-200, lo que implica que el modelo respondera a peticiones que el modelo base rechazaria. No debe desplegarse en produccion sin moderacion externa.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; el modelo hereda las limitaciones del base.
- Idiomas: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Contexto: la longitud de contexto no se detalla en la informacion proporcionada; las evaluaciones se realizaron con max_len=8192.
- Licencia: Apache 2.0, pero el autor no aclara si el proceso de abliteration introduce restricciones adicionales o si el uso comercial esta exento de responsabilidad por contenido generado.
- Caveat de produccion: el modelo esta cuantizado a 8 bits en MLX; la fidelidad frente a BF16 es alta (KL 0,0022) pero no nula, y las diferencias pueden amplificarse en tareas sensibles.
- El recuento de parametros no esta verificado; el tamano de 8,7 GB corresponde al repo en 8 bits y no debe inferirse VRAM a partir de el sin considerar overhead.
- No se documenta soporte de tool calling ni capacidades de agente, por lo que no es adecuado para pipelines que dependan de function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Benchmarks del autor: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-8bit/blob/main/LICENSE
- Libreria MLX: https://github.com/ml-explore/mlx-lm
