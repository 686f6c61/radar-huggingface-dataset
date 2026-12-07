# Cqyiii/PC-CRC-G0-4B-seed73

## Resumen

PC-CRC-G0-4B-seed73 es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3.5-4B, publicado por el usuario Cqyiii como parte del trabajo de investigacion "Decoupling Solving from Abstention: Single-Rollout Conformal Risk Control for Hard-Budget LLM Reasoning" (Chen y Li, arXiv:2611.31065). No es un modelo fundacional, sino un solver congelado (step-50) que aprende a resolver problemas bajo un presupuesto estricto de tokens, separando la fase de resolucion de la fase de decision sobre si entregar o abstenerse.

El adaptador se entrena con ExtBF-GRPO y recompensas binarias verificables: una respuesta correcta entregada obtiene 1, una incorrecta o no entregada obtiene 0. Sobre ese solver congelado, el metodo Tail-CRC aplica control de riesgo conformal: calcula la media de los mayores ⌈L/10⌉ surprisals de token en la respuesta (tail10_nll) y fija un umbral sobre familias de calibracion reservadas, de modo que la probabilidad marginal de entregar una respuesta incorrecta quede acotada.

Es relevante porque aborda un problema practico de los LLM con razonamiento de presupuesto fijo: decidir cuando abstenerse en lugar de alucinar. El repositorio contiene unicamente el adaptador (0,6 GB, 402 tensores de factores en formato PEFT frente a los 498 del export original), no los pesos completos del modelo base, que debe descargarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion lineal hibrida (base Qwen3.5-4B); adaptador LoRA sobre modulos de atencion y proyeccion |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento usa un presupuesto de 4.096 tokens con cierre en el token 2.048 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el export original bajo `original/` conserva los factores exactos de inferencia |
| Rango y alpha LoRA | 32 / 32 (los 24 grupos QKV de atencion lineal tienen rango y alpha efectivos de 96) |
| Modelo base | Qwen/Qwen3.5-4B (revision 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a) |
| Libreria | peft (compatible con Transformers, PyTorch, safetensors) |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un transformer decoder-only con atencion lineal en parte de sus capas (24 grupos QKV con rango y alpha efectivos de 96). El modelo base ata los embeddings de entrada y salida; cargar el adaptador directamente anade un delta separado en la proyeccion de salida, por lo que para fusionar en pesos independientes hay que desatar primero la cabeza de salida y mantener intactos los embeddings de entrada.

El entrenamiento usa ExtBF-GRPO con recompensa binaria y forzado externo de presupuesto: 400 familias de entrenamiento DAPO, 50 pasos de optimizador, 16 prompts y 8 rollouts por prompt, learning rate 1e-5, rango y alpha 32, y un presupuesto de 4.096 tokens con cierre en el token 2.048. El solver se congela tras el entrenamiento y el filtro de calibracion (Tail-CRC) se ajusta por separado sobre familias de calibracion reservadas usando una unica rollout completada. El paper promedia las semillas 41 y 73 dentro de cada familia; este adaptador concreto es una sola semilla y no codifica el filtro de calibracion ni el estimando agrupado.

## Capacidades

- Razonamiento matematico bajo presupuesto estricto de tokens: el solver esta entrenado para resolver problemas con un limite duro de generacion y cierre forzado.
- Generacion de respuestas verificables: el entrenamiento usa recompensas binarias sobre respuestas correctas o incorrectas.
- Decision de abtencion: combinado con el codigo de Tail-CRC, permite decidir si entregar una respuesta completada o abstenerse en funcion de un umbral de riesgo conformal.
- Calculo de tail10_nll: la puntuacion de calibracion se obtiene promediando los mayores ⌈L/10⌉ surprisals de token en el span de respuesta de longitud L.
- Capacidades del modelo base (Qwen3.5-4B): no detalladas en la informacion proporcionada; el adaptador no documenta tool calling, agentes ni vision de forma especifica.
- Multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico con presupuesto controlado: el solver resuelve problemas con un limite duro de tokens (4.096 con cierre en 2.048), adecuado para pipelines donde el coste por consulta debe estar acotado.
- Sistemas de abtencion calibrada: integrado con el codigo de Tail-CRC, permite fijar un umbral de tail10_nll para limitar la probabilidad marginal de entregar una respuesta incorrecta, util en entornos donde un error es costoso.
- Evaluacion de investigacion en control de riesgo conformal: sirve como solver congelado para reproducir los experimentos del paper y comparar umbrales entre familias de problemas.
- Despliegue con vLLM y PEFT: el repositorio documenta rutas fijadas para vLLM y HF PEFT, incluida la fusion QKV del 4B y la cabeza de salida separada, lo que permite servir el adaptador en produccion.
- Verificacion de integridad de adaptadores: el repositorio incluye SHA256SUMS.txt y verification.json para comprobar los dos layouts (PEFT y export original) antes de desplegar.
- Transferencia entre dominios con perdida de cobertura observable: el paper reporta la perdida de cobertura al transferir umbrales entre dominios, lo que permite usar el adaptador para estudiar el coste de reutilizar umbrales calibrados en otro dominio.
- Experimentos de semillas multiples: junto con el adaptador seed 41, permite reproducir el promedio de semillas dentro de familia que usa el analisis del paper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona comparaciones historicas de box-score y white-box, overruns de riesgo DAPO para el 8B y perdida de cobertura observada en transferencia, pero no incluye cifras numericas de MMLU, HumanEval, GSM8K ni similares. El unico dato numerico de rendimiento es el MAE de log-probabilidad de token crudo de 0,00787374 medido en la comprobacion historica del modelo fusionado en A100 sobre 32 tokens DEV.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 0,6 GB y requiere cargar el modelo base Qwen3.5-4B completo.
- GPU recomendadas: la model card menciona un entorno historico A100 con PyTorch 2.8.0+cu128, Transformers 5.8.1 y PEFT 0.19.1; no se detallan otras GPU.
- GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: vLLM y HF PEFT (rutas fijadas documentadas en el repositorio); llama.cpp, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PC-CRC-G0-4B-seed73 | Adaptador LoRA sobre 4B | No disponible | Apache-2.0 | Hugging Face (adaptador) |
| PC-CRC-G0-4B-seed41 | Adaptador LoRA sobre 4B | No disponible | Apache-2.0 | Hugging Face (adaptador) |
| PC-CRC-G0-8B-seed41 | Adaptador LoRA sobre 8B | No disponible | Apache-2.0 | Hugging Face (adaptador) |
| PC-CRC-G0-8B-seed73 | Adaptador LoRA sobre 8B | No disponible | Apache-2.0 | Hugging Face (adaptador) |

Las alternativas directas son las otras tres variantes del mismo trabajo (semilla 41 y modelo base 8B). No se dispone de datos de rendimiento comparativo entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar Qwen/Qwen3.5-4B por separado y cargar el adaptador con PEFT; no incluye pesos completos.
- Una sola semilla: este adaptador no codifica el filtro de calibracion ni el estimando agrupado del paper; los resultados del paper promedian las semillas 41 y 73.
- Umbrales dependientes del dominio: los umbrales de Tail-CRC dependen del dominio y del presupuesto de despliegue; la transferencia entre dominios conlleva perdida de cobertura observada.
- Carga directa con delta de salida: el 4B ata embeddings de entrada y salida, por lo que cargar el adaptador directamente anade un delta separado en la proyeccion de salida; fusionar requiere desatar la cabeza primero.
- Verificacion limitada a serializacion y proyeccion: la verificacion publica comprueba serializacion y proyeccion, no generaciones end-to-end; estas pueden variar con el renderer y el backend de inferencia.
- Riesgo de alucinacion: el adaptador esta disenado precisamente para mitigarlo mediante abtencion calibrada, pero la proteccion depende del umbral y de la calibracion correcta.
- Sesgos e idiomas: no disponibles en la informacion proporcionada.
- Uso comercial: la licencia Apache-2.0 lo permite tanto para el adaptador como para el modelo base, pero conviene revisar los terminos del paper y del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Cqyiii/PC-CRC-G0-4B-seed73
- Paper arXiv: https://arxiv.org/abs/2611.31065
- Paper PDF: https://arxiv.org/pdf/2611.31065
- Codigo de reproduccion Tail-CRC: https://github.com/Cqyiiii/tail-crc
- Guia de adaptadores: https://github.com/Cqyiiii/tail-crc/blob/main/ADAPTERS.md
- Dataset numerico: https://huggingface.co/datasets/Cqyiii/tail-crc-observations
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Variante seed 41 (4B): https://huggingface.co/Cqyiii/PC-CRC-G0-4B-seed41
- Variante seed 41 (8B): https://huggingface.co/Cqyiii/PC-CRC-G0-8B-seed41
- Variante seed 73 (8B): https://huggingface.co/Cqyiii/PC-CRC-G0-8B-seed73
