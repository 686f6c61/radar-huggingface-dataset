# dougalldeepmind/2026-12-11-qwen36-0-da-qwen-style-15-noagent

## Resumen

Este repositorio contiene un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo base Qwen/Qwen3.6-27B (revision `8f33b98937c6031bb49e713dee3e8e185aafd26f`). No se trata de un modelo completo, sino de un delta de pesos en formato PEFT que debe combinarse con el modelo base para poder utilizarse. Lo publica el usuario dougalldeepmind como parte de un experimento reproducible de investigacion sobre ajuste constitucional, con fecha de generacion 2026-12-11.

El adaptador se ha entrenado con la receta `sft` sobre una mezcla de datos denominada `da-qwen-style-15-noagent` (version del dataset `6a7dd70d65b95c23be52f57c3702a3f5be240095`, fichero `mixture.jsonl`). Segun la model card, el entrenamiento activa el modo de razonamiento (thinking) del modelo base y emplea una sola epoca con 138 pasos de optimizador. El nombre del repositorio sugiere una variante sin capacidades de agente, aunque la model card no lo desarrolla explicitamente.

La relevancia de esta publicacion es fundamentalmente metodologica: incluye el `train_config.yaml` resuelto y un `training_meta.json` con todos los argumentos y pines necesarios para reproducir el entrenamiento mediante `uv run train --config train_config.yaml`. El tamano del repositorio es de 1,3 GB, coherente con un adaptador LoRA de rango 64 sobre un modelo de 27B de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.6-27B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (max_seq_len de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) + tokenizer + train_config.yaml + training_meta.json |
| Rango LoRA | r=64, alpha=128, dropout=0.05 |
| Modelo base | Qwen/Qwen3.6-27B @ 8f33b98937c6031bb49e713dee3e8e185aafd26f |
| Dataset de entrenamiento | dougalldeepmind/2026-12-11-da-qwen-style-15-noagent-mix @ 6a7dd70d65b95c23be52f57c3702a3f5be240095 (mixture.jsonl) |
| Epocas | 1.0 |
| Learning rate | 1e-4 |
| Batch size / grad accum | 1 / 16 |
| Pasos de optimizador | 138 |
| Thinking mode | activado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.6-27B, un transformer decoder-only del que la informacion proporcionada no detalla la arquitectura interna (atencion, capas, cabezas). El ajuste es un LoRA de rango 64 con alpha 128 y dropout 0.05, entrenado con la receta `sft` (ajuste supervisado clasico sobre pares instruccion-respuesta) durante una sola epoca. El entrenamiento usa batch size 1 con acumulacion de gradiente de 16, learning rate 1e-4, longitud maxima de secuencia de 8192 tokens y un presupuesto de tokens por lote dinamico de 8000, con agregacion de perdida `seq-mean-token-mean`.

La model card indica que la "constitucion" del modelo se hereda de los datos de entrenamiento y no se declara en el lanzamiento, lo que sugiere un trabajo de ajuste constitucional (constitutional AI) cuyo contenido no se explicita. El modo thinking del modelo base esta activo durante el entrenamiento. La procedencia del entrenamiento queda registrada con el comando exacto, el commit del repositorio de codigo (`Lessons_from_constituitional_AFT` @ `7ad349a6...`) y los pines de dataset y modelo base, lo que permite reproducir el proceso. No se documentan datos sobre numero total de tokens vistos, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen3.6-27B, con modo thinking activado durante el ajuste.
- Ajuste supervisado sobre una mezcla de datos de estilo Qwen (`da-qwen-style`), orientado a reproducir el formato de respuesta de esa familia.
- El nombre del repositorio indica una variante "noagent", es decir, sin entrenamiento especifico en capacidades de agente o tool calling.
- Capacidades multilingues: no disponible (no declaradas en la model card).
- Capacidades de vision o audio: no disponible.
- Soporte de tool calling / function calling: no disponible; el sufijo "noagent" sugiere que no se ha entrenado para ello.
- Capacidades especiales (decodificacion especulativa, atencion lineal, etc.): no disponible.

## Casos de uso

- Reproduccion de experimentos de ajuste constitucional: el repositorio incluye el config resuelto y el comando de procedencia, por lo que un investigador puede re-ejecutar el entrenamiento con `uv run train --config train_config.yaml` y comparar resultados con este adaptador como referencia.
- Investigacion sobre mezclas de datos: el adaptador sirve para estudiar el efecto de la mezcla `da-qwen-style-15-noagent` sobre el comportamiento del modelo base, comparando respuestas con y sin el LoRA.
- Prototipado de asistentes de texto en espanol u otros idiomas: combinando el adaptador con el modelo base en un pipeline de transformers o vLLM, se puede evaluar si el ajuste mejora el estilo de respuesta para un dominio concreto.
- Evaluacion de LoRA de bajo coste: con r=64 y una sola epoca, el adaptador es un punto de partida ligero para medir la ganancia de un SFT minimo antes de invertir en entrenamientos mayores.
- Base para ajustes posteriores: al ser un adaptador PEFT, se puede fusionar con el modelo base y aplicar encima otros LoRA o tecnicas como DPO, sirviendo como checkpoint intermedio en una cadena de experimentos.
- Docencia y formacion: el repositorio es un ejemplo completo de trazabilidad de un entrenamiento (pines de dataset, modelo base, commit de codigo, config resuelto), util para ensenar buenas practicas de reproducibilidad en IA open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en si ocupa 1,3 GB, pero la inferencia requiere cargar el modelo base Qwen3.6-27B completo.
- VRAM estimada para el modelo base en bf16: aproximadamente 54 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 80 GB para comodidad en contexto de 8192 tokens.
- En cuantizacion de 8 bits, el modelo base rondaria 27-30 GB de VRAM; en 4 bits, aproximadamente 14-16 GB, aunque la model card no declara cuantizaciones soportadas.
- GPU recomendadas: A100 80GB o H100 para bf16 sin cuantizar; RTX 4090 (24 GB) o A6000 (48 GB) solo con cuantizacion agresiva.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; vLLM o TGI si se fusiona el adaptador con el modelo base; llama.cpp u Ollama requeririan conversion previa a GGUF, no documentada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este adaptador (LoRA sobre Qwen3.6-27B) | 27B (base) | 8192 (entrenamiento) | PEFT safetensors | no disponible | Ajuste SFT de 1 epoca, 138 pasos |
| Qwen/Qwen3.6-27B (base) | 27B | no disponible | safetensors | no disponible | Modelo base sin ajuste |
| Otros LoRA SFT sobre Qwen | variable | variable | PEFT safetensors | variable | No disponible comparativa concreta |

No se dispone de informacion suficiente para comparar rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: sin el modelo base Qwen3.6-27B en la revision exacta indicada no puede utilizarse.
- Entrenado durante una sola epoca y 138 pasos: el ajuste es muy ligero y puede no producir cambios sustanciales de comportamiento frente al modelo base.
- La licencia no esta declarada, lo que impide determinar si el uso comercial esta permitido; ademas, la licencia efectiva puede estar condicionada por la del modelo base Qwen.
- El nombre "noagent" sugiere ausencia de entrenamiento en tool calling y flujos de agente; no debe asumirse soporte de function calling.
- No se declaran idiomas soportados; el comportamiento multilingue dependera del modelo base y de la mezcla de datos, no documentada.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 27B, sin datos de evaluacion que lo cuantifiquen.
- La "constitucion" heredada de los datos no se declara, por lo que se desconocen sesgos y criterios de alineacion aplicados.
- Repositorio con 0 descargas y 0 likes: sin validacion externa ni evidencia de uso en produccion.
- No hay informacion sobre cuantizaciones probadas ni sobre rendimiento medido, por lo que las estimaciones de hardware son orientativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dougalldeepmind/2026-12-11-qwen36-0-da-qwen-style-15-noagent
- Dataset de entrenamiento: https://huggingface.co/datasets/dougalldeepmind/2026-12-11-da-qwen-style-15-noagent-mix
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio de codigo de entrenamiento: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT
