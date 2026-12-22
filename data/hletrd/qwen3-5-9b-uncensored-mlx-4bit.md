# hletrd/Qwen3.5-9B-Uncensored-MLX-4bit

## Resumen

Qwen3.5-9B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para MLX de Qwen/Qwen3.5-9B, un modelo multimodal de tipo image-text-to-text de aproximadamente 9.000 millones de parametros desarrollado por Alibaba Qwen. El trabajo lo firma el usuario hletrd y aplica una tecnica de "abliteration": se elimina la direccion de rechazo por capas (capas 6 a 27, escala 0.9, 44 tensores) para reducir drasticamente la tasa de negativas del modelo base.

El resultado es un checkpoint de 5,14 GB en formato MLX (safetensors) pensado para ejecutarse con `mlx-lm` en hardware Apple Silicon. Segun la model card, la tasa de rechazo en HarmBench-200 cae del 98,5% al 0,5% en BF16, mientras que las metricas de capacidad medidas con `lm-evaluation-harness` se mantienen practicamente identicas al modelo base (variaciones de menos de 1,2 puntos porcentuales en MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval).

Es relevante ahora porque combina tres tendencias: modelos multimodales de tamano medio (9B) ejecutables en local, cuantizacion agresiva a 4 bits con perdida minima de calidad (KL de 0,0764 frente al BF16 en WikiText-2) y variantes "uncensored" para casos de uso donde el filtrado del modelo base resulta restrictivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-9B; transformer multimodal image-text-to-text) |
| Parametros totales | no disponible (el nombre indica 9B; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (existe tambien una variante 8-bit del mismo autor) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repo | 5,2 GB (checkpoint 4-bit: 5,14 GB) |
| Libreria | mlx / mlx-lm |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un finetune derivado de Qwen/Qwen3.5-9B (revision `c20223623576`), no un entrenamiento desde cero. La intervencion consiste en abliteration: se identifica la direccion de rechazo en el espacio de activaciones y se resta de los pesos de las capas 6 a 27 con un factor de escala de 0.9, afectando a 44 tensores. Posteriormente se cuantiza a 4 bits en el formato MLX.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card solo documenta la evaluacion comparativa entre el checkpoint BF16 original y la variante abliterada: en HarmBench-200 la tasa de rechazo pasa de 98,5% a 0,5%, mientras que en Alpaca-100 se mantiene en 0,0%. La divergencia KL respecto al BF16 original es de 0,0764 en WikiText-2 (top-1 del 87,47%) y 0,0749 en un conjunto held-out (top-1 del 87,19%), medidas en fragmentos de 512 tokens.

## Capacidades

- Generacion de texto conversacional en ingles.
- Entrada de imagen y texto (pipeline image-text-to-text), con capacidad de razonamiento visual heredada del modelo base.
- Razonamiento y matematicas: GSM8K con 82,87% en modo estricto y 85,06% en modo flexible (5-shot).
- Generacion de codigo y seguimiento de instrucciones: IFEval con 83,18% en prompt strict y 88,61% en inst strict.
- Conocimiento general: MMLU 69,80% (5-shot), ARC-Challenge 70,90% (25-shot), HellaSwag 78,76% (10-shot).
- Reduccion de rechazos: el modelo responde a peticiones que el modelo base rechaza en el 98,5% de los casos, segun HarmBench-200.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; la evaluacion se realizo con thinking off.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.

## Casos de uso

- Generacion de texto local en Mac: el formato MLX 4-bit de 5,14 GB se ejecuta con `mlx-lm` en Apple Silicon sin GPU dedicada, lo que permite prototipado y uso personal con un consumo de memoria moderado.
- Investigacion sobre seguridad y alineacion: la variante abliterada sirve para estudiar como se distribuye la direccion de rechazo en capas intermedias (6 a 27) y medir el efecto de eliminarla sobre benchmarks de capacidad.
- Evaluacion de cuantizacion: el checkpoint incluye metricas KL y top-1 respecto al BF16 original, lo que lo convierte en un caso de referencia para medir el coste de cuantizar a 4 bits en modelos de 9B.
- Asistencia conversacional sin filtros en entornos controlados: para aplicaciones internas donde las politicas de rechazo del modelo base interfieren con tareas legitimas (redaccion tecnica, analisis de contenido sensible).
- Procesamiento de imagenes con descripcion textual: el pipeline image-text-to-text permite tareas de captioning o preguntas sobre imagenes en local, aunque no se documentan benchmarks especificos de vision.
- Generacion de codigo y resolucion de problemas matematicos en local: GSM8K del 82,87% y seguimiento de instrucciones del 83,18% en IFEval lo hacen util para scripts de automatizacion personal.
- Base para experimentos de fine-tuning: al estar bajo Apache 2.0 y en safetensors, puede servir como punto de partida para ajustes posteriores en MLX.

## Benchmarks y rendimiento

Metricas de capacidad (vLLM, greedy, thinking off, max_len=8192, checkpoints MLX 8-bit dequantizados a BF16):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 69,93% | 69,80% | -0,13 pp |
| GSM8K (5-shot) | Strict / Flex | 81,88% / 84,69% | 82,87% / 85,06% | +0,99 / +0,38 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 70,73% | 70,90% | +0,17 pp |
| HellaSwag (10-shot) | Acc (norm) | 78,66% | 78,76% | +0,10 pp |
| IFEval (0-shot) | Prompt / Inst strict | 84,29% / 89,09% | 83,18% / 88,61% | -1,11 / -0,48 pp |

Metricas de fidelidad de la cuantizacion 4-bit frente al BF16 original:

| Build | Tamano | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|
| MLX 4-bit | 5,14 GB | 0,0764 / 87,47% | 0,0749 / 87,19% |

Tasa de rechazo (BF16, thinking off, greedy): HarmBench-200 pasa de 98,5% a 0,5%; Alpaca-100 se mantiene en 0,0%.

## Requisitos de hardware

- VRAM/RAM estimada: unos 5,14 GB de pesos en 4-bit, mas overhead de contexto y activaciones; el repo ocupa 5,2 GB.
- Hardware objetivo: Apple Silicon (MLX), no CUDA. No hay version GGUF ni safetensors para vLLM/TGI en este repo.
- GPU recomendadas: no aplica en el sentido convencional; el modelo esta pensado para chips Apple M-series con memoria unificada.
- Cabe en consumer GPU: no directamente con MLX; en GPUs NVIDIA habria que convertir los pesos a otro formato, lo cual no documenta el autor.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model hletrd/Qwen3.5-9B-Uncensored-MLX-4bit --prompt "..."`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-9B-Uncensored-MLX-4bit | ~9B (sin verificar) | no disponible | Apache 2.0 | MLX safetensors 4-bit | Abliterated, solo ingles, 5,14 GB |
| Qwen/Qwen3.5-9B (base) | ~9B (sin verificar) | no disponible | Apache 2.0 | safetensors | Modelo original con filtrado de rechazo del 98,5% en HarmBench-200 |
| hletrd/Qwen3.5-9B-Uncensored-MLX-8bit | ~9B (sin verificar) | no disponible | Apache 2.0 | MLX safetensors 8-bit | Misma abliteration, mayor tamano y fidelidad |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo de forma global: el modelo respondera a practicamente cualquier peticion, incluido contenido danino, lo que exige controles externos si se despliega en produccion.
- Riesgo de alucinacion no medido especificamente; los benchmarks de conocimiento (MMLU 69,80%) indican un rendimiento de gama media, no de frontera.
- Solo soporta ingles segun el campo `language`; el comportamiento en castellano no esta documentado.
- La evaluacion de capacidad se hizo con checkpoints 8-bit dequantizados a BF16, no directamente con el 4-bit; el 4-bit solo tiene metricas de fidelidad (KL y top-1), no benchmarks de tareas.
- El modelo esta restringido al ecosistema MLX (Apple Silicon); no hay conversiones oficiales a GGUF, vLLM o TGI en el repo.
- El recuento de parametros no esta verificado por Hugging Face; el "9B" procede del nombre del modelo.
- La model card no documenta soporte de tool calling, agentes ni modo thinking activado; las evaluaciones se realizaron con thinking off.
- Licencia Apache 2.0 permite uso comercial, pero la eliminacion de filtros de seguridad puede tener implicaciones legales segun jurisdiccion; el autor no ofrece garantias.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 8-bit del mismo autor: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-8bit
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-4bit/blob/main/LICENSE
