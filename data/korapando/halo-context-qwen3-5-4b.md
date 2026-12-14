# korapando/halo-context-qwen3.5-4b

## Resumen

halo-context-qwen3.5-4b es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3.5-4B, desarrollado por Kora (equipo White Circle) y publicado desde la cuenta de Hugging Face korapando. El modelo está entrenado específicamente para gestionar su propia ventana de contexto mediante una herramienta de código, sobre las cuatro familias de tareas de ContextBench: búsquedas clave-valor, triaje de logs, retención de aguja (needle retention) y un bloc de notas tipo sudoku. Fue creado para la competición White Circle Halo Competition, en la categoría de post-entrenamiento.

Se trata de un adaptador LoRA de rango 64 y alpha 128 fusionado en los pesos del modelo base en bfloat16, entrenado con el framework open source Halo. El resultado reportado es una recompensa de 1.000 en ContextBench sobre tareas nuevas (semillas 1, 2 y 3, con el modo de razonamiento desactivado), frente a 0.044 del modelo base sin entrenar con la misma herramienta y 0.047 de un agente que no hace nada. El techo de estas tareas es 1.000.

La relevancia del modelo es acotada pero clara: demuestra que un ajuste fino pequeño (586 pasos de 8 ejemplos sobre una H200) puede enseñar a un modelo de 4B a gestionar activamente su contexto mediante llamadas a herramientas, una capacidad cada vez más demandada en agentes de contexto largo. No obstante, sus capacidades están limitadas a las cuatro familias de tareas entrenadas y al modo sin razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), ajuste fino con LoRA fusionado; soporta image-text-to-text segun tags |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; no inferir del tamano del repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); adaptador LoRA en `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (revision 851bf6e8) y aplica un adaptador LoRA de rango 64 y alpha 128, fusionado en los pesos en bfloat16. El entrenamiento se realizó con Halo, el framework open source de White Circle, mediante SFT: 586 pasos de 8 ejemplos sobre una única GPU H200. El dataset de entrenamiento, halo-context-qwen3.5-4b-sft, contiene ejemplos escritos por políticas scriptadas, ninguno generado por un modelo, lo que evita el sesgo de destilación de otro modelo.

La innovación principal no es arquitectónica sino de comportamiento: el modelo aprende a invocar una herramienta de código para gestionar su propia ventana de contexto (lecturas clave-valor, triaje de logs, retención de información relevante y mantenimiento de un bloc de notas). El entrenamiento y la evaluación se hicieron con el modo de razonamiento desactivado (thinking off).

## Capacidades

- Gestión activa del contexto mediante una herramienta de código, entrenada sobre cuatro familias de tareas de ContextBench.
- Búsquedas clave-valor sobre información almacenada en el contexto.
- Triaje de logs: identificación y filtrado de entradas relevantes.
- Retención de aguja (needle retention): localizar y conservar información concreta en contextos largos.
- Mantenimiento de un bloc de notas tipo sudoku (sketchpad) para razonamiento estructurado.
- Generación de texto conversacional (pipeline text-generation).
- Soporte de image-text-to-text segun los tags del repositorio (no detallado en la model card).
- No se documentan capacidades de tool calling general, agentes multi-paso fuera de las tareas entrenadas, multilingüismo ni modo de razonamiento (este último se usa desactivado en el entrenamiento y la evaluación).

## Casos de uso

- Investigación sobre gestión de contexto en agentes: el modelo sirve como referencia reproducible para estudiar cómo un LLM de 4B aprende a decidir cuándo consultar, resumir o descartar información de su ventana mediante herramientas.
- Evaluación comparativa en ContextBench: útil como baseline entrenado frente al modelo base (0.044) y a agentes pasivos (0.047) en las cuatro familias de tareas.
- Triaje de logs en pipelines de observabilidad: el modelo puede filtrar y priorizar entradas de log dentro de un contexto largo usando la herramienta de código aprendida, aunque solo dentro del dominio entrenado.
- Extracción de pares clave-valor en documentos extensos: adecuado para prototipos donde se necesita localizar datos concretos en contextos que superan la ventana nominal.
- Reproducción de experimentos de post-entrenamiento: el adaptador LoRA y el dataset SFT publicados permiten replicar o extender el entrenamiento con Halo.
- Estudio de retención de información (needle-in-a-haystack): el modelo entrenado en retención de aguja puede usarse como sujeto de pruebas en experimentos de memoria a largo plazo dentro del contexto.

## Benchmarks y rendimiento

| Modelo / configuración | ContextBench reward (semillas 1, 2, 3; thinking off) |
|---|---|
| halo-context-qwen3.5-4b con herramienta | 1.000 |
| halo-context-qwen3.5-4b con herramienta y guía de estrategia | 1.000 |
| Qwen3.5-4B base con herramienta | 0.044 (tres semillas) |
| Qwen3.5-4B base con guía de estrategia | 0.008 (semilla 1) |
| Agente que no hace nada | 0.047 |

El techo de estas tareas es 1.000. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el recuento de parámetros no está verificado y no debe inferirse del tamaño del repositorio (9.6 GB, que incluye pesos y adaptador).
- GPU de entrenamiento documentada: una H200 para 586 pasos de 8 ejemplos.
- GPU recomendadas para inferencia: no disponible en la información proporcionada.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: transformers (librería indicada); el tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ContextBench reward | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-context-qwen3.5-4b | no disponible (base 4B) | no disponible | 1.000 (con herramienta) | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B (nominal) | no disponible | 0.044 (con herramienta) | apache-2.0 | Hugging Face |
| Agente pasivo (referencia) | no aplica | no aplica | 0.047 | no aplica | no aplica |

No se dispone de datos de otros modelos comparables de la misma categoría (gestión de contexto mediante herramientas) en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente sobre las cuatro familias de tareas de ContextBench; no hay garantía de generalización a otras tareas de gestión de contexto.
- Entrenado y medido con el modo de razonamiento desactivado (thinking off); el comportamiento con razonamiento activado no está documentado.
- El resultado de 1.000 corresponde al techo de las tareas evaluadas, lo que puede indicar sobreajuste a esas familias concretas.
- Dataset de entrenamiento generado por políticas scriptadas, no por modelos; puede no reflejar la distribución de conversaciones reales.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un ajuste fino sobre Qwen3.5-4B, hereda los sesgos del modelo base.
- Idiomas soportados no disponibles; no se confirma soporte multilingüe más allá del base.
- Licencia apache-2.0 permite uso comercial, pero el modelo base es Copyright 2026 Alibaba Cloud bajo Apache 2.0; conviene revisar los términos del modelo base para producción.
- El recuento de parámetros no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir del tamaño del repositorio.
- Sin descargas ni likes en el momento de la consulta; madurez y soporte de la comunidad no demostrados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/korapando/halo-context-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset SFT: https://huggingface.co/datasets/korapando/halo-context-qwen3.5-4b-sft
- Writeup (Space): https://huggingface.co/spaces/korapando/halo-context
- Código (rama submission): https://github.com/alexandonian/halo/tree/submission
- Framework Halo: https://github.com/whitecircle/halo
