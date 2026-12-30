# maxhuangmax/Qwen4-35B-A3B-ApexRL-GGUF

## Resumen

Qwen4-35B-A3B-ApexRL-GGUF es la distribucion cuantizada en formato GGUF del modelo Qwen4-35B-A3B-ApexRL (release 1228), un modelo multimodal de tipo Mixture-of-Experts (MoE) publicado por maxhuangmax sobre la base Qwen4-35B-A3B. El modelo original se ha ajustado mediante un pipeline de SFT seguido de reinforcement learning con verificacion de ejecucion (RLVR), orientado a razonamiento matematico de nivel olimpiada, ciencia de posgrado y generacion de codigo Python ejecutable. Su nombre indica 35B de parametros totales con 3B activos por token, aunque los metadatos del Hub registran 56.376.690.560 parametros en los pesos completos.

La relevancia del release radica en que empaqueta el modelo en una suite de siete niveles de cuantizacion Dynamic 2.0 con imatrix, manteniendo en Q8_0 las capas criticas (atencion, Gated DeltaNet/SSM, expertos compartidos, embeddings y cabeza de salida). El resultado es que incluso las variantes de 2 a 3 bits (35-42 GB en disco) conservan puntuaciones altas en AIME 2025 y GPQA-Diamond y alcanzan entre 181,6 y 185,8 tokens/s en una unica GPU NVIDIA RTX PRO 6000 Blackwell de 96 GB, lo que permite ejecutar el modelo en hardware de consumo o de gama profesional aislado.

El repositorio incluye ademas un `mmproj` en BF16 sin perdida de 0,90 GB para la parte de vision, y forma parte de un ecosistema de cinco repositorios bajo licencia Apache 2.0 que cubre pesos BF16 y FP8, el conjunto de evaluacion ApexRL-Eval-Bench (42 tareas ejecutables) y un dataset de self-play verificado por ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con Gated DeltaNet (SSM) y atencion; multimodal image-text-to-text |
| Parametros totales | 56.376.690.560 segun metadatos del Hub (el nombre comercial indica 35B) |
| Parametros activos | 3B (segun la nomenclatura A3B del modelo; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en 7 niveles: Q8_0, UD-Q4_K_XL, UD-Q3_K_XL, UD-Q2_K_XL, UD-IQ2_XXS y el resto de la suite Dynamic 2.0 imatrix; BF16 y FP8 blockwise [128,128] en los repos hermanos |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con `mmproj` BF16 de 0,90 GB para vision); BF16 y FP8 en repos hermanos |
| Tamano del repositorio | 322,2 GB |
| Precision de capas criticas | Atencion, Gated DeltaNet (ssm), expertos compartidos, embeddings y cabeza de salida fijados en Q8_0 |

## Arquitectura y entrenamiento

La model card describe un modelo MoE con componentes hibridos de atencion y Gated DeltaNet (etiquetado como `ssm` en la cuantizacion), lo que combina mecanismos de atencion clasicos con capas de estado recurrente. La parte multimodal se sirve mediante un proyector `mmproj` en BF16 sin perdida de 0,90 GB. El pipeline de entrenamiento consta de una etapa de SFT (Stage-1) seguida de reinforcement learning con recompensas verificadas por ejecucion (RLVR) y trayectorias de self-play generadas con pesos abiertos.

Un dato tecnico destacable es el compromiso explicito del ajuste: la etapa de SFT acorto la longitud de razonamiento entre un 17 % y un 43 % de tokens. Esto mejoro el codigo Python de backend (90 % frente a 80 % en la base) y el cumplimiento de restricciones bilingues estrictas (50 % frente a 33,3 %), pero degradó LiveCodeBench v6 en BF16 (48,75 % frente a 62,50 % de la base). El propio autor identifica la recuperacion de busqueda algoritmica profunda tipo ICPC como prioridad para el siguiente release.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento matematico de nivel olimpiada: AIME 2025 con cons@4 del 96,7 % en BF16.
- Razonamiento cientifico de posgrado: GPQA-Diamond con 84,34 % en BF16.
- Generacion de codigo Python ejecutable, verificado con unit tests.
- Capacidad multimodal de entrada imagen-texto a texto (pipeline `image-text-to-text`).
- Modos de esfuerzo de razonamiento configurables: `reasoning_effort` con valores `none`, `low`, `high` y `xhigh`; la model card menciona etiquetas think, no reproducidas aqui.
- Cumplimiento de restricciones estrictas en prompts bilingues (+16,7 % frente a la base).
- Compatibilidad con endpoints y uso conversacional (tag `endpoints_compatible`, `conversational`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico asistido: el modelo obtiene 96,7 % en AIME 2025 con cons@4 en BF16, por lo que es adecuado para tutoria y resolucion de problemas de competicion donde se requiere justificacion paso a paso, con la variante `UD-Q4_K_XL` disponible para equipos de 96 GB.
- Revision cientifica y respuesta a preguntas de posgrado: el 84,34 % en GPQA-Diamond permite usar el modelo como asistente interno para consultas de fisica, quimica y biologia avanzadas en ingles y chino, con cuantizaciones de 2-3 bits como alternativa si la VRAM es limitada.
- Automatizacion de backend Python: el ajuste con self-play verificado por ejecucion eleva la tasa de pruebas unitarias ejecutables al 90 % en benchmark interno, util para generar codigo de servidor con tests ejecutables en pipelines de CI.
- Atencion al cliente bilingue: al soportar ingles y chino y cumplir mejor las restricciones estrictas de formato bilingue (50 % frente a 33,3 %), es adecuado para sistemas de soporte con plantillas estrictas de respuesta.
- Procesamiento multimodal de documentos: al estar marcado como `image-text-to-text` con un `mmproj` BF16 de 0,90 GB, se puede desplegar para extraer informacion de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Despliegue en entornos con GPU unica: la variante `UD-IQ2_XXS` ocupa 35,42 GB en disco y rinde 181,6 tokens/s en una RTX PRO 6000, lo que permite servir el modelo en una unica GPU profesional sin clúster.
- Investigacion sobre RLVR y sintesis de datos: el ecosistema publica el framework ApexRL, el arnes de 42 tareas y el dataset de trayectorias de self-play Apache 2.0, reutilizables para reproducir el pipeline o entrenar variantes propias.

## Benchmarks y rendimiento

Datos medidos en una NVIDIA RTX PRO 6000 Blackwell (96 GB). `AIME 2025` y `GPQA-Diamond` se evaluaron con `reasoning_effort="xhigh"`.

| Modelo / build | Runtime | Disco | Velocidad | AIME 2025 (30Q) | GPQA-Diamond | ApexRL-Eval-Bench (42Q) | LiveCodeBench v6 | Media 4 suites |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B Base oficial (FP8) | vLLM 0.36.0 | 60,16 GB | 158,0 tok/s | 88,33 % (avg@4, cons@4 93,3 %) | 85,86 % (170/198) | 74,15 % | 62,50 % (50/80) | 77,71 % |
| ApexRL-1228 BF16 | vLLM 0.36.0 | 69,10 GB | 159,0 tok/s | 88,33 % (avg@4, cons@4 96,7 %) | 84,34 % (167/198) | 80,83 % | 48,75 % (39/80) | 75,56 % |
| ApexRL-1228 FP8 oficial | vLLM 0.36.0 | 60,16 GB | 158,3 tok/s | 85,00 % (avg@2, cons@2 86,7 %) | 82,00 % (82/100) | 80,83 % | 48,33 % (29/60) | 74,04 % |
| ApexRL-1228 UD-Q4_K_XL | llama.cpp | 46,21 GB | 185,8 tok/s | 76,67 % (avg@2, cons@2 86,7 %) | 81,67 % (49/60) | 74,15 % | 57,50 % (23/40) | 72,50 % |
| ApexRL-1228 UD-Q3_K_XL | llama.cpp | 41,80 GB | 184,2 tok/s | 85,00 % (avg@2, cons@2 83,3 %) | 86,67 % (52/60) | 74,15 % | 52,50 % (21/40) | 74,58 % |
| ApexRL-1228 UD-Q2_K_XL | llama.cpp | 38,17 GB | 183,8 tok/s | 83,33 % (avg@2, cons@2 86,7 %) | 83,33 % (50/60) | 78,75 % | 52,50 % (21/40) | 74,48 % |
| ApexRL-1228 UD-IQ2_XXS | llama.cpp | 35,42 GB | 181,6 tok/s | 83,33 % (avg@2, cons@2 86,7 %) | 81,67 % (49/60) | 78,33 % | 55,00 % (22/40) | 74,58 % |

Nota de comparabilidad: las filas GGUF `UD-*` se evaluaron sobre los 40 problemas mas recientes de `test6.jsonl` con `llama-server --jinja`, la base y BF16 sobre 80 problemas y la FP8 sobre 60, por lo que las cifras de LiveCodeBench v6 no son directamente homogeneas. El autor declara una perdida del 0 % en ApexRL-Eval-Bench entre BF16 y FP8 oficial.

## Requisitos de hardware

- VRAM estimada: las cuantizaciones GGUF van de 35,42 GB (`UD-IQ2_XXS`) a 46,21 GB (`UD-Q4_K_XL`); los pesos FP8 ocupan 60,16 GB y BF16 69,10 GB. A estos tamanos hay que anadir la cache KV, no cuantificada en los datos disponibles.
- GPU empleada en las mediciones: 1x NVIDIA RTX PRO 6000 Blackwell de 96 GB, con 181,6 a 185,8 tokens/s en llama.cpp y 158 a 159 tokens/s en vLLM 0.36.0.
- En consumer GPU: la model card afirma que `UD-Q2_K_XL` y `UD-IQ2_XXS` "corren comodamente en GPU unicas de 24 GB"; sin embargo, los tamanos en disco declarados (38,17 y 35,42 GB) superan esa cifra, por lo que el uso en 24 GB exigiria descarga parcial a RAM o un build adicional no documentado.
- Opciones de despliegue: llama.cpp y `llama-server --jinja` para los GGUF; vLLM 0.36.0 para las variantes BF16 y FP8. No se documentan builds de Ollama, TGI ni otros servers.
- Modelo de vision: requiere cargar el `mmproj` BF16 de 0,90 GB junto con los pesos.
- Latencia: no disponible; solo se publican cifras de throughput.

## Comparativa con modelos similares

La model card menciona como alternativas de la misma generacion a `DeepSeek-V4.1-Flash-1214` (748B), `GLM-5.4` (Loop Transformer) y `MiniMax-M4` (2,74T totales, 66B activos), pero no aporta datos de parametros activos, contexto, benchmarks ni licencias de esos modelos. La comparativa con modelos equivalentes queda por tanto limitada a lo siguiente:

| Modelo | Parametros | Contexto | Prestaciones publicas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ApexRL (1228) | 56,38B totales, 3B activos segun nombre | no disponible | AIME 2025 96,7 % cons@4 (BF16); GPQA-Diamond 84,34 % | Apache 2.0 | Hugging Face (BF16, FP8, GGUF) |
| Qwen4-35B-A3B Base oficial | no disponible | no disponible | AIME 2025 93,3 % cons@4; GPQA-Diamond 85,86 % | no disponible | FP8 en vLLM 0.36.0 |
| DeepSeek-V4.1-Flash-1214 | 748B | no disponible | no disponible | no disponible | solo mencionado en la model card |
| GLM-5.4 | no disponible | no disponible | no disponible | no disponible | solo mencionado en la model card |
| MiniMax-M4 | 2,74T totales, 66B activos | no disponible | no disponible | no disponible | solo mencionado en la model card |

## Limitaciones y advertencias

- Regresion en programacion competitiva: LiveCodeBench v6 cae a 48,75 % en BF16 frente al 62,50 % de la base oficial FP8, con muestras de evaluacion no homogeneas entre filas.
- Degradacion por cuantizacion: AIME 2025 baja a 76,67 % en `UD-Q4_K_XL` frente al 88,33 % del BF16, aunque GPQA-Diamond se mantiene entre 81 % y 87 % en todos los niveles.
- Longitud de contexto no documentada: no hay dato de ventana maxima, relevante para casos de uso con documentos largos.
- Cobertura idiomatica limitada oficialmente a ingles y chino; no hay evaluacion publicada en castellano ni en otros idiomas.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de calibracion, tasa de alucinacion ni resistencias a jailbreaks.
- Sesgos: no se aporta ninguna analisis de sesgos demograficos, culturales o de seguridad, pese a que el pipeline incluye multimodalidad.
- Licencia Apache 2.0 permite uso comercial y modificacion, pero no se declara informacion sobre los datos de entrenamiento de la etapa base ni sobre derechos de terceros en el dataset de self-play.
- Builds y cifras heterogeneas: la evaluacion de las filas GGUF sobre 40 problemas frente a 80 en la base impide comparaciones directas de LiveCodeBench.
- La etiqueta de parametros del nombre (35B) no coincide con el recuento del Hub (56,38B); conviene verificar antes de dimensionar infraestructura.
- Requisito de `llama-server` con plantilla Jinja (`--jinja`) para reproducir los resultados publicados de los GGUF.

## Enlaces

- Repositorio GGUF: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-GGUF
- Modelo base: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL
- Variante FP8: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-FP8
- Framework y benchmark ApexRL-Eval-Bench: https://huggingface.co/datasets/maxhuangmax/ApexRL-Eval-Bench
- Dataset de self-play: https://huggingface.co/datasets/maxhuangmax/ApexRL-Open-SelfPlay-1228
