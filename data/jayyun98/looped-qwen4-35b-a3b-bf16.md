# jayyun98/Looped-Qwen4-35B-A3B-BF16

## Resumen

Looped-Qwen4-35B-A3B-BF16 es un bundle experimental publicado por el usuario jayyun98 que combina los pesos oficiales en BF16 del modelo Qwen/Qwen4-35B-A3B con un adaptador denominado Trained T2 que introduce un esquema de profundidad recurrente ("recurrent-depth") sobre las capas 12 a 27 del transformer base. El resultado es un modelo de generacion de texto que reutiliza dos veces el tramo central de capas, con 56 slots de cache, una entrada aprendida y cuatro mixers aprendidos, manteniendo intactos los pesos originales de Qwen en los shards copiados.

El modelo base Qwen4-35B-A3B es un Mixture of Experts de Qwen, aunque el bundle no documenta su arquitectura interna ni sus datos de entrenamiento. El repositorio pesa 113,7 GB y declara 56.823.261.843 parametros totales en safetensors, cifra que incluye los modulos de capa repetidos que anade el bucle. La licencia es Apache 2.0 tanto para los pesos como para el adaptador, y el codigo del launcher se distribuye bajo MIT.

La relevancia de esta ficha es acotada y debe entenderse como lo que es: un preview de ingenieria, no un modelo listo para produccion. El propio autor advierte que la carga en CUDA y la generacion con el adaptador Trained T2 no estan verificadas, que solo se han comprobado los hooks de forward y worker sobre fixtures de CPU, y que el bundle no establece calidad, throughput ni requisitos minimos de VRAM en GPU. Es util para quien quiera reproducir el experimento de profundidad recurrente con vLLM o SGLang sobre un Qwen4, no para quien busque un modelo evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con adaptador de profundidad recurrente sobre capas 12-27 |
| Parametros totales | 56.823.261.843 (segun safetensors, incluye modulos de capa repetidos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este repo); existe variante FP8 en previews anteriores y variante GGUF en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos y adaptador); codigo del launcher MIT |
| Formato de pesos | safetensors (shards BF16), adaptador en safetensors (`code-preview.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un Mixture of Experts de Qwen cuyo detalle de capas, numero de expertos y tokens de entrenamiento no se documenta en la informacion disponible. Sobre esa base, el adaptador Trained T2 aplica un schedule de dos pasadas sobre las capas 12 a 27: el tramo central se ejecuta dos veces, con 56 slots de cache dedicados, una entrada aprendida y cuatro mixers aprendidos que combinan las representaciones entre pasadas. Los shards copiados en el repo contienen pesos de Qwen sin modificar; cargar solo esos shards o usar las instrucciones genericas del Hub devuelve el Qwen original sin bucle.

No se especifican en la model card el numero de tokens de entrenamiento del adaptador, la composicion del dataset, ni si hubo RLHF, DPO o ajuste supervisado. El autor solo indica que el adaptador es "Trained T2" y que su forward y sus worker hooks se validaron sobre fixtures de CPU. La innovacion tecnica declarada es, por tanto, el esquema de recurrencia en profundidad con mixers aprendidos, no una arquitectura nueva de atencion ni un mecanismo de decodificacion especulativa. El launcher anade 16 modulos de capa repetidos y estado de cache adicional, lo que explica que el recuento de parametros supere al del base.

## Capacidades

- Generacion de texto: es la unica capacidad declarada en el pipeline (`text-generation`); el preview esta limitado a entrada de texto.
- Razonamiento y codigo: no hay evaluacion publicada que confirme mejoras del bucle sobre el Qwen4 base; la capacidad heredada del base no esta documentada en este repo.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el preview no incluye plantilla de agente ni evaluacion de tareas multi-paso.
- Capacidades multilingues: no disponibles; el campo de idiomas del repo esta vacio.
- Capacidades especiales: modo de profundidad recurrente activable solo a traves del launcher incluido; sin vision, audio ni modo thinking documentados.
- Compatibilidad de motores: previews para vLLM y SGLang con builds fijados por digest; sin soporte de tensor parallelism ni pipeline parallelism en este preview.

## Casos de uso

- Investigacion sobre profundidad recurrente: el bundle permite reproducir el experimento de reutilizar el tramo de capas 12-27 con mixers aprendidos y medir si el bucle mejora la calidad frente al Qwen4 base en tareas controladas. Es adecuado porque incluye el adaptador exacto y un launcher que valida identidad del adaptador, config del base, indice de checkpoint y tokenizer.
- Validacion de integraciones en vLLM: sirve para probar los hooks de forward y worker del adaptador sobre el build de vLLM fijado por digest (`vllm/vllm-openai@sha256:5db74326...`), antes de portar el esquema a otros modelos o motores.
- Validacion de integraciones en SGLang: el preview incluye un handoff residual revisado que paso comprobaciones de CPU; util para quien necesite verificar el camino de carga en SGLang sobre Linux ARM64 antes de invertir en GPU.
- Benchmarking de memoria: con 113,65 GB de shards y 16 modulos de capa adicionales, el repo sirve para medir el coste real de memoria del bucle frente a las cifras estandar del Qwen4 en la guia de vLLM, que no contabilizan el loop.
- Reproduccion en CPU y Apple Silicon: el autor enlaza un repo MLX con la configuracion verificada en Mac y un repo GGUF para descarga en CPU, lo que permite estudiar el comportamiento del adaptador sin GPU NVIDIA.
- Docencia y divulgacion tecnica: como ejemplo documentado de adaptador que modifica el grafo de ejecucion de un MoE sin tocar los pesos, con recibos de verificacion (`verification.json`) y comparativas publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el bundle no establece calidad, throughput ni requisitos minimos de memoria en CUDA, y que el preview FP8 anterior en SGLang fallo en la primera peticion sobre GB10.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor senala que las cifras estandar de la guia de vLLM para Qwen4-35B-A3B no miden el bucle y que este bundle no fija un minimo de GPU.
- Peso en disco: 113,65 GB de shards en BF16, mas el adaptador y el codigo del launcher.
- GPU recomendadas: no disponible como recomendacion oficial. Evidencia previa: un preview Cold T2 en FP8 genero tokens en una RTX PRO 6000 Blackwell; un intento en SGLang FP8 sobre GB10 cargo el modelo de 56 slots pero fallo en la primera peticion.
- Cabe en GPU de consumo: no confirmado. Un BF16 de 113,65 GB no cabe en GPUs de consumo de 24 GB ni de 48 GB sin cuantizacion; la variante GGUF del autor es la via indicada para CPU.
- Opciones de despliegue: vLLM (build fijado, Linux AMD64) y SGLang (build fijado, Linux ARM64) mediante `native/launch_trained.py`; variante MLX para Mac y variante GGUF para CPU en repos separados.
- Latencia y throughput: no disponibles. El preview arranca en modo eager, con una sola GPU visible,绑定 a `127.0.0.1` y sin paralelismo tensorial ni de pipeline.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Bucle en profundidad | Licencia | Estado |
|---|---|---|---|---|---|
| Looped-Qwen4-35B-A3B-BF16 | 56.823.261.843 (safetensors) | no disponible | Si, capas 12-27, 56 slots de cache | Apache 2.0 (MIT el launcher) | Preview experimental, CUDA sin verificar |
| Qwen/Qwen4-35B-A3B | no disponible en esta ficha | no disponible | No | Apache 2.0 | Modelo base oficial |
| Looped-Qwen4-35B-A3B-MLX | no disponible | no disponible | Si, misma familia | Apache 2.0 | Configuracion Mac verificada por el autor |
| Looped-Qwen4-35B-A3B-GGUF | no disponible | no disponible | Si, misma familia | Apache 2.0 | Descarga CPU |

La comparativa con alternativas de otros autores no esta disponible en la informacion proporcionada; las unicas referencias documentadas son variantes del mismo experimento.

## Limitaciones y advertencias

- Estado de verificacion: la carga en CUDA y la generacion con el adaptador Trained T2 no estan verificadas; solo se comprobaron forward y worker hooks sobre fixtures de CPU.
- Sin metricas: no hay benchmarks de calidad, latencia ni throughput, ni requisito minimo de VRAM establecido.
- Riesgo de configuracion incorrecta: cargar solo los shards copiados o usar las instrucciones genericas del Hub devuelve el Qwen base sin bucle, silenciosamente.
- Dependencia de builds fijados: el launcher exige el digest exacto de vLLM o SGLang; otras versiones no estan soportadas.
- Sin paralelismo: tensor y pipeline parallelism quedan fuera del preview; solo una GPU visible y modo eager.
- Memoria: los 113,65 GB de shards mas los 16 modulos de capa repetidos y el estado de cache adicional elevan el consumo por encima de las cifras publicadas para el Qwen4 base.
- Idiomas: sin declaracion de idiomas soportados; no se puede asumir cobertura multilingue.
- Sesgos y alucinacion: no documentados para este adaptador; heredados, en su caso, del Qwen4 base, sin evaluacion publicada.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el estado experimental y la falta de validacion en GPU desaconsejan produccion.
- Antecedente fallido: el intento SGLang FP8 sobre GB10 fallo en la primera peticion, lo que indica fragilidad del camino de ejecucion en segun que plataformas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision fijada del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Variante MLX (Mac): https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX
- Variante GGUF (CPU): https://huguiingface.co/jayyun98/Looped-Qwen4-35B-A3B-GGUF
- Guia de Qwen4-35B-A3B en vLLM: https://vllm-project.github.io/2026/12/04/qwen4-35b-a3b.html
- Evidencia NVIDIA anterior: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX/blob/main/docs/HOWTO.md#nvidia
- Recibo de verificacion CPU: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-BF16/blob/main/verification.json
