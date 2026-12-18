# harness-hub/Qwen4-35B-A3B-pi-adapted-GGUF

## Resumen

Qwen4-35B-A3B-pi-adapted-GGUF es la version cuantizada en formato GGUF del adaptador LoRA `harness-hub/Qwen4-35B-A3B-pi-adapted`, entrenado con aprendizaje por refuerzo dentro del arnes "pi" sobre el modelo base `Qwen/Qwen4-35B-A3B`. El adaptador se ha fusionado en los pesos BF16 del modelo base antes de convertirlo a GGUF para su uso con llama.cpp, de modo que un unico fichero funciona con tres niveles de esfuerzo de razonamiento: `low`, `high` y `xhigh`.

El modelo esta orientado a tareas de agentes y resolucion de problemas de ingenieria de software. Segun la model card, mantiene el rendimiento del modelo base en SWE-bench Pro (hard 51) y Terminal-Bench 2.1 en todos los niveles de esfuerzo, pero con entre un 9 % y un 33 % menos de tokens de salida por intento resuelto, lo que reduce el coste computacional en inferencia local. El identificador del modelo sugiere una arquitectura MoE de 35B de parametros totales con 3B activos, aunque la model card no detalla la arquitectura y la informacion disponible no permite confirmarlo.

La relevancia actual radica en que ofrece un modelo de agentes de codigo con razonamiento ajustable y menor consumo de tokens, empaquetado en un unico fichero GGUF de 60 GB (Q8_0) que se sirve directamente con `llama serve` y una ventana de contexto de 262 144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el identificador sugiere MoE, sin confirmar en la model card) |
| Parametros totales | No disponible (recuento de parametros sin verificar; no inferir del identificador) |
| Parametros activos | No disponible |
| Longitud de contexto | 262 144 tokens (configurado en el ejemplo de `llama serve` con `-c 262144`) |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado de 60 GB) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el adaptador original se fusiono sobre safetensors BF16 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base `Qwen/Qwen4-35B-A3B`. Si detalla el proceso de adaptacion: se entreno un adaptador LoRA mediante aprendizaje por refuerzo dentro del arnes "pi", con el modelo base `Qwen/Qwen4-35B-A3B` como punto de partida. El adaptador afecta a 40 proyecciones de atencion, y la fusion se realizo con la formula W + (alpha / r) · B·A en float32, con conversion posterior a BF16, el mismo procedimiento empleado en las evaluaciones.

La conversion a GGUF se hizo directamente a Q8_0 con `convert_hf_to_gguf.py` de llama.cpp (commit `8142a9c76663bf117b3583eea5c25f170f9e47f6`). El fichero resultante incluye la tabla de embeddings n-gram por capa del modelo base (22 GB del total de 60 GB) y la cabeza de prediccion multi-token, que llama.cpp omite al cargar. Solo se incluye el modelo de texto: la torre de vision queda excluida. La plantilla de chat embebida lee el parametro `reasoning_effort` con valores `low`, `high` y `xhigh`; el adaptador se entreno con los tres niveles a la vez.

## Capacidades

- Generacion de texto y razonamiento con nivel de esfuerzo ajustable (`low`, `high`, `xhigh`) mediante `reasoning_effort`.
- Resolucion de tareas de ingenieria de software: SWE-bench Pro y Terminal-Bench 2.1 son los benchmarks de referencia.
- Uso como agente dentro del arnes pi mediante el servidor llama.cpp (`pi install git:github.com/huggingface/pi-llama`).
- Menor consumo de tokens de salida por intento resuelto que el modelo base (9-33 % segun benchmark y nivel de esfuerzo).
- Contexto largo de hasta 262 144 tokens.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags) y uso conversacional.
- Capacidades de vision: no disponibles en esta version GGUF (la torre de vision no se incluye).
- Multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no documentado explicitamente en la model card.

## Casos de uso

- Agentes de resolucion de incidencias en repositorios: el modelo puede ejecutarse bajo el arnes pi apuntando al servidor llama.cpp local, gestionando tareas de parcheo de codigo con contexto de hasta 262 144 tokens y reduciendo tokens generados por intento respecto al modelo base.
- Automatizacion de tareas de terminal: con Terminal-Bench 2.1 como referencia, es adecuado para agentes que ejecutan comandos y diagnostican fallos en entornos de linea de comandos.
- Inferencia local con llama.cpp: el fichero Q8_0 se sirve con `llama serve -hf harness-hub/Qwen4-35B-A3B-pi-adapted-GGUF:Q8_0 -c 262144 --jinja`, sin necesidad de infraestructura de servidores GPU dedicada.
- Ajuste de coste por nivel de razonamiento: en tareas donde la latencia importa, usar `reasoning_effort: low` reduce tokens de salida (hasta un 33 % menos por intento resuelto en SWE-bench Pro), y subir a `high` o `xhigh` cuando se requiere mas precision.
- Integracion en pipelines de agentes con API compatible con endpoints: el tag `endpoints_compatible` permite exponerlo como servicio conversacional compatible con clientes de API.
- Evaluacion comparativa de adaptadores LoRA: util como referencia reproducible para estudiar el efecto de adaptadores entrenados con RL sobre el consumo de tokens en tareas de agentes.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo fusionado servido en BF16 con vLLM bajo el arnes pi (temperatura 1.0, contexto de 256k, 64k tokens de salida por llamada del modelo). La model card advierte de que el fichero GGUF no se ha reevaluado a traves de llama.cpp y que la cuantizacion Q8_0 puede alterar ligeramente los resultados.

| Benchmark | Nivel de esfuerzo | Diferencia frente al base | Tokens de salida |
|---|---|---|---|
| SWE-bench Pro (hard 51) | low | -1.0 puntos | 19-33 % menos por intento resuelto |
| SWE-bench Pro (hard 51) | high | 0.0 puntos | 19-33 % menos por intento resuelto |
| SWE-bench Pro (hard 51) | xhigh | 0.0 puntos | 19-33 % menos por intento resuelto |
| Terminal-Bench 2.1 | low | -4.5 puntos | 9-11 % menos |
| Terminal-Bench 2.1 | high | +1.4 puntos | 9-11 % menos |
| Terminal-Bench 2.1 | xhigh | +1.6 puntos | 9-11 % menos |

Dato adicional de la model card: en SWE-bench Pro con esfuerzo `high`, el adaptador usa un 21 % menos de tokens de salida que el modelo base en `low` y empata con el base en `high` (69.3 %).

## Requisitos de hardware

- El fichero Q8_0 ocupa 60 GB, de los cuales 22 GB corresponden a la tabla de embeddings n-gram por capa del modelo base.
- VRAM estimada para inferencia: no disponible de forma explicita; el tamano del fichero (60 GB) da una referencia del espacio de pesos en memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el tamano de 60 GB en Q8_0 excede la VRAM de las GPU de consumo habituales, pero la model card no lo confirma.
- Opciones de despliegue: llama.cpp (`llama serve`), con plantilla Jinja (`--jinja`) y contexto configurable (`-c 262144`); cliente pi mediante `pi install git:github.com/huggingface/pi-llama`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para construir una comparativa con modelos alternativos. La unica referencia directa es el modelo base `Qwen/Qwen4-35B-A3B`, frente al cual el adaptador mantiene el rendimiento en SWE-bench Pro y Terminal-Bench 2.1 con menos tokens de salida (ver tabla de benchmarks).

| Modelo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| Qwen4-35B-A3B-pi-adapted-GGUF | No disponible | 262 144 | SWE-bench Pro: -1.0/0.0/0.0; Terminal-Bench 2.1: -4.5/+1.4/+1.6 frente al base | apache-2.0 |
| Qwen/Qwen4-35B-A3B (base) | No disponible | No disponible | Referencia de comparacion | No disponible |

## Limitaciones y advertencias

- Los benchmarks se obtuvieron con el modelo fusionado en BF16 servido por vLLM; el fichero GGUF no se ha reevaluado con llama.cpp y la cuantizacion Q8_0 puede modificar ligeramente los resultados.
- El fichero solo contiene el modelo de texto: la torre de vision no esta incluida, por lo que no hay capacidades de vision.
- La cabeza de prediccion multi-token esta en el fichero pero llama.cpp la omite al cargar.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinacion en la informacion disponible.
- El recuento de parametros no esta verificado y no debe inferirse del identificador del modelo.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El modelo esta disenado para ejecutarse con la plantilla de chat embebida que lee `reasoning_effort`; usar otra plantilla puede alterar el comportamiento esperado.
- El repositorio registra 0 descargas y 4 likes en el momento de la consulta, por lo que la validacion comunitaria es muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted-GGUF
- Adaptador original (model card completa con resultados y receta de entrenamiento): https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Blog anunciado (pendiente de publicacion): https://huggingface.co/blog/qwen4-harness-adapters
- Cliente pi para llama.cpp: git:github.com/huggingface/pi-llama
