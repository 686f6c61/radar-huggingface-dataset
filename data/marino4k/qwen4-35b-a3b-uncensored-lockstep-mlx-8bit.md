# Marino4k/Qwen4-35B-A3B-Uncensored-Lockstep-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-Lockstep-MLX-8bit es un ajuste fino mediante LoRA de capas superiores sobre el modelo mlx-community/Qwen4-35B-A3B-Uncensored-v2-MLX-8bit, publicado por el usuario Marino4k. Se trata de una variante cuantizada a 8 bits en formato MLX, pensada para ejecutarse en Apple Silicon mediante las librerias MLX y oMLX. El modelo base es un transformer de tipo MoE (Mixture of Experts) de la familia Qwen4, con 35B parametros totales y 3B activos por token, y una variante "uncensored" derivada de la version oficial.

El objetivo del ajuste, denominado Lockstep, es doble: mejorar la fidelidad al texto literal de las instrucciones (fechas, rutas, cadenas exactas) y reducir el consumo innecesario de tokens de razonamiento, manteniendo intacto el drafter de decodificacion especulativa MTP (Multi-Token Prediction) para no degradar la velocidad de inferencia. Es relevante para desarrolladores que despliegan modelos en Mac con memoria unificada y necesitan salidas verbatim fiables sin renunciar al rendimiento del decodificador especulativo.

El ajuste modifica unicamente 1,67 millones de parametros en las 8 capas superiores (32 a 39) mediante una fusion de dos shards, y el archivo mtp.safetensors queda intacto bit a bit. El repositorio ocupa 61,6 GB y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con MTP para decodificacion especulativa |
| Parametros totales | 35B (35.000 millones, segun el nombre del modelo) |
| Parametros activos | 3B (A3B, segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), incluye mtp.safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 35B parametros totales y 3B activos por token. Sobre esa base se aplica un ajuste LoRA "quirurgico" en las 8 capas superiores (32 a 39), que modifica solo 1,67 millones de parametros mediante una fusion de dos shards. El drafter MTP (mtp.safetensors, correspondiente al upstream Lightning MTP del 7 de diciembre) se mantiene bit-exacto sin tocar, lo que preserva la tasa de aceptacion del borrador y la velocidad de decodificacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo base o en el ajuste. La innovacion tecnica destacable es la combinacion de un LoRA de bajo rango en capas superiores con la preservacion intacta del mecanismo de decodificacion especulativa MTP, junto con plantillas de chat parcheadas para compatibilidad de clientes (alias de reasoning_effort y resolucion de conflictos entre enable_thinking y reasoning_effort).

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo thinking configurable mediante reasoning_effort (valores high, medium, low, off/none, con alias como minimal).
- Fidelidad verbatim mejorada: preserva cadenas exactas como fechas, rutas y literales, incluso dentro de JSON escapado.
- Tool calling / function calling nativo con salida JSON en etiquetas tool_call.
- Razonamiento multi-paso y agentes, con soporte de conversaciones multi-turno.
- Decodificacion especulativa mediante MTP (Lightning MTP), con alta tasa de aceptacion del borrador.
- Capacidades matematicas (suite Hard Math) y de seguimiento de instrucciones (IFEval).
- Modo sin censura (uncensored) heredado del modelo base.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Generacion de codigo en produccion: el modelo soporta tool calling nativo y decodificacion especulativa MTP, lo que permite integrarlo en pipelines de CI/CD o asistentes de codigo con latencias bajas (175,4 tok/s en una ejecucion de 1.024 tokens segun la validacion del autor).
- Edicion literal de documentos y plantillas: la mejora en fidelidad verbatim (95% con effort=off frente al 80% del base) lo hace adecuado para tareas donde fechas, rutas o cadenas exactas no deben reescribirse silenciosamente.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con tool calling para consultas estructuradas (por ejemplo, get_weather con JSON limpio), aunque el contexto maximo no esta documentado.
- Agentes autonomos en local: el soporte de razonamiento multi-paso y reasoning_effort configurable permite controlar el equilibrio entre profundidad de razonamiento y consumo de tokens en flujos de agentes.
- Asistente de desarrollo en Apple Silicon: al ejecutarse con MLX/oMLX en Mac con memoria unificada, sirve como asistente local sin depender de la nube, con opciones de ahorro de memoria (SSD N-gram Offload) para equipos de 64 GB.
- Procesamiento de JSON y salidas estructuradas: la validacion del autor confirma preservacion exacta de cadenas dentro de JSON escapado estricto, util para extraccion de datos y generacion de respuestas estructuradas.
- Razonamiento matematico asistido: mantiene paridad con el base en la suite Hard Math (94% con effort=off y 96% auditado con effort=high), adecuado para tutoria o resolucion de problemas paso a paso.

## Benchmarks y rendimiento

Resultados publicados por el autor comparando el modelo base (mlx-community/Qwen4-35B-A3B-Uncensored-v2-MLX-8bit) con Lockstep bajo prompts y evaluacion identicos:

| Suite | Base | Lockstep | Delta / Notas |
|---|---|---|---|
| Verbatim Fidelity (effort=off) | 80,0% | 95,0% | +15,0 pts |
| Verbatim Fidelity (effort=high) | 45,0% | 70,0% | +25,0 pts |
| IFEval-100 Strict (effort=off) | 71,0% | 76,0% | +5,0 pts |
| IFEval-100 Strict (effort=high) | 76,0% | 80,0% | +4,0 pts (-35% tokens think medianos, -25% truncamientos) |
| IQ Suite (effort=off) | 100,0% | 100,0% | Paridad |
| IQ Suite (effort=high) | 93,3% | 93,3% | Paridad (-32% tokens think medianos) |
| Hard Math (effort=off) | 94,0% | 88,0% raw / 94,0% auditado | Paridad con el base |
| Hard Math (effort=high) | 94,0% | 92,0% raw / 96,0% auditado | Paridad con el base |

Nota del autor sobre Hard Math: las puntuaciones raw con regex (88,0% off / 92,0% high) reflejan artefactos de extraccion de respuestas en LaTeX, no regresiones de razonamiento; la auditoria manual confirmo paridad completa.

Validacion en vivo con oMLX 0.8.6rc2 sobre Apple Silicon (M5 Max, 128 GB de memoria unificada):

| Comprobacion | Resultado | Telemetria |
|---|---|---|
| Alias de plantilla y conflictos | 4/4 HTTP 200 | medium->high, minimal->low, none->off (0 think), enable_thinking=True + off -> off |
| Fidelidad verbatim en 2 turnos (effort=none, temp=0.0) | 2/2 exactos | Preserva 2026/12/09 :: [ALPHA_09] -> "keep_exact" en raw y en JSON escapado |
| Tool calling en vivo (effort=high) | Pass | JSON nativo en etiquetas tool_call: get_weather({"city": "Seattle"}) |
| Decodificacion Lightning MTP (1.024 tokens de codigo) | 175,4 tok/s | 85,4% de aceptacion del borrador (637/746, 2,73 tok/ciclo) |
| Prueba de chat con prompt de 4,8k (effort=xhigh, temp=1.0) | 145 tok/s | 2.385 tok/s de prefill, 0,41 s de TTFT |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint completo ocupa aproximadamente 57,4 GiB; con SSD N-gram Offload activado, los pesos residentes bajan a aproximadamente 37 GiB (la tabla PLE/N-gram de unos 20,5 GB se descarga a SSD).
- GPU recomendadas: Apple Silicon con memoria unificada. El autor valida sobre M5 Max con 128 GB. No se documentan requisitos para GPU NVIDIA.
- Encaje en consumer GPU: no aplica directamente, ya que el modelo esta en formato MLX para Apple Silicon. Segun el autor:
  - Mac de 128 GB o mas: SSD N-gram Offload OFF (recomendado) para maximo rendimiento.
  - Mac de 96 GB: OFF para un solo modelo, ON para contexto largo.
  - Mac de 64 GB: ON obligatorio (pesos residentes de unos 37 GiB dentro del limite de unos 48 GB de GPU de macOS; aproximadamente 5% menos de velocidad de decodificacion).
  - Mac de 48 GB o menos: no recomendado (37 GiB residentes superan el limite de unos 36 GB de GPU de macOS y no queda margen para la cache KV).
- Opciones de despliegue: MLX / mlx-lm y oMLX (servidor compatible con OpenAI por HTTP). El autor indica activar Trust Remote Code para tokenization_qwen4.py y encoding_qwen4.py, y Lightning MTP para usar el drafter mtp.safetensors.
- Latencia y throughput: 175,4 tok/s en decodificacion con MTP (1.024 tokens de codigo, 85,4% de aceptacion del borrador); 145 tok/s con prompt de 4,8k, 2.385 tok/s de prefill y 0,41 s de TTFT en M5 Max de 128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Lockstep-MLX-8bit | 35B totales / 3B activos | no disponible | Verbatim 95% (off) / 70% (high); IFEval 76% / 80% | Apache 2.0 | Hugging Face (MLX) |
| mlx-community/Qwen4-35B-A3B-Uncensored-v2-MLX-8bit (base) | 35B totales / 3B activos | no disponible | Verbatim 80% (off) / 45% (high); IFEval 71% / 76% | Apache 2.0 | Hugging Face (MLX) |
| Qwen4-35B-A3B (familia oficial) | 35B totales / 3B activos | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni especificaciones de contexto para la version oficial de Qwen4-35B-A3B en la informacion proporcionada, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el modelo es una variante uncensored, lo que implica menor filtrado de contenido sensible.
- Riesgo de alucinacion: no se cuantifica en la informacion disponible; el autor advierte que a temperaturas altas (temp=1.0, effort=xhigh) los priors profundos de Qwen4 pueden aflorar ocasionalmente en ediciones literales delicadas (por ejemplo, formateo de fechas con barra a guion). A temp=0.0 o con reasoning_effort="none" la adherencia verbatim es sustancialmente mas estricta.
- Limitaciones de contexto o idioma: el modelo esta etiquetado solo en ingles (en); la longitud de contexto no esta documentada. El autor advierte que un presence_penalty demasiado alto puede provocar mezcla de idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; no se indican restricciones adicionales en la informacion disponible.
- Caveats para produccion: requiere Apple Silicon y el stack MLX/oMLX; Trust Remote Code debe estar activado para los scripts de tokenizacion; en Mac de 48 GB o menos no se recomienda su despliegue; el SSD N-gram Offload reduce aproximadamente un 5% la velocidad de decodificacion en equipos de 64 GB; el modelo no esta validado en GPU NVIDIA.
- El recuento de parametros (35B/3B) proviene del nombre del modelo y no ha sido verificado, segun la propia ficha de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Marino4k/Qwen4-35B-A3B-Uncensored-Lockstep-MLX-8bit
- Modelo base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-Uncensored-v2-MLX-8bit
- Libreria MLX: https://github.com/ml-explore/mlx
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
