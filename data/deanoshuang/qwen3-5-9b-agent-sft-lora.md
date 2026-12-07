# deanoshuang/qwen3.5-9b-agent-sft-lora

## Resumen

El modelo `deanoshuang/qwen3.5-9b-agent-sft-lora` es un adaptador LoRA de rango 32 entrenado mediante supervisión fina (SFT) sobre el modelo base Qwen/Qwen3.5-9B. Lo desarrolla el usuario de Hugging Face deanoshuang como parte de un estudio comparativo de tres versiones (Base, SFT y etapa 2) orientado a tareas agénticas de ingeniería de software y terminal. El adaptador busca mejorar el comportamiento del modelo base en episodios multi-paso con llamadas a herramientas, ejecución de comandos y razonamiento estructurado, manteniendo al mismo tiempo capacidades generales de matemáticas, ciencia, seguimiento de instrucciones y chat.

Técnicamente se trata de un adaptador PEFT que modifica únicamente el modelo de lenguaje, dejando congelado el torreón de visión del modelo base multimodal. El entrenamiento se realizó sobre 5.598 filas con 33,2 millones de tokens de pérdida, combinando trayectorias verificadas de SWE (61,1 %), terminal (14,0 %) y una porción de retención (25,0 %). El adaptador tiene 86.556.672 parámetros entrenables y se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en que ejemplifica el patrón de especialización barata sobre modelos abiertos de tamaño medio (9B) para tareas de agente: un único epoch, 3,87 horas en una NVIDIA B200 y un coste aproximado de 32 USD. No obstante, la evaluación publicada es limitada (solo Terminal-Bench 2.0, una semilla) y la mejora medida sobre el modelo base no es estadísticamente significativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen3.5-9B; clase servida `Qwen3_5ForConditionalGeneration` |
| Parámetros totales | 86.556.672 parámetros entrenables en el adaptador (el modelo base no se declara en la información disponible) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó un tope por fila de 65.536 tokens) |
| Tipos de cuantización | no disponible (el adaptador se publica en safetensors; el merge se hace en bfloat16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); requiere fusión con el base para servir |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 con dropout 0,05, aplicado a las proyecciones q/k/v/o, in_proj_qkv/z/b/a, out_proj y gate/up/down de las 32 capas del modelo de lenguaje. El torreón de visión del modelo base permanece congelado y el adaptador no lo toca. La pérdida se calcula únicamente sobre los turnos del asistente (razonamiento, contenido y llamadas a herramientas), enmascarando prompts y observaciones. El tokenizador y la plantilla de chat son los del modelo base, y el modo de razonamiento (etiquetas think) es el comportamiento por defecto.

El entrenamiento usó AdamW con LR 1e-4, decaimiento coseno, 3 % de warm-up, weight decay 0, grad clip 1.0, batch efectivo 16, un epoch (350 pasos) y semilla 42. Los datos provienen exclusivamente de profesores abiertos (sin trazas de modelos cerrados): `nvidia/Nemotron-SFT-Instruction-Following-Chat-v3`, `nvidia/Nemotron-SFT-Math-v4`, `nvidia/Nemotron-Science-v1`, `nvidia/Open-SWE-Traces` y `ai-and/termgrade-trajectories`, con licencias CC-BY-4.0, ODC-BY-1.0 y Apache 2.0. Se aplicaron pantallas de descontaminación para excluir las tareas de benchmark y sus repositorios de todas las fuentes. El checkpoint seleccionado es el final (paso 350 de 350), sin selección sobre conjunto de desarrollo. El entrenamiento se ejecutó en una NVIDIA B200 durante 3,87 horas a 8.761 tokens/s, con un pico de memoria de 71,7 GB y un coste aproximado de 32 USD.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activado por defecto (etiquetas think).
- Ejecución de tareas agénticas de ingeniería de software: episodios multi-paso con edición de código, ejecución de tests y uso de herramientas.
- Tareas de terminal: manejo de herramientas de línea de comandos y scripts de shell.
- Llamadas a herramientas (tool calling / function calling) en formato conversacional multi-turno.
- Capacidades multimodales heredadas del modelo base (image-text-to-text), aunque no evaluadas tras el ajuste.
- Retención de matemáticas, ciencia, seguimiento de instrucciones y chat gracias a la porción de retención del dataset.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Automatización de tareas de mantenimiento de repositorios: el adaptador puede recibir un issue, inspeccionar el código, aplicar parches y ejecutar la suite de tests en un bucle agéntico, aprovechando su entrenamiento sobre trayectorias de SWE verificadas.
- Agente de terminal para operaciones de sistemas: ejecución de comandos, interpretación de salidas y corrección de errores en scripts de shell, adecuado por su porción de datos de TermGrade.
- Asistente de CI/CD con tool calling: integración en pipelines para diagnosticar fallos de build, proponer correcciones y volver a lanzar jobs, con el modo de razonamiento activado para trazas multi-paso.
- Copiloto de depuración interactiva: conversaciones multi-turno donde el modelo alterna razonamiento y llamadas a herramientas para aislar la causa de un fallo.
- Generación de scripts de automatización: creación y refinado de scripts de shell y utilidades de línea de comandos a partir de descripciones en lenguaje natural.
- Evaluación de agentes en entornos controlados: servir el adaptador fusionado en vLLM para reproducir protocolos de Terminal-Bench o SWE-bench en investigación interna.
- Chat técnico general con retención de instrucciones: tareas de pregunta-respuesta técnica y matemáticas básicas, aunque con menor especialización que el modelo base en esos dominios.

## Benchmarks y rendimiento

| Benchmark | Este adaptador | Base (Qwen3.5-9B) | Diferencia (pp), McNemar p |
|---|---|---|---|
| Terminal-Bench 2.0 (89 tareas), éxito | 20,2 % (18/89) [13,2; 29,7] | 19,1 % (17/89) [12,3; 28,5] | +1,1 [-7,9; 10,1], p = 1,00 |

No se han publicado resultados de SWE-bench Pro, HLE ni ASI-Bench para este adaptador en la información disponible. La evaluación usó una sola semilla y no es comparable con el leaderboard de Terminal-Bench, que requiere cinco ensayos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, el adaptador se fusiona en bfloat16 con el modelo base de 9B, lo que requiere aproximadamente 18 GB solo para pesos en bf16 (estimación orientativa, no publicada por el autor).
- GPU recomendadas: NVIDIA B200 fue la usada para entrenamiento; para inferencia se recomienda A100 80 GB o H100 para bf16 sin cuantizar. No se documentan requisitos específicos de inferencia.
- Cabe en GPU de consumo: no confirmado; en cuantizaciones de 4 bits del modelo base fusionado podría caber en GPUs de 24 GB, pero el autor no lo documenta.
- Opciones de despliegue: fusión con `scripts/merge_adapter.sh merge` en bf16 y servicio con vLLM usando los flags de `configs/eval/model.yaml`; el adaptador también puede cargarse en caliente con PEFT sobre el base.
- Latencia y throughput: no disponibles para inferencia. En entrenamiento se registraron 8.761 tokens/s en una B200.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-9b-agent-sft-lora | 86,5 M entrenables (sobre base 9B) | no disponible | LoRA SFT agéntico | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B (no confirmado) | no disponible | Modelo multimodal general | no disponible en la información | Hugging Face |
| Adaptadores agénticos sobre modelos de 7-9B | variable | variable | SFT sobre trayectorias | variable | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- El ajuste se hizo solo con texto; la capacidad multimodal tras el fine-tuning no está evaluada.
- La evaluación en Terminal-Bench usa una sola semilla y no es comparable con el leaderboard oficial (que exige cinco ensayos).
- La mejora sobre el modelo base no es estadísticamente significativa (p = 1,00; intervalo de confianza amplio).
- Los datos de terminal provienen de una única familia sintética de tareas (TermGrade: herramientas de línea de comandos y scripts de shell); no cubren compilación desde fuentes, entrenamiento de ML ni tareas de seguridad.
- Solo se declara soporte de inglés; el rendimiento en castellano no está evaluado.
- Riesgo de alucinación inherente al modelo base, no mitigado específicamente por el adaptador.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B debe verificarse por separado.
- El adaptador requiere fusión o carga con PEFT; no es un modelo autónomo listo para servir sin el base.

## Enlaces

- Hugging Face: https://huggingface.co/deanoshuang/qwen3.5-9b-agent-sft-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de código, datos y resultados: https://github.com/Deanpuzzleai/qwen3.5-9b-sft
