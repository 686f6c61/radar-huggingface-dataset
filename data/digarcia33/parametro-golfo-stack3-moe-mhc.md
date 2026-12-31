# digarcia33/parametro-golfo-stack3-moe-mhc

## Resumen

`parametro-golfo-stack3-moe-mhc` es un modelo de lenguaje causal (causal-lm) entrenado desde cero por el usuario `digarcia33` en el marco del proyecto CervantesLabs / Parámetro golfo, en su etapa Minigolfo. Se trata de un modelo de arquitectura MoE (mixture of experts) con atención multicabezal (mhc, por las siglas que aparecen en el identificador del modelo) y 189.461.648 parámetros totales, desarrollado específicamente para las lenguas peninsulares del Estado español: castellano (es), catalán (ca), gallego (gl) y euskera (eu).

El modelo se publica como una serie de cinco checkpoints intermedios (`ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100`) que permiten trazar la evolución del entrenamiento. Se entrenó sobre 979 millones de tokens del dataset `rubenfb23/parametro-golfo-train` y consumió un presupuesto de cómputo de 2.9371e+17 FLOPs (6ND), lo que representa el 97.90 % del presupuesto objetivo de Minigolfo (3e17 FLOPs). Su relevancia radica en que es un modelo de código abierto (licencia Apache 2.0) y entrenado desde cero, lo que lo hace útil como referencia para reproducir y evaluar el entrenamiento de modelos pequeños multilingües con arquitectura MoE en hardware de consumo (una sola NVIDIA GeForce RTX 5090, 3.132 GPU-h).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con Mixture of Experts (MoE) y atención multicabezal (mhc) |
| Parametros totales | 189.461.648 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es (castellano), ca (catalán), gl (gallego), eu (euskera) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con auto_map personalizado de Hugging Face en cada checkpoint; requiere trust_remote_code=True) |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje autorregresivo (causal-lm) con capas MoE (mixture of experts) y atención multicabezal, implementada mediante código personalizado incluido en el campo `auto_map` de cada checkpoint de Hugging Face, por lo que su carga exige `trust_remote_code=True`. El identificador del modelo (`stack3-moe-mhc`) indica una variante "stack3" con MoE y mhc; los detalles concretos de número de expertos, dimensión de embeddings, número de capas y función de activación no están disponibles en la información proporcionada.

El entrenamiento se realizó desde cero sobre 979.000.000 tokens del dataset `rubenfb23/parametro-golfo-train` (revisión `afaac338583a34e7437504a26f2bfb12f7424285`), con semilla 101 y una única NVIDIA GeForce RTX 5090, consumiendo 3.132 GPU-hora y 2.9371e+17 FLOPs (6ND), es decir, el 97.90 % del presupuesto computacional de la etapa Minigolfo (3e17 FLOPs). No se proporcionan datos sobre composición del dataset, uso de RLHF, DPO u otras técnicas de alineamiento, ni sobre innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autorregresiva en cuatro lenguas peninsulares (es, ca, gl, eu).
- Modelado de lenguaje causal: cálculo de probabilidades y perplejidad sobre texto en los idiomas soportados.
- Evaluación directa mediante la métrica BPB (bits por byte) en conjuntos held-out oficiales de Parámetro golfo (v1.2).
- No consta soporte de tool calling, function calling, modo thinking, visión, audio ni razonamiento multi-paso; al ser un modelo de 189M de parámetros entrenado solo como LM base, estas capacidades no están documentadas.
- No consta instrucción seguida (chat/instrucción), dado que solo se describe entrenamiento de LM con objetivo de modelado de lenguaje.

## Casos de uso

- Investigación sobre arquitecturas MoE de pequeño tamaño: permite reproducir y comparar el efecto de las capas MoE frente a transformers densos en un presupuesto de 3e17 FLOPs, usando los cinco checkpoints intermedios (`ck_010` a `ck_100`).
- Evaluación de modelado de lenguaje en lenguas peninsulares: utilizable como línea base para medir BPB en castellano, catalán, gallego y euskera con el protocolo oficial de Parámetro golfo v1.2.
- Continuación de preentrenamiento: los checkpoints permiten reanudar el entrenamiento o hacer fine-tuning posterior en dominios concretos (jurídico, administrativo, técnico) en las cuatro lenguas soportadas.
- Experimentación con cuantización y despliegue: con 189M de parámetros y ~3.8 GB de repo, sirve para probar conversiones a GGUF/safetensors y medir la degradación de la perplejidad en cuantizaciones de baja precisión.
- Generación de texto y completado de secuencias en aplicaciones de baja latencia en CPU o GPU de consumo: al ser un modelo pequeño, encaja en prototipos de autocompletado o generación auxiliar en catalán, gallego o euskera sin depender de APIs externas.
- Investigación de atención multicabezal (mhc): el checkpoint permite inspeccionar y comparar patrones de atención y comportamiento de expertos con respecto a arquitecturas de referencia del proyecto Parámetro golfo.

## Benchmarks y rendimiento

El autor publica la evaluación oficial BPB en held-out v1.2 con `prefix_token_id=1` para los cinco checkpoints:

| Corte | ES | CA | GL | EU | BPB ponderado |
|---|:---:|:---:|:---:|:---:|:---:|
| ck_010 | 1.0560 | 1.1758 | 1.2340 | 1.3661 | 1.1776 |
| ck_025 | 0.9794 | 1.0820 | 1.1411 | 1.2498 | 1.0863 |
| ck_050 | 0.9368 | 1.0304 | 1.0880 | 1.1879 | 1.0360 |
| ck_075 | 0.9201 | 1.0062 | 1.0683 | 1.1574 | 1.0144 |
| ck_100 | 0.8957 | 0.9780 | 1.0387 | 1.1243 | 0.9865 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (16 bits): aproximadamente 0,4 GB de pesos (189M de parámetros × 2 bytes) más overhead de KV cache y activaciones; cabe holgadamente en cualquier GPU de consumo.
- VRAM estimada en fp32: aproximadamente 0,8 GB de pesos; también cabe en GPUs consumer.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM es suficiente; el entrenamiento se realizó en una NVIDIA GeForce RTX 5090 (3.132 GPU-h). Para inferencia son suficientes RTX 3050, RTX 4060, RTX 4090 o incluso CPU.
- Opciones de despliegue: Transformers de Hugging Face con `trust_remote_code=True` y `auto_map` personalizado; se desconoce soporte nativo en vLLM, llama.cpp, Ollama o TGI, ya que no consta conversión oficial a GGUF ni configuración publicada.
- Latencia y throughput: no disponibles; al tratarse de un modelo de ~189M de parámetros con capas MoE, se espera baja latencia en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| parametro-golfo-stack3-moe-mhc | 189.461.648 | no disponible | apache-2.0 | Hugging Face (digarcia33) |
| Otros checkpoints de Parámetro golfo (stack1, stack2, etc.) | no disponible | no disponible | no disponible | Repositorio CervantesLabs / Parámetro golfo |
| Alternativas públicas de ~100-200M parámetros para lenguas peninsulares | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de comparación con modelos equiparables en la información proporcionada; la comparación se limita a las líneas publicadas del propio proyecto Parámetro golfo.

## Limitaciones y advertencias

- Modelo de mimbre no alineado: no consta instrucción ni alineamiento (RLHF/DPO), por lo que no es adecuado como chat directamente sin fine-tuning.
- Riesgo de alucinación alto propio de un LM base entrenado con 979M de tokens; el BPB ponderado en `ck_100` es de 0,9865, todavía por encima de valores de modelos más grandes y con más datos.
- Cobertura lingüística limitada a es, ca, gl y eu; no se garantiza un rendimiento aceptable en otras lenguas.
- La carga del modelo requiere `trust_remote_code=True` y código personalizado (auto_map), lo que implica ejecutar código del autor; revisar el repositorio antes de instalar en producción.
- No se ha publicado información sobre longitud de contexto máxima, sesgos concretos ni restricciones adicionales de la licencia Apache 2.0 (que permite uso comercial con atribución y sin garantías).
- El tamaño del repo es de 3,8 GB para los cinco checkpoints, lo que indica overhead de archivos repetidos por checkpoint (`auto_map` incluido en cada uno).
- No se dispone de cuantizaciones oficiales ni resultados de despliegue en motores de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/digarcia33/parametro-golfo-stack3-moe-mhc
- Repositorio de CervantesLabs / Parámetro golfo: https://github.com/cervanteslabs/parametro-golfo
- Código/arquitectura de este modelo: https://github.com/DAG00DAG33/parametro-golfo/commit/1e946506dc1d1258193a4ae4902b3f9c6a2c7ae5
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train (revisión `afaac338583a34e7437504a26f2bfb12f7424285`)
