# I3lueee/Bonsai-2.5-27B-DFlash2-b16-helper-GGUF

## Resumen

Bonsai 2.5 27B - DFlash2 helper es un modelo borrador (draft model) para decodificacion especulativa, no un modelo conversacional autonomo. Lo publica el usuario I3lueee en Hugging Face y deriva de la cadena z-lab/Qwen3.8-27B-DFlash2, adaptada primero por naklitechie para Ternary Bonsai 2 y reajustada aqui sobre respuestas generadas por Ternary Bonsai 2.5 27B de PrismML. Su funcion es proponer bloques de 16 tokens que el modelo objetivo de 27B verifica en una sola pasada mediante un arbol de 16 hipotesis, de modo que el texto final es identico al que produciria el 27B, solo que mas rapido.

El modelo es un transformer pequeno de aproximadamente 1.924 millones de parametros (1,92B), distribuido como un unico GGUF Q4_K_M de 1,06 GB. No es un MoE y no se documenta su longitud de contexto nativa, aunque hereda la del linaje Qwen3.8-27B. La relevancia es practica: en una AMD RX 9070 con ROCm 7.2 y un fork especifico de llama.cpp, el autor mide 168,8 tok/s frente a 144,9 tok/s del helper de partida, manteniendo salida identica.

Es una pieza de infraestructura para acelerar inferencia local de un 27B ternario en hardware de consumo AMD, no un modelo para usar con `transformers` de forma directa ni para tareas generativas por si mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo borrador para decodificacion especulativa DFlash2, bloques de 16 tokens) |
| Parametros totales | 1.924.404.480 (~1,92B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Bonsai25-DFlash2-b16-r16-Q4_K_M.gguf`, 1,06 GB) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa construido sobre la arquitectura DFlash2 de z-lab para Qwen3.8-27B, posteriormente adaptada por naklitechie para Ternary Bonsai 2. El autor lo reajusta con LoRA de rango 128 aplicado sobre las proyecciones de atencion y MLP, ademas de las capas de fusion y normalizacion, con los pesos fusionados (merged) en el checkpoint final. El ajuste se realiza sobre aproximadamente 4000 respuestas generadas por el propio Ternary Bonsai 2.5 27B en modo greedy, lo que alinea la distribucion del borrador con la del modelo objetivo y eleva la tasa de aceptacion de tokens.

La innovacion clave es el entrenamiento para bloques de 16 tokens en lugar de 8: el borrador propone un bloque completo y el 27B lo verifica como un arbol de 16 hipotesis en una sola pasada. El resultado es una aceleracion medible sin degradacion de calidad, porque todos los tokens aceptados pasan por la verificacion del modelo grande. No se documentan datos de RLHF ni DPO, ni el volumen total de tokens de entrenamiento mas alla de las ~4000 respuestas citadas.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa en bloques de 16.
- Verificacion delegada al modelo objetivo de 27B, con salida identica a la del 27B.
- Integracion con el motor bonsai-2.5-speed (fork de llama.cpp) mediante `--spec-type draft-dflash`.
- Soporte de decodificacion greedy en el benchmark publicado.
- Compatible con endpoints (tag `endpoints_compatible`) segun metadatos del repo.
- No soporta tool calling, agentes, vision ni audio de forma documentada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Aceleracion de inferencia local de Ternary Bonsai 2.5 27B en AMD RX 9070: se carga como `-md` junto al modelo objetivo y eleva el throughput de 144,9 a 168,8 tok/s en el benchmark de cuatro prompts del autor.
- Despliegue en estaciones Windows con ROCm 7.2: el motor documentado (bonsai-2.5-speed) y el script `launch/serve_bonsai.cmd` permiten reproducir la configuracion exacta sin ajustes manuales.
- Servicio conversacional de baja latencia: al mantener la salida identica al 27B, se puede usar en atencion al cliente o asistentes donde la velocidad importa y la calidad no puede degradarse.
- Generacion de codigo asistida en local: el 27B ternario es el que produce el codigo; el helper solo acelera la generacion, util en entornos sin GPU de datacenter.
- Experimentacion con decodificacion especulativa: sirve como referencia para medir el impacto del tamano de bloque (8 frente a 16) y del reajuste sobre respuestas del modelo objetivo.
- Investigacion sobre destilacion de borradores: el pipeline (LoRA r=128 sobre respuestas greedy del 27B) es replicable para otros modelos objetivo.

## Benchmarks y rendimiento

Datos medidos por el autor en RX 9070, motor propio, arbol de 16, greedy, benchmark de cuatro prompts:

| Helper | tok/s |
|---|---|
| Helper de Bonsai 2 de naklitechie (punto de partida) | 144,9 |
| Reajuste sobre respuestas de Bonsai 2.5 (bloque 8) | 154,0 |
| Este modelo (bloque 16, con las correcciones del motor de ese dia) | 168,8 |

La salida de texto es identica en los tres casos, ya que el 27B verifica cada token. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, lo cual es esperable al tratarse de un modelo borrador.

## Requisitos de hardware

- VRAM estimada para el borrador: ~1,1 GB en Q4_K_M (tamano del archivo).
- VRAM adicional para el modelo objetivo Ternary Bonsai 2.5 27B en Q2_0 (segun el ejemplo de lanzamiento del autor); el total depende de la cuantizacion del 27B.
- GPU de referencia del autor: AMD RX 9070 con ROCm 7.2 en Windows.
- GPU NVIDIA: no documentadas para este motor concreto; el fork esta orientado a AMD.
- Despliegue: exclusivamente mediante el motor bonsai-2.5-speed (fork de llama.cpp) con `llama-server`, flags `-ngl 99 -ngld 99 -fa on -np 1 --spec-type draft-dflash --spec-draft-n-max 15` y `DAILY4B_TREE=16`.
- Throughput medido: 168,8 tok/s en el benchmark del autor.
- Latencia: no disponible de forma desagregada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Bonsai-2.5-27B-DFlash2-b16-helper-GGUF) | ~1,92B | no disponible | Borrador DFlash2, bloque 16 | Apache 2.0 | GGUF en HF |
| naklitechie/Qwen3.8-27B-DFlash2-ternary-bonsai2 | no disponible | no disponible | Borrador para Ternary Bonsai 2, bloque 8 | Apache 2.0 | HF |
| z-lab/Qwen3.8-27B-DFlash2 | no disponible | no disponible | Borrador DFlash2 para Qwen3.8-27B | Apache 2.0 | HF |
| Ternary Bonsai 2.5 27B (prism-ml) | 27B (ternario) | no disponible | Modelo objetivo verificado | no disponible | GGUF en HF |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo de 27B y el motor bonsai-2.5-speed no produce salida util.
- Dependencia fuerte del fork de llama.cpp y de flags concretos; otros motores (vLLM, TGI, Ollama estandar) no estan soportados de forma documentada.
- Entrenado sobre ~4000 respuestas de un unico modelo objetivo; puede degradarse si se empareja con otra cuantizacion o version del 27B.
- Solo se publica Q4_K_M; no hay variantes de mayor o menor precision.
- Sin datos de sesgos, alucinacion o cobertura idiomatica; al heredar el linaje Qwen3.8, los sesgos del modelo objetivo son los relevantes.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el modelo objetivo y su licencia recae en el usuario.
- El benchmark es de cuatro prompts en un unico hardware; no es representativo de cargas diversas.

## Enlaces

- Hugging Face: https://huggingface.co/I3lueee/Bonsai-2.5-27B-DFlash2-b16-helper-GGUF
- Modelo base: https://huggingface.co/naklitechie/Qwen3.8-27B-DFlash2-ternary-bonsai2
- Origen DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Modelo objetivo: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-gguf
- Motor: https://github.com/Tudor-projs/bonsai-2.5-speed
