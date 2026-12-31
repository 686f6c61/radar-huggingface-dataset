# LT-services/Zenko-mini-250m

## Resumen

Zenko mini 250M es un modelo de lenguaje conversacional bilingue (frances e ingles) desarrollado por LT Services, entrenado desde cero en una unica GPU RTX 3060 de 12 GB. Se trata de la version conversacional (instruction-tuned) del modelo base Zenko mini 250M Base, con 249.631.232 parametros en una arquitectura densa de tipo transformer con atencion con QK-norm y SwiGLU.

El modelo resuelve la necesidad de contar con un asistente pequeno y ligero que siga el formato de conversacion, responda en el idioma de la pregunta y produzca ocasionalmente un breve razonamiento previo. Su relevancia reside en su bajo coste de entrenamiento e inferencia (8.000 millones de tokens de pre-entrenamiento mas 2.000 millones de la fase de instruccion) y en su licencia Apache 2.0, que permite uso comercial y modificacion sin restricciones.

Con 4.096 tokens de contexto y un vocabulario de 98.304 tokens, el modelo esta disenado como un asistente de juguete (toy assistant) para investigacion, prototipado y experimentacion con modelos pequenos, no como un sistema fiable para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 22 capas, hidden size 768, atencion con QK-norm, SwiGLU (clase Qwen3_5ForCausalLM) |
| Parametros totales | 249.631.232 (249,6 M) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens para conversaciones |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no detalla cuantizaciones publicadas) |
| Idiomas soportados | Frances (fr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Zenko mini 250M es un transformer denso de 22 capas con hidden size de 768, atencion con QK-norm, activacion SwiGLU y un vocabulario BPE de 98.304 tokens para frances e ingles. Se carga directamente con la clase `Qwen3_5ForCausalLM` disponible en `transformers` (requiere transformers >= 5.2) sin necesidad de `trust_remote_code`.

El entrenamiento se desarrollo en tres fases. First, pre-entrenamiento de 8.000 millones de tokens sobre 61 datasets abiertos (40 % ingles, 27 % frances, 13 % codigo, 9 % matematicas, 7 % sintetico, 4 % otros idiomas) usando Muon + AdamW con un esquema warmup-stable-decay. Despues, la fase de instruccion anadio 2.000 millones de tokens adicionales, integrando en la fase de decay 254.224 ejemplo de conversacion (dos tercios en frances, un tercio en ingles) provenientes de `kurakurai/luth-sft` (~155.000 ejemplos franceses), unos 11.000 dialogos franceses generados con LLM y unos 87.000 dialogos en ingles generados con LLM; solo los turnos del asistente computan en la perdida. Finalmente, un fine-tune de renombrado de 400 pasos sobre un 30 % de muestra de esas conversaciones, con el nombre nuevo y 1.128 ejemplos de identidad.

Una innovacion destacable es la incorporacion de etiquetas `think` en el formato de chat: aproximadamente el 40 % de las respuestas comienzan con un breve razonamiento entre `<reflexion>` y `</reflexion>`, y la generacion se detiene en `<|fin_tour|>`. El formato completo es `<|debut|><|systeme|>...<|fin_tour|><|utilisateur|>...<|fin_tour|><|assistant|><reflexion>...</reflexion>respuesta<|fin_tour|>`.

## Capacidades

- Generacion de texto en frances e ingles, con respuesta en el mismo idioma de la pregunta.
- Seguimiento del formato de chat con turnos de sistema, usuario y asistente.
- Razonamiento breve ocasional (etiquetas think) en aproximadamente el 40 % de las respuestas.
- Conocimiento general basico y respuestas a preguntas practicas sencillas.
- Aritmetica y preguntas trampa basicas (aunque poco fiables).
- Identificacion del propio modelo y su creador cuando se le pide.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision, audio y otras modalidades: no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales: el modelo puede mantener conversaciones multi-turno de hasta 4.096 tokens para validar plantillas de chat y pipelines de inferencia antes de migrar a modelos mayores.
- Investigacion academica sobre modelos pequenos: con 249,6 M de parametros y entrenamiento reproducible en una RTX 3060, sirve de referencia para estudiar tecnicas de alineacion, Muon vs AdamW o el efecto de fases de instruccion cortas.
- Experimentos de destilacion y cuantizacion: su tamano permite cuantizar y desplegar en hardware modesto, siendo util como banco de pruebas para tecnicas de compresion.
- Generacion de texto en entornos con recursos limitados: asistente offline en portatiles o dispositivos embebidos con GPU integrada para tareas triviales de reescritura o resumen corto.
- Evaluacion de plantillas de chat y etiquetas think: permite estudiar el comportamiento de modelos que intercalan razonamiento y respuesta sin coste computacional elevado.
- Docencia sobre entrenamiento de LLM: su composicion detallada (fases, datasets, hiperparametros y curva de perdida que baja de 2,72 a 1,49 en las respuestas del asistente) lo convierte en un caso practico didactico.

## Benchmarks y rendimiento

El autor publica resultados de precision zero-shot (%) con `acc_norm` de lm-evaluation-harness sobre 8 benchmarks, pero no se incluyen los valores numericos en la informacion proporcionada (solo una imagen `benchmarks.svg` sin datos textuales). La unica cifra disponible es la perdida sobre respuestas del asistente en 600 conversaciones reservadas, que pasa de 2,72 (modelo base) a 1,49. Las comparaciones cualitativas indican que con 8-10 B tokens de entrenamiento el modelo supera a Pythia-160M (300 B tokens) en los 8 benchmarks y a GPT-2 en 7 de 8, y adelanta a SmolLM2-135M (2 T tokens) en los 3 benchmarks franceses pero queda por detras en ingles; los modelos entrenados con billones de tokens (SmolLM2, LFM2.5, Qwen2.5 con 18 T) siguen claramente por delante.

| Benchmark | Zenko mini 250M | Comparativa textual |
|---|---|---|
| 8 benchmarks (acc_norm) | valores no disponibles (imagen sin datos) | Supera Pythia-160M en 8/8 y GPT-2 en 7/8 |
| 3 benchmarks franceses | valores no disponibles | Supera SmolLM2-135M; por detras de modelos con billones de tokens |
| Perdida en respuestas del asistente | 2,72 (base) -> 1,49 (instruido) | — |

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32 (4 bytes/parametro) ~1,0 GB; en FP16/BF16 ~0,5 GB; con cuantizacion a 8 bits ~0,25 GB y a 4 bits ~0,13 GB (calculado sobre 249,6 M de parametros).
- GPU recomendadas: modelos consumer como RTX 3050 (8 GB), RTX 3060 (12 GB) o superiores; tambien GPUs de mas de 16 GB como A100 y H100, aunque sobredimensionadas. El propio autor lo entreno en una RTX 3060 de 12 GB.
- Cabe en cualquier GPU consumer con al menos 1 GB de VRAM (incluso GTX 1650 o GTX 1060 en cuantizacion).
- Opciones de despliegue: `transformers` (>= 5.2) con `AutoModelForCausalLM`; el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible (no se publican pesos GGUF).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zenko mini 250M | 249,6 M | 4.096 | 8 B + 2 B tokens | Apache 2.0 | HF (transformers) |
| Pythia-160M | 160 M | 2.048 | 300 B tokens | Apache 2.0 | HF (transformers) |
| GPT-2 | 117 M-1,5 B | 1.024 | ~40 B tokens | MIT | HF (transformers) |
| SmolLM2-135M | 135 M | 8.192 | 2 T tokens | Apache 2.0 | HF (transformers) |

Segun el autor, Zenko mini 250M supera a Pythia-160M en los 8 benchmarks evaluados y a GPT-2 en 7 de 8, pero queda por detras de SmolLM2-135M en ingles y por detras de modelos entrenados con billones de tokens (SmolLM2, LFM2.5, Qwen2.5). Las cifras concretas de los benchmarks no se han publicado en la informacion disponible.

## Limitaciones y advertencias

- Los hechos son frecuentemente incorrectos y la aritmetica no es fiable, incluso cuando el razonamiento previo parece cuidadoso.
- Sin mensaje de sistema, no suele dar su nombre cuando se le pregunta; con mensaje de sistema sí lo da, pero tiende a repetirlo en respuestas no relacionadas.
- Puede repetirse en respuestas largas.
- No tiene ajuste de seguridad (safety tuning); no debe usarse para tareas importantes.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos.
- Soporte bilingue restringido a frances e ingles; el pre-entrenamiento incluye solo un 4 % de otros idiomas.
- Es un modelo de 250 M de parametros; su calidad queda muy por detras de modelos entrenados con billones de tokens, incluso de tamano similar como SmolLM2-135M en ingles.
- Licencia Apache 2.0: sin restricciones para uso comercial, pero el modelo carece de garantias de fiabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LT-services/Zenko-mini-250m
- Modelo base: https://huggingface.co/LT-services/Zenko-mini-250m-base
- Dataset de conversaciones francesas: https://huggingface.co/datasets/kurakurai/luth-sft
