# irems3223/swarmsignal-qwen3-4b-lora

## Resumen

Swarmsignal-qwen3-4b-lora es un adaptador LoRA (Low-Rank Adaptation) desarrollado por irems3223 sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. El adaptador se ha entrenado en el contexto de la competición White Circle Halo (pista ft-hf), dentro del proyecto SwarmSignal, cuyo objetivo es el enrutamiento de publicaciones de un panel de equipo (team-board) hacia agentes bajo un presupuesto de tokens. Se trata, por tanto, de un artefacto de ajuste fino orientado a una tarea concreta de clasificación y asignación, no de un modelo generalista.

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507 (aproximadamente 4.000 millones de parámetros) y se distribuye como adaptador LoRA en formato safetensors. El repositorio ocupa 0,3 GB, lo que es coherente con un adaptador de bajo rango y no con pesos completos. La licencia, los idiomas soportados y los datos de rendimiento no están declarados en la información disponible.

Su relevancia es acotada: sirve como ejemplo reproducible de ajuste fino con la herramienta Halo sobre un dataset específico (swarmsignal-sft) y como pieza de un sistema multiagente de enrutamiento. No debe considerarse un modelo listo para producción general, dado que no se han publicado evaluaciones ni condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredado del modelo base Qwen/Qwen3-4B-Instruct-2507); adaptador LoRA |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-4B ronda los 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la del modelo base Qwen3-4B-Instruct-2507 no se detalla en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; las cuantizaciones aplicarian al modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA que se aplica sobre Qwen/Qwen3-4B-Instruct-2507, un transformer denso de la familia Qwen3. El adaptador congela los pesos del modelo base e introduce matrices de bajo rango en determinadas capas, lo que reduce drásticamente el número de parámetros entrenables y el tamaño del repositorio (0,3 GB). No se especifica el rango, el alpha ni las capas objetivo del LoRA en la información disponible.

El entrenamiento se realizó con la herramienta Halo, usando la configuración `competition/swarmsignal/configs/sft-qwen3-4b-lora.yaml` y el dataset `irems3223/swarmsignal-sft`. Se trata de un ajuste supervisado (SFT) orientado a la tarea de enrutamiento de publicaciones de un panel de equipo hacia agentes bajo un presupuesto de tokens. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se declaran innovaciones técnicas adicionales más allá del propio flujo de ajuste fino.

## Capacidades

- Ajuste específico para enrutamiento: el adaptador está entrenado para asignar publicaciones de un team-board a agentes, presumiblemente con restricciones de presupuesto de tokens.
- Generación de texto y razonamiento: hereda las capacidades del modelo base Qwen3-4B-Instruct-2507, aunque no se han documentado evaluaciones tras el ajuste.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (dependería del modelo base).
- Soporte de agentes y razonamiento multi-paso: el proyecto se enmarca en un sistema multiagente (SwarmSignal), pero no se detalla el comportamiento del adaptador en este aspecto.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Enrutamiento de publicaciones en paneles de equipo: el adaptador se usaría para clasificar cada mensaje o publicación y asignarlo al agente adecuado, aprovechando el ajuste específico sobre el dataset swarmsignal-sft.
- Gestión de presupuesto de tokens en sistemas multiagente: puede emplearse para decidir qué agente atiende una tarea en función del coste en tokens, tal como plantea el proyecto SwarmSignal.
- Reproducción de experimentos de ajuste fino: sirve como referencia para replicar el pipeline de Halo con la configuración publicada.
- Prototipado de asistentes de coordinación de equipos: útil para experimentar con la asignación automática de tareas en entornos de desarrollo.
- Investigación sobre LoRA en modelos de 4B: permite estudiar el efecto del ajuste de bajo rango sobre Qwen3-4B en una tarea de clasificación/enrutamiento.
- Evaluación comparativa de adaptadores: puede integrarse en bancos de pruebas internos para medir la degradación o mejora respecto al modelo base en tareas de enrutamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; para el modelo base Qwen3-4B-Instruct-2507 se requiere aproximadamente 8-10 GB en FP16 y en torno a 3-4 GB en cuantización de 4 bits (estimación orientativa, no confirmada en la información proporcionada).
- GPU recomendadas: no disponible. Por tamaño del modelo base, cabría en GPUs consumer como RTX 3060 de 12 GB o superiores en cuantización; en FP16 haría falta una RTX 4090, A100 o H100.
- ¿Cabe en GPU consumer? Probablemente sí con el modelo base cuantizado; el adaptador LoRA en sí es ligero (0,3 GB).
- Opciones de despliegue: no disponible. El adaptador podría cargarse con librerías compatibles con PEFT (por ejemplo, transformers + peft); para servir el modelo base se podría usar vLLM, llama.cpp u Ollama, aunque no se documenta en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| irems3223/swarmsignal-qwen3-4b-lora | Adaptador LoRA sobre Qwen3-4B | No disponible | No disponible | No disponible | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | ~4.000 M | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Hugging Face |
| Alternativas de enrutamiento especializado | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifican condiciones de uso comercial ni restricciones, lo que impide su adopción en producción sin aclaración previa.
- Sesgos conocidos: no documentados; al heredar el modelo base, podría reproducir sesgos de Qwen3-4B-Instruct-2507.
- Riesgo de alucinación: no evaluado tras el ajuste; el adaptador está orientado a una tarea acotada y podría degradar el comportamiento general del modelo base.
- Limitaciones de contexto e idioma: no disponibles.
- Especialización estrecha: el ajuste se centra en el enrutamiento de publicaciones bajo presupuesto de tokens; su uso fuera de ese dominio no está validado.
- Sin evaluaciones publicadas: no hay benchmarks ni métricas que respalden su rendimiento.
- Artefacto de competición: su origen en la White Circle Halo Competition sugiere que es un experimento, no un modelo mantenido para uso general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/irems3223/swarmsignal-qwen3-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/irems3223/swarmsignal-sft
- Código y evaluación: https://github.com/iremsinmaz/halo/tree/work/competition/swarmsignal
- Writeup del proyecto: https://huggingface.co/spaces/irems3223/swarmsignal
