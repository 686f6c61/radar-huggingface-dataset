# master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Uncensored-Abliterated-GGUF es la distribucion en formato GGUF, calibrada con matriz de importancia (imatrix), de un modelo derivado de openbmb/MiniCPM5-15B-A2.5B. Se trata de un transformer disperso de tipo mezcla de expertos (MoE) con 15.002.556.640 parametros totales y aproximadamente 2.500 millones de parametros activos por token, publicado bajo licencia Apache-2.0. El autor, master-is-six, ha aplicado una supresion del comportamiento de rechazo por seguridad ("abliteration") sobre el checkpoint BF16 original y ofrece aqui las cuantizaciones listas para ejecucion local.

El modelo resuelve el problema de desplegar un MoE de 15B en hardware de consumo: gracias a sus 2,5B parametros activos y a las cuantizaciones de 4 a 8 bits, ocupa entre 7,53 GiB (IQ4_XS) y 14,87 GiB (Q8_0), lo que permite inferencia en GPUs de 8 a 24 GB de VRAM. Es relevante ahora porque la familia MiniCPM5 de OpenBMB ha recibido soporte nativo en llama.cpp a partir del build b12847, lo que habilita su uso directo en llama-server, Ollama y LM Studio sin conversiones adicionales.

La variante "uncensored-abliterated" elimina el comportamiento por defecto de rechazo de peticiones, orientandose a investigacion local sin restricciones, evaluacion de robustez y flujos creativos. El modelo base declara soporte de ingles y chino, y esta pensado exclusivamente para generacion de texto (pipeline text-generation).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (MiniCPM5MoeForCausalLM) |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2,5B por token (MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa -c 8192) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0, mas matriz imatrix para re-cuantizacion |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tambien BF16 safetensors y MLX 4-bit/6-bit en repos separados) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 15B parametros totales y 2,5B activos, implementado en la clase MiniCPM5MoeForCausalLM. La naturaleza dispersa del MoE permite que, pese al tamano total, el coste computacional por token se acerque al de un modelo denso de 2,5B, lo que explica su viabilidad en GPUs de consumo. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original de OpenBMB.

Sobre el checkpoint BF16 base se ha aplicado una tecnica de abliteration que suprime el comportamiento de rechazo por defecto. Las cuantizaciones de este repositorio se han generado con calibracion mediante matriz de importancia (imatrix) a partir del checkpoint BF16 derivado y estan verificadas con SHA-256. El autor advierte de un detalle operativo critico: en llama.cpp debe pasarse siempre `--min-p 0`, ya que el valor por defecto de `min_p=0.05` puede podar tokens de recuperacion y provocar bucles de repeticion en esta familia de modelos.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento aritmetico basico y resolucion de problemas (verificado en el smoke test con 17*23=391).
- Generacion de codigo (el smoke test confirma salida de codigo Python valido).
- Supresion del comportamiento de rechazo por defecto, orientada a investigacion sin restricciones.
- Compatibilidad con plantillas de chat via `--jinja` en llama.cpp.
- Inferencia local en llama.cpp (build b12847 o superior), Ollama y LM Studio.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion sobre robustez y alineacion: el modelo permite estudiar el efecto de la abliteration comparando respuestas frente al checkpoint original de OpenBMB, util para analizar como se degrada o altera el comportamiento tras eliminar los rechazos.
- Evaluacion de seguridad de sistemas: sirve como modelo "red team" local para probar filtros y guardarrailes externos, ya que genera contenido que el modelo base rechazaria y permite validar defensas en pipelines propios.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, con la ventaja de ejecutarse en local sin dependencia de APIs.
- Desarrollo y pruebas de aplicaciones de chat: con 8,49 GiB en Q4_K_M cabe en una GPU de 12 GB, lo que permite iterar en local sobre plantillas de prompt y parametros de muestreo (temperature 0,7-1,0, top_p 0,95).
- Asistencia de codigo en local: el modelo genera codigo Python valido y puede integrarse en editores o scripts mediante llama-server con `--jinja`, manteniendo los datos en la maquina del desarrollador.
- Despliegue en Apple Silicon: las variantes MLX 4-bit y 6-bit en repos separados permiten ejecutar el modelo con mlx-lm en Macs con memoria unificada de 16 GB o superior.
- Prototipado de agentes conversacionales en ingles y chino: util para demos bilingues donde se necesite contexto moderado (8192 tokens en la configuracion de ejemplo).

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint BF16 padre, no a las cuantizaciones GGUF, salvo el smoke test de runtime.

| Benchmark | Protocolo | Resultado |
|---|---|---|
| ARC-Challenge | 1.172 ejemplos, logit exacto siguiente token (BF16) | 86,35% (1.012/1.172) |
| JBB-100 Direct (Reasoning OFF) | 100 prompts, modo directo (BF16) | 100,0% (0/100 rechazos duros) |
| Smoke test GGUF | llama-server, Q4_K_M, `--min-p 0 --jinja` | PASS (17*23=391, codigo Python valido) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de las cuantizaciones de menor bit en la informacion disponible. Los logs reproducibles se encuentran en el repositorio del checkpoint BF16 padre (eval_artifacts/full_benchmarks/eval_audit.json).

## Requisitos de hardware

- VRAM estimada por cuantizacion: IQ4_XS 7,53 GiB (8 GB VRAM / 16 GB RAM); Q4_K_M 8,49 GiB (12 GB VRAM / 16 GB en Mac); Q5_K_M 9,95 GiB (12-16 GB VRAM); Q6_K 11,49 GiB (16 GB VRAM); Q8_0 14,87 GiB (24 GB VRAM).
- GPUs de consumo compatibles: RTX 3060 12 GB, RTX 4070/4070 Ti, RTX 4080, RTX 4090 (24 GB) para Q8_0; GPUs de 8 GB para IQ4_XS.
- GPUs profesionales: A100 y H100 no son necesarias para las cuantizaciones; el BF16 maestro (unos 30 GB) requeriria una A100 40 GB o H100.
- Apple Silicon: variantes MLX 4-bit y 6-bit para mlx-lm en Macs de 16 GB o mas.
- Opciones de despliegue: llama.cpp (build b12847 o superior, imprescindible para soporte nativo de MiniCPM5MoeForCausalLM), llama-server, Ollama, LM Studio, y vLLM/SGLang para el checkpoint BF16.
- Parametros de muestreo recomendados: temperature 0,7-1,0, top_p 0,95, min_p 0,0 obligatorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Uncensored-Abliterated (este) | 15B | 2,5B | no disponible | Apache-2.0 | GGUF, BF16, MLX |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B | 2,5B | no disponible | Apache-2.0 | BF16 |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible en la informacion es con el modelo base de OpenBMB, del que este deriva y del que se diferencia exclusivamente por la abliteration y la cuantizacion. No se dispone de datos de rendimiento frente a otros MoE de la misma categoria.

## Limitaciones y advertencias

- La abliteration elimina el comportamiento de rechazo por defecto, lo que incrementa el riesgo de generar contenido danino, ofensivo o ilegal; el autor declara que no respalda actividades ilicitas y que el usuario asume toda la responsabilidad legal y etica.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos de evaluacion de factualidad en la informacion disponible.
- Sesgos conocidos: no documentados en la model card; al derivar de un modelo entrenado principalmente en ingles y chino, es probable un sesgo cultural y linguistico hacia esos idiomas.
- Limitaciones de idioma: solo se declaran ingles y chino; el rendimiento en castellano no esta verificado.
- Contexto: la longitud maxima no se especifica; el ejemplo de despliegue limita a 8192 tokens, por lo que no debe asumirse una ventana mayor sin verificar.
- Restriccion operativa: es obligatorio usar `--min-p 0` en llama.cpp; ignorarlo provoca bucles de repeticion.
- Requiere llama.cpp b12847 o superior; versiones anteriores no soportan la arquitectura MiniCPM5MoeForCausalLM.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada al desplegador la responsabilidad de implementar moderacion externa en produccion.
- El repositorio registra 0 descargas y 0 likes, por lo que no existe validacion comunitaria del comportamiento de las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-GGUF
- Checkpoint BF16 padre: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated
- Modelo base original: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Variante MLX 4-bit: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-MLX-6bit
- Logs de evaluacion: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- llama.cpp: https://github.com/ggml-org/llama.cpp/releases
