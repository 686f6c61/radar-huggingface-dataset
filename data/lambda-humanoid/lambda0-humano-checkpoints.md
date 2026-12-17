# lambda-humanoid/lambda0-humano-checkpoints

## Resumen

λ₀ HUMANO Checkpoints es una colección de ocho checkpoints de inferencia publicados por lambda-humanoid para el benchmark HUMANO de robótica humanoide, centrados en tareas de loco-manipulación. Cada checkpoint corresponde a una suite independiente del benchmark (Basic, Advanced, Movement, Object, Goal, Condition, Spatial y Long) y se ha obtenido mediante post-entrenamiento a partir del checkpoint de mid-training Stage-II `lambda-humanoid/lambda0-midtrain-100k`.

El modelo base λ₀ tiene 2B parámetros y utiliza un backbone VLM Qwen3.5 que permanece congelado durante el ajuste fino por suite. El entrenamiento emplea 20.000 pasos de optimización con batch global de 128, predicción de velocidad y un contrato de acción y propiocepción `robot_sonic_dex3` de 46 dimensiones de propiocepción y 78 dimensiones de acción. El repositorio ocupa 76,5 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en que proporciona checkpoints autocontenidos listos para inferencia en un pipeline de robótica concreto, con estadísticas de normalización por suite (`q01/q99`) calculadas estrictamente sobre el split de entrenamiento de cada suite, lo que facilita la reproducibilidad y la evaluación comparativa en tareas de manipulación con humanoides.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone VLM Qwen3.5 congelado con cabeza de predicción de velocidad para robótica |
| Parametros totales | 2B (modelo λ₀) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los checkpoints parten del modelo λ₀ de 2B parámetros inicializado desde `lambda-humanoid/lambda0-midtrain-100k` (Stage-II mid-training). Sobre esa base se realiza un post-entrenamiento independiente por cada suite del benchmark HUMANO, manteniendo el backbone VLM Qwen3.5 congelado (`--freeze_vlm`). El objetivo de entrenamiento es predicción de velocidad, con 20.000 pasos de optimización y batch global de 128 en todas las suites.

El contrato de observación y acción es `robot_sonic_dex3` (identificador 5), con 46 dimensiones de propiocepción y 78 dimensiones de acción. Cada subdirectorio de suite incluye `model.safetensors`, `config.json`, `processor_config.json`, `tokenizer.json`, `tokenizer_config.json`, `chat_template.jinja` y un `data_bundle` con `manifest.json` y estadísticas de normalización `q01/q99` calculadas solo sobre el split de entrenamiento de esa suite, con protección `scale=1.0` en las dimensiones constantes del pulgar (64 y 71).

## Capacidades

- Generación de acciones de loco-manipulación para robots humanoides en el espacio de acción `robot_sonic_dex3` (78D) a partir de observaciones propioceptivas de 46D.
- Ejecución de políticas especializadas por suite: Basic, Advanced, Movement, Object, Goal, Condition, Spatial y Long.
- Procesamiento multimodal mediante el backbone VLM Qwen3.5 congelado (tokenizador y processor incluidos por checkpoint).
- Inferencia autocontenida por suite, con normalización específica calculada sobre el split de entrenamiento correspondiente.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingüe en la información disponible.

## Casos de uso

- Evaluación reproducible en el benchmark HUMANO: cargar cada checkpoint de suite y ejecutar la política sobre el split de test correspondiente, aprovechando las estadísticas `q01/q99` incluidas para normalizar observaciones de forma consistente.
- Manipulación de objetos con humanoides: usar el checkpoint `object/` para políticas entrenadas específicamente en tareas de interacción con objetos dentro del contrato `robot_sonic_dex3`.
- Navegación y desplazamiento: emplear el checkpoint `movement/` para tareas de locomoción del humanoide con observaciones propioceptivas de 46D.
- Tareas de razonamiento espacial: aplicar el checkpoint `spatial/` en escenarios que requieren localización y relación espacial entre el robot y el entorno.
- Tareas de larga duración: utilizar el checkpoint `long/` para episodios extendidos donde la política debe mantener coherencia a lo largo de múltiples pasos.
- Investigación en post-entrenamiento robótico: partir de estos checkpoints como referencia para comparar estrategias de ajuste fino con backbone VLM congelado frente a ajuste completo.
- Integración en pipelines de simulación: desplegar los checkpoints en entornos simulados compatibles con el contrato de acción `robot_sonic_dex3` para validar políticas antes de transferencia a hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio completo ocupa 76,5 GB, repartido entre ocho checkpoints de suite; cada suite se puede descargar de forma independiente con `--include "<suite>/*"`.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del tamaño efectivo del checkpoint por suite y del backbone VLM Qwen3.5.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan frameworks específicos (vLLM, llama.cpp, Ollama, TGI) en la información disponible; los checkpoints incluyen `config.json`, `processor_config.json` y tokenizador para carga estándar con bibliotecas de Hugging Face.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas de loco-manipulación para humanoides con backbone VLM).

## Limitaciones y advertencias

- Cada checkpoint está especializado en una única suite del benchmark HUMANO; no se debe esperar generalización entre suites sin evaluación previa.
- El backbone VLM Qwen3.5 está congelado durante el post-entrenamiento, por lo que las capacidades lingüísticas y visuales del modelo no se han adaptado específicamente a las tareas robóticas.
- Las estadísticas de normalización `q01/q99` están calculadas sobre el split de entrenamiento de cada suite; aplicarlas fuera de esa distribución puede degradar el rendimiento.
- El contrato de acción y propiocepción está fijado a `robot_sonic_dex3` (46D/78D); no es directamente transferible a otras morfologías o espacios de acción sin reentrenamiento.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de distribución en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales específicas del proyecto.
- No se proporcionan datos de latencia, throughput ni requisitos de hardware verificados para producción.

## Enlaces

- Hugging Face: https://huggingface.co/lambda-humanoid/lambda0-humano-checkpoints
- Checkpoint de mid-training: https://huggingface.co/lambda-humanoid/lambda0-midtrain-100k
- Benchmark HUMANO (repositorio): https://github.com/Symbiosis-Robotics/HUMANO
