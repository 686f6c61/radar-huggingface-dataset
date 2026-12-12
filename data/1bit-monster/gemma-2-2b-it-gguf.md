# 1bit-MONSTER/gemma-2-2b-it-GGUF

## Resumen

`1bit-MONSTER/gemma-2-2b-it-GGUF` es un repositorio de redistribucion del GGUF Q4_K_M de Gemma 2 2B Instruct, originalmente cuantizado por bartowski a partir de `google/gemma-2-2b-it`. El autor (1bit-MONSTER) no ha cuantizado ni convertido los pesos: rehostea los bytes de bartowski en una revision concreta (commit `855f67c`) y anade mediciones de rendimiento propias sobre hardware Strix Halo con su motor de inferencia (1bit engine, ruta llama.cpp GGUF). Es, por tanto, un espejo con ficha tecnica de rendimiento, no un modelo nuevo.

El modelo subyacente es Gemma 2 2B Instruct de Google DeepMind: un transformer decoder-only denso de 2.614.341.888 parametros, disenado para instrucciones y conversacion en un rango de tamano que cabe en hardware de consumo. La relevancia de este repositorio concreto es doble: por un lado, ofrece una ruta de despliegue verificada en GPUs integradas AMD (Ryzen AI Max+ 395 / Radeon 8060S) con cifras de throughput reales; por otro, el propio autor advierte de que la calidad de esta cuantizacion Q4_K_M queda por debajo de su umbral interno (95 % de coincidencia top-1), lo que convierte la ficha en una advertencia util para quien priorice fidelidad sobre tamano.

La licencia es la Gemma Terms of Use de Google, no una licencia open source estandar, lo que condiciona el uso comercial y la redistribucion. El repo ocupa 1,7 GB y contiene un unico archivo GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Gemma 2) |
| Parametros totales | 2.614.341.888 (2,6 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Gemma Terms of Use (Google) |
| Formato de pesos | GGUF (`gemma-2-2b-it-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo base es Gemma 2 2B Instruct, un transformer decoder-only denso de 2,6 B parametros. La informacion proporcionada no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO; la model card del repositorio se limita a la redistribucion y a las mediciones de inferencia. Tampoco se documentan innovaciones arquitectonicas especificas (atencion lineal, decodificacion especulativa, etc.) en el material disponible.

Lo que si documenta el repositorio es el proceso de cuantizacion: bartowski genero el Q4_K_M a partir de los pesos BF16 de `google/gemma-2-2b-it`, y 1bit-MONSTER rehostea esos bytes sin modificacion en la revision `855f67caed130e1befc571b52bd181be2e858883`. La validacion de calidad se hizo comparando la salida del Q4_K_M contra el BF16 original sobre 16 ventanas de 512 tokens de wikitext-2, en CPU, el 2026-11-29: 92,6 % de coincidencia top-1 y KLD medio de 0,0207. El autor fija su umbral de calidad para una cuantizacion anunciada en el 95 %, por lo que este archivo queda explicitamente por debajo.

## Capacidades

- Generacion de texto conversacional (modelo etiquetado como `conversational` e instruct).
- Respuesta a instrucciones en formato chat, segun el modelo base `gemma-2-2b-it`.
- Razonamiento basico y tareas de conocimiento general propias de un modelo de 2,6 B parametros.
- Generacion de codigo y matematicas sencillas: capacidad esperable del modelo base, aunque no se documentan resultados en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada (la ficha del repo no lista idiomas).
- Capacidades especiales (vision, audio, modo thinking): no disponible; el modelo base es solo texto.
- Compatibilidad con endpoints (`endpoints_compatible`) segun los tags del repositorio.

## Casos de uso

- Despliegue en GPU integrada AMD: el repositorio esta medido y validado sobre Ryzen AI Max+ 395 (Radeon 8060S) con el motor 1bit; es un caso de uso directo para equipos sin GPU dedicada que necesiten un modelo instruct pequeno y funcional.
- Prototipado rapido de asistentes conversacionales: con 2,6 B parametros y un GGUF de 1,7 GB, permite levantar un chatbot local en minutos para validar prompts y flujos antes de migrar a un modelo mayor.
- Pruebas de integracion de motores de inferencia: util como modelo de referencia para verificar que una build de llama.cpp o del 1bit engine responde correctamente (el autor documenta esta comprobacion en su ticket de medicion).
- Generacion de texto en local con requisitos de memoria bajos: el formato GGUF Q4_K_M permite ejecucion en CPU y en GPUs de gama baja, adecuado para entornos sin acelerador dedicado.
- Educacion e investigacion sobre cuantizacion: el repo incluye metricas de fidelidad (top-1, KLD) frente al BF16, lo que lo convierte en un ejemplo practico para estudiar el impacto de Q4_K_M en modelos pequenos.
- Tareas de clasificacion o extraccion simple en pipelines offline: un modelo instruct de este tamano puede resolver tareas acotadas de transformacion de texto sin dependencia de API externa.
- Baseline en evaluaciones comparativas: sirve como referencia de calidad minima frente a modelos de mayor tamano en pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. El repositorio si publica mediciones de inferencia y de fidelidad de cuantizacion:

| Metrica | Valor | Condiciones |
|---|---|---|
| Coincidencia top-1 vs BF16 | 92,6 % | 16 x 512 tokens wikitext-2, CPU, 2026-11-29 |
| KLD medio vs BF16 | 0,0207 | mismas condiciones |
| Prompt processing (pp512) | 1.235 ± 14 tok/s | Strix Halo, HRX, llama.cpp build `5776842df`, `-ngl 99` |
| Generacion (tg128) | 30 ± 2.7 tok/s | mismas condiciones, `llama-bench -p 512 -n 128 -r 3` |
| pp512 (backend Vulkan, retirado) | 2.429 tok/s | 2026-09, backend eliminado |
| tg128 (backend Vulkan, retirado) | 39,4 tok/s | 2026-09, backend eliminado |

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa parte de los 1,7 GB del repo; cabe con holgura en GPUs de 4 GB o mas, y en CPU con RAM suficiente.
- GPU recomendadas: el autor valida AMD Ryzen AI Max+ 395 (Radeon 8060S, ruta HRX). Por formato GGUF, es compatible con cualquier GPU soportada por llama.cpp.
- GPU de consumo: si, cabe en tarjetas de gama baja y media (por ejemplo, RTX 3060 12 GB, RTX 4060 8 GB) y en GPUs integradas.
- Opciones de despliegue: llama.cpp (ruta usada por el autor), motor 1bit (`1bit serve -m gemma-2-2b-it-Q4_K_M.gguf --device hrx`), y cualquier runtime compatible con GGUF (Ollama, etc.) segun el formato.
- Latencia y throughput: 1.235 tok/s de prompt processing y 30 tok/s de generacion en Strix Halo con HRX; cifras no disponibles para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este repo (Gemma 2 2B IT Q4_K_M) | 2,6 B | no disponible | GGUF Q4_K_M | Gemma Terms | Redistribucion con metricas; 92,6 % top-1 vs BF16 |
| `google/gemma-2-2b-it` (BF16) | 2,6 B | no disponible | safetensors | Gemma Terms | Referencia de calidad; mayor peso en disco y VRAM |
| `bartowski/gemma-2-2b-it-GGUF` | 2,6 B | no disponible | GGUF (varias cuantizaciones) | Gemma Terms | Origen de los bytes; ofrece Q8_0 y otras variantes |
| Otros modelos de ~2-3 B | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Calidad de cuantizacion por debajo del umbral del propio autor: 92,6 % de coincidencia top-1 frente al 95 % que exige para una cuantizacion anunciada; recomienda Q8_0 o superior para uso donde la fidelidad importe.
- Modelo de 2,6 B parametros: capacidad limitada en razonamiento complejo, matematicas y codigo frente a modelos de mayor tamano; riesgo de alucinacion inherente a esa escala.
- Licencia Gemma Terms of Use: no es open source estandar; impone restricciones de uso comercial y obligaciones de atribucion, y se aplica tambien la Gemma Prohibited Use Policy.
- Idiomas soportados no documentados en el repositorio; no se puede garantizar calidad fuera del ingles sin verificacion.
- Longitud de contexto no documentada en la informacion disponible.
- Repositorio espejo: no hay garantia de mantenimiento ni de actualizacion respecto al original de bartowski o de Google.
- Mediciones de rendimiento realizadas en una unica configuracion (Strix Halo, ventana compartida, 3 repeticiones); no extrapolables a otras GPUs.
- Sin resultados de benchmarks de calidad publicados; la evaluacion debe hacerse por cuenta del usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/gemma-2-2b-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Cuantizacion original: https://huggingface.co/bartowski/gemma-2-2b-it-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
