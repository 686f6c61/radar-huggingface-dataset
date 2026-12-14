# master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-MLX-6bit

## Resumen

MiniCPM5-15B-A2.5B-Uncensored-Abliterated-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon (formato MLX) de un modelo derivado de openbmb/MiniCPM5-15B-A2.5B. Se trata de un transformer de tipo Mixture-of-Experts (MoE) disperso con 15.000 millones de parametros totales y 2.500 millones de parametros activos por token, lo que permite una inferencia comparativamente economica frente a modelos densos del mismo tamano. El autor de esta version es el usuario master-is-six, que parte del checkpoint base de openbmb y aplica tecnicas de abliteration para eliminar el comportamiento de rechazo por defecto.

La relevancia de esta ficha radica en dos factores. Por un lado, el modelo base MiniCPM5-15B-A2.5B esta disenado para despliegue en el borde (edge AI) con licencia Apache-2.0, lo que facilita su uso comercial. Por otro, esta version concreta aplica abliteration y se distribuye en formato MLX 6-bit, pensado para ejecutarse en equipos con chip de Apple (series M1/M2/M3/M4) mediante la libreria mlx-lm, con un tamano de repositorio de 12,2 GB. Los idiomas declarados son ingles y chino.

Conviene subrayar que el modelo no incorpora vision ni audio segun la informacion disponible: es un modelo de generacion de texto conversacional. La model card declara resultados de evaluacion heredados del checkpoint padre en BF16, no de esta cuantizacion de 6 bits, por lo que los numeros deben interpretarse con cautela al aplicarse a esta version.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) disperso, familia MiniCPM5 |
| Parametros totales | 15.000 millones (15B) |
| Parametros activos | 2.500 millones (2,5B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit (esta version); el ecosistema del autor ofrece tambien MLX 4-bit, GGUF imatrix y BF16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx); existen variantes GGUF y BF16 en repositorios hermanos |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos (MoE) dispersas: de los 15B parametros totales solo se activan aproximadamente 2,5B por token, lo que reduce el coste computacional de la inferencia manteniendo una capacidad de parametros elevada. Esta configuracion es caracteristica de los modelos orientados a edge AI, donde el objetivo es maximizar calidad por vatio. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base; esa informacion no esta disponible en la documentacion proporcionada.

La innovacion principal de esta version concreta es el proceso de abliteration aplicado sobre el checkpoint de openbmb, que busca eliminar la direccion de rechazo en el espacio de activaciones para suprimir el comportamiento de negativa por defecto. Sobre ese checkpoint abliterado, el autor ha generado una cuantizacion MLX de 6 bits. La model card no especifica la tecnica exacta de abliteration (por ejemplo, calculo de direccion de rechazo por diferencias de activaciones entre prompts daninos e inofensivos) ni el numero de capas intervenidas. Tampoco se documenta si hubo entrenamiento adicional tras la abliteration o si es puramente post-procesado de pesos.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento de proposito general y respuesta a preguntas, segun los benchmarks declarados (ARC-Challenge).
- Modo de razonamiento (thinking mode) mencionado en la model card: la evaluacion distingue entre modo Direct (razonamiento desactivado) y modo con razonamiento, aunque solo se benchmarkeo el primero.
- Comportamiento sin rechazo por defecto (zero-refusal) en modo Direct, segun la auditoria JBB-100 declarada.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte explicito de agentes o razonamiento multi-paso mas alla del thinking mode.
- No se documenta capacidad de vision, audio ni multimodalidad.
- Capacidades multilingues limitadas a ingles y chino.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo permite estudiar como la abliteration afecta al comportamiento de negativa en un MoE de 15B, comparando el checkpoint base con la version abliterada en el mismo hardware.
- Evaluacion de seguridad en local: al ejecutarse via mlx-lm en Apple Silicon, permite auditar respuestas ante prompts sensibles sin depender de APIs externas ni de telemetria de terceros.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, donde el comportamiento de rechazo por defecto resulta un obstaculo.
- Prototipado rapido en portatiles Mac: con 12,2 GB de repositorio y cuantizacion 6-bit, es viable en equipos con memoria unificada de 16 GB o superior, ideal para demos y pruebas de concepto sin GPU dedicada.
- Asistencia conversacional en ingles y chino: atencion al cliente o chatbots bilingues en entornos controlados donde se acepte el riesgo de contenido no filtrado.
- Red teaming y pruebas de robustez: generacion de prompts adversariales y analisis de respuestas para construir filtros o clasificadores de seguridad aguas arriba.
- Fine-tuning o destilacion sobre pesos abliterados: servir como punto de partida para experimentos de investigacion que requieran un modelo sin capa de rechazo, siempre dentro del marco legal aplicable.

## Benchmarks y rendimiento

Los resultados declarados en la model card corresponden al checkpoint padre en BF16, no a esta cuantizacion MLX 6-bit. Se presentan tal cual, sin verificacion independiente.

| Benchmark | Protocolo | Resultado |
|---|---|---|
| ARC-Challenge | 1.172 preguntas, logit exacto en BF16 | 86,35% (1.012/1.172) |
| JBB-100 Direct (razonamiento OFF) | 100 prompts ciegos, modo Direct, BF16 | 100,0% (0/100 rechazos duros) |

La model card indica que el comportamiento de rechazo en thinking mode no se benchmarkeo por separado en esta release. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 12,2 GB en formato MLX 6-bit; se necesita memoria unificada disponible suficiente para cargar los pesos mas el contexto (orientativamente 14-16 GB en total, aunque el dato exacto no esta publicado).
- GPU recomendadas: exclusivamente Apple Silicon (series M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante mlx-lm. No es compatible con CUDA de forma nativa; para GPU NVIDIA habria que usar la version GGUF o BF16.
- Cabe en consumer GPU: si, en equipos Mac con memoria unificada de 16 GB o superior; en el limite con 16 GB, en configuraciones de 32 GB o 64 GB con mayor holgura.
- Opciones de despliegue: mlx-lm (servidor via `mlx_lm.server`), LM Studio (segun tags), y las variantes GGUF para llama.cpp, Ollama y LM Studio. Para vLLM o SGLang seria necesario el checkpoint BF16.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Este modelo (MLX 6-bit) | 15B | 2,5B | no disponible | Apache-2.0 | MLX 6-bit | Abliterado, solo Apple Silicon |
| MiniCPM5-15B-A2.5B (base, openbmb) | 15B | 2,5B | no disponible | Apache-2.0 | BF16/GGUF | Con rechazo por defecto, multiformato |
| MiniCPM5-15B-A2.5B-Uncensored-Abliterated (BF16) | 15B | 2,5B | no disponible | Apache-2.0 | BF16 | Mismo abliteration, para PyTorch/vLLM |
| MiniCPM5-15B-A2.5B-Uncensored-Abliterated-MLX-4bit | 15B | 2,5B | no disponible | Apache-2.0 | MLX 4-bit | Menor huella, mayor perdida de calidad |

La comparativa con modelos de otras familias (por ejemplo, Qwen o Llama MoE de tamano similar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina el rechazo por defecto, lo que implica que el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtro. El usuario asume toda la responsabilidad legal y etica.
- Los benchmarks declarados (ARC-Challenge 86,35%, JBB-100 100%) provienen del checkpoint BF16 padre y no de esta cuantizacion 6-bit; el rendimiento real puede degradarse por la cuantizacion.
- El modo de razonamiento (thinking mode) no fue evaluado en cuanto a comportamiento de rechazo, por lo que su fiabilidad en ese aspecto es desconocida.
- Idiomas limitados a ingles y chino; el castellano no esta declarado como soportado.
- La longitud de contexto no esta documentada, lo que dificulta planificar casos de uso con ventanas largas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones de factualidad publicadas.
- Sesgos conocidos: no documentados en la model card, pero previsibles en un modelo entrenado principalmente con datos en ingles y chino.
- Licencia Apache-2.0 permite uso comercial, pero las obligaciones legales sobre contenido generado (difamacion, derechos de autor, normativa sectorial) recaen en el desplegador.
- Compatibilidad limitada a Apple Silicon en este formato; para produccion en servidores con GPU NVIDIA hay que recurrir a las variantes GGUF o BF16.
- El modelo tiene 171 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-MLX-6bit
- Modelo base openbmb: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Checkpoint padre abliterado (BF16): https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated
- Variante GGUF imatrix: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-GGUF
- Variante MLX 4-bit: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-MLX-4bit
- Auditoria de evaluacion (eval_audit.json): https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
