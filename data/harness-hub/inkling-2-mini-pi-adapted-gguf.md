# harness-hub/Inkling-2-Mini-pi-adapted-GGUF

## Resumen

Inkling-2-Mini-pi-adapted-GGUF es la conversión al formato GGUF de un adaptador LoRA denominado "pi", entrenado mediante aprendizaje por refuerzo sobre el modelo base thinkingmachines/Inkling-2-Mini. Lo publica el usuario harness-hub y está pensado específicamente para su uso con llama.cpp, de modo que el adaptador pueda servirse localmente sin depender de vLLM. El repositorio incluye tanto el adaptador LoRA en F16 (unos 27 MB) como una versión fusionada del adaptador con el modelo base y cuantizada a Q8_0 (unos 28 GB).

El objetivo del adaptador no es elevar la precisión máxima del modelo base, sino reducir el coste computacional necesario para alcanzarla: según la model card, el adaptador alcanza la puntuación final del modelo base en Terminal-Bench 2.1 en 25 minutos en lugar de 60, y en SWE-bench Pro en 60 minutos en lugar de 116. Además, reduce el número de llamadas a herramientas entre un 22 % y un 33 % y los tokens de salida entre un 38 % y un 40 % por tarea resuelta.

El modelo base cuenta con 13.369.344 parámetros totales según los safetensors del adaptador, un tamaño muy reducido que lo sitúa en la categoría de modelos pequeños orientados a agentes. La licencia es Apache 2.0 y el formato de pesos es GGUF, lo que facilita su despliegue en entornos locales con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base thinkingmachines/Inkling-2-Mini; adaptador LoRA) |
| Parametros totales | 13.369.344 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (configuración de evaluación y ejemplo de servicio) |
| Tipos de cuantizacion | Q8_0 (fusionado); adaptador en F16; se mencionan IQ4_NL y NVFP4 como alternativas del base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el adaptador original) |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA entrenado con aprendizaje por refuerzo dentro del entorno "pi" sobre el modelo base thinkingmachines/Inkling-2-Mini. El adaptador se distribuye en dos variantes: como LoRA independiente en F16 (aproximadamente 27 MB) que se aplica sobre el GGUF del modelo base, y como modelo fusionado y cuantizado a Q8_0 (aproximadamente 28 GB) que integra el adaptador en los pesos BF16 del base antes de la cuantización.

La conversión se realizó con el script `convert_lora_to_gguf.py` de llama.cpp en el commit `33aeb17f85869279e3821f746bc645357139bc2c`, partiendo de la copia del adaptador bajo los nombres de módulo del checkpoint base (directorio `vllm/`). La versión fusionada se generó con `llama-export-lora` sobre el fichero BF16 de ggml-org/Inkling-2-Mini-GGUF y posteriormente se cuantizó a Q8_0 con `llama-quantize`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el algoritmo de RL empleado.

## Capacidades

- Ejecución de tareas de agente en terminal (Terminal-Bench 2.1) y resolución de incidencias de software (SWE-bench Pro), según las evaluaciones reportadas.
- Uso intensivo de llamadas a herramientas (tool calling) dentro de un harness de agentes, con reducción del número de llamadas respecto al base.
- Razonamiento multi-paso con un esfuerzo de razonamiento configurable (`high`, `none`); el adaptador está entrenado y evaluado con `high`.
- Modo de razonamiento extendido con hasta 32.000 tokens de salida por turno en la configuración de evaluación.
- Generación de código y parches en flujos de trabajo tipo SWE-bench.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de tareas de terminal: el adaptador está entrenado para operar en entornos de línea de comandos y resuelve tareas de Terminal-Bench 2.1 alcanzando la puntuación del base en 25 minutos en lugar de 60, lo que lo hace adecuado para pipelines de CI que ejecutan agentes con presupuesto de tiempo acotado.
- Resolución automática de issues en repositorios: en SWE-bench Pro (hard 51) alcanza la puntuación del base en 60 minutos en lugar de 116, útil para bots que abren pull requests a partir de incidencias.
- Despliegue local en estaciones de trabajo: al distribuirse en GGUF y ejecutarse con llama.cpp, permite servir el agente sin GPU de datacenter, con la versión Q8_0 fusionada de unos 28 GB.
- Agentes con presupuesto de tokens limitado: la reducción del 38-40 % en tokens de salida y del 22-33 % en llamadas a herramientas lo hace apropiado para entornos donde cada token generado cuesta tiempo, como inferencia en CPU o GPU de consumo.
- Integración en el harness pi: se puede instalar el cliente con `pi install git:github.com/huggingface/pi-llama` y apuntarlo al servidor llama.cpp con `pi --model llama-cpp/inkling-pi`.
- Evaluación de adaptadores LoRA sobre modelos pequeños: el repositorio sirve como referencia de conversión de adaptadores a GGUF mediante `convert_lora_to_gguf.py` y `llama-export-lora`.

## Benchmarks y rendimiento

| Benchmark | Modelo base | Adaptador pi | Mejora |
|---|---|---|---|
| Terminal-Bench 2.1 (1 h por tarea, pass@3) | 56,2 % | 70,8 % | +14,6 puntos |
| SWE-bench Pro (hard 51, 2 h por tarea) | 66,7 % | 70,6 % | +3,9 puntos |
| Llamadas a herramientas (Terminal-Bench 2.1) | referencia | -22 % | reducción |
| Llamadas a herramientas (SWE-bench Pro) | referencia | -33 % | reducción |
| Tokens de salida (Terminal-Bench 2.1) | referencia | -38 % | reducción |
| Tokens de salida (SWE-bench Pro) | referencia | -40 % | reducción |

Nota: estos resultados provienen del adaptador servido con vLLM bajo el harness pi (esfuerzo de razonamiento `high`, temperatura 1,0, contexto de 131k, 32k tokens de salida por turno). Los ficheros GGUF no han sido reevaluados a través de llama.cpp y una base cuantizada alterará los resultados. No son comparables con las puntuaciones de la model card de Inkling-2-Mini, que usa otra configuración.

## Requisitos de hardware

- VRAM estimada: la versión fusionada Q8_0 ocupa aproximadamente 28 GB, por lo que requiere al menos 28-32 GB de VRAM para servirse completa en GPU.
- El adaptador LoRA independiente en F16 ocupa unos 27 MB y se suma al peso del GGUF del modelo base.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, la Q8_0 fusionada encaja en GPUs con 32 GB o más.
- GPU de consumo: no se confirma compatibilidad con GPUs de consumo en la información disponible; el tamaño de 28 GB supera la VRAM de la mayoría de tarjetas consumer actuales.
- Opciones de despliegue: llama.cpp mediante `llama serve`, con contexto de 131.072 tokens (`-c 131072`) y alias `inkling-pi`. La evaluación original se realizó con vLLM.
- Latencia y throughput: no disponibles de forma directa; la model card reporta tiempos de resolución por tarea (25 min frente a 60 en Terminal-Bench 2.1; 60 min frente a 116 en SWE-bench Pro).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-pi-adapted (este) | 13.369.344 | 131.072 | Apache 2.0 | GGUF, safetensors | Adaptador RL para agentes, orientado a reducir coste por tarea |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | safetensors | Sin adaptador; referencia de precisión y coste |
| ggml-org/Inkling-2-Mini-GGUF | no disponible | no disponible | no disponible | GGUF | Base cuantizado sobre el que se aplica el LoRA |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks se obtuvieron con vLLM y el harness pi; los GGUF no han sido reevaluados con llama.cpp, por lo que el rendimiento real puede diferir.
- La cuantización del modelo base aleja los pesos de aquellos sobre los que se entrenó el adaptador; la model card recomienda Q8_0 como valor por defecto y advierte de que IQ4_NL y NVFP4 se desvían más.
- El adaptador está entrenado y evaluado con esfuerzo de razonamiento `high`; para esfuerzo `none` se indica usar otro adaptador (preview).
- No se detallan sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini, cuya licencia no se especifica en la información proporcionada.
- El repositorio tiene un tamaño de 27,8 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables para su descarga.
- No se especifican los idiomas soportados ni la composición del dataset de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-GGUF
- Adaptador original: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF del modelo base: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Adaptador preview: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-preview-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Cliente pi para llama.cpp: https://github.com/huggingface/pi-llama
