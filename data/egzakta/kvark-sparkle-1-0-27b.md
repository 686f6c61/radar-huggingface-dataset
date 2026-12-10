# Egzakta/Kvark-Sparkle-1.0-27B

## Resumen

Kvark-Sparkle-1.0-27B es un ajuste fino (finetune) del modelo Qwen3.8-27B desarrollado por Egzakta, orientado a razonamiento eficiente. Su propuesta central es reducir de forma drastica el numero de tokens de razonamiento necesarios para alcanzar una precision practicamente identica a la del modelo base: segun el autor, responde en aproximadamente la mitad del tiempo que Qwen3.8-27B manteniendo la misma exactitud en benchmarks como GPQA Diamond, AIME, LiveCodeBench, IFEval y MMLU-Pro.

El modelo conserva la arquitectura del base sin cambios: 27.800 millones de parametros en BF16, 64 capas (48 de atencion lineal y 16 de atencion completa), un contexto nativo de 262.144 tokens y un encoder de vision de 27 capas, por lo que mantiene la capacidad image-text-to-text. Ademas incorpora una cabeza MTP (multi-token prediction) heredada del modelo base, utilizada para decodificacion especulativa.

Es relevante para desarrolladores que despliegan modelos de razonamiento en produccion, ya que el coste dominante en ese escenario son los tokens generados en la fase de pensamiento. Reducir entre un 60 % y un 62 % los tokens de razonamiento medianos en tareas como GPQA o AIME se traduce directamente en menor latencia y menor coste por consulta. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.8-27B sin cambios: 64 capas (48 de atencion lineal, 16 de atencion completa) |
| Parametros totales | 27.356.728.560 (~27,8B) en BF16 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; evaluado hasta 64k |
| Tipos de cuantizacion | BF16, FP8 (para vLLM), GGUF desde Q8_0 hasta IQ4_XS (para llama.cpp) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 y FP8), GGUF |

Otros datos tecnicos declarados: atencion completa con 24 cabezas de consulta, 4 cabezas clave-valor y dimension de cabeza 256; tamano oculto 5.120; vocabulario de 248.320 tokens; cache KV de 64 KiB por token en BF16 y 32 KiB en FP8, almacenada solo en las 16 capas de atencion completa; cabeza MTP de 1 capa para decodificacion especulativa; encoder de vision de 27 capas.

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B y mantiene su arquitectura intacta, lo que incluye el diseno hibrido de atencion (48 capas con atencion lineal y 16 con atencion completa), la cabeza MTP para decodificacion especulativa y el encoder de vision. Esta continuidad arquitectonica permite reutilizar todo el ecosistema de despliegue del modelo base (vLLM, llama.cpp) sin adaptaciones.

El ajuste fino se realizo sobre una mezcla de datasets publicos orientados a razonamiento, matematicas, instrucciones y codigo: DeepMath-103K (zwhe99), IF_multi_constraints_upto5 (allenai), SuperGPQA (m-a-p) y LiveCodeBench code_generation_lite. La model card no detalla el numero total de tokens de entrenamiento, la composicion exacta de la mezcla ni si se aplicaron fases de RLHF o DPO; esa informacion no esta disponible. La innovacion declarada es el propio objetivo del entrenamiento: preservar la precision del base reduciendo la longitud de las cadenas de razonamiento, lo que se traduce en menores tiempos de respuesta.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (thinking mode), activable o desactivable.
- Razonamiento eficiente: cadenas de pensamiento mas cortas que el modelo base con precision comparable.
- Codigo: generacion y resolucion de problemas de programacion, evaluado en LiveCodeBench.
- Matematicas: resolucion de problemas de competicion (AIME 2025 y 2026).
- Vision: pipeline image-text-to-text con encoder de vision de 27 capas (capacidad heredada del base).
- Seguimiento de instrucciones estricto, evaluado con IFEval a nivel de prompt.
- Decodificacion especulativa mediante la cabeza MTP incluida en los pesos.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Razonamiento cientifico asistido: el modelo obtiene 89,3 en GPQA Diamond con una mediana de 3.122 tokens de razonamiento, lo que permite integrarlo en herramientas de apoyo a investigacion donde la latencia importa y las consultas son de dominio experto.
- Tutoria y resolucion de problemas matematicos: con 93,3 en AIME y una reduccion del 62 % en tokens de razonamiento frente al base, es adecuado para plataformas interactivas de resolucion de problemas donde el usuario espera respuesta en segundos.
- Generacion de codigo en produccion: 82,7 pass@1 en LiveCodeBench con una mediana de 6.664 tokens de razonamiento (frente a 19.950 del base) lo hace viable en asistentes de IDE y pipelines de revision de codigo donde el coste por generacion es critico.
- Procesamiento de documentos con imagen y texto: al conservar el encoder de vision y el pipeline image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados.
- Agentes con ventanas de contexto largas: el contexto nativo de 262.144 tokens y una cache KV reducida (64 KiB por token en BF16, solo en 16 capas) permiten mantener conversaciones o sesiones de agente extensas con menor presion de memoria.
- Despliegue en infraestructura modesta: las variantes GGUF (15,3 a 29,0 GB) y FP8 (29 GB) permiten servir el modelo en una sola GPU de 24-48 GB o en configuraciones consumer con cuantizacion agresiva, manteniendo el modo de razonamiento.
- Atencion al cliente tecnica: el buen resultado en IFEval (91,3) y el contexto largo permiten gestionar conversaciones multi-turno con instrucciones de formato estrictas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). Ambos modelos ejecutados con pesos FP8, thinking on, limite de 64k tokens, temperatura 1.0, top_p 0.95 y top_k 20.

| Benchmark | Sparkle (precision) | Qwen3.8-27B (precision) | Diferencia | Tokens razonamiento Sparkle | Tokens razonamiento Qwen | Reduccion |
|---|---|---|---|---|---|---|
| GPQA Diamond (198 items x 5 seeds) | 89,3 | 89,4 | -0,1 | 3.122 | 7.854 | -60 % |
| AIME 2025 y 2026 (60 problemas x 5 seeds) | 93,3 | 94,0 | -0,7 | 5.502 | 14.318 | -62 % |
| LiveCodeBench (pass@1, subconjunto de 50 problemas recientes, 3 seeds) | 82,7 | 77,3 | +5,4 | 6.664 | 19.950 | -67 % |
| IFEval (strict accuracy a nivel de prompt) | 91,3 | 92,4 | -1,1 | 470 | 714 | -34 % |
| MMLU-Pro (subconjunto de 980 items) | 83,3 | 84,0 | -0,7 | 429 | 727 | -41 % |

Tiempo mediano hasta la respuesta declarado en la model card: 13,7 s para Sparkle frente a 28,1 s para Qwen3.8-27B. No se han publicado resultados de benchmarks adicionales fuera de los anteriores en la informacion disponible.

## Requisitos de hardware

- VRAM en BF16: aproximadamente 52 GB de pesos, mas cache KV (64 KiB por token en BF16); requiere una GPU de 80 GB (A100, H100) para contexto largo.
- VRAM en FP8: aproximadamente 29 GB de pesos; encaja en una A100 40 GB, L40S 48 GB o RTX 6000 Ada con margen para cache KV.
- GGUF: de 15,3 GB (IQ4_XS) a 29,0 GB (Q8_0); la variante IQ4_XS permite ejecucion en GPUs consumer de 24 GB (RTX 4090, RTX 3090) con contexto limitado.
- GPU recomendadas: H100 o A100 80 GB para BF16 con contexto completo; A100 40 GB o L40S para FP8; RTX 4090/3090 para GGUF cuantizado.
- Despliegue: vLLM con la variante FP8, llama.cpp con los GGUF (que incluyen la cabeza MTP para decodificacion especulativa), y transformers como libreria base.
- Latencia y throughput: el autor declara un tiempo mediano de respuesta de 13,7 s frente a 28,1 s del base en las condiciones de evaluacion descritas; no se han publicado cifras de throughput (tokens/s) en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA Diamond | LiveCodeBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kvark-Sparkle-1.0-27B | 27,8B denso | 262.144 | 89,3 | 82,7 | Apache 2.0 | Hugging Face (BF16, FP8, GGUF) |
| Qwen3.8-27B (base) | 27,8B denso | 262.144 | 89,4 | 77,3 | no disponible en la informacion proporcionada | Hugging Face |
| Alternativas de ~27B con razonamiento | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con el modelo base es la mas informativa: Sparkle mantiene la precision en GPQA y AIME (diferencias dentro del intervalo de confianza) y mejora en LiveCodeBench (+5,4 puntos), a cambio de una ligera perdida en IFEval y MMLU-Pro, con una reduccion de tokens de razonamiento de entre el 34 % y el 67 %. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Resultados no verificados: todos los benchmarks proceden del model-index del autor con `verified: false`; no hay evaluacion independiente.
- Idiomas: solo se declara soporte de ingles; el rendimiento en castellano no esta caracterizado.
- Perdida de precision: el modelo es ligeramente inferior al base en IFEval (-1,1), MMLU-Pro (-0,7) y AIME (-0,7); en tareas que exigen maxima exactitud puede ser preferible el base.
- Riesgo de alucinacion: inherente a los modelos de razonamiento; la reduccion de tokens de pensamiento puede aumentar el riesgo en problemas que requieren cadenas largas, aunque el autor reporta una tasa de truncamiento en el limite de 64k tokens (9 de 34 en GPQA) que conviene monitorizar.
- Regla de parada personalizada: la version 1.0 emplea una regla de parada de prompt personalizada, segun la nota del autor sobre la version 1.5; esto puede complicar la integracion con plantillas de chat estandar.
- Capacidades de vision y tool calling: aunque el pipeline es image-text-to-text, no se detalla el rendimiento en tareas visuales ni se confirma soporte de function calling.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B, no detalladas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Egzakta/Kvark-Sparkle-1.0-27B
- Variante FP8 para vLLM: https://huggingface.co/Egzakta/Kvark-Sparkle-1.0-27B-FP8
- Variante GGUF para llama.cpp: https://huggingface.co/Egzakta/Kvark-Sparkle-1.0-27B-GGUF
- Version posterior 1.5: https://huggingface.co/Egzakta/Kvark-Sparkle-1.5-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset DeepMath-103K: https://huggingface.co/datasets/zwhe99/DeepMath-103K
- Dataset IF_multi_constraints_upto5: https://huggingface.co/datasets/allenai/IF_multi_constraints_upto5
- Dataset SuperGPQA: https://huggingface.co/datasets/m-a-p/SuperGPQA
- Dataset LiveCodeBench code_generation_lite: https://huggingface.co/datasets/livecodebench/code_generation_lite
