# Cqyiii/PC-CRC-G0-4B-seed41

## Resumen

PC-CRC-G0-4B-seed41 es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3.5-4B, publicado por el autor Cqyiii como parte del trabajo de investigación "Decoupling Solving from Abstention: Single-Rollout Conformal Risk Control for Hard-Budget LLM Reasoning" (Chen y Li, arXiv:2611.31065). No se trata de un modelo completo, sino de un solver congelado (paso 50) que constituye una de las dos semillas (seed 41) utilizadas en los experimentos de Solve-then-Calibrate. Su propósito es resolver problemas de razonamiento matemático bajo un presupuesto de tokens estricto, con recompensas binarias verificables.

El enfoque metodológico separa el aprendizaje de la resolución del problema de la decisión de abstenerse o enviar una respuesta. El solver se entrena con ExtBF-GRPO y recompensas binarias; una vez congelados sus pesos, el método Tail-CRC aplica un control de riesgo conformal sobre una única rollout completada, promediando los mayores surprisales de tokens (tail10_nll) en el span de respuesta y ajustando un umbral sobre familias de calibración reservadas. El objetivo es controlar la probabilidad marginal de enviar una respuesta incorrecta.

El adaptador tiene un tamaño de repositorio de 0,6 GB y se distribuye bajo licencia Apache-2.0. Es relevante para investigadores que trabajen en razonamiento con presupuesto acotado, control de riesgo conformal y mecanismos de abstención calibrada en modelos de lenguaje. No incorpora el filtro de calibración ni el estimando agrupado del paper: es únicamente uno de los solvers congelados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-4B; atencion lineal en 24 grupos QKV |
| Parametros totales | No disponible (adaptador LoRA; el base Qwen3.5-4B tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (presupuesto de entrenamiento de 4.096 tokens con cierre en el token 2.048) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT), con representacion original en `original/` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un transformer con atención lineal en 24 grupos QKV cuyo rango efectivo y alpha son 96. El base ata sus embeddings de entrada y salida; la carga directa del adaptador añade un delta separado en la proyección de salida, por lo que para fusionar en pesos independientes hay que desatar primero la cabeza de salida manteniendo intactos los embeddings de entrada. El adaptador usa rank y alpha 32.

El entrenamiento emplea ExtBF-GRPO con recompensas binarias verificables y forzado de presupuesto externo: una respuesta correcta enviada obtiene 1, mientras que una respuesta incorrecta o la no presentación obtienen 0. Se usaron 400 familias de entrenamiento DAPO, 50 pasos de optimizador, 16 prompts y 8 rollouts por prompt, con learning rate 1e-5 y un presupuesto de 4.096 tokens con cierre en el token 2.048. El paper promedia las semillas 41 y 73 dentro de cada familia; este adaptador de semilla única no codifica el filtro de calibración. El export original contiene 498 tensores de factores y el layout PEFT 402. Los adaptadores fueron entrenados con Tinker.

## Capacidades

- Resolución de problemas de razonamiento matemático bajo presupuesto de tokens estricto (hard-budget reasoning).
- Generación de respuestas con recompensa binaria verificable (correcto/incorrecto).
- Mecanismo de abstención calibrada mediante Tail-CRC (requiere código complementario y umbral ajustado sobre datos de calibración).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el diseño es de una única rollout completada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: etiquetas think no mencionadas; el modelo base es de tipo image-text-to-text según el código de carga (`AutoModelForImageTextToText`), aunque las capacidades de visión no se detallan.

## Casos de uso

- Investigación en control de riesgo conformal: el adaptador sirve como solver congelado para reproducir los experimentos de Tail-CRC, aplicando el código complementario para ajustar el umbral de envío sobre familias de calibración reservadas.
- Razonamiento matemático con presupuesto acotado: adecuado para escenarios donde el coste computacional por consulta está limitado a un número fijo de tokens (4.096 con cierre en 2.048).
- Estudio de abstención calibrada: permite analizar la probabilidad marginal de enviar una respuesta incorrecta y comparar con las líneas base históricas de box-score y white-box.
- Reproducción de resultados del paper: junto con el dataset numérico de observaciones y el código de reproducción, permite replicar las comparaciones entre semillas 41 y 73.
- Evaluación de portabilidad de adaptadores PEFT: el repositorio incluye verificación de factores, mapeos de proyección y checksums SHA-256, útil para validar pipelines de serialización.
- Investigación sobre entrenamiento con RL y recompensas verificables: sirve como referencia de un solver entrenado con ExtBF-GRPO y DAPO para estudiar dinámicas de aprendizaje bajo presupuesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta medidas de paridad de portabilidad: un MAE de log-probabilidad de token bruto de 0,00299518 para el modelo fusionado en A100 y de 0,0033021 para la carga directa PEFT, ambas sobre 32 tokens DEV. No se proporcionan cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador pesa 0,6 GB y requiere cargar el base Qwen3.5-4B completo.
- GPU recomendadas: el entorno histórico de portabilidad usó A100; no se detallan otras GPU.
- Cabe en consumer GPU: no confirmado en la información disponible; dependerá del base de 4B y del backend.
- Opciones de despliegue: PEFT con Transformers (versión con soporte para Qwen3.5), vLLM (rutas fijadas documentadas en el código), PyTorch 2.8.0+cu128, Transformers 5.8.1 y PEFT 0.19.1 en el entorno histórico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PC-CRC-G0-4B-seed41 | Adaptador LoRA sobre 4B | No disponible (presupuesto 4.096) | No disponible | Apache-2.0 | Hugging Face |
| PC-CRC-G0-4B-seed73 | Adaptador LoRA sobre 4B | No disponible | No disponible | Apache-2.0 | Hugging Face |
| PC-CRC-G0-8B-seed41 | Adaptador LoRA sobre 8B | No disponible | No disponible | Apache-2.0 | Hugging Face |
| PC-CRC-G0-8B-seed73 | Adaptador LoRA sobre 8B | No disponible | No disponible | Apache-2.0 | Hugging Face |

Las alternativas comparables son las otras variantes del mismo trabajo (semilla 73 y base 8B), todas publicadas por el mismo autor. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el base Qwen/Qwen3.5-4B y la revisión fijada (851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a).
- No incorpora el filtro de calibración ni el estimando agrupado del paper; el umbral de envío debe ajustarse con el código complementario y depende del dominio y del presupuesto de despliegue.
- Los umbrales son dependientes del dominio y del presupuesto, por lo que no son transferibles sin recalibración.
- El paper reporta excesos de riesgo DAPO para el modelo de 8B y pérdida de cobertura observada en transferencia; estos caveats aplican al marco, no solo a este adaptador.
- Riesgo de alucinación: no cuantificado en la información disponible, aunque el diseño de abstención calibrada busca mitigar el envío de respuestas incorrectas.
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma y contexto: no disponibles.
- La verificación pública es de serialización y proyección; las generaciones end-to-end frescas pueden variar según el renderer y el backend de inferencia.
- Para fusionar en pesos independientes hay que desatar la cabeza de salida; hacerlo mal puede alterar el comportamiento.
- Uso comercial permitido por Apache-2.0, pero el modelo está orientado a investigación y no se documentan garantías de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Cqyiii/PC-CRC-G0-4B-seed41
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Paper arXiv: https://arxiv.org/abs/2611.31065
- Paper PDF: https://arxiv.org/pdf/2611.31065
- Código de reproducción Tail-CRC: https://github.com/Cqyiiii/tail-crc
- Guía de adaptadores: https://github.com/Cqyiiii/tail-crc/blob/main/ADAPTERS.md
- Dataset numérico: https://huggingface.co/datasets/Cqyiii/tail-crc-observations
- Variante seed 73 (4B): https://huggingface.co/Cqyiii/PC-CRC-G0-4B-seed73
- Variante seed 41 (8B): https://huggingface.co/Cqyiii/PC-CRC-G0-8B-seed41
- Variante seed 73 (8B): https://huggingface.co/Cqyiii/PC-CRC-G0-8B-seed73
