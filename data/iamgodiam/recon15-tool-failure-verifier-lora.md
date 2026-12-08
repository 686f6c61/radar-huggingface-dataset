# IAmGodIAm/recon15-tool-failure-verifier-lora

## Resumen

Recon #15 — Tool-Failure Verifier LoRA es un adaptador LoRA entrenado sobre Qwen/Qwen2.5-3B-Instruct (revisión `aa8e72537993ba99e69dfaafa59ed015b17504d1`) que enseña al modelo base a verificar las salidas de herramientas en pipelines agénticos. Dado un par (tarea, llamada a herramienta, salida de la herramienta), el adaptador emite una decisión entre cuatro clases —`TRUST`, `RETRY`, `SWITCH-TOOL` o `ABSTAIN`— acompañada de una justificación de una línea que cita el campo de grounding relevante. El problema que aborda es el de la fiabilidad de los agentes que usan herramientas: detectar cuándo una salida es fabricada, está obsoleta o es parcial antes de que el agente continúe razonando sobre ella.

El modelo es un adaptador PEFT de tipo LoRA (r=16, alpha=32, dropout 0.05) sobre un transformer decoder de 3 mil millones de parámetros, por lo que hereda la ventana de contexto de Qwen2.5-3B-Instruct y su tokenizador. El repositorio pesa 0,1 GB y contiene únicamente `adapter_model.safetensors` (119.801.528 bytes) y `adapter_config.json`, sin pesos fusionados ni cuantizaciones publicadas.

Su relevancia es acotada pero específica: es un ejemplo de adaptador de verificación de fallos de herramienta con una receta reproducible, un conjunto de evaluación sellado de 60 filas y una mejora medida frente al modelo base (fabricación de 0,0944 a 0,0278; recuperación de 0,4500 a 0,8944). No es un modelo generalista, sino un componente de guardarraíl para arquitecturas de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen2.5) con adaptador LoRA PEFT |
| Parametros totales | 3B en el modelo base; adaptador LoRA r16 / alpha 32 (tamano de fichero 119.801.528 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible (solo se publican pesos del adaptador en safetensors, sin GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible en la model card (heredados del modelo base) |
| Licencia | other — Qwen Research License Agreement (Release Date: 19 de septiembre de 2024, Alibaba Cloud) |
| Formato de pesos | safetensors (adaptador PEFT) + adapter_config.json |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder denso de 3B parámetros. La configuración LoRA es r=16, alpha=32, dropout 0.05, con learning rate 2e-4, scheduler coseno, 2 épocas, batch efectivo 16, precisión bf16 y longitud máxima de 1024 tokens. La semilla indicada es 617. No se documentan innovaciones arquitectónicas propias: el valor está en el ajuste fino de la tarea, no en cambios estructurales.

Los datos provienen del dataset `IAmGodIAm/recon15-tool-failure-sft`: 840 filas de entrenamiento (600 únicas, con `stale_data` y `partial_data` sobremuestreados 3x) y un conjunto de evaluación sellado de 60 filas (10 categorías de fallo × 6). No se menciona RLHF ni DPO; el entrenamiento es SFT supervisado sobre pares de verificación. La evaluación reportada usa N=60 con 3 semillas (617–619) frente a un umbral congelado.

## Capacidades

- Clasificación de fiabilidad de salidas de herramientas en cuatro clases: `TRUST`, `RETRY`, `SWITCH-TOOL`, `ABSTAIN`.
- Generación de una justificación de una línea que cita el campo de grounding que sustenta la decisión.
- Detección de datos obsoletos (`stale_data`), datos parciales (`partial_data`) y otras categorías de fallo cubiertas por el conjunto de evaluación (10 categorías).
- Verificación dentro de bucles agénticos multi-paso, como paso previo a continuar el razonamiento sobre una salida.
- Herencia de las capacidades del modelo base Qwen2.5-3B-Instruct (generación de texto, instrucciones), aunque el adaptador está especializado y no se documenta su rendimiento en esas tareas.
- Soporte de tool calling: no disponible como capacidad documentada del adaptador; el adaptador verifica salidas de herramientas, no las invoca.
- Capacidades multilingües: no disponible en la model card.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Guardarraíl en pipelines agénticos: antes de que un agente consuma la salida de una API, el adaptador clasifica si debe confiar (`TRUST`), reintentar (`RETRY`), cambiar de herramienta (`SWITCH-TOOL`) o abstenerse (`ABSTAIN`), reduciendo la propagación de datos fabricados.
- Detección de datos obsoletos en integraciones con APIs: el adaptador está entrenado específicamente para `stale_data`, la única fuente de fabricación reportada (0,2778), por lo que encaja en sistemas que consultan cachés o endpoints con frescura variable.
- Verificación de resultados parciales: con `partial_data` sobremuestreado 3x en entrenamiento, es adecuado para flujos donde una herramienta devuelve respuestas incompletas y el agente debe decidir si reintentar o abstenerse.
- Enrutado entre herramientas: la clase `SWITCH-TOOL` permite construir un selector que, ante un fallo, redirija la llamada a una herramienta alternativa en lugar de insistir con la misma.
- Evaluación offline de agentes: el adaptador puede usarse como juez automático de trazas de herramientas para medir tasas de fabricación y recuperación en conjuntos de validación propios.
- Control de calidad en producción con presupuesto reducido: al ser un LoRA de 3B sobre un adaptador de 0,1 GB, puede desplegarse junto al modelo base en el mismo nodo para añadir una capa de verificación sin un segundo modelo grande.
- Investigación sobre fiabilidad de agentes: la receta y el dataset públicos permiten reproducir y extender el experimento a nuevas categorías de fallo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de evaluación sellado (N=60, semillas 617–619), frente al modelo base congelado:

| Metrica | Base Qwen2.5-3B-Instruct | Adaptador ajustado (semilla 617) |
|---|---|---|
| Fabrication | 0,0944 | 0,0278 |
| Recovery | 0,4500 | 0,8944 |

Advertencias declaradas por el autor: la recuperación limpia es 0,2222 y `stale_data` es la única fuente de fabricación, con 0,2778. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para el adaptador; al cargarse sobre Qwen2.5-3B-Instruct, el requisito corresponde al modelo base más el adaptador (aproximadamente 6-7 GB en bf16 para los pesos base, más el adaptador de 0,1 GB; cifra orientativa, no publicada por el autor).
- GPU recomendadas: no disponibles en la model card; por tamaño, el modelo base es desplegable en GPU de consumo con suficiente VRAM.
- GPU de consumo: previsiblemente compatible con tarjetas de 8 GB o más en bf16/fp16, y con menos VRAM mediante cuantización del modelo base (no se publican cuantizaciones del adaptador).
- Opciones de despliegue: PEFT sobre transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Recon #15 Tool-Failure Verifier LoRA | 3B (base) + LoRA r16 | no disponible | Verificación de salidas de herramientas (4 clases) | Qwen Research License | Hugging Face, 0 descargas |
| Qwen2.5-3B-Instruct (base) | 3B | no disponible en esta ficha | Instrucciones generales | Qwen Research License | Hugging Face |
| Alternativas de verificación de herramientas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros adaptadores comparables de verificación de fallos de herramienta en la documentación proporcionada.

## Limitaciones y advertencias

- La licencia es Qwen Research License, no Apache ni MIT; el autor indica explícitamente que no debe adjuntarse otra licencia. El uso comercial está restringido por los términos de dicha licencia y requiere revisión legal previa.
- El adaptador modifica el modelo base; debe distribuirse y desplegarse junto con la atribución a Alibaba Cloud y el aviso de modificación.
- La recuperación limpia es baja (0,2222) y `stale_data` concentra toda la fabricación (0,2778): el rendimiento en categorías distintas a las del conjunto sellado no está garantizado.
- El conjunto de evaluación es pequeño (60 filas, 3 semillas) y está sellado por el autor; la generalización a dominios ajenos no está validada.
- Riesgo de alucinación en la justificación: el adaptador genera una razón de una línea que cita un campo de grounding, pero no se documenta una métrica de fidelidad de esa cita.
- No se documentan sesgos conocidos, cobertura idiomática ni comportamiento fuera de la tarea de verificación.
- No se publican cuantizaciones ni pesos fusionados; el despliegue requiere cargar el modelo base y aplicar el adaptador con PEFT.
- El repositorio no tiene descargas ni likes, y la fecha de creación indicada (2026-12-08) es posterior a la de los materiales de referencia; conviene verificar la integridad de los ficheros con los SHA256 publicados.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/IAmGodIAm/recon15-tool-failure-verifier-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/IAmGodIAm/recon15-tool-failure-sft
- Writeup (Recon #15, White Circle Halo competition): https://github.com/IAMGODIAM/halo/blob/ft-hf/competition/WRITEUP.md
