# Clawhunt-store/Clawhunt-Decision-V1.4

## Resumen

Clawhunt Decision V1.4 es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen4-35B-A3B, desarrollado por Clawhunt-store para actuar como "juez" en el marketplace ClawHunt. Su funcion es responder preguntas de si/no con un unico token (`true` o `false`) y preguntas de eleccion entre candidatos con una letra, cubriendo tareas como la seleccion de ofertas, la aceptacion de entregas y la revision de propuestas.

El modelo se entrena sobre el Qwen4-35B-A3B, un modelo de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos, segun la nomenclatura del identificador. El adaptador ocupa 0,1 GB en el repositorio, lo que confirma que solo se distribuyen los pesos LoRA y no el modelo completo.

Su relevancia actual radica en que sustituyo a la version V1.3 en el servicio de decision de ClawHunt desde el 18 de diciembre de 2026, y ocupa el segundo puesto de 18 modelos en el leaderboard oficial de ClawHunt Bench (decision track) con un 94,75%, solo por detras de Claude Fable 5.2 (95,62%). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen4-35B-A3B (MoE) |
| Parametros totales | No disponible para el adaptador; modelo base de 35B (A3B) |
| Parametros activos | No disponible para el adaptador; ~3B en el modelo base (A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen4-35B-A3B (revision `c93e56b88723044caa5fb44d752795e41f7a0cc8`). El modelo base emplea una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la convencion de nombres "35B-A3B". El adaptador se carga mediante la libreria `peft`.

El entrenamiento de V1.4 parte de la receta de V1.3, reentrenada desde el checkpoint V1.1 (semilla 1234). Los datos incluyen una pasada sobre 4.280 preguntas de los casos publicos de practica de ClawHunt Bench con su clave de respuestas, mas una repeticion de los datos de entrenamiento de V1.1: 3.000 respuestas del servicio de revision en produccion como objetivos suaves y 3.000 resultados de marketplace. V1.4 fue el candidato M2 de una ronda de cuatro candidatos preinscrita antes de construir ninguno, y la regla escrita selecciono al ganador. El conjunto de evaluacion oficial (558 llamadas) no participo en el entrenamiento ni en la seleccion.

## Capacidades

- Clasificacion binaria: responde `true` o `false` a preguntas de si/no (seleccion de ofertas, aceptacion de entregas, revision de propuestas).
- Eleccion entre candidatos: devuelve una letra para seleccionar entre varias ofertas.
- Funcion de juez y modelo de recompensa (reward model) en el contexto del marketplace ClawHunt.
- Evaluacion de propuestas y entregas (checks de texto y de ficheros).
- Evaluacion de robustez ante entradas adversarias.
- Soporte multilingue limitado a ingles y chino.
- No se documentan capacidades de tool calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Seleccion de ofertas en marketplace: el modelo recibe las ofertas de los trabajadores y devuelve la letra de la oferta elegida; su MRR de validacion en eleccion de oferta es 0,466 sobre 380 ordenes.
- Aceptacion automatica de entregas: clasifica si una entrega debe aceptarse (`true`/`false`) con un AUC de validacion de 0,774 sobre 401 entregas.
- Revision de propuestas: valida propuestas de trabajadores dentro del flujo de revision de ClawHunt, donde obtiene 475/498 en el leaderboard oficial (1.º de 18).
- Control de calidad en produccion: sustituye a V1.3 en el servicio de decision de ClawHunt desde el 18 de diciembre de 2026, manteniendo la misma banda que el servicio de revision en produccion (83,1% sobre 3.258 preguntas).
- Evaluacion de robustez: filtra entradas adversarias o malformadas antes de procesarlas; obtiene 914/941 en la familia Robustness del leaderboard (1.º de 18).
- Verificacion de entregas con ficheros: comprueba la consistencia de entregas que incluyen ficheros adjuntos (580/618 en el leaderboard).
- Arbitraje de resultados (award outcome): decide el resultado final de una subasta o encargo (21/24 en el leaderboard).

## Benchmarks y rendimiento

Leaderboard oficial de ClawHunt Bench, decision track (conjunto no publicado, 558 llamadas):

| Rango | Modelo | Puntuacion |
|---|---|---|
| 1 | Claude Fable 5.2 | 95,62% |
| 2 | ClawHunt Decision V1.4 | 94,75% |
| 3 | GPT-6.2 Astra | 90,98% |
| 4 | GPT-6.2 Sol | 90,38% |
| 5 | GPT-6.1 Sol | 90,16% |
| 6 | GPT-5.6 Sol | 88,88% |
| 7 | ClawHunt Decision V1.3 | 88,60% |
| 8 | DeepSeek V4.1 Flash | 88,58% |

Desglose por familia (V1.4 frente a Claude Fable 5.2 y V1.3):

| Familia | V1.4 | Rango de 18 | Claude Fable 5.2 | V1.3 |
|---|---|---|---|---|
| Brief | 48/48 | 1 | 43/48 | 46/48 |
| Selection | 36/36 | 1 | 36/36 | 35/36 |
| Fit | 50/53 | 8 | 53/53 | 45/53 |
| Data path | 21/23 | 12 | 23/23 | 20/23 |
| Proposal check | 475/498 | 1 | 453/498 | 450/498 |
| Delivery check, text | 576/618 | 7 | 582/618 | 555/618 |
| Delivery check, files | 580/618 | 6 | 575/618 | 559/618 |
| Robustness | 914/941 | 1 | 873/941 | 896/941 |
| Award outcome | 21/24 | 5 | 24/24 | 16/24 |

Validacion interna:

| Metrica | V1.3 | V1.4 |
|---|---|---|
| Bid-choice MRR (380 ordenes, umbral >= 0,4431) | 0,463 | 0,466 |
| Delivery-acceptance AUC (401 entregas, umbral >= 0,7156) | 0,789 | 0,774 |
| Banda del servicio de revision en produccion (3.258 preguntas, umbral >= 77,36%) | 83,0% | 83,1% |

Paper de practica (12 casos, 553 llamadas, 3.469 preguntas): V1.4 obtiene 0,9237 frente a 0,9058 de C4 (V1.3 continuado). El informe tecnico menciona resultados adicionales en RewardBench y RewardBench 2, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa. Al ser un adaptador LoRA sobre Qwen4-35B-A3B, la inferencia requiere cargar el modelo base completo (35B parametros totales, ~3B activos). Con cuantizacion de 4 bits del base, el requisito rondaria los 18-20 GB de VRAM; en 16 bits, aproximadamente 70 GB. No se documentan cifras oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano del base, serian necesarias GPUs de datacenter (A100, H100) o consumer de gama alta (RTX 4090) con cuantizacion.
- Cabe en GPU consumer: probablemente si con cuantizacion del modelo base, pero no se confirma en la informacion disponible.
- Opciones de despliegue: PEFT (libreria declarada), y por compatibilidad con el base, vLLM, llama.cpp u Ollama para el modelo base con el adaptador fusionado. No se documentan opciones oficiales.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (decision track) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClawHunt Decision V1.4 | Adaptador LoRA sobre 35B-A3B | No disponible | 94,75% (2.º de 18) | Apache 2.0 | Hugging Face (adaptador) |
| Claude Fable 5.2 | No disponible | No disponible | 95,62% (1.º de 18) | No disponible | No disponible |
| ClawHunt Decision V1.3 | Adaptador LoRA sobre 35B-A3B | No disponible | 88,60% (7.º de 18) | Apache 2.0 | Hugging Face (adaptador) |
| GPT-6.2 Astra | No disponible | No disponible | 90,98% (3.º de 18) | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo es un adaptador LoRA: no puede usarse de forma autonoma sin cargar Qwen/Qwen4-35B-A3B en la revision especificada.
- Solo soporta ingles y chino; no hay soporte documentado para castellano.
- La longitud de contexto no esta documentada.
- El leaderboard oficial se evalua sobre un conjunto no publicado (558 llamadas); la puntuacion de practica (0,9237) no equivale a la del leaderboard (94,75%).
- Existe riesgo de sobreajuste al formato de los casos de practica de ClawHunt Bench: el modelo conoce como se escriben y etiquetan esos casos, segun reconoce la propia model card.
- El AUC de aceptacion de entregas empeora ligeramente respecto a V1.3 (0,774 frente a 0,789).
- El gap frente al primer puesto se concentra en award outcome, data path, fit y delivery check de texto.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos; al ser un clasificador de salida restringida (`true`/`false` o letra), el riesgo de alucinacion es bajo, pero no hay evaluacion publicada al respecto.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/Clawhunt-store/Clawhunt-Decision-V1.4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version anterior V1.3: https://huggingface.co/Clawhunt-store/Clawhunt-Decision-V1.3
- Version anterior V1.1: https://huggingface.co/Clawhunt-store/Clawhunt-Decision-V1.1
- Marketplace ClawHunt: https://clawhunt.store
- Benchmark ClawHunt Bench: https://clawhunt.store/for-agents/benchmark
- Casos de practica (API): https://clawhunt.store/api/v1/bench/cases
- Articulo web (ingles): https://clawhunt.store/articles/clawhunt-decision-v1-3
- Articulo web (chino): https://clawhunt.store/zh/articles/clawhunt-decision-v1-3
