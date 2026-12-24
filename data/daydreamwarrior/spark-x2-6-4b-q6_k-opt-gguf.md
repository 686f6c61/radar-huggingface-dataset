# daydreamwarrior/Spark-X2.6-4B-Q6_K-OPT-GGUF

## Resumen

Spark-X2.6-4B-Q6_K-OPT-GGUF es una cuantizacion en formato GGUF del modelo Spark-X2.6-4B, un modelo de lenguaje de tipo general-purpose orientado a despliegue en dispositivo (on-device) y a tareas de agente del mundo real. El modelo base lo desarrolla XHToken (familia Spark-X) y esta cuantizacion la genera la cuenta daydreamwarrior mediante el script `q6k_opt_quantize.py` incluido en el propio repositorio.

La pieza diferencial de esta release no es el modelo en si, sino el metodo de cuantizacion: el archivo `*-Q6_K-OPT.gguf` usa la misma estructura de bloques `block_q6_K` que llama.cpp estandar, pero elige los parametros de bloque (escalas FP16 y subescalas de 8 bits) resolviendo un minimo global exacto del error cuadratico ponderado, en lugar de una aproximacion iterativa. Segun los datos del autor, esto mejora la perplejidad media en WikiText-2 de 26,4261 (Q6_K estandar) a 25,8853, manteniendo compatibilidad total con llama.cpp sin modificaciones.

El modelo base tiene 4.112.079.360 parametros, soporta ingles y chino, y se distribuye bajo licencia Apache 2.0. Es relevante ahora porque combina una ventana de contexto y capacidades de agente propias de un modelo de 4B con un artefacto cuantizado que conserva mejor la distribucion de salida que una cuantizacion Q6_K convencional, lo que reduce el coste de validacion en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer del modelo base; sin detalle en la informacion) |
| Parametros totales | 4.112.079.360 |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K-OPT (GGUF, bloques `block_q6_K`); el repo incluye tambien BF16 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`); el repo publica ademas `*-BF16.gguf` |

## Arquitectura y entrenamiento

El modelo base Spark-X2.6-4B conserva exactamente la misma arquitectura que su predecesor Spark-X2.5-4B, segun la model card, y las mejoras de capacidad provienen de un post-entrenamiento revisado. La informacion disponible no detalla el tipo de arquitectura interna, numero de capas, dimensiones, cabezas de atencion ni el volumen o composicion del dataset de entrenamiento, ni si se emplearon tecnicas concretas de RLHF, DPO o refuerzo. Si se indica que el repositorio es una copia modernizada de `XHToken/Spark-X2.6-4B` con el "thinking effort" por defecto configurado en `low`, lo que implica soporte de modo de razonamiento mediante etiquetas think.

En cuanto al proceso de cuantizacion, cada superbloque de 256 pesos se almacena como una escala FP16 `d16`, 16 subescalas enteras de 8 bits `d8[0..15]` y 256 valores enteros de 6 bits `d6[i]`, reconstruyendo el peso como `d16 · d8[⌊i/16⌋] · d6[i]`. El cuantizador minimiza el error cuadratico ponderado `E = Σ a_i² (a_i − d16 · d8 · d6)²` sobre todos los `d16` FP16 finitos, `d8 ∈ [−128, 127]` y `d6 ∈ [−32, 31]`. La busqueda se hace sobre `d16`: para una subescala fija `s` el `d6` optimo es el redondeo de `a_i / s`, se establece una cota superior con el bloque todo-ceros y un barrido de 48 escalas, se poda por cotas inferiores estrictas subbloque a subbloque y las comparaciones cercanas a empate se resuelven con aritmetica entera exacta, de modo que el resultado no depende del compilador, del nivel de optimizacion ni del numero de hilos. Todos los valores de la tabla de resultados mantienen el `attn_gate` en BF16.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento con modo de pensamiento, controlable mediante el parametro de esfuerzo de razonamiento (el repo fija `low` por defecto) y etiquetas think.
- Programacion y generacion de codigo: la model card menciona mejoras sustanciales en tareas de codigo respecto a Spark-X2.5-4B.
- Orientado a agentes y tareas de agente en entornos reales (el titulo de la model card se refiere explicitamente a "on-device agents for real-world tasks").
- Multilingue en ingles y chino.
- Compatible con endpoints de Hugging Face (`endpoints_compatible` en los tags del Hub).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de agente en dispositivo: el modelo esta disenado para "on-device agents", por lo que es adecuado para aplicaciones de escritorio o moviles que necesitan ejecutar tareas de agente sin depender de la nube; la cuantizacion Q6_K-OPT reduce el peso a un tamano manejable manteniendo fidelidad distribucional cercana al original.
- Generacion asistida de codigo en herramientas de desarrollo: la model card reporta mejoras sustanciales en codigo frente a la generacion anterior, y la cuantizacion en GGUF permite integrarlo en extensiones de IDE que corren sobre llama.cpp.
- Razonamiento multi-paso con modo thinking: el control de esfuerzo de razonamiento permite ajustar el coste entre respuestas rapidas (esfuerzo bajo) y cadenas de razonamiento largas, util en tareas de planificacion o analisis.
- Atencion al cliente y chat multilingue en ingles y chino: el tag `conversational` y el soporte de ambos idiomas lo hacen apto para bots de atencion en mercados angloparlantes y sinofonos.
- Evaluacion y comparacion de metodos de cuantizacion: el repositorio publica el script `q6k_opt_quantize.py` y metricas de PPL y KLD frente a Q6_K y Q8_0, por lo que sirve como caso de estudio reproducible para quien investiga cuantizacion de bajo bit.
- Despliegue en infraestructura con endpoints compatibles con Hugging Face: los tags del Hub indican `endpoints_compatible`, lo que facilita subir el artefacto GGUF a un endpoint gestionado sin adaptar el pipeline.
- Investigacion en modelos compactos de 4B: el modelo sirve como referencia de una familia que compite en el segmento de modelos pequenos con foco en despliegue local.

## Benchmarks y rendimiento

Los unicos datos cuantitativos publicados en la informacion disponible son metricas de degradacion por cuantizacion evaluadas sobre el conjunto de test completo de WikiText-2 para `XHToken/Spark-X2.6-4B` (las tres cuantizaciones conservan el `attn_gate` en BF16):

| Metrica | Q6_K-OPT | Q6_K | Q8_0 |
|---|---|---|---|
| Mean PPL | 25,885301 ± 0,235797 | 26,426114 ± 0,241382 | 26,288162 ± 0,240214 |
| Mean KLD | 0,022577 ± 0,000222 | 0,023148 ± 0,000287 | 0,004466 ± 0,000113 |
| 99,9% KLD | 0,780640 | 0,862982 | 0,231163 |
| RMS Δp | 3,294 ± 0,039 % | 3,369 ± 0,037 % | 1,491 ± 0,035 % |
| Same top p | 93,283 ± 0,064 % | 93,326 ± 0,064 % | 97,302 ± 0,041 % |

Lectura de los datos: Q6_K-OPT reduce la perplejidad media un 2,05 % respecto a Q6_K estandar (de 26,4261 a 25,8853), baja el KLD medio de 0,023148 a 0,022577 y mejora claramente la cola del KLD (99,9% en 0,7806 frente a 0,8630) y el RMS Δp (3,294 % frente a 3,369 %). En cambio, Q8_0 sigue siendo netamente mejor en fidelidad distribucional (KLD medio 0,004466), a cambio de mayor tamano.

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; la model card menciona una grafica `benchmark.svg` pero los numeros no aparecen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.112.079.360 parametros, un GGUF Q6_K-OPT ocupa en torno a 3,5-4 GB de pesos (6 bits por peso mas escalas); el repo completo ocupa 11,6 GB porque incluye tambien el archivo BF16 (cuyos pesos rondarian los 8,2 GB). Con KV cache y overhead del runtime, prever del orden de 5-6 GB de VRAM para contexto moderado.
- GPU recomendadas: las cuantizaciones Q6_K-OPT son practicas en tarjetas consumer de 8 GB o superiores (RTX 3060 8 GB, RTX 4060 Ti 8/16 GB, RTX 4070, RTX 4080, RTX 4090); para produccion en servidor se puede usar A100, H100 o L40S, aunque el tamano del modelo no las exige.
- Cabe en GPU consumer: si, en cualquier GPU con 8 GB o mas de VRAM; el archivo BF16 completo exigiria del orden de 10 GB o mas y no cabria en tarjetas de 8 GB.
- Opciones de despliegue: llama.cpp (el autor indica explicitamente que el archivo carga en llama.cpp sin modificar), Ollama y otros servidores compatibles con GGUF; vLLM y TGI requeririan pesos en safetensors/BF16 del modelo base.
- Latencia y throughput: no disponible. El autor solo documenta determinismo del proceso de cuantizacion, no metricas de inferencia.

## Comparativa con modelos similares

La informacion disponible no permite comparar con otros modelos de la misma categoria mas alla de las propias variantes de cuantizacion del mismo modelo base. La comparativa de cuantizaciones (PPL, KLD, RMS Δp y same top p) ya se ha presentado en la seccion de benchmarks. Para el modelo base, el autor solo indica que Spark-X2.6-4B compite en el segmento de modelos compactos para despliegue en dispositivo, pareciendo mejoras frente a Spark-X2.5-4B; no hay tablas con otras familias.

## Limitaciones y advertencias

- Datos incompletos: no se documenta la arquitectura interna (capas, dimensiones, tipo de atencion), ni el numero o composicion de tokens de entrenamiento, ni el procedimiento de post-entrenamiento.
- Ventana de contexto: no disponible, critico si se piensa en tareas de agente con contexto largo.
- Idiomas: solo ingles y chino; el rendimiento en castellano no esta garantizado y no hay evaluaciones publicadas.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; los modelos de 4B suelen ser mas vulnerables en razonamiento factual.
- Sesgos: no se documentan analisis de sesgo.
- Compatibilidad de cuantizacion: el archivo depende de llama.cpp sin modificaciones, pero otras herramientas que asuman parametros de bloque Q6_K generados de forma estandar pueden producir resultados sospechosamente peores, ya que solo se comparten el formato `block_q6_K`, no los parametros elegidos.
- Licencia Apache 2.0: permite uso comercial sin restricciones relevantes, con las obligaciones habituales de atribucion.
- Al ser una cuantizacion comunitaria, la reproducibilidad depende de que el archivo `q6k_opt_quantize.py` y las condiciones de ejecucion se mantengan accesibles.
- El "thinking effort" por defecto es `low` en este repositorio: para tareas que exijan razonamiento profundo hay que subirlo explicitamente o los resultados pueden ser mas pobres de lo esperado.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/daydreamwarrior/Spark-X2.6-4B-Q6_K-OPT-GGUF
- Modelo base: https://huggingface.co/daydreamwarrior/Spark-X2.6-4B
- Modelo original: https://huggingface.co/XHToken/Spark-X2.6-4B
- Slack (Tokenspark): https://join.slack.com/t/tokenspark/shared_invite/zt-432qf8l2f-5~dLyXv8uETr0P0UuC07nw
- Discord: https://discord.gg/kTDE2Hg8aw
- YouTube: https://www.youtube.com/@SparkLLM
- dev.to: https://dev.to/sparkllm
- Bluesky: https://bsky.app/profile/sparkllm.bsky.social
- X: https://x.com/sparkllm
- Zhihu: https://www.zhihu.com/people/zhiikz7qh7m
