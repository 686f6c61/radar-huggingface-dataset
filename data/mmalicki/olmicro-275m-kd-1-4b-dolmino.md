# mmalicki/olmicro-275m-kd-1.4b-dolmino

## Resumen

El modelo `mmalicki/olmicro-275m-kd-1.4b-dolmino` es un experimento de destilación de conocimiento (knowledge distillation) sobre la familia Olmicro de Ai2. Consiste en un estudiante de 275 millones de parámetros afinado a partir del checkpoint final de la etapa 1 de `allenai/olmicro-275m-base`, guiado por un profesor congelado de 1.400 millones de parámetros (`olmicro-1.4b`) tomado al final de la etapa 2.

El objetivo del entrenamiento era consumir 1.000 millones de tokens de predicción sobre el dataset `allenai/dolma3_dolmino_mix-100B-1025`, pero el autor lo detuvo en 201.064.448 tokens (aproximadamente 201 millones). La pérdida combina un 70 % de KL forward escalada por la temperatura al cuadrado con T=2 sobre la distribución completa del profesor y un 30 % de entropía cruzada dura, aplicada sobre documentos empaquetados con contexto de 2048 tokens.

Es relevante por su valor metodológico más que por su rendimiento final: publica curvas de perplejidad validadas, resultados de benchmarks con intervalos de confianza del 95 % y una comparación frente al estudiante inicial (etapa 1), el modelo oficial de 275M tras 100B de tokens de midtraining (etapa 2) y el profesor de 1.4B. El repo ocupa 16,5 GB y requiere `trust_remote_code=True` con una implementación Olmicro empaquetada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Olmicro (implementación custom, según el repo requiere `trust_remote_code=True`; detalles internos no disponibles) |
| Parámetros totales | 275.493.760 |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 2048 tokens (usada en la evaluación de perplejidad) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`custom_code`) |

## Arquitectura y entrenamiento

El modelo es un finetuning de destilación sobre `allenai/olmicro-275m-base`, concretamente desde el último checkpoint de la etapa 1. El profesor es un Olmicro de 1,4B congelado al final de la etapa 2. La arquitectura concreta (transformer u otra variante) no se detalla en la información disponible más allá de la referencia a la implementación Olmicro empaquetada en el repositorio.

El entrenamiento se realizó sobre documentos empaquetados del mix `allenai/dolma3_dolmino_mix-100B-1025`, con un objetivo de 1.000 millones de tokens de predicción que se interrumpió a los 201.064.448 tokens. La función de pérdida es 0,7 × KL forward escalada por T² (T=2) más 0,3 × entropía cruzada dura. La validación usa ficheros separados del mismo mix, aunque el autor advierte que el profesor puede haber visto esos ficheros. No hay un control pareado solo con entropía cruzada, y los cambios respecto a la inicialización incluyen el efecto del entrenamiento adicional.

La perplejidad de validación (sobre 192.512 tokens con contexto de 2048) evoluciona así: profesor 8,1603; checkpoint inicial 13,6463; 1.310.720 tokens 13,6224; 63.963.136 tokens 12,8597; 126.091.264 tokens 12,8252; 187.170.816 tokens 12,8247; 201.064.448 tokens 12,8332. La mejora se estanca a partir de los 126M de tokens y repunta ligeramente en el último checkpoint.

## Capacidades

- Modelo de lenguaje base de 275M de parámetros orientado a modelado de lenguaje y continuaciones de texto.
- Evaluado en tareas zero-shot de razonamiento y sentido común: OpenBookQA, ARC-Challenge, ARC-Easy, PIQA, WinoGrande y HellaSwag.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües ni idiomas soportados.
- No se documentan capacidades de visión, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- Investigación en destilación de conocimiento: reproducción del experimento con las instrucciones de `instructions.md` del repositorio para estudiar la brecha entre KL over distribución completa y entropía cruzada dura en modelos de menos de 1B.
- Línea base de ablaciones: comparar el estudiante destilado (201M de tokens, PPL 12,8332) frente al inicial (13,6463) y frente al modelo oficial de la etapa 2 en sus propias evaluaciones.
- Experimentos educativos de preentrenamiento/continued pretraining: modelo pequeño con métricas y curvas publicadas, útil para validar pipelines de entrenamiento en entornos limitados.
- Evaluación de implementaciones Olmicro custom: probar la integración de `trust_remote_code` en pipelines propios frente al código oficial.
- Generación de texto en entornos muy restringidos (tras cuantización, que no está documentada) si se acepta su calidad limitada; el modelo base de 275M está disponible bajo Apache 2.0.
- Análisis de datos de evaluación: reutilizar los ficheros de `benchmarks/README.md` para recalcular métricas con normalización de caracteres y cuantificar intervalos de confianza.

## Benchmarks y rendimiento

Resultados zero-shot (porcentajes; precisión normalizada por caracteres salvo WinoGrande, que usa precisión bruta):

| Test | N | 275M etapa 1 | KD 187M | KD 201M | 275M etapa 2 | Profesor 1.4B | Δ 201M vs etapa 1 (pp, IC 95 %) |
|---|---:|---:|---:|---:|---:|---:|---:|
| OpenBookQA | 500 | 30,40 | 30,40 | 30,60 | 31,40 | 41,00 | +0,20 [-1,84, +2,24] |
| ARC-Challenge | 1172 | 27,73 | 29,27 | 29,18 | 32,42 | 52,47 | +1,45 [-0,45, +3,35] |
| PIQA | 1838 | 67,79 | 66,87 | 66,38 | 66,81 | 75,57 | -1,41 [-2,60, -0,23] |
| ARC-Easy | 2376 | 54,92 | 57,20 | 57,28 | 61,95 | 79,04 | +2,36 [+0,85, +3,86] |
| WinoGrande | 1267 | 52,96 | 52,64 | 53,12 | 52,01 | 64,80 | +0,16 [-1,88, +2,20] |
| HellaSwag | 10042 | 42,42 | 40,44 | 40,54 | 42,29 | 66,60 | -1,88 [-2,35, -1,41] |
| Macro | - | 46,04 | 46,14 | 46,18 | 47,82 | 63,25 | +0,14 [-0,52, +0,81] |

La macro media del checkpoint KD 201M (46,18) no es estadísticamente distinguible de la etapa 1 (46,04). Mejora en ARC-Easy y ARC-Challenge, pero empeora de forma significativa en PIQA y HellaSwag. El profesor de 1.4B queda lejos (macro 63,25) y la etapa 2 oficial (47,82) también supera al checkpoint KD.

Perplejidad de validación (192.512 tokens, contexto 2048): 12,8332 en el checkpoint 201.064.448, frente a 13,6463 en la inicialización.

## Requisitos de hardware

- VRAM estimada para inferencia con pesos en fp16/bf16: aproximadamente 0,55 GB para los pesos más estados de activación y caché KV, que con 2048 tokens de contexto son modestos.
- El repositorio completo ocupa 16,5 GB (incluye múltiples checkpoints), pero un checkpoint individual del estudiante de 275M ronda los 550 MB en fp32 y 275 MB en bf16.
- Cabe con holgura en GPU de consumo: RTX 3060, RTX 4060, GTX 1660 y superiores, así como en CPU.
- Opciones de despliegue: el repo no documenta integración con vLLM, llama.cpp, Ollama o TGI; el autor indica `trust_remote_code=True` con la implementación Olmicro empaquetada, por lo que el despliegue estándar no está verificado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro zero-shot | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| olmicro-275m-kd-1.4b-dolmino (201M KD) | 275M | 2048 | 46,18 | Apache 2.0 | Hugging Face |
| olmicro-275m etapa 2 (oficial Ai2) | 275M | 2048 (usado en eval) | 47,82 | No disponible en la información | Modelo base de Ai2 |
| olmicro-1.4b (profesor) | 1.4B | 2048 (usado en eval) | 63,25 | No disponible en la información | Modelo de Ai2 |

No hay otros modelos comparables documentados en la información disponible.

## Limitaciones y advertencias

- Entrenamiento incompleto: 201.064.448 de 1.000.000.000 de tokens objetivo (20 %).
- Sin control pareado con entropía cruzada: no se puede atribuir la mejora al componente KL de forma aislada.
- La evaluación de validación usa ficheros que el profesor pudo haber visto; el autor lo advierte explícitamente.
- Empeora significativamente frente a la inicialización en PIQA (-1,41 pp) y HellaSwag (-1,88 pp), y la macro no mejora de forma significativa (+0,14 pp).
- Licencia Apache 2.0, permisiva para uso comercial; no obstante, la utilidad práctica comercial de un modelo de 275M con macro de sentimimiento común en torno a 46 es limitada.
- Requiere `trust_remote_code=True` con código custom: revisar la implementación Olmicro empaquetada antes de ejecutarla.
- No se documentan idiomas soportados, sesgos ni probabilidad de alucinación específica; como modelo base de 275M, no está alineado para instrucciones ni para uso conversacional.
- Cuantizaciones y despliegue en vLLM/llama.cpp/Ollama no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/mmalicki/olmicro-275m-kd-1.4b-dolmino
- Modelo base: https://huggingface.co/allenai/olmicro-275m-base
- Dataset: https://huggingface.co/datasets/allenai/dolma3_dolmino_mix-100B-1025
- Ficheros de referencia en el repo: `run.json`, `instructions.md`, `benchmarks/README.md` (en la raíz del repositorio de Hugging Face)
