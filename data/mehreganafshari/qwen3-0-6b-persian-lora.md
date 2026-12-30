# mehreganafshari/qwen3-0.6b-persian-lora

## Resumen

`mehreganafshari/qwen3-0.6b-persian-lora` es un adaptador LoRA publicado por el usuario mehreganafshari sobre el modelo base Qwen/Qwen3-0.6B, desarrollado por Alibaba Qwen. El objetivo es el ajuste supervisado (SFT) del modelo base para instrucciones en persa (`fa`), tarea para la que Qwen3-0.6B no está específicamente optimizado. El adaptador se ha entrenado con 2.500 ejemplos de instrucciones en persa extraídos de la configuración `fa` del dataset `amiralifirouzi/Persian-SFT-102K`.

Se trata de un experimento educativo, según indica la propia model card, con un tamaño de repositorio que el listado de Hugging Face reporta como 0.0 GB (lo que sugiere que los pesos del adapter pueden no estar presentes o son de tamaño despreciable). El autor reporta una reducción de la pérdida de validación de 1,9672 (base) a 1,4873 (LoRA) y de la pérdida de test de 1,9502 (base) a 1,4907 (LoRA), lo que indica una mejora medible en la modelización del dominio persa, aunque sin benchmarks estandarizados publicados.

Su relevancia es limitada pero ilustrativa: muestra cómo un adaptador de bajo rango (r=8) sobre un modelo de 0,6B parámetros puede adaptarse a un idioma con pocos recursos con un coste computacional mínimo, y sirve como referencia reproducible para experimentos de fine-tuning multilingüe con PEFT y TRL.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | 0,6B en el modelo base; parámetros del adaptador no disponibles (LoRA r=8, alpha=16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens durante el entrenamiento; el contexto nativo de Qwen3-0.6B no se indica en la información disponible |
| Tipos de cuantizacion | No disponible (el adaptador se entrenó en FP16; el modelo base soporta cuantización estándar de Qwen3, pero no se documenta aquí) |
| Idiomas soportados | Persa (`fa`); el modelo base Qwen3 soporta múltiples idiomas, no detallados en la ficha |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA en la carpeta `adapter/`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-0.6B, un transformer decoder-only de 0,6B parámetros. El entrenamiento emplea LoRA con rango 8, alpha 16 y dropout 0,05, aplicado a todas las proyecciones de atención y MLP. La configuración de entrenamiento es: longitud máxima de secuencia 512, batch size 1 con acumulación de gradiente de 8 (batch efectivo 8), 1 época, precisión FP16 y semilla 42.

Los datos provienen de 2.500 ejemplos de instrucciones en persa de la configuración `fa` de `amiralifirouzi/Persian-SFT-102K`, con SFT supervisado mediante TRL. No se documenta el uso de RLHF, DPO ni otras etapas de alineación posteriores. El autor reporta pérdidas de validación y test antes y después del ajuste (ver resumen), así como un CSV/JSON con la tabla comparativa, valoraciones y registro de entrenamiento en el repositorio. No se describen innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto en persa con instrucciones ajustadas mediante SFT.
- Razonamiento y respuesta a instrucciones heredadas del modelo base Qwen3-0.6B.
- Generación de código y matemáticas básicas (capacidades del modelo base, no verificadas específicamente tras el ajuste).
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el entrenamiento con secuencia máxima de 512 limita el contexto efectivo.
- Capacidades multilingües: orientado a persa; el modelo base Qwen3 soporta varios idiomas, pero el adaptador puede degradar el rendimiento en otros idiomas.
- Modo de razonamiento con etiquetas think: el modelo base Qwen3 lo incluye, pero no se documenta su comportamiento tras el ajuste LoRA.

## Casos de uso

- Asistentes conversacionales en persa de bajo coste: el adaptador sobre un modelo de 0,6B puede desplegarse en CPU o GPU de gama baja para respuestas en persa con baja latencia, adecuado para prototipos y entornos con recursos limitados.
- Clasificación y extracción de información en persa: ajustar o reutilizar el adaptador para tareas de etiquetado, resumen o extracción de entidades en textos persas, aprovechando el SFT sobre instrucciones.
- Educación e investigación en NLP persa: sirve como punto de partida reproducible para experimentos de fine-tuning con LoRA sobre modelos pequeños, con configuración y registro de entrenamiento documentados.
- Generación de respuestas en atención al cliente en persa: para consultas cortas (hasta 512 tokens de contexto efectivo), el modelo puede gestionar interacciones simples; no es adecuado para conversaciones multi-turno largas.
- Traducción asistida o parafraseo persa: el ajuste sobre instrucciones persas puede mejorar la fluidez en tareas de reescritura, aunque sin benchmarks que lo confirmen.
- Prototipado de pipelines de SFT con TRL y PEFT: el repositorio incluye logs y tablas comparativas que pueden reutilizarse como plantilla para experimentos similares en otros idiomas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta pérdidas de validación y test:

| Metrica | Modelo base | LoRA ajustado |
|---|---|---|
| Pérdida de validación | 1,9672 | 1,4873 |
| Pérdida de test | 1,9502 | 1,4907 |

No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones en persa comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,6B en FP16 requiere aproximadamente 1,2-1,5 GB de VRAM; en cuantización de 4 bits puede bajar a menos de 1 GB. El adaptador LoRA añade un coste despreciable.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en CPU para inferencia con llama.cpp si se convierte el modelo base a GGUF y se aplica el adaptador.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM; también en Apple Silicon y CPU.
- Opciones de despliegue: transformers + peft (según el ejemplo de la model card), vLLM (con soporte de adaptadores LoRA), llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF. TGI no está documentado para este adaptador.
- Latencia y throughput estimados: no disponibles. Para un modelo de 0,6B en GPU consumer se esperan decenas de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mehreganafshari/qwen3-0.6b-persian-lora | 0,6B (base) + LoRA r=8 | 512 (entrenamiento) | Pérdida test 1,4907; sin benchmarks | No disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-0.6B | 0,6B | No disponible en la información | No disponible | No disponible en la información | Hugging Face (modelo base oficial) |
| Otros adaptadores persas sobre modelos pequeños | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría (adaptadores persas sobre modelos de 0,6B); los datos de modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Es un experimento educativo según el propio autor; no está pensado para producción sin evaluación adicional.
- El entrenamiento usa solo 2.500 ejemplos y 1 época, lo que limita la cobertura y generalización del ajuste.
- La longitud máxima de secuencia de 512 tokens restringe el contexto efectivo en inferencia; no es adecuado para tareas que requieran contexto largo.
- No hay benchmarks estandarizados ni evaluaciones humanas publicadas; la mejora se basa únicamente en pérdidas de validación y test.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; habría que consultar la licencia del modelo base Qwen3-0.6B y la del adaptador.
- Riesgo de alucinación inherente a modelos de 0,6B, probablemente agravado por el ajuste con pocos datos.
- El adaptador está orientado a persa; el rendimiento en otros idiomas puede degradarse respecto al modelo base.
- El repositorio reporta 0.0 GB de tamaño y 0 descargas, lo que sugiere que los archivos del adaptador pueden no estar correctamente subidos o son de tamaño despreciable; conviene verificar la carpeta `adapter/` antes de usarlo.
- Sesgos conocidos: no documentados, pero heredados del modelo base y del dataset de instrucciones persas utilizado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/mehreganafshari/qwen3-0.6b-persian-lora
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset Persian-SFT-102K: https://huggingface.co/datasets/amiralifirouzi/Persian-SFT-102K
