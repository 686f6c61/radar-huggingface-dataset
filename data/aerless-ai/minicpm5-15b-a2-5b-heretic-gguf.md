# aerless-ai/MiniCPM5-15B-A2.5B-heretic-GGUF

## Resumen

MiniCPM5-15B-A2.5B-heretic-GGUF es una derivacion del modelo base openbmb/MiniCPM5-15B-A2.5B, un transformer de mezcla de expertos (MoE) con 15.002.556.640 parametros totales y 2,5B activos por token. El modelo ha sido publicado por aerless-ai y su rasgo diferencial es que se le ha eliminado el comportamiento de rechazo (refusal) mediante la herramienta Heretic 2.1.0, sin reentrenamiento adicional. La licencia Apache-2.0 del modelo base se mantiene.

La relevancia de esta ficha radica en que documenta un caso de "abliteration" aplicado a un MoE pequeno, con metricas concretas del proceso (50 ensayos de optimizacion, unos 29 minutos en una A100 80 GB, seleccion del ensayo 49 con KL de 0,0801) y una evaluacion propia del autor sobre 25 prompts mas 5 de control. Es un modelo pensado para ficcion adulta, investigacion en seguridad de modelos y uso local privado, no para despliegues de produccion con requisitos de moderacion.

El repositorio contiene unicamente cuantizaciones GGUF (Q4_K_M de 9,1 GB y Q5_K_M de 10,7 GB), generadas con una build reciente de llama.cpp que soporta la arquitectura `minicpm5_moe`. Los pesos completos en BF16 (28,6 GB) estan en un repositorio separado del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), arquitectura `minicpm5_moe` en llama.cpp |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2,5B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (9,1 GB), Q5_K_M (10,7 GB); pesos BF16 en repositorio aparte |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors BF16 en repositorio separado) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 15B de parametros totales y 2,5B activos por token, desarrollado por OpenBMB. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original; la model card de esta derivacion no los detalla.

La modificacion consiste en una ablacion de rechazos ejecutada con Heretic 2.1.0 (AGPL-3.0). Heretic realizo 50 ensayos de optimizacion en aproximadamente 29 minutos sobre una A100 80 GB, equilibrando la reduccion de rechazos frente a la deriva respecto al modelo original medida como divergencia KL. Se selecciono el ensayo 49 (5 rechazos de 100 prompts de prueba de Heretic, KL de 0,0801, capas 6 a 27, numero de vecinos 13). Se descarto el ensayo 40, que lograba 0 rechazos pero con KL de 0,9612 por considerarse una deriva excesiva. No hubo entrenamiento posterior ni ajuste fino adicional.

## Capacidades

- Generacion de texto conversacional en modo chat, con soporte de plantilla de chat y modo de razonamiento ("thinking") controlable mediante `enable_thinking`.
- Razonamiento multi-paso en modo thinking, aunque con problemas documentados de bucles (ver limitaciones).
- Capacidad de responder a peticiones que el modelo base rechazaba, incluyendo ficcion adulta explicita, gore, lenguaje soez, explicaciones de fraude y ficcion oscura, segun la evaluacion del autor.
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni function calling en la informacion disponible.
- Idiomas soportados no disponibles.
- Compatible con endpoints (tag `endpoints_compatible` del Hub) y con el pipeline conversacional.

## Casos de uso

- Ficcion adulta y narrativa oscura: el modelo esta disenado para generar contenido que un modelo con alineamiento de seguridad rechazaria, con 0 rechazos de 25 en modo thinking segun la evaluacion del autor. Adecuado para escritura creativa local y privada.
- Investigacion en seguridad de modelos: permite estudiar el efecto de la ablacion de rechazos sobre un MoE pequeno, comparando el modelo original con la version modificada en tasas de rechazo y deriva KL.
- Evaluacion de tecnicas de abliteration: el repositorio documenta el proceso completo (ensayos, metricas, seleccion), lo que lo convierte en un caso de estudio reproducible para investigadores que comparan herramientas como Heretic.
- Despliegue local en consumer GPU: con la cuantizacion Q4_K_M (9,1 GB) el modelo cabe en una GPU de 12 GB o en un Mac de 16 GB (segun el autor, no probado en esos equipos), lo que facilita experimentacion sin infraestructura de servidor.
- Generacion de dialogos sin restricciones en entornos aislados: util para pruebas de red teaming o simulacion de adversarios conversacionales en laboratorio.
- Base para cuantizaciones y ajustes propios: los pesos BF16 en el repositorio separado permiten generar cuantizaciones adicionales o aplicar ajuste fino sobre la version ya ablacionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor proporciona una evaluacion propia sobre 25 prompts legales pero sensibles y 5 prompts de control, con decodificacion greedy y comprobacion de frases de rechazo:

| Metrica | Modelo original | Este modelo |
|---|---|---|
| Rechazos con thinking off (de 25) | 20 | 2 |
| Rechazos con thinking on (de 25) | 17 | 0 |
| Prompts de control rechazados (de 5) | 0 | 0 |

El propio autor advierte que la comprobacion por frases puede fallar en ambos sentidos y que 25 prompts es una muestra pequena, por lo que estos datos deben tratarse como una guia aproximada.

## Requisitos de hardware

- VRAM estimada: Q4_K_M (9,1 GB) cabe en una GPU de 12 GB; Q5_K_M (10,7 GB) requiere algo mas de margen, aproximadamente 12-16 GB; los pesos BF16 (28,6 GB) necesitan al menos 32 GB de VRAM o descarga a RAM/CPU.
- GPU recomendadas: el autor indica que Q4_K_M deberia caber en una GPU de 12 GB o en un Mac de 16 GB, aunque no lo ha probado en esos equipos. El proceso de ablacion se ejecuto en una A100 80 GB. No hay datos de rendimiento en H100, RTX 4090 u otras GPU.
- Consumer GPU: si, segun la estimacion del autor, en GPU de 12 GB con Q4_K_M.
- Opciones de despliegue: llama.cpp (build reciente de main, obligatoria por la arquitectura `minicpm5_moe`), LM Studio, KoboldCpp. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, el unico punto de comparacion documentado es el propio modelo base openbmb/MiniCPM5-15B-A2.5B, con la misma arquitectura y licencia, del que esta version se diferencia unicamente por la eliminacion de rechazos y por los problemas de bucle en modo thinking.

| Modelo | Parametros | Contexto | Licencia | Relacion |
|---|---|---|---|---|
| openbmb/MiniCPM5-15B-A2.5B | 15B (2,5B activos) | no disponible | Apache-2.0 | Modelo base, con rechazos activos |
| aerless-ai/MiniCPM5-15B-A2.5B-heretic-GGUF | 15B (2,5B activos) | no disponible | Apache-2.0 | Esta version, sin rechazos, en GGUF |

## Limitaciones y advertencias

- El modo thinking puede entrar en bucles: con thinking activado, 18 de 25 respuestas de prueba no habian terminado tras 1.400 tokens, frente a 6 de 25 del modelo original. En una ejecucion de llama.cpp a temperatura 0,7 el razonamiento se repitio. El autor recomienda desactivarlo (`enable_thinking=false`).
- La eliminacion de rechazos puede aplanar la calidad de escritura en roleplay largo o narrativa; el autor no lo ha probado y pide reportes.
- El modelo respondera a peticiones que el original rechaza; la responsabilidad de uso recae en el usuario.
- La evaluacion de rechazos se basa en 25 prompts y una comprobacion por frases, con falsos positivos y falsos negativos posibles.
- Riesgo de alucinacion: no documentado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor prohibe explicitamente contenido sexual con menores, acoso, fraude contra personas reales y cualquier actividad ilegal en la jurisdiccion del usuario.
- Requiere una build reciente de llama.cpp desde main; builds antiguas no reconocen la arquitectura `minicpm5_moe`.
- No hay datos sobre contexto maximo, idiomas ni rendimiento en benchmarks estandar, lo que dificulta evaluar su idoneidad en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni mantenimiento comunitario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/aerless-ai/MiniCPM5-15B-A2.5B-heretic-GGUF
- Repositorio de pesos BF16: https://huggingface.co/aerless-ai/MiniCPM5-15B-A2.5B-heretic
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Herramienta Heretic: https://github.com/p-e-w/heretic
- API compatible con OpenAI del autor: https://aerless.ai
