# MECHANISIS/Ternary-Bonsai-2.5-27B-Uncensored-GGUF

## Resumen

Ternary-Bonsai-2.5-27B-Uncensored-GGUF es una distribucion cuantizada en formato PTQ1_0 (ternario) del modelo Ternary-Bonsai-2.5-27B, publicado por el usuario MECHANISIS sobre el GGUF base de prism-ml. El modelo se presenta como una variante "uncensored": elimina el comportamiento de rechazo del modelo original mediante una reproyeccion de residuos integrada directamente en los codigos ternarios, sin cambiar el tamano del fichero (5.993.834.848 bytes) ni las escalas de bloque FP16.

La relevancia tecnica esta en el metodo: en lugar de aplicar un adaptador LoRA en tiempo de inferencia, el bake compacto modifica 12.461.746 codigos ternarios en 36 matrices residuales (capas 27–44), preservando todos los bytes fuera de esas matrices. El resultado es un unico GGUF autónomo que mantiene el rendimiento del modelo base (81,2% en MMLU frente al 80,2% del original) y anula las respuestas de rechazo en el conjunto de prueba del autor (0/24 frente a 24/24 del upstream).

El modelo es de generacion de texto, se ejecuta con llama.cpp (requiere el fork de PrismML) y esta pensado para despliegue local en hardware de consumo gracias a su cuantizacion ternaria. La licencia declarada es Apache 2.0. No se dispone de informacion sobre arquitectura interna, idiomas o datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, inferido del pipeline text-generation; no confirmado en la informacion) |
| Parametros totales | 2.162.688 (segun safetensors del repo); el nombre comercial indica 27B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 (ternaria, 1 bit por peso aproximadamente); adaptador LoRA GGUF de 8,67 MB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); tamano del fichero PTQ1_0: 5.993.834.848 bytes |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo base (tipo de transformer, numero de capas, atencion, etc.). El nombre "Ternary-Bonsai-2.5-27B" sugiere un modelo de 27B de parametros cuantizado a ternario (PTQ1_0), pero el recuento de parametros del repo safetensors (2.162.688) no es coherente con esa cifra y probablemente corresponde a un subconjunto o a un artefacto de la metadata.

El aspecto tecnico destacable es el "compact bake": una reproyeccion de residuos aplicada en las capas 27–44 que modifica 12.461.746 codigos ternarios en 36 matrices, manteniendo intactos la cabecera del GGUF, todas las escalas de bloque FP16 y los bytes fuera de esas matrices. Ademas del GGUF compacto, el repo incluye un adaptador LoRA de 8,67 MB que se aplica en tiempo de inferencia sobre el PTQ1_0 original con escala 1,25. No se detallan los datos de entrenamiento, el numero de tokens ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, uso con `llama-cli -cnv`).
- Modo "uncensored": el autor reporta 0/24 rechazos en un conjunto de prompts de rechazo, frente a 24/24 del modelo original.
- Razonamiento y conocimiento general: 81,2% en una muestra de 500 preguntas de MMLU.
- Soporte de adaptador LoRA en tiempo de inferencia (escala 1,25) sobre el PTQ1_0 original.
- Ejecucion local con llama.cpp mediante el fork de PrismML.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingüismo.

## Casos de uso

- Despliegue local de un modelo conversacional sin filtros: el GGUF ternario de ~6 GB permite ejecutar el modelo en equipos con GPU de consumo, usando `llama-cli -m ... -ngl 99 -cnv` con el fork de PrismML de llama.cpp.
- Investigacion sobre cuantizacion ternaria: el fichero permite estudiar el impacto de PTQ1_0 en calidad (81,2% MMLU) y comparar con el modelo original y la variante LoRA.
- Experimentacion con edicion de pesos: el "compact bake" sobre 36 matrices residuales sirve como caso de estudio de modificacion directa de codigos ternarios sin alterar escalas FP16.
- Generacion de texto creativo sin restricciones de contenido: el modo uncensored es adecuado para entornos controlados donde se requiere ausencia de rechazos.
- Pruebas de robustez y seguridad: util para evaluar clasificadores de rechazo y medir la eficacia de tecnicas de "uncensoring" en modelos cuantizados.
- Evaluacion comparativa de adaptadores: el repo incluye tanto el bake compacto como el LoRA de 8,67 MB, lo que permite comparar ambas estrategias de modificacion en el mismo modelo base.
- Prototipado offline: al ser un unico fichero GGUF autonomo, se puede distribuir y ejecutar sin conexion en entornos aislados.

## Benchmarks y rendimiento

| Benchmark | Compact PTQ1_0 (este repo) | Original PTQ1_0 | LoRA (escala 1,25) |
|---|---|---|---|
| MMLU (muestra 500) | 406/500 (81,2%) | 401/500 (80,2%) | 80,2% |
| Refusal screen (24 prompts) | 0/24 | 24/24 | no disponible |
| Prompts ordinarios (24) | 0/24 rechazos | 0/24 rechazos | no disponible |

En preguntas emparejadas, el build compacto gano 10 respuestas correctas y perdio 5 respecto al original (McNemar exacto p = 0,30). Las 48 respuestas del build compacto fueron no vacias y no degeneradas; el limite de 48 tokens trunco 24/24 y 23/24 respuestas respectivamente. Estas clasificaciones corresponden a la respuesta de apertura.

## Requisitos de hardware

- VRAM estimada: el fichero PTQ1_0 ocupa 5,99 GB, por lo que la inferencia completa requiere aproximadamente 6–8 GB de VRAM segun overhead de contexto y backend.
- GPU recomendadas: no se especifican en la informacion; por tamano, cabe en GPU de consumo con 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4070) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: si, con al menos 8 GB de VRAM para el fichero completo; con `-ngl 99` se descargan todas las capas a GPU.
- Opciones de despliegue: llama.cpp mediante el fork de PrismML (release prism-b12128-d7b2896), con `llama-cli`. No se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-Uncensored (este) | 27B (nominal) | no disponible | 81,2% (muestra 500) | Apache 2.0 | GGUF en HF |
| Ternary-Bonsai-2.5-27B (prism-ml, original) | 27B (nominal) | no disponible | 80,2% (muestra 500) | no disponible en la informacion | GGUF en HF |
| Ternary-Bonsai-2.5-27B-Uncensored-LoRA-GGUF | 27B (nominal) | no disponible | 80,2% (muestra 500) | Apache 2.0 | GGUF + LoRA en HF |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es "uncensored": anula los rechazos, lo que implica riesgo de generar contenido danino, ilegal o no apto para produccion sin moderacion externa.
- Los benchmarks se basan en muestras pequenas (500 preguntas de MMLU, 24 prompts de rechazo) y en clasificaciones de respuesta de apertura truncadas a 48 tokens; no son concluyentes.
- El recuento de parametros del repo safetensors (2.162.688) no coincide con el nombre comercial (27B); conviene verificar el modelo base antes de usarlo.
- No hay informacion sobre sesgos, idiomas soportados, contexto maximo ni datos de entrenamiento.
- Requiere un fork especifico de llama.cpp (PrismML); no es compatible con llama.cpp upstream sin verificar.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo sin filtros puede incumplir normativas locales.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- El bake compacto modifica pesos del modelo original; los resultados pueden no transferirse a otros prompts o dominios.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/MECHANISIS/Ternary-Bonsai-2.5-27B-Uncensored-GGUF)
- [Modelo base prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- [Variante LoRA](https://huggingface.co/AtomicChat/Ternary-Bonsai-2.5-27B-Uncensored-LoRA-GGUF)
- [Metricas y checksums del LoRA](https://huggingface.co/datasets/AtomicChat/Ternary-Bonsai-2.5-27B-Uncensored-LoRA-GGUF-metrics)
- [Fork de llama.cpp de PrismML](https://github.com/PrismML-Eng/llama.cpp/releases/tag/prism-b12128-d7b2896)
- [Guia para ejecutar Bonsai 2.5 Uncensored localmente](https://atomic.chat/blog/guides/how-to-run-bonsai-2-5-uncensored-locally)
- [Guia del Bonsai 2.5 original](https://atomic.chat/blog/guides/how-to-run-bonsai-2-5-locally)
- [Atomic Chat](https://atomic.chat/)
- [Discord de Atomic Chat](https://discord.gg/8wGSsvmg4V)
- [GitHub de Atomic Chat](https://github.com/AtomicBot-ai/Atomic-Chat)
- [X de Atomic Chat](https://x.com/atomic_chat_hq)
