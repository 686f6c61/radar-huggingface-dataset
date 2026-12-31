# harness-hub/Qwen3.8-Flash-Next-pi-adapted-GGUF

## Resumen

Qwen3.8-Flash-Next-pi-adapted-GGUF es una cuantización Q8_0 en formato GGUF del adaptador LoRA `harness-hub/Qwen3.8-Flash-Next-pi-adapted`, que a su vez se entrenó con aprendizaje por refuerzo dentro del harness pi sobre el modelo base `Qwen/Qwen3.8-Flash-Next`. El adaptador está fusionado en los pesos BF16 del modelo base antes de la cuantización y dividido en cinco shards de aproximadamente 190 GB en total. También se distribuye el LoRA por separado en F16 (23 MB) para aplicarlo con `--lora` de llama.cpp sobre un GGUF del modelo base.

El objetivo del adaptador es reducir la verbosidad y el uso de herramientas en tareas de agentes: según su model card, mantiene resultados dentro del ruido estadístico en Terminal-Bench 2.1 con entre un 20 % y un 30 % menos de tokens de salida y entre un 13 % y un 24 % menos de llamadas a herramientas por tarea resuelta, mientras que en SWE-bench Pro (hard 51) cae entre 3 y 5 puntos con un 25 % a 26 % menos de tokens en los niveles `low` y `xhigh`. Un mismo adaptador funciona en los tres niveles de esfuerzo de razonamiento (`low`, `medium` y `xhigh`).

La relevancia actual es práctica: permite servir un modelo de razonamiento multimodal (pipeline `image-text-to-text`, aunque el tower de visión no se incluye en estos GGUF) con llama.cpp a 256k de contexto y un perfil de gasto de tokens menor, lo que reduce coste por tarea en flujos de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención completa e híbrida (el LoRA actúa sobre las 12 capas de atención completa); modelo base Qwen3.8-Flash-Next |
| Parametros totales | no disponible (el tamaño del recuento no está verificado; el repo GGUF fusionado ocupa unos 190 GB en Q8_0) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256k, según la configuración de evaluación y de ejemplo de llama.cpp) |
| Tipos de cuantizacion | Q8_0 (modelo fusionado, en 5 shards); LoRA en F16 (rank 32, alpha 64) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community 1.0 (`qwen-community-1.0`, etiquetada como "other" en los tags) |
| Formato de pesos | GGUF (modelo fusionado cuantizado y LoRA F16 para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre las proyecciones q, k, v y o de las 12 capas de atención completa del modelo base Qwen3.8-Flash-Next (48 proyecciones en total). Se entrenó con aprendizaje por refuerzo dentro del harness pi y se entrenó de forma simultánea para los tres niveles de `reasoning_effort` (`low`, `medium` y `xhigh`), de modo que un único adaptador cubre todos los niveles sin cambiar de checkpoints. El proceso de fusión se realizó con `merge_and_unload` de PEFT: W + (alpha / r) · B·A en float32 y posterior conversión a BF16.

La conversión a GGUF se hizo con `convert_hf_to_gguf.py` de llama.cpp (commit `525dba5653262812d0a607e9ef1d81a9c74a2fee`) directamente desde el checkpoint fusionado a Q8_0, con un tamaño máximo de 45 GB por shard. El LoRA se convirtió con `convert_lora_to_gguf.py` al mismo commit. Solo se incluye la parte de texto: el tower de visión no está en estos archivos. La plantilla de chat embebida es la del modelo base y lee el parámetro `reasoning_effort`. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento con tres niveles de esfuerzo configurables (`low`, `medium`, `xhigh`) mediante `reasoning_effort`.
- Uso de herramientas (tool calling / function calling) y ejecución de tareas de agentes multi-paso, con reducción de llamadas a herramientas por tarea resuelta frente al modelo base.
- Ingeniería de software automatizada: el adaptador se evalúa en SWE-bench Pro (hard 51) y en entornos de terminal (Terminal-Bench 2.1).
- Integración nativa con el harness pi mediante el paquete `pi-llama` (`pi install git:github.com/huggingface/pi-llama`).
- Capacidad multimodal declarada en el pipeline (`image-text-to-text`), aunque los GGUF publicados no incluyen el tower de visión.
- Capacidades multilingües: no disponible.
- Modo de razonamiento interno: la model card menciona el entrenamiento con etiquetas think del modelo base; no se detalla el comportamiento específico en el adaptador.

## Casos de uso

- Agentes de terminal: el modelo mantiene los resultados de Terminal-Bench 2.1 dentro del ruido estadístico del base (−4,3 / +0,4 / +1,6 puntos en `low` / `medium` / `xhigh`) con hasta un 30 % menos de tokens de salida, por lo que es adecuado para bucles de agente en entornos de shell donde el coste por tarea importa.
- Automatización de ingeniería de software: sirve en tareas de SWE-bench Pro con 14 % a 27 % menos llamadas a herramientas en todos los niveles, útil en pipelines de resolución de issues o parches donde se busca menor número de pasos.
- Despliegue local con llama.cpp: el GGUF fusionado Q8_0 se sirve con `llama serve` a 256k de contexto, apropiado para entornos con GPU de datacenter donde se prefiere un binario nativo sin pila de servidores Python.
- Adaptación sobre GGUF de terceros: el LoRA F16 de 23 MB se aplica con `--lora` sobre cuantizaciones del base como `unsloth/Qwen3.8-Flash-Next-GGUF`, útil cuando se quiere cambiar de cuantización sin volver a fusionar.
- Orquestación con el harness pi: se integra con `pi --model llama-cpp/flash-pi` para agentes que ya usan el harness, sin cambios en la lógica del agente.
- Selección de coste por nivel de esfuerzo: permite configurar `low` para tareas rutinarias y `xhigh` para las complejas con el mismo checkpoint, simplificando la gestión de versiones en producción.
- Evaluación de inferencia cuantizada: útil como referencia para comparar el efecto de Q8_0 frente a BF16 en tareas de agentes, aunque los resultados publicados son del LoRA en BF16 con vLLM.

## Benchmarks y rendimiento

Los datos provienen de la evaluación del adaptador servido como LoRA sobre el base BF16 con vLLM, bajo el harness pi (temperatura 1,0, contexto 256k, 64k tokens de salida por llamada al modelo). Los GGUF no se han reevaluado con llama.cpp.

| Benchmark | Nivel | Diferencia frente al base |
|---|---|---|
| Terminal-Bench 2.1 | low | −4,3 puntos |
| Terminal-Bench 2.1 | medium | +0,4 puntos |
| Terminal-Bench 2.1 | xhigh | +1,6 puntos |
| SWE-bench Pro (hard 51) | todos | −3 a −5 puntos (dentro del intervalo del 95 %) |

| Métrica de eficiencia | low | medium | xhigh |
|---|---|---|---|
| Tokens de salida (Terminal-Bench 2.1) | −20 a −30 % | −20 a −30 % | −20 a −30 % |
| Llamadas a herramientas (Terminal-Bench 2.1) | −13 a −24 % | −13 a −24 % | −13 a −24 % |
| Tokens de salida (SWE-bench Pro) | −25 % | no disponible | −26 % |
| Llamadas a herramientas (SWE-bench Pro) | −14 a −27 % | −14 a −27 % | −14 a −27 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo GGUF fusionado ocupa unos 190 GB en Q8_0, repartido en cinco shards de hasta 45 GB cada uno; la carga completa requiere aproximadamente esa cifra de memoria de GPU o de memoria de sistema con descarga de capas a CPU.
- GPU recomendadas: no hay recomendaciones explícitas en la información disponible; por el tamaño del conjunto de pesos, el despliegue en GPU requiere hardware de datacenter con memoria agregada elevada (varias GPU o nodos con NVLink), no una única tarjeta de consumo.
- GPU de consumo: el Q8_0 fusionado no cabe en una RTX 4090 (24 GB) ni en tarjetas de 48 GB; la alternativa es el LoRA F16 de 23 MB aplicado sobre una cuantización más pequeña del base.
- Opciones de despliegue: llama.cpp (`llama serve -hf harness-hub/Qwen3.8-Flash-Next-pi-adapted-GGUF:Q8_0 -c 262144 --jinja`), con soporte de `--lora` para el adaptador separado; la evaluación original se hizo con vLLM sobre el LoRA en BF16.
- Latencia y throughput: no disponible; la model card solo informa de reducciones relativas de tokens de salida (20 % a 30 % en Terminal-Bench 2.1, 25 % a 26 % en SWE-bench Pro en `low` y `xhigh`) y de llamadas a herramientas.

## Comparativa con modelos similares

| Modelo | Formato | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-pi-adapted-GGUF (este) | GGUF Q8_0 + LoRA F16 | 256k | −4,3 / +0,4 / +1,6 pts en Terminal-Bench 2.1; −3 a −5 pts en SWE-bench Pro frente al base | Qwen Community 1.0 | Hugging Face, 5 shards (~190 GB) |
| Qwen3.8-Flash-Next (base, BF16) | safetensors | 256k (configuración de evaluación) | Referencia de comparación en los dos benchmarks citados | Qwen Community 1.0 | Hugging Face |
| Qwen3.8-Flash-Next-pi-adapted (LoRA sin cuantizar) | safetensors LoRA | 256k | Resultados de la model card (evaluado en BF16 con vLLM) | Qwen Community 1.0 | Hugging Face |
| unsloth/Qwen3.8-Flash-Next-GGUF | GGUF | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Los resultados de benchmarks se obtuvieron con el LoRA en BF16 servido con vLLM, no con los GGUF; la model card advierte de que la cuantización Q8_0 puede alterar ligeramente las cifras y que no se ha reevaluado con llama.cpp.
- El LoRA se entrenó y evaluó sobre bases sin cuantizar: el autor indica que no ha evaluado el adaptador sobre bases cuantizadas.
- El LoRA no debe aplicarse sobre el GGUF fusionado Q8_0, que ya lo contiene; hacerlo duplicaría el efecto del adaptador.
- No se incluye el tower de visión: aunque el pipeline declarado es `image-text-to-text`, estos archivos solo contienen el modelo de texto.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; no se han publicado evaluaciones de fiabilidad fuera de los benchmarks de agentes.
- Idiomas soportados: no disponible.
- Licencia: Qwen Community 1.0, con condiciones propias que deben revisarse para uso comercial; la ficha de Hugging Face etiqueta la licencia como "other".
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- El modelo se creado el 29 de diciembre de 2026 y actualizado el 30 de diciembre de 2026; es un artefacto muy reciente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/harness-hub/Qwen3.8-Flash-Next-pi-adapted-GGUF
- Adaptador LoRA original: https://huggingface.co/harness-hub/Qwen3.8-Flash-Next-pi-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Blog post del adaptador: https://huggingface.co/blog/qwen4-harness-adapters
- llama.cpp: https://github.com/ggml-org/llama.cpp
- GGUF del base (referencia para aplicar el LoRA): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Paquete pi-llama: https://github.com/huggingface/pi-llama
