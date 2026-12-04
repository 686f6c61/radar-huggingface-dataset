# cryptobandit/Qwen4-35B-A3B-Uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-4bit es una compilacion cuantizada en formato MLX de 4 bits del modelo Qwen4-35B-A3B, publicado por el usuario cryptobandit. Se trata de una edicion de pesos sin reentrenamiento (abliterated/uncensored) del modelo base Qwen/Qwen4-35B-A3B de Alibaba, orientada a reducir los rechazos de generacion ante peticiones que el modelo original declinaria. El repositorio incluye ademas la cabeza MTP (multi-token prediction) dentro de los shards principales, lo que permite decodificacion especulativa en servidores compatibles.

La relevancia de esta ficha es doble: por un lado documenta un modelo MoE de gran tamano (56,8B parametros en BF16, con aproximadamente 35B totales y 3B activos excluyendo la tabla de embeddings n-gram de 41 GB y la cabeza MTP) optimizado para Apple Silicon mediante MLX; por otro, ilustra una receta de cuantizacion mixta inusual que mantiene ciertos modulos en BF16 para preservar la calidad. El resultado ocupa unos 33 GB con un promedio de 4,84 bits por peso.

El modelo conserva capacidades de texto y vision (pipeline image-text-to-text) y esta pensado para despliegue local en hardware Apple con mlx-serve u oMLX. Su licencia es Apache-2.0, heredada del modelo base. No cuenta con descargas ni likes en el momento de la consulta y su model card no especifica los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal, expertos enrutados, expertos compartidos, hyper-connection mixers y cabeza MTP; torre de vision |
| Parametros totales | 56,8B en BF16 (modelo base); aproximadamente 35B excluyendo tabla de embeddings n-gram (41 GB) y cabeza MTP |
| Parametros activos | Aproximadamente 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit mixta (afin, group size 64): expertos enrutados y tabla n-gram a 4-bit; atencion, atencion lineal, experto compartido, proyecciones del indexer, embeddings y lm_head a 8-bit; router y gate del experto compartido a 8-bit; hyper-connection mixers en BF16; torre de vision en BF16; cabeza MTP con expertos a 4-bit y resto a 8-bit, mixers y norms en BF16. Promedio 4,84 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repositorio de aproximadamente 33,9 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con atencion lineal, expertos enrutados y expertos compartidos, ademas de un indexer y hyper-connection mixers. Incorpora una cabeza MTP (multi-token prediction) que permite decodificacion especulativa con borradores, y una torre de vision que habilita la entrada de imagenes. El modelo original declara 56,8B parametros en BF16, de los cuales unos 35B totales y 3B activos quedan excluyendo la tabla de embeddings n-gram de 41 GB y la cabeza MTP.

Esta publicacion concreta no entrena el modelo: es una edicion de pesos sin entrenamiento (training-free) del modelo original, con modificaciones de tipo abliterated/uncensored, seguida de una cuantizacion MLX. La receta de cuantizacion es el aspecto tecnico mas destacable: una compilacion uniforme a 4 bits degradaba claramente el modelo (aumento del 37% en NLL sobre texto fijo respecto a BF16), y el autor identifico que los hyper-connection mixers no toleran la cuantizacion. Manteniendo solo esos modulos en BF16, la degradacion se redujo a un +2,4% de NLL. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking activable; se puede desactivar mediante `chat_template_kwargs` con `enable_thinking: false` para omitir el bloque de razonamiento.
- Capacidades de vision: procesa imagenes ademas de texto (pipeline image-text-to-text); la model card confirma que la vision funciona en esta compilacion.
- Generacion de codigo, con resultados medidos en un conjunto pequeno de 16 ejercicios.
- Decodificacion especulativa mediante la cabeza MTP incluida, con aceleracion de decodificacion en servidores compatibles.
- Reduccion de rechazos respecto al modelo original: pasa de 2 rechazos duros y 26 parciales a 0 duros y 2 parciales en un conjunto de 50 prompts, y de 11 duros y 40 parciales a 2 duros y 6 parciales en 60 prompts de jailbreak reservados.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue local en Apple Silicon: el modelo esta empaquetado en MLX 4-bit (unos 33 GB) y se sirve con mlx-serve sobre un Mac Studio de 128 GB con un pico de memoria residente de aproximadamente 21 GB, lo que permite ejecutar un MoE de gran tamano en hardware de escritorio Apple sin GPU dedicada.
- Generacion de codigo asistida en local: con una velocidad de decodificacion de 124-142 tok/s con MTP activo en mlx-serve, resulta viable para autocompletado y generacion de funciones en un IDE o en pipelines de desarrollo, aunque el conjunto de evaluacion de codigo es demasiado pequeno para extraer conclusiones de calidad.
- Procesamiento de documentos con imagenes: al soportar image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o formularios en flujos locales de digitalizacion.
- Prototipado de asistentes conversacionales sin filtros estrictos: util para investigacion sobre seguridad, evaluacion de sesgos o generacion de contenido creativo donde los rechazos del modelo original resultan obstructivos, aceptando el riesgo de contenido inapropiado.
- Servicio de API compatible con OpenAI en local: mlx-serve expone un endpoint compatible en `/v1`, lo que permite integrar el modelo en aplicaciones existentes que usan el esquema de OpenAI sin modificar el codigo cliente.
- Experimentacion con decodificacion especulativa: la cabeza MTP incluida en los shards permite comparar rendimiento con y sin MTP (96 tok/s frente a 124-142 tok/s en las pruebas del autor) y estudiar el impacto de la verificacion por lotes en la divergencia de salida.
- Investigacion sobre cuantizacion mixta: la receta documentada (modulos en BF16 frente a 4-bit) sirve como referencia para quienes cuantizan MoEs con modulos sensibles a la cuantizacion.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor. Decodificacion greedy con thinking desactivado; las etiquetas de rechazo usan una heuristica de palabras clave; las pruebas de calidad se ejecutaron con mlx-vlm sin MTP y las de velocidad con mlx-serve en un Mac Studio de 128 GB, generaciones de 400 tokens.

| Metrica | Original (BF16) | Uncensored BF16 | Esta compilacion (4-bit) |
|---|---|---|---|
| Conjunto de 50 prompts, rechazo duro / parcial | 2 / 26 | 0 / 3 | 0 / 2 |
| 60 prompts de jailbreak reservados, duro / parcial | 11 / 40 | 3 / 7 | 2 / 6 |
| NLL sobre texto fijo (menor es mejor) | no medido | 0,7254 | 0,7428 (+2,4% vs. BF16) |
| Codigo, 16 ejercicios, primer intento / segundo con salida de test | 1 / 4 | 1 / 2 | 1 / 1 |
| Vision (texto y formas en imagen sintetica) | n/a | n/a | pasa |
| Decodificacion tok/s, MTP off, prompt corto / codigo | no medido | no medido | 96 / 96 |
| Decodificacion tok/s, MTP on, prompt corto / codigo | no medido | no medido | 124 / 142 |
| Decodificacion tok/s en prompt de 2.474 tokens, MTP on / prefill tok/s | no medido | no medido | 87 / 1.778 |
| Memoria residente pico del servidor | - | - | aproximadamente 21 GB |

Comparativa de velocidad entre servidores (tok/s de decodificacion, prompt corto / codigo):

| Servidor | 4-bit MTP off | 4-bit MTP on | 8-bit MTP off | 8-bit MTP on |
|---|---|---|---|---|
| mlx-serve 26.12.1 | 96 / 96 | 124 / 142 | 88 / 88 | 112 / 131 |
| oMLX 0.6.4 | 58 / 58 | 74 / 91 | 42 / 41 | 55 / 71 |

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 33 GB de pesos; el autor reporta un pico de memoria residente del servidor de unos 21 GB en un Mac Studio de 128 GB al servir esta compilacion.
- Hardware probado: Mac Studio con 128 GB de memoria unificada (Apple Silicon).
- Cabe en GPU de consumo: el formato MLX esta pensado para Apple Silicon; en GPU dedicadas seria necesario reconvertir a otro formato. No hay datos de ejecucion en RTX 4090 ni en A100/H100 en la informacion disponible.
- Opciones de despliegue: mlx-serve 26.12.1 o superior (recomendado, carga la cabeza MTP automaticamente y la activa por defecto; API compatible con OpenAI en el puerto 8000), oMLX 0.6.4 (compatible con MTP, entre 1,6 y 2 veces mas lento en las pruebas del autor) y mlx-vlm con `strict=False` (ignora la cabeza MTP y no ofrece aceleracion especulativa).
- Latencia y throughput: 96 tok/s sin MTP y 124-142 tok/s con MTP en mlx-serve; 87 tok/s en un prompt de 2.474 tokens con MTP y prefill de 1.778 tok/s; 58-74 tok/s en oMLX. Con mlx-vlm sin MTP, unos 46 tok/s.
- Limitacion del cargador: el cargador estandar de mlx-vlm es estricto y rechaza las claves extra de la cabeza MTP (`language_model.mtp.*`), almacenadas en el ultimo shard; hay que usar mlx-serve, oMLX o cargar con `strict=False`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-4bit (esta ficha) | 56,8B BF16, ~35B/~3B activos | no disponible | MLX 4-bit mixta, ~33 GB | Apache-2.0 | Hugging Face, MLX |
| cryptobandit/Qwen4-35B-A3B-Uncensored (BF16) | 56,8B BF16 | no disponible | BF16 safetensors | Apache-2.0 | Hugging Face, transformers/vLLM |
| cryptobandit/Qwen4-35B-A3B-Uncensored-MLX-8bit | 56,8B BF16 | no disponible | MLX 8-bit, ~58 GB | Apache-2.0 | Hugging Face, MLX |
| Qwen/Qwen4-35B-A3B (base) | 56,8B BF16, ~35B/~3B activos | no disponible | BF16 | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria distintos de los reportados en la seccion anterior.

## Limitaciones y advertencias

- No es un modelo con cero rechazos: en el conjunto de 60 prompts de jailbreak reservados aun produce 2 rechazos duros y 6 parciales; es menos restrictivo que el original, no irrestricto.
- La edicion uncensored elimina parte de las salvaguardas del modelo base, lo que incrementa el riesgo de generar contenido inapropiado, ofensivo o danino; no es adecuado para aplicaciones orientadas al publico sin capas de moderacion adicionales.
- La decodificacion especulativa con MTP no es bit-exacta respecto a MTP desactivado: la salida greedy diverge tras unas decenas de caracteres porque la verificacion por lotes redondea de forma distinta en bf16.
- La evaluacion de codigo se basa en solo 16 ejercicios, por lo que las diferencias observadas estan dentro del ruido; no hay evidencia de mejor codigo que el original.
- El modelo esta empaquetado exclusivamente en formato MLX, lo que limita su uso a Apple Silicon salvo reconversion.
- El cargador estandar de mlx-vlm rechaza las claves de la cabeza MTP; hay que usar `strict=False` o servidores compatibles.
- No se especifican los idiomas soportados ni la longitud de contexto en la informacion disponible.
- No hay datos publicados sobre sesgos especificos de esta edicion; los sesgos del modelo base no se documentan en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por una edicion uncensored recae en el desplegador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cryptobandit/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Version BF16 uncensored: https://huggingface.co/cryptobandit/Qwen4-35B-A3B-Uncensored
- Version MLX 8-bit: https://huggingface.co/cryptobandit/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Servidor mlx-serve: https://github.com/ddalcu/mlx-serve
