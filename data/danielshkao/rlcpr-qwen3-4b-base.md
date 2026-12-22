# DanielSHKao/RLCPR-Qwen3-4B-Base

## Resumen

RLCPR-Qwen3-4B-Base es un checkpoint de ajuste fino mediante aprendizaje por refuerzo (RL) del modelo Qwen3-4B-Base, publicado por el autor DanielSHKao bajo el proyecto RLCPR. Corresponde al paso de entrenamiento global 600 de un proceso de RL y se distribuye como pesos completos en BF16 consolidados desde cuatro shards FSDP, listos para su uso con Hugging Face Transformers sin necesidad de fusionar adaptadores.

El modelo parte de la arquitectura Qwen3 de 4B parámetros (4.411.424.256 pesos segun los metadatos del Hub) y hereda la licencia Apache 2.0 del modelo base. Su relevancia es limitada y experimental: se trata de una publicacion con 78 descargas y sin resultados de benchmarks declarados, orientada a reproducir o continuar el trabajo de investigacion del proyecto RLCPR mas que a un uso productivo inmediato.

La model card no incluye informacion sobre la longitud de contexto, la composicion del dataset de entrenamiento ni el algoritmo concreto de RL empleado, por lo que muchos parametros de la ficha quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B-Base, ajustado con RL) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; cuantizacion a GGUF/INT8 no documentada) |
| Idiomas soportados | Ingles (segun metadatos y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, pesos completos en shards; sin adaptadores) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen3-4B-Base y ha sido modificado mediante aprendizaje por refuerzo (RL) por el proyecto RLCPR. El checkpoint publicado corresponde al paso global 600 (`global_step_600`) de ese proceso de entrenamiento. Los pesos se exportaron desde cuatro shards FSDP consolidados a BF16 en Safetensors.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, la funcion de recompensa, el algoritmo de RL concreto ni si hubo etapas adicionales de SFT o DPO. El repositorio del proyecto (GitHub) es la referencia indicada para el codigo de entrenamiento, pero el estado del optimizador y los datos de entrenamiento no se incluyen en esta release.

## Capacidades

- Generacion de texto autoregresiva en ingles, con el ejemplo de carga y completion proporcionado en la model card.
- Hereda las capacidades del modelo base Qwen3-4B-Base, aunque la model card no detalla cuales se conservan tras el RL.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Capacidades especiales (modo thinking, vision, audio): no documentadas en la model card.

## Casos de uso

- Investigacion en aprendizaje por refuerzo: el checkpoint sirve para reproducir o continuar experimentos del proyecto RLCPR, comparando el paso 600 con el modelo base Qwen3-4B-Base para medir el efecto del RL.
- Evaluacion comparativa de checkpoints intermedios: util para analizar la evolucion de la calidad durante el entrenamiento RL en tareas de generacion de texto en ingles.
- Generacion de texto en ingles en entornos de laboratorio: el ejemplo de completion (`"The capital of France is"`) ilustra su uso basico con `transformers>=4.51.0` y `accelerate`.
- Punto de partida para ajuste fino posterior: al ser pesos completos en BF16 con licencia Apache 2.0, puede servir como base para SFT adicional en dominios especificos.
- Pruebas de infraestructura de inferencia: util para validar pipelines con TGI o endpoints compatibles, dado que el modelo esta etiquetado como `text-generation-inference` y `endpoints_compatible`.
- Estudio de sesgos y comportamiento post-RL: permite analizar como el ajuste por refuerzo altera las respuestas del modelo base en comparacion directa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica explicitamente que no se reclaman puntuaciones de benchmark y que los resultados pueden ser inexactos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,8 GB solo para pesos, mas overhead de activaciones y KV cache (estimacion tipica de 10-12 GB en total para contexto moderado).
- GPU recomendadas: A100 40GB, H100, L40S o cualquier GPU con al menos 16 GB de VRAM para BF16.
- Compatibilidad con GPU de consumo: cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB) en BF16; en GPUs de 8-12 GB seria necesario cuantizar, aunque no se documentan pesos cuantizados en esta release.
- Opciones de despliegue: Hugging Face Transformers con `accelerate` (soporte oficial documentado); TGI y endpoints compatibles segun los tags del Hub. No se documenta soporte para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| RLCPR-Qwen3-4B-Base | 4,41B | no disponible | Apache 2.0 | Checkpoint RL paso 600, solo ingles, sin benchmarks |
| Qwen/Qwen3-4B-Base | ~4B | no disponible en esta informacion | Apache 2.0 | Modelo base original del que deriva |
| Otros fine-tunes de Qwen3-4B | ~4B | variable | variable | No disponibles en la informacion proporcionada |

## Limitaciones y advertencias

- La model card advierte explicitamente de que las salidas pueden ser inexactas y recomienda evaluar el modelo para el uso previsto.
- No hay benchmarks publicados, por lo que no existe evidencia cuantitativa de mejora frente al modelo base.
- Solo se declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- La longitud de contexto no esta especificada en la informacion disponible.
- Es un checkpoint intermedio (paso 600) de un proceso de RL; no se garantiza que sea la version final ni la mejor del entrenamiento.
- No se incluyen datos de entrenamiento, estado del optimizador ni codigo en la release; la reproducibilidad depende del repositorio externo.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3-4B-Base conviene revisar tambien las condiciones del modelo upstream.
- El uso en produccion no esta respaldado por evaluaciones publicadas; se recomienda tratar este modelo como experimental.

## Enlaces

- Hugging Face: https://huggingface.co/DanielSHKao/RLCPR-Qwen3-4B-Base
- Repositorio del proyecto: https://github.com/DanielSHKao/RLCPR
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
