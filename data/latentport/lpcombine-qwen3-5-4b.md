# latentport/LPCombine-Qwen3.5-4B

## Resumen

LPCombine-Qwen3.5-4B es un artefacto de investigacion publicado por latentport (Simon P. Villani) que no es un modelo de lenguaje en sentido estricto, sino un componente de estado combinable construido sobre Qwen/Qwen3.5-4B. Su funcion es fusionar dos contextos capturados de forma independiente en un unico estado reanudable, de modo que un modelo base pueda continuar la generacion como si ambos contextos hubieran sido procesados en una sola pasada. Resuelve el problema de reutilizar y combinar prefills parciales sin recalcular el contexto completo.

El artefacto se apoya en la libreria LatentPort (version 0.4.11 o superior) y en el checkpoint del modelo base, que no se redistribuye aqui. El repositorio pesa 0,0 GB y contiene principalmente un readout en FP32 almacenado en `model.safetensors`, con 5.245.440 parametros, ajustado sobre 18.432 tokens sinteticos con el modelo congelado en NF4.

Es relevante ahora porque introduce una primitiva de gestion de contexto (combinacion de caches de atencion con recuperacion de activaciones de embedding) que puede reducir coste de prefill en pipelines de agentes y sistemas multi-sesion. No obstante, su alcance es experimental: el propio autor documenta limitaciones de recuperacion de tokens y resultados de tarea muy bajos en las pruebas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Readout de combinacion de estados sobre Qwen3.5-4B (transformer del modelo base; arquitectura del readout no detallada) |
| Parametros totales | 5.245.440 (artefacto `model.safetensors`); el modelo base Qwen3.5-4B no se incluye en el repo |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base; no especificada en la model card) |
| Tipos de cuantizacion | BF16, NF4, GGUF (soportados por el runtime LatentPort) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (los pesos del modelo base quedan sujetos a sus terminos upstream) |
| Formato de pesos | safetensors (readout en FP32); requiere checkpoint del modelo base en BF16, NF4 o GGUF |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo generativo nuevo: implementa una operacion de combinacion de estados (`combine`) que concatena el contexto derecho a la cache del contexto izquierdo, en ese orden. Con LatentPort 0.4.11, los nuevos snapshots almacenan activaciones de embedding de entrada; en modo cache-only, la combinacion busca esas activaciones en la tabla de embeddings del modelo activo y reproduce el contexto derecho recuperado. La captura con `model.live()` permite omitir los tokens de replay retenidos.

El readout en FP32 se ajusto sobre 18.432 tokens sinteticos con el modelo base congelado en NF4. La model card indica que el checkpoint base esta fijado a una revision concreta de Qwen/Qwen3.5-4B y que el runtime exige el mismo modelo, pesos, tokenizador, backend y politica de posicion para ambos estados de entrada. Los backends soportados son BF16, NF4 y GGUF; en GGUF se usa el runtime nativo de LatentPort y un `model_path` local (se cita el archivo Q4_K_M de lmstudio-community).

## Capacidades

- Combinacion de dos contextos independientes en un unico estado reanudable, preservando el orden izquierda-derecha.
- Decodificacion cache-only en los tres backends (BF16, NF4, GGUF), con recuperacion del contexto derecho a partir de activaciones de embedding.
- Captura de estados residentes con `model.live()` y opcion `retain_replay=True` para replay de tokens retenidos.
- Instalacion del estado combinado en una sesion activa mediante `session.combine(right)`.
- Operacion por linea de comandos: `latentport combine LEFT RIGHT OUTPUT --method cache` sobre estados guardados.
- Compatibilidad con guardado y carga de snapshots (validado en BF16, NF4 y GGUF).
- No se documentan capacidades propias de generacion, razonamiento, codigo, vision, tool calling ni multilingues; estas dependen integramente del modelo base Qwen3.5-4B.

## Casos de uso

- Agentes multi-sesion con contexto fragmentado: fusionar el estado de una sesion previa (por ejemplo, preferencias del usuario) con el estado de la sesion actual para continuar la conversacion sin recalcular el prefill completo.
- Sistemas de retrieval con prefills reutilizables: capturar el contexto de un documento y combinarlo con el contexto de la consulta, aprovechando la decodificacion cache-only para evitar reinyectar el documento entero.
- Evaluacion de tecnicas de gestion de cache: servir como banco de pruebas reproducible para comparar combinacion de estados frente a prefill nativo en tareas como HumanEval y GSM8K.
- Pipelines con presupuesto de computo ajustado: reducir el coste de prefill en despliegues NF4 o GGUF donde el contexto derecho se recupera por busqueda de embeddings en lugar de reenviar tokens.
- Investigacion sobre estados latentes: estudiar la fidelidad de la recuperacion de contexto y la equivalencia de logits frente a la concatenacion nativa.
- Prototipado de memoria persistente en asistentes: almacenar snapshots de contexto y recombinarlos segun la tarea, con validacion de que el siguiente token greedy coincide con el append nativo.

## Benchmarks y rendimiento

La model card reporta validaciones de recuperacion exacta y equivalencia de logits, no benchmarks de calidad de modelo.

| Prueba | BF16 | NF4 | GGUF |
|---|---|---|---|
| Coincidencia del siguiente token greedy frente a append nativo | 4/4 | 4/4 | 4/4 |
| Guardado y carga de snapshot | superado | superado | superado |
| Coincidencia de completions nativas en split HumanEval/GSM8K | no disponible | 4/4 | 4/4 |
| Puntuacion de tarea con `combine()` en ese split | no disponible | 1/4 | 1/4 |
| Puntuacion de tarea con prefill nativo en ese split | no disponible | 1/4 | 1/4 |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks de calidad del modelo base en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; depende del checkpoint Qwen3.5-4B y del backend. En NF4 un modelo de 4B suele requerir del orden de 3-4 GB, y en BF16 alrededor de 8-9 GB, pero estas cifras no las proporciona la model card.
- GPU recomendadas: no especificadas. La validacion GPU citada uso el archivo GGUF Q4_K_M de lmstudio-community; no se detalla la GPU empleada.
- Ajuste en GPU de consumo: probable en NF4 y GGUF para un modelo de 4B, aunque no confirmado por el autor.
- Opciones de despliegue: runtime LatentPort 0.4.11 o superior con extras `bf16`, `nf4` o `gguf`; en GGUF, runtime nativo con `model_path` local. No se documenta soporte de vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LPCombine-Qwen3.5-4B | 5,2 M (readout) + base Qwen3.5-4B | no disponible | Combinacion de estados de contexto | Apache-2.0 | Hugging Face (82 descargas) |
| Qwen/Qwen3.5-4B | 4B (aprox., segun nombre) | no disponible | Modelo generativo base | no disponible | Hugging Face |
| Alternativas de combinacion de cache | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros artefactos comparables de combinacion de estados en la documentacion proporcionada.

## Limitaciones y advertencias

- La operacion reproduce el contexto derecho; cada activacion almacenada debe mapear a un token unico en el checkpoint activo.
- Los snapshots antiguos deben recapturarse para obtener la cache de embeddings.
- Cualquier separador deseado debe insertarse antes de la captura.
- Requiere identidad estricta de modelo, pesos, tokenizador, backend y politica de posicion entre ambos estados.
- Los resultados de tarea en el split HumanEval/GSM8K fueron 1/4 tanto con `combine()` como con prefill nativo, lo que no permite atribuir calidad generativa al artefacto.
- El repositorio no incluye los pesos del modelo base; el uso comercial queda sujeto a los terminos upstream de Qwen.
- No hay datos publicados sobre sesgos, alucinacion, cobertura idiomatica ni rendimiento en produccion.
- El artefacto es experimental y con muy baja adopcion (82 descargas, 0 likes); no se recomienda como dependencia critica sin validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/LPCombine-Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Revision del modelo base fijada: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Web del autor: https://latentport.com
- Codigo fuente: https://github.com/LatentPort/latentport
- Paquete PyPI: https://pypi.org/project/latentport/
- Perfil del autor: https://au.linkedin.com/in/simon-villani
- Archivo GGUF de referencia: https://huggingface.co/lmstudio-community/Qwen3.5-4B-GGUF/blob/f9f88ac3e234be915e23811a6d28ea287bdb927e/Qwen3.5-4B-Q4_K_M.gguf
