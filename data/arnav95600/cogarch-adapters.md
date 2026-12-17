# arnav95600/cogarch-adapters

## Resumen

CogArch adapters es un conjunto de 195 adaptadores LoRA publicados por Arnav Gupta (usuario `arnav95600`) asociados al artículo "CogArch: An Empirical Study of Human-Inspired Components in a Self-Improving Language Model Team" (arXiv:2612.02741). No es un modelo independiente, sino una colección de pesos PEFT que se aplican sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct (1.500 millones de parámetros, congelado durante todo el entrenamiento).

Los adaptadores provienen de 21 ejecuciones de entrenamiento en las que un "equipo" de cinco partes (cuatro especialistas —lógico, creativo, escéptico y empático— más un coordinador) practica sobre problemas, recibe únicamente retroalimentación binaria de acierto o error y mejora sus pesos mediante DPO con un término NLL en cinco ciclos sucesivos. El repositorio incluye las variantes experimentales del estudio (con y sin memoria, con personas neutras, crédito simple, sin compartición, un solo equipo, sin objetivos de razonamiento propio, sin pares de práctica y sin replay).

Su relevancia es fundamentalmente de investigación: permite reproducir y analizar el estudio empírico sobre auto-mejora multiagente con modelos pequeños, aunque el propio autor advierte que son artefactos de investigación no probados en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parámetros totales | Base: 1.500 millones; adaptadores LoRA con rango 16 (no se indica el número exacto de parámetros por adaptador) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el entrenamiento usó longitud máxima de 3.072 tokens) |
| Tipos de cuantización | No disponible (los pesos se publican en safetensors sin cuantizar) |
| Idiomas soportados | Inglés (etiqueta `en` en la model card) |
| Licencia | MIT para adaptadores y prompts; Apache 2.0 para el modelo base Qwen2.5-1.5B-Instruct |
| Formato de pesos | Safetensors (`adapter_model.safetensors`) con configuración PEFT (`adapter_config.json`) |
| Librería | PEFT |
| Tamaño del repositorio | 14,4 GB |
| Configuración LoRA | Rango 16, alpha 32, dropout 0,05 |
| Entrenamiento | DPO (beta 0,1) + término NLL (peso 1,0), learning rate 2e-5, 3 épocas por ciclo, batch 1 con acumulación de gradiente 2 |

## Arquitectura y entrenamiento

Cada adaptador es un LoRA de rango 16 y alpha 32 con dropout 0,05 aplicado sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros que permanece congelado y actúa como referencia fija en DPO. Cada ejecución consta de cinco ciclos de entrenamiento: en cada ciclo el equipo practica sobre 100 problemas, recibe solo una señal binaria de corrección y, a continuación, cada una de las cinco partes entrena con DPO más un término NLL sobre pares de preferencia construidos a partir de ese ciclo, partiendo de su adaptador anterior. Ninguna ejecución revirtió un adaptador en ningún ciclo, por lo que los pesos publicados corresponden siempre al ciclo 5.

El estudio compara condiciones experimentales etiquetadas como `full`, `no-memory`, `neutral-personas`, `simple-credit`, `no-sharing`, `one-team`, `no-own-reasoning`, `no-practice-pairs` y `no-replay`, con semillas 1 a 3 para las cinco primeras (dos equipos por semilla) y semilla 1 para las cuatro últimas. En total se publican 195 adaptadores: 18 ejecuciones con dos equipos y 3 con un equipo, cinco partes cada una. La combinación de las respuestas se realiza mediante un coordinador que elige entre las respuestas de los cuatro especialistas, según el método descrito en el artículo. Los prompts de sistema y las temperaturas de muestreo exactos usados en cada parte están en la carpeta `prompts/` (temperatura 0,6 para especialistas y 0,3 para el coordinador).

## Capacidades

- Generación de texto en inglés sobre el modelo base Qwen2.5-1.5B-Instruct.
- Cuatro roles especializados diferenciados por adaptador y prompt: lógico, creativo, escéptico y empático.
- Rol de coordinador que selecciona la respuesta de uno de los cuatro especialistas.
- Razonamiento multi-paso dentro de un flujo de equipo con memoria, compartición de información y crédito entre partes (en la condición `full`).
- Aprendizaje por preferencias (DPO) con señal de recompensa binaria durante el entrenamiento.
- No se documentan capacidades de tool calling, function calling, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Investigación reproducible en auto-mejora multiagente: cargar los adaptadores de una condición y semilla concretas para replicar los resultados del artículo sobre los ocho benchmarks en inglés evaluados, usando los prompts exactos de `prompts/`.
- Estudio de dinámicas de equipo con roles: comparar la condición `full` frente a `no-sharing` o `no-memory` para medir el efecto de la compartición de información y la memoria en el rendimiento del equipo.
- Análisis de personas y prompts: evaluar el efecto de `neutral-personas` frente a personas diferenciadas, teniendo en cuenta que el artículo reporta que, de media, los prompts de persona reducen la precisión del especialista respecto al mismo adaptador sin ellos.
- Ablaciones de señal de crédito: usar `simple-credit` frente a `full` para estudiar cómo la asignación de crédito entre partes afecta al aprendizaje con recompensa binaria.
- Experimentos de DPO sobre modelos pequeños: reutilizar la configuración (rango 16, alpha 32, beta 0,1, NLL 1,0) como línea base para nuevos estudios de preferencias con Qwen2.5-1.5B-Instruct.
- Docencia y formación: ilustrar conceptos de PEFT, DPO y sistemas multiagente con pesos reales y datos de ejecución públicos en `duvi-ai/cogarch-runs` (`report.json` y `call-log.jsonl.gz` por ejecución).
- Análisis de trayectorias de entrenamiento: inspeccionar `training-config.json` y `training-metrics.json` de cada parte para estudiar pérdida y recompensa por paso en el ciclo 5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los adaptadores se evaluaron sobre ocho benchmarks en inglés en el artículo, pero no incluye cifras en el repositorio; las mediciones por ciclo están en los datos de ejecución (`report.json` y `call-log.jsonl.gz`) del dataset `duvi-ai/cogarch-runs`.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 1.500 millones de parámetros; en FP16 requiere aproximadamente 3 GB de pesos más overhead de activaciones y KV cache; en cuantización de 4 bits (no publicada en el repo, pero aplicable al base) se situaría en torno a 1-1,5 GB. Los adaptadores LoRA añaden una cantidad pequeña de memoria adicional.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. Cabe en GPU de consumo.
- Opciones de despliegue: PEFT + Transformers (ejemplo oficial en la model card), vLLM con soporte de adaptadores LoRA, TGI y llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota: el repositorio ocupa 14,4 GB por contener 195 adaptadores; para una inferencia concreta solo se descarga la subcarpeta del adaptador deseado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogArch adapters (sobre Qwen2.5-1.5B-Instruct) | 1.500 M base + LoRA rango 16 | No disponible (entrenamiento a 3.072 tokens) | Colección de 195 adaptadores LoRA para equipos multiagente con DPO | MIT (adaptadores) / Apache 2.0 (base) | Hugging Face, 0 descargas, 0 likes |
| Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 tokens (según la documentación pública de Qwen) | Modelo instructivo generalista | Apache 2.0 | Hugging Face, ampliamente usado |
| Adaptadores LoRA individuales de la comunidad sobre Qwen2.5-1.5B | 1.500 M base + LoRA | Depende del entrenamiento | Ajuste de una sola tarea o rol | Variable | Hugging Face |

La comparativa con alternativas concretas de la misma categoría (colecciones de adaptadores multiagente sobre modelos de 1,5 B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Artefactos de investigación: el autor indica explícitamente que no han sido ajustados ni probados para ningún uso en producción.
- Modelo base pequeño (1,5 B) y evaluación limitada a ocho benchmarks en inglés; no hay datos de rendimiento multilingüe.
- El artículo reporta que, de media, los prompts de persona reducen la precisión del especialista en comparación con el mismo adaptador usado sin ellos.
- Solo se publican los adaptadores del ciclo 5; los de los ciclos 1 a 4 no están disponibles.
- Riesgo de alucinación inherente a un modelo de 1,5 B; no se han publicado evaluaciones de seguridad ni de sesgos.
- La combinación de las cinco partes requiere implementar el mecanismo del coordinador descrito en el artículo; no se incluye código de orquestación en el repositorio.
- Restricciones de licencia: los adaptadores son MIT y el base Apache 2.0, por lo que el uso comercial está permitido en principio, pero sin garantías de calidad para producción.
- El repositorio pesa 14,4 GB; conviene descargar solo la subcarpeta del adaptador necesario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/arnav95600/cogarch-adapters
- Artículo (arXiv): https://arxiv.org/abs/2612.02741
- Dataset de ejecuciones: https://huggingface.co/datasets/duvi-ai/cogarch-runs
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
