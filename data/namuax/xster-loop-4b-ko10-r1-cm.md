# namuax/Xster-Loop-4B-ko10-R1-cm

## Resumen

Xster-Loop-4B-ko10-R1-cm es un modelo de lenguaje de 4.022 millones de parametros desarrollado por namuax como **control experimental** de otro modelo de la misma familia, Xster-Loop-4B-ko10. Se construye mediante un *retrofit* sobre Qwen/Qwen3-4B-Base: se sustituye un bloque contiguo de capas decodificadoras centrales (capas 9 a 26, 18 capas en total) por un unico bloque compartido que puede ejecutarse `r` veces, y se anaden conexiones hiper-multi-flujo (mHC) en la frontera del bucle. La diferencia clave con el modelo principal es que este se entrena siempre con `r=1`, consumiendo el mismo presupuesto de FLOPs que el modelo con bucle completo (184.742 pasos, 48,4B tokens).

El modelo esta pensado exclusivamente para investigacion comparativa: permite aislar el efecto del mecanismo de profundidad recurrente frente a un entrenamiento con la misma arquitectura y mezcla de datos pero sin bucle efectivo. Los datos de entrenamiento son FineWeb-Edu (90 %) y FineWeb-2 en coreano (10 %), con lo que el modelo cubre ingles y coreano. Se distribuye bajo licencia Apache-2.0, en BF16 (parametros mHC en FP32), con pesos en safetensors y codigo personalizado (`trust_remote_code=True`) para el bloque de bucle.

Al ser un modelo base sin ajuste por instrucciones ni alineamiento de seguridad, su utilidad practica es limitada fuera de entornos de evaluacion, y su contexto maximo es de solo 2.048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador con bloque de bucle compartido (looped transformer, recurrent depth) y mHC (multi-stream hyper-connections) |
| Parametros totales | 4.022.468.120 (4,02B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; parametros mHC en FP32) |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 8,0 GB), con codigo personalizado en `modeling_loop_qwen3.py` |

## Arquitectura y entrenamiento

Xster-Loop reemplaza un bloque contiguo de capas decodificadoras intermedias (capas 9 a 26, 18 capas) por un unico bloque compartido que se ejecuta `r` veces. En la frontera del bucle se introducen mHC (multi-stream hyper-connections): el estado oculto se copia en 4 flujos, cada pasada lee una mezcla ponderada de flujos y escribe su incremento a traves de una matriz de mezcla normalizada con Sinkhorn. Con `r=1` y los valores iniciales de mHC, el bloque es exactamente el modelo original, por lo que el entrenamiento parte de los pesos preentrenados de Qwen3-4B-Base (retrofit, no entrenamiento desde cero). Los parametros mHC (`res`, `pre`, `post`) se mantienen en FP32 y el resto de pesos en BF16. Cada pasada del bucle utiliza sus propias ranuras de cache KV.

El entrenamiento se realizo con 48,4B tokens (FineWeb-Edu 100BT al 90 % y FineWeb-2 en coreano al 10 %), en 184.742 pasos equivalentes a 114.441 × 1,614 (la ratio de FLOPs de entrenamiento del curriculum del modelo con bucle), siempre con `r=1`. Se uso el optimizador AdamW con learning rate 3e-5 (1e-2 para los parametros mHC), 500 pasos de warm-up y precision mixta BF16 con FSDP2 sobre 8 GPU NVIDIA B300. Los primeros 30,1B tokens son identicos a los del modelo con bucle (misma semilla).

## Capacidades

- Generacion de texto autoregresiva en ingles y coreano.
- Razonamiento y conocimiento general evaluado en tareas de opcion multiple (ARC, PIQA, HellaSwag, WinoGrande, MMLU) y coreano (KMMLU, HAE-RAE).
- Resolucion de problemas matematicos basicos (GSM8K con exact match estricto).
- Ejecucion configurable del bloque de bucle mediante `set_loops(r)`; el valor recomendado para este modelo es `r=1`.
- Inferencia con y sin cache KV (generacion greedy identica en ambos modos, segun el autor).
- No dispone de tool calling, function calling, modo thinking, vision, audio ni capacidades de agente, al ser un modelo base.
- No tiene ajuste por instrucciones ni alineamiento de seguridad.

## Casos de uso

- **Control experimental en investigacion sobre profundidad recurrente**: comparar este modelo (`r=1`, mismo presupuesto de FLOPs) con Xster-Loop-4B-ko10 (`r=4`) para medir el efecto aislado del bucle en tareas como copia multi-paso, donde el autor reporta que este control supera al modelo con bucle en 7-8 puntos.
- **Ablacion de arquitectura en laboratorio**: servir como linea base para estudiar el impacto de mHC y del bloque compartido frente a Qwen3-4B-Base sin modificar la mezcla de datos.
- **Evaluacion de modelos base en ingles y coreano**: ejecutar suites lm-evaluation-harness (ARC, PIQA, HellaSwag, WinoGrande, MMLU, GSM8K, KMMLU, HAE-RAE) con prompts y shots por defecto para obtener metricas comparables.
- **Estudio de eficiencia de contexto y cache KV**: aprovechar que cada pasada del bucle usa ranuras de cache KV propias para analizar el comportamiento de la cache en `r=1` frente a `r>1`.
- **Investigacion sobre mezclas bilingues**: analizar el efecto de un 10 % de datos en coreano sobre el rendimiento en KMMLU y HAE-RAE frente al modelo base.
- **Prototipado de decodificacion greedy reproducible**: validar que la generacion con y sin cache KV produce tokens identicos, util para pruebas de regresion en pipelines de inferencia.

## Benchmarks y rendimiento

Resultados medidos con lm-evaluation-harness (prompts y shots por defecto, batch 32, longitud maxima 4096, BF16, conjuntos de test completos). Metricas: acc_norm para ARC, PIQA, HellaSwag y HAE-RAE; acc para WinoGrande, MMLU y KMMLU; exact match estricto para GSM8K. EN avg = media de las 7 primeras tareas; KO avg = media de KMMLU y HAE-RAE.

| Modelo | r | arc_easy | arc_challenge | piqa | winogrande | hellaswag | mmlu | gsm8k | kmmlu | haerae | EN avg | KO avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Xster-Loop-4B-ko10-R1-cm (este modelo) | 1 | 79,7 | 55,7 | 78,7 | 66,5 | 73,3 | 64,9 | 63,2 | 41,8 | 60,1 | 68,9 | 51,0 |
| Qwen3-4B-Base | 1 | 76,1 | 51,6 | 77,7 | 70,6 | 73,7 | 71,2 | 74,1 | 50,0 | 58,9 | 70,7 | 54,4 |
| Xster-Loop-4B-ko10 (con bucle) | 4 | 79,8 | 57,2 | 79,0 | 68,5 | 74,0 | 67,8 | 75,7 | 44,3 | 65,4 | 71,7 | 54,8 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 8-9 GB para pesos (4,02B parametros a 2 bytes) mas overhead de cache KV y activaciones; el repo ocupa 8,0 GB.
- GPU recomendadas: el entrenamiento se realizo sobre 8 GPU NVIDIA B300 con FSDP2; para inferencia bastan GPU con 12-16 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas (por ejemplo RTX 3060 12GB, RTX 4070, RTX 4090) en BF16; con cuantizacion a 8 bits o 4 bits cabria en tarjetas de 8 GB, aunque no se publican pesos cuantizados.
- Opciones de despliegue: transformers con `trust_remote_code=True` (probado con transformers 5.25) y `dtype=torch.bfloat16`; no se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EN avg | KO avg | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xster-Loop-4B-ko10-R1-cm | 4,02B | 2.048 | 68,9 | 51,0 | Apache-2.0 | Hugging Face |
| Qwen3-4B-Base | 4,02B | no disponible en la informacion | 70,7 | 54,4 | Apache-2.0 | Hugging Face |
| Xster-Loop-4B-ko10 (con bucle, r=4) | 4,02B | no disponible en la informacion | 71,7 | 54,8 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo destinado exclusivamente a comparaciones de investigacion; el autor recomienda usar siempre `r=1`.
- En la tarea de copia multi-paso (copy-chain) puntua 7-8 puntos por encima del modelo con bucle en `r=4`, lo que indica que el bucle no aporta ventaja en todas las tareas.
- Contexto limitado a 2.048 tokens, insuficiente para tareas de contexto largo.
- Es un modelo base (preentrenado) sin ajuste por instrucciones ni alineamiento de seguridad; no debe desplegarse en produccion orientada a usuarios sin post-entrenamiento.
- Riesgo de alucinacion y sesgos propios de un modelo base entrenado principalmente con FineWeb-Edu y un 10 % de datos en coreano.
- Requiere `trust_remote_code=True` para cargar el bloque de bucle definido en `modeling_loop_qwen3.py`; conviene auditar ese codigo antes de ejecutarlo, aunque el autor afirma que es PyTorch puro sin acceso a red ni a ficheros.
- Licencia Apache-2.0 heredada del modelo base; permite uso comercial, pero el proposito declarado es investigacion.
- Cero descargas y cero likes en el momento de la consulta, sin senales de adopcion ni mantenimiento comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/namuax/Xster-Loop-4B-ko10-R1-cm
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Modelo con bucle (referencia de la comparativa): no se proporciona URL directa en la informacion disponible
