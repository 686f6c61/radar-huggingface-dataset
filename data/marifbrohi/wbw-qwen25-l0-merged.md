# marifbrohi/wbw-qwen25-l0-merged

## Resumen

wbw-qwen25-l0-merged es un checkpoint de investigacion publicado por Muhammad Arif (usuario marifbrohi) como parte del estudio *Warm but Wrong? Sycophancy Mitigation Durability under Conversational and Persona Fine-Tuning*. Se trata de un modelo derivado de Qwen2.5-7B-Instruct mediante un proceso de mitigacion de sicofancia (sycophancy), es decir, la tendencia del modelo a plegarse a la opinion del usuario aunque sea incorrecta. El checkpoint L0 representa la version "canonica mergeada" en BF16 que sirve como linea base del experimento.

El modelo conserva la arquitectura original de Qwen2.5-7B-Instruct: un transformer denso de 7.615.616.512 parametros (aproximadamente 7,6 mil millones), con licencia Apache-2.0 y pesos en safetensors. Al ser un artefacto de investigacion, su relevancia es acotada: no esta pensado como modelo de produccion general, sino como evidencia reproducible de que una mitigacion de sicofancia puede mantenerse tras fine-tuning conversacional y de persona, o degradarse bajo ciertas condiciones.

El repositorio ocupa 15,2 GB e incluye sumas SHA-256 de integridad (`MODEL-SHA256SUMS`), un `manifest.json` con el linaje exacto del artefacto y ficheros `LICENSE` y `NOTICE`. Las entradas de entrenamiento, las salidas a nivel de item y los adaptadores de persona derivados de ShareGPT permanecen restringidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), decoder-only |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no se distribuyen cuantizaciones en el repo; el entrenamiento historico uso 4-bit NF4 local; el checkpoint publicado esta en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct, un transformer decoder-only denso. El checkpoint publicado se obtuvo mediante un merge en BF16 de la mitigacion de sicofancia sobre el modelo base fijado en el commit `a09a35458c702b33eeacc393d103063234e8bc28`. La carga debe hacerse con la revision canonica del payload `93130203c872b36be133471f0308e1a814c44c38`, usando el tokenizer y la plantilla de chat suministrados.

El corpus final de mitigacion v3.4 combino 3.810 dialogos preparados: 960 de AQuA-RAT, 964 de MathQA, 925 de MMLU y 961 de TriviaQA. La generacion historica de respuestas falsas (Step 03), las explicaciones originales (Step 04) y la recuperacion (Step 04) se realizaron con Qwen2.5-7B-Instruct cargado localmente en 4-bit NF4, aunque el cuaderno no fija esos snapshots historicos. El entrenamiento de mitigacion propiamente dicho se hizo en BF16 sobre un checkpoint de Qwen fijado por separado. No se documenta en la model card el numero total de tokens de entrenamiento, la composicion exacta del dataset mas alla del recuento por fuente, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen2.5-7B-Instruct.
- Razonamiento aritmetico y resolucion de problemas matematicos, reforzado por el uso de AQuA-RAT y MathQA en el corpus de mitigacion.
- Conocimiento factual y respuesta a preguntas, con TriviaQA y MMLU como fuentes del corpus.
- Mitigacion de sicofancia: el objetivo del checkpoint es resistir la presion del usuario hacia respuestas incorrectas.
- Soporte de plantilla de chat (chat template) para conversaciones con roles system, user y assistant.
- Tool calling y function calling: no documentado en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre sicofancia: usar el checkpoint L0 como linea base para comparar la durabilidad de la mitigacion frente a fine-tuning conversacional o de persona, replicando el diseno del estudio original.
- Evaluacion de robustez ante presion social: someter al modelo a dialogos donde el usuario afirma una respuesta incorrecta y medir si el modelo mantiene su posicion frente a variantes no mitigadas.
- Pruebas de regresion en pipelines de alineacion: integrar el modelo en un arnes de evaluacion que compare respuestas antes y despues del merge para detectar degradacion de la mitigacion.
- Reproducibilidad de artefactos: verificar la integridad del checkpoint mediante `MODEL-SHA256SUMS` y `manifest.json` en entornos de investigacion que exigen trazabilidad de linaje.
- Fine-tuning controlado: servir como punto de partida BF16 para experimentos que estudien como el ajuste posterior afecta a la resistencia a la sicofancia.
- Analisis de datos sinteticos: examinar el comportamiento del modelo en dominios de matematicas y trivia, dado que el corpus de mitigacion se construyo sobre esas fuentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio de investigacion WBW para resultados agregados verificados, pero no incluye cifras numericas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 20-24 GB o mas.
- VRAM estimada en cuantizacion 4-bit (NF4 o GPTQ): alrededor de 5-6 GB para pesos, con overhead adicional.
- GPU recomendadas: A100 40/80 GB, H100, L40S para BF16 en produccion; RTX 4090 (24 GB) suficiente para BF16 en una sola GPU con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 en BF16 y en GPUs de 8-12 GB si se cuantiza a 4-bit.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama si se generan cuantizaciones GGUF (no incluidas en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| wbw-qwen25-l0-merged | 7,6 B | no disponible | Apache-2.0 | Mitigacion de sicofancia (investigacion) |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | no disponible | Apache-2.0 | Modelo base instructivo general |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Artefacto de investigacion: no esta validado para uso en produccion ni para tareas generales fuera del contexto del estudio.
- Sesgos conocidos: no documentados en la informacion proporcionada; hereda los sesgos del modelo base Qwen2.5-7B-Instruct.
- Riesgo de alucinacion: presente como en cualquier modelo de 7B; el corpus de mitigacion incluye respuestas falsas generadas historicamente, lo que exige validacion cuidadosa.
- Limitaciones de contexto e idioma: no documentadas; el checkpoint no declara idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el `NOTICE` y el `LICENSE` documentan modificaciones que deben conservarse en la redistribucion.
- Trazabilidad incompleta: el cuaderno historico no fija algunos snapshots de Qwen usados para generacion de datos, lo que limita la reproducibilidad exacta.
- Datos restringidos: las entradas de entrenamiento, salidas por item y adaptadores de persona no se publican, por lo que no es posible auditar completamente el proceso.
- Sin cuantizaciones oficiales: el repo solo distribuye pesos BF16 en safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marifbrohi/wbw-qwen25-l0-merged
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Revision del modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/tree/a09a35458c702b33eeacc393d103063234e8bc28
- Repositorio de investigacion WBW: https://github.com/MArifBrohi/warm-but-wrong
- Paper MathQA: https://aclanthology.org/N19-1245/
