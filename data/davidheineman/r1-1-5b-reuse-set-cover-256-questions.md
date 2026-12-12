# davidheineman/r1-1.5b-reuse-set-cover-256-questions

## Resumen

Este repositorio contiene un adaptador LoRA entrenado sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer de 1.500 millones de parametros destilado de DeepSeek-R1. El adaptador lo publica el usuario davidheineman bajo la etiqueta science-of-rl-data, una linea de trabajo orientada al estudio empirico del uso de datos en aprendizaje por refuerzo. El nombre del repositorio indica que se trata de un "teacher" final para la tarea Set cover, entrenado con 4.096 respuestas generadas sobre un pool de 256 preguntas.

El interes del artefacto es metodologico mas que de producto: no es un modelo generalista pensado para despliegue, sino una pieza de un experimento sobre reutilizacion de datos (data reuse) en RL. La tarea Set cover (recubrimiento de conjuntos) es un problema combinatorio clasico que se usa como banco de pruebas para medir como influye el tamano del pool de preguntas y el numero de respuestas por pregunta en el rendimiento final del modelo.

Al ser un adaptador PEFT sobre un modelo de 1.5B, el coste de almacenamiento es minimo (0.1 GB en el repositorio) y se puede cargar junto al modelo base con la libreria peft y transformers. La model card no documenta licencia, idiomas ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B) con adaptador LoRA entrenado mediante PEFT |
| Parametros totales | 1.500 millones en el modelo base; el adaptador LoRA anade un numero reducido de parametros entrenables (no disponible el recuento exacto) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base DeepSeek-R1-Distill-Qwen-1.5B) |
| Tipos de cuantizacion | no disponible; al ser un adaptador PEFT, la cuantizacion aplica al modelo base (el adaptador se distribuye en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base por separado |
| Tamano del repositorio | 0.1 GB |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B |
| Libreria | peft |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de la familia Qwen2.5 con 1.500 millones de parametros, destilado por DeepSeek a partir de su modelo R1 para heredar capacidades de razonamiento con cadenas de pensamiento largas. Sobre esa base se ha entrenado un adaptador LoRA, por lo que solo se actualiza un subconjunto de pesos de bajo rango mientras el resto del modelo permanece congelado.

Segun la model card, el adaptador es un "teacher" final para la tarea Set cover, entrenado con 4.096 respuestas sobre un pool de 256 preguntas. Esto encaja con un pipeline de aprendizaje por refuerzo en el que se generan multiples respuestas por pregunta (16 por pregunta en este caso) y se usan para entrenar o destilar al modelo. No se detalla en la informacion disponible el algoritmo de RL empleado (PPO, GRPO u otro), la composicion del dataset, ni si hubo fases de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto autoregresiva sobre el modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento con cadenas de pensamiento heredado de la destilacion de DeepSeek-R1 (etiquetas think en el formato del modelo base).
- Resolucion de la tarea especifica Set cover, para la que fue entrenado el adaptador.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente para este adaptador.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre reutilizacion de datos en RL: el adaptador sirve como referencia ("teacher") para estudiar como varia el rendimiento al cambiar el tamano del pool de preguntas y el numero de respuestas por pregunta en tareas combinatorias.
- Reproducibilidad de experimentos de science-of-rl-data: permite recargar exactamente el mismo checkpoint y comparar contra variantes con otros pools (por ejemplo, 64 o 128 preguntas) para aislar el efecto del data reuse.
- Generacion de soluciones para problemas de recubrimiento de conjuntos: util como generador de candidatos en un pipeline que luego filtra o verifica con un solver exacto.
- Destilacion hacia modelos mas pequenos: al ser un teacher, sus salidas pueden usarse para entrenar estudiantes en la misma tarea.
- Analisis de calidad de datos sinteticos: las 4.096 respuestas asociadas al entrenamiento permiten estudiar diversidad y redundancia en la generacion.
- Banco de pruebas de PEFT: ejemplo minimo (0.1 GB) para validar pipelines de carga de adaptadores LoRA con transformers y peft antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.5B en FP16 ocupa aproximadamente 3 GB de pesos; con overhead de activaciones y cache KV, un entorno de 6-8 GB de VRAM es suficiente para contextos moderados.
- En cuantizacion de 8 bits, el modelo base ronda los 1.5-2 GB; en 4 bits, alrededor de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; para lotes grandes o contextos muy largos, A100 o H100 aportan margen.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 8 GB o mas.
- Opciones de despliegue: transformers + peft (ruta oficial indicada en la model card); para servir en produccion se puede exportar el adaptador fusionado con el base y usar vLLM, TGI o llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-set-cover-256-questions | 1.5B (base) + LoRA | no disponible | Set cover (adaptador especializado) | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | no disponible en esta ficha | Razonamiento general | MIT (modelo base) | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens | Instrucciones generales | Apache 2.0 | Hugging Face |

La comparacion con alternativas de la misma categoria es limitada porque este repositorio es un adaptador de investigacion sobre una tarea concreta y no un modelo generalista. Los datos de contexto y licencia del modelo base se indican a titulo orientativo y conviene verificarlos en sus respectivas model cards.

## Limitaciones y advertencias

- Es un adaptador especializado en Set cover; su uso fuera de esa tarea probablemente degrade el comportamiento respecto al modelo base sin adaptar.
- No hay informacion sobre licencia, lo que impide confirmar si se permite uso comercial.
- No se documentan idiomas soportados ni sesgos conocidos.
- Riesgo de alucinacion inherente al modelo base y acentuado en tareas de razonamiento combinatorio si las respuestas no se verifican con un solver.
- Al ser un "teacher" entrenado con datos generados, puede reproducir sesgos y artefactos de su propio proceso de generacion.
- El repositorio tiene 0 descargas y 0 likes, y no se ha validado de forma independiente; tratarlo como artefacto de investigacion, no como componente listo para produccion.
- Requiere cargar el modelo base por separado; el adaptador por si solo no es ejecutable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-set-cover-256-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Libreria PEFT: https://github.com/huggingface/peft
