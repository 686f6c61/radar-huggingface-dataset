# flintglass/PrismVerify-Clean-35B-A3B-GGUF

## Resumen

PrismVerify-Clean-35B-A3B es un modelo especializado en deteccion de alucinaciones y verificacion de groundedness para pipelines de generacion aumentada por recuperacion (RAG). Lo desarrolla Flintglass Labs y se deriva del modelo base Qwen/Qwen3.6-35B-A3B mediante un ajuste fino con LoRA y entrenamiento por refuerzo GRPO (RLVR) sobre un corpus propio, el PrismVerify-Clean-Corpus, con licencia Apache-2.0. El modelo resuelve un problema concreto: dado un par de afirmaciones y su contexto de referencia, emitir un veredicto estructurado en JSON sobre si la afirmacion esta respaldada, contradicha o no verificable.

La ficha que nos ocupa corresponde al repositorio de cuantizaciones GGUF para llama.cpp, con tres variantes (Q4_K_M, Q5_K_M y Q6_K) generadas a partir del checkpoint BF16. El modelo cuenta con 35.505.251.456 parametros totales en formato safetensors y una arquitectura MoE (mezcla de expertos) heredada del base, con aproximadamente 3.000 millones de parametros activos por token, lo que explica la nomenclatura A3B.

Su relevancia actual radica en el enfoque de evaluacion: el autor publica resultados sobre 1.000 afirmaciones y 500 pares contrafactuales, con una tasa de falsos positivos reducida de forma notable (1,80% a 0,80%, y de 2,87% a 0,96% en preguntas financieras/numericas) respecto al modelo base, manteniendo la precision global por pares en el 97,60%. Es, por tanto, un modelo utilitario de verificacion, no un modelo generativo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Qwen/Qwen3.6-35B-A3B) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | aproximadamente 3.000 millones (nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K (GGUF); BF16 en el repo base |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (este repo); safetensors/BF16 y adaptador LoRA en el repo base |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer con mezcla de expertos de 35.500 millones de parametros totales y unos 3.000 millones activos por token. Sobre esa base, Flintglass Labs aplico un ajuste fino con LoRA y un entrenamiento de refuerzo GRPO (RLVR) usando exclusivamente el corpus PrismVerify-Clean-Corpus, de licencia Apache-2.0. El checkpoint seleccionado (paso 20) se eligio estrictamente sobre el conjunto de validacion (800 afirmaciones / 400 pares, con una precision por pares del 97,00% en validacion).

La innovacion tecnica principal es el protocolo de decodificacion "Reason-First JSON": el modelo razona primero y emite despues un veredicto estructurado en JSON, con decodificacion greedy (temperature=0.0, max_tokens=384) y sin modo thinking. El entrenamiento RLVR con GRPO se oriento a reducir falsos positivos, penalizando la marca erronea de afirmaciones veraces como alucinaciones. El corpus de entrenamiento fue generado por Gemma-4-31B-IT y verificado a ciegas por GPT-OSS-120B, segun indica el autor.

## Capacidades

- Verificacion de afirmaciones: clasifica cada claim como respaldada, contradicha o no verificable (clasificacion de tres clases) contra un contexto de referencia.
- Deteccion de alucinaciones: identifica afirmaciones no soportadas por la evidencia recuperada.
- Verificacion por pares contrafactuales: compara pares de afirmaciones para detectar la que no esta fundamentada.
- Salida estructurada en JSON: el 100% de las respuestas son JSON valido segun la evaluacion del autor.
- Razonamiento previo al veredicto (reason-first): emite una cadena de razonamiento antes de la etiqueta final.
- Preguntas financieras y numericas: capacidad especifica evaluada sobre 418 afirmaciones de financial_numerical_qa.
- Integracion con llama.cpp: las cuantizaciones GGUF son compatibles con llama-cli y el ecosistema llama.cpp.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Verificacion de respuestas RAG en produccion: tras recuperar fragmentos y generar una respuesta, se pasa cada afirmacion junto con el contexto al modelo, que emite un veredicto JSON para filtrar o marcar contenido no fundamentado antes de mostrarlo al usuario.
- Moderacion de contenido generado: en pipelines de atencion al cliente, el modelo puede actuar como segunda capa que valida las respuestas del LLM generativo contra la base de conocimiento, reduciendo respuestas inventadas.
- Auditoria de respuestas financieras: gracias a su baja tasa de falsos positivos en preguntas numericas (0,96%), es adecuado para validar cifras, importes y datos contables extraidos de documentos.
- Control de calidad en generacion de documentacion tecnica: verificar que las afirmaciones de un manual o informe estan respaldadas por las fuentes citadas antes de publicar.
- Filtrado en pipelines de evaluacion automatica: usar el modelo como juez de groundedness en suites de evaluacion de otros LLM, con salidas JSON parseables y bajo consumo de tokens (108,1 de media).
- Verificacion en agentes multi-paso: integrar el modelo como herramienta de verificacion intermedia en un agente que consulta fuentes y necesita confirmar cada paso antes de continuar.
- Despliegue local con llama.cpp: la cuantizacion Q4_K_M permite ejecutar el modelo en infraestructura propia sin depender de APIs externas, util para entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Resultados del autor sobre el checkpoint BF16/LoRA (antes de cuantizar), con n=1.000 afirmaciones y 500 pares contrafactuales, decodificacion greedy identica:

| Modelo | Pairwise Acc | Halluc F1 | FPR | 3-Class Acc | FinQA Pairwise | FinQA FPR | JSON valido | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.6-35B-A3B (base, reason-first) | 97,60% | 98,81% | 1,80% | 97,60% | 95,69% | 2,87% | 100,00% | 121,6 |
| PrismVerify-Clean-35B-A3B | 97,60% | 98,80% | 0,80% | 98,50% | 96,17% | 0,96% | 100,00% | 108,1 |
| Delta vs base | 0,00 pts | -0,01 pts | -1,00 pts | +0,90 pts | +0,48 pts | -1,91 pts | 0,00 | -13,5 |

Baselines de referencia del autor via OpenRouter (n=1.000):

| Modelo | Pairwise Acc | Halluc F1 | FPR | 3-Class Acc | FinQA Pairwise | FinQA FPR |
|---|---:|---:|---:|---:|---:|---:|
| GPT-OSS-120B (verificador) | 98,40% | 99,20% | 1,20% | 98,90% | 98,56% | 0,96% |
| Qwen3.6-35B-A3B | 97,20% | 98,60% | 1,40% | 98,30% | 95,69% | 2,39% |
| Gemma-4-31B-IT (generador) | 97,00% | 98,49% | 1,00% | 97,00% | 93,78% | 1,44% |
| Qwen3.8-27B | 96,40% | 98,20% | 2,00% | 97,70% | 94,74% | 1,91% |
| DeepSeek-V3.2 | 88,20% | 93,74% | 1,80% | 90,90% | 76,56% | 0,96% |

## Requisitos de hardware

- VRAM estimada: Q4_K_M en torno a 21-22 GB, Q5_K_M en torno a 25-26 GB y Q6_K en torno a 28-30 GB (estimacion a partir de los 35.500 millones de parametros; el autor no publica cifras exactas).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para las tres cuantizaciones con contexto amplio; RTX 4090 (24 GB) puede ejecutar Q4_K_M con contexto moderado.
- Cabe en GPU de consumo: si, Q4_K_M en RTX 4090 o RTX 3090 (24 GB) con contexto reducido; Q5_K_M y Q6_K requieren 32 GB o mas o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) es el soporte principal; tambien Ollama y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles; el autor solo confirma que Q4_K_M paso una prueba de humo en vivo con llama-cli.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Pairwise Acc | FPR | Licencia |
|---|---|---|---|---|---|---|
| PrismVerify-Clean-35B-A3B | 35,5B (3B activos) | no disponible | Verificacion RAG | 97,60% | 0,80% | Apache-2.0 |
| Qwen3.6-35B-A3B (base) | 35,5B (3B activos) | no disponible | Generacion general | 97,60% | 1,80% | Apache-2.0 |
| GPT-OSS-120B | 120B | no disponible | Generacion/verificacion | 98,40% | 1,20% | no disponible |
| Gemma-4-31B-IT | 31B | no disponible | Generacion general | 97,00% | 1,00% | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado su comportamiento en castellano ni otros idiomas.
- Es un modelo de verificacion, no un generador de proposito general: usarlo para generacion libre dara resultados pobres.
- La evaluacion la publica el propio autor sobre su corpus; no hay validacion independiente de los resultados.
- El protocolo de decodificacion (reason-first JSON, greedy, max_tokens=384, sin thinking) es parte del rendimiento reportado; desviarse de el puede degradar la precision.
- La mejora en falsos positivos se mide frente al mismo modelo base con el mismo prompt; la comparacion con baselines de OpenRouter usa prompts distintos, lo que limita la comparacion directa.
- Riesgo de alucinacion residual: aunque el FPR es bajo, el modelo puede marcar erroneamente afirmaciones veraces o validar afirmaciones sutilmente incorrectas.
- Sesgos: no se documentan sesgos especificos; el corpus de entrenamiento fue generado y verificado por otros modelos, lo que puede heredar sus sesgos.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el corpus deben cumplir tambien sus propias condiciones.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismVerify-Clean-35B-A3B-GGUF
- Repo base (BF16 + LoRA): https://huggingface.co/flintglass/PrismVerify-Clean-35B-A3B
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismVerify-Clean-Corpus
- Modelo base original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
