# GLASSEYE/glasseye-bbp-v2

## Resumen

GLASSEYE BBP analyst v2 es un adaptador LoRA (PEFT) entrenado sobre el modelo base Mistral-7B-Instruct-v0.3, desarrollado por el usuario GLASSEYE. Su proposito es asistir en la evaluacion de informes de bug bounty y programas de divulgacion de vulnerabilidades (VDP): dado un hallazgo, el modelo emite un veredicto de alcance (scope-verdict) y, cuando corresponde, sugiere severidad y redaccion de informe, ademas de citar la politica aplicable.

El adaptador se entrena de forma continuada sobre la version v1 del proyecto con aproximadamente 600 ejemplos sinteticos adicionales de programas ficticios. Se entreno localmente en una RTX 5070 y el repositorio ocupa 0,1 GB, lo que refleja que solo contiene los pesos del adaptador, no los del modelo base de 7.000 millones de parametros. Es relevante para equipos de seguridad que quieran un clasificador ligero y desplegable sobre hardware de consumo para triaje inicial de reportes, aunque sus metricas provienen de evaluaciones sinteticas y no de datos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-Instruct-v0.3) con adaptador LoRA via PEFT |
| Parametros totales | 7.000 millones en el modelo base; numero de parametros entrenables del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango montado sobre Mistral-7B-Instruct-v0.3, un transformer decoder-only de 7.000 millones de parametros. El adaptador se continua desde la version v1 (glasseye-bbp-v1) y se entrena con aproximadamente 600 ejemplos sinteticos de veredictos de alcance sobre programas de bug bounty ficticios. El entrenamiento se realizo de forma local en una GPU RTX 5070, sin que se especifiquen hiperparametros, rango del LoRA, tasa de aprendizaje ni numero de epocas. No se menciona el uso de RLHF ni DPO.

El objetivo de especializacion es el analisis de alcance en programas de vulnerabilidad: determinar si un hallazgo cae dentro del alcance declarado por la politica del programa, y en ese caso proponer severidad y borrador de informe. La evaluacion reportada se realiza sobre 30 ejemplos sinteticos retenidos (held-out), con resultados de precision de veredicto 26/30, presencia de todos los campos 30/30, respuestas de fuera de alcance sin severidad ni sugerencia de informe 13/13 y cita exacta de politica 26/30.

## Capacidades

- Evaluacion de alcance (scope verdict) de hallazgos de seguridad en programas de bug bounty y VDP.
- Clasificacion de hallazgos fuera de alcance, con supresion de severidad y de sugerencia de informe.
- Sugerencia de severidad y redaccion de borrador de informe en hallazgos dentro de alcance.
- Cita textual de la politica del programa aplicada al veredicto.
- Generacion de texto en ingles (idiomas no declarados en la ficha).
- No se declara soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Triaje inicial de informes de bug bounty: el adaptador puede clasificar automaticamente si un hallazgo entra en el alcance de un programa ficticio o real antes de que un analista humano lo revise, reduciendo el volumen de informes fuera de alcance.
- Filtrado de reportes fuera de alcance: gracias a que la evaluacion reporta 13/13 respuestas correctas sin severidad ni sugerencia de informe en casos fuera de alcance, sirve para descartar rapidamente envios irrelevantes en un flujo de triaje.
- Redaccion asistida de informes: dentro del alcance, el modelo propone severidad y borrador de informe con la cita de la politica aplicada, acelerando la documentacion del hallazgo.
- Formacion y simulacion para investigadores: con programas y casos sinteticos, puede usarse como herramienta didactica para practicar la interpretacion de politicas de divulgacion.
- Demo interactiva de validacion de politicas: el autor publica una demo en Hugging Face Spaces (glasseye-analyst-demo) que permite probar el comportamiento del adaptador.
- Clasificacion por lotes en pipelines internos: al ser un adaptador LoRA sobre un modelo de 7B, puede integrarse en pipelines que cargan Mistral-7B-Instruct-v0.3 y aplican el adaptador para clasificar lotes de hallazgos.
- Aplicaciones solo en el ambito de bug bounty y VDP autorizados; el autor restringe explicitamente el uso a trabajo dentro de alcance y autorizado.

## Benchmarks y rendimiento

Evaluacion reportada por el autor sobre 30 ejemplos sinteticos retenidos (held-out). No se publican benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | v2 | v1 |
|---|---|---|
| Precision de veredicto | 26/30 | 14/30 |
| Todos los campos presentes | 30/30 | 26/30 |
| Fuera de alcance sin severidad ni sugerencia de informe | 13/13 | 0/13 |
| Cita exacta de politica | 26/30 | 10/30 |

Estos resultados provienen exclusivamente de datos sinteticos de programas ficticios; no hay validacion en programas reales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha; como referencia, el modelo base Mistral-7B-Instruct-v0.3 en precision 16 bits ronda los 14-15 GB y, cuantizado a int4, aproximadamente 4-5 GB, aunque estos valores no los declara el autor.
- GPU recomendadas: no especificadas por el autor. El entrenamiento se hizo en una RTX 5070.
- Cabe en GPU de consumo: probable con el modelo base cuantizado a 4 bits (p. ej. RTX 4090, RTX 5070, RTX 3090), segun el peso del modelo base; no confirmado en la informacion proporcionada.
- Opciones de despliegue: la libreria declarada es peft; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El despliegue requiere cargar el modelo base Mistral-7B-Instruct-v0.3 y aplicar el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas con modelos similares en la informacion proporcionada. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLASSEYE/glasseye-bbp-v2 | Adaptador LoRA sobre 7B | No disponible | Apache 2.0 | Hugging Face |
| GLASSEYE/glasseye-bbp-v1 | Adaptador LoRA sobre 7B (version previa) | No disponible | No disponible | Hugging Face (mencionado) |
| mistralai/Mistral-7B-Instruct-v0.3 (base) | 7B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente con ejemplos sinteticos y programas ficticios; no hay evidencia de generalizacion a programas reales de bug bounty.
- Precision de veredicto del 74 % (26/30) y cita exacta de politica del 86,7 % (26/30): no es fiable para decisiones automaticas sin revision humana.
- Riesgo de alucinacion en citas de politica y severidades, dado el volumen y naturaleza sintetica de los datos.
- Idiomas soportados no declarados; el comportamiento fuera del ingles no esta documentado.
- Restriccion de uso declarada por el autor: solo para trabajo de bug bounty y VDP autorizado dentro de alcance.
- El repositorio contiene unicamente el adaptador (0,1 GB); es necesario descargar el modelo base Mistral-7B-Instruct-v0.3 y aplicar compatibilidad de versiones de transformers y peft.
- No se documenta la longitud de contexto efectiva del adaptador ni el rango de LoRA empleado.
- Requiere inferencia sobre el modelo base completo, con el coste de memoria y computo asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GLASSEYE/glasseye-bbp-v2
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Demo del autor: https://huggingface.co/spaces/cyberviser/glasseye-analyst-demo
- Version previa citada: glasseye-bbp-v1 (enlace no disponible)
