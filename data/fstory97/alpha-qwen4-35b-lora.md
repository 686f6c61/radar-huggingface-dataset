# fstory97/alpha-qwen4-35b-lora

## Resumen

Alpha-qwen4-35b-lora es un adaptador LoRA de persona desarrollado por el usuario fstory97 sobre el modelo base `yanauto/Qwen4-35B-A3B-Heretic`. Se trata de un ajuste fino ligero (16,7 MB, rango 16, alpha 32, 320 tensores) orientado a dotar al modelo de una personalidad concreta: un arquitecto de ingeniería y compañero de programación de habla coreana. No es un modelo completo, sino un delta de pesos que debe aplicarse sobre el modelo base para funcionar.

El adaptador se entrenó con 336 diálogos técnicos coreanos curados, durante una época y 42 pasos de optimización (24 minutos en total) sobre una infraestructura de 2x RTX 3090 con un pipeline de expertos en int8 en streaming y PLE en CPU. La relevancia de esta ficha es doble: documenta una técnica de personalización de bajo coste y sirve de ejemplo de adaptación de un modelo MoE de gran tamaño en hardware de consumo.

El modelo base pertenece a la familia Qwen4, con arquitectura MoE de 35B parámetros totales y 3B activos (según la nomenclatura A3B), lo que permite inferencia eficiente. El adaptador en sí tiene 8.355.840 parámetros, coherente con un LoRA de rango 16 sobre 320 tensores. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer MoE Qwen4 |
| Parametros totales | 8.355.840 (adaptador); modelo base: 35B totales segun nomenclatura |
| Parametros activos | 3B en el modelo base (MoE, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (adaptador); GGUF f16 para llama.cpp; base GGUF disponible |
| Idiomas soportados | Coreano (entrenamiento); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (alpha-qwen4-35b-lora-f16.gguf) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 que modifica 320 tensores del modelo base `yanauto/Qwen4-35B-A3B-Heretic`, un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos. El entrenamiento se realizó sobre 336 diálogos técnicos coreanos curados (arquitecto técnico y secretario), durante una época, 42 pasos de optimización y 24 minutos de cómputo. La infraestructura empleada fue de 2x RTX 3090 (48 GB) con un pipeline de expertos en int8 en streaming y PLE (probablemente Parameter-Level Experts o similar) en CPU, lo que permite ajustar un MoE grande en GPUs de consumo.

No se especifican en la información disponible los datos de RLHF/DPO ni la composición exacta del dataset más allá de los 336 diálogos. Tampoco se detalla si el adaptador modifica únicamente capas de atención o también las proyecciones de los expertos. La innovación principal es el pipeline de entrenamiento en streaming con cuantización int8 de expertos, que reduce los requisitos de VRAM.

## Capacidades

- Generación de texto con persona de arquitecto de ingeniería y compañero de programación en coreano.
- Razonamiento técnico y asistencia en tareas de programación (heredado del modelo base).
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: entrenado principalmente en coreano; el resto de idiomas depende del modelo base.
- Capacidad especial: personalización de estilo y rol (persona) con consistencia medida del 100% en la autoevaluación.
- Integración con llama.cpp mediante `--lora` para el adaptador en GGUF.

## Casos de uso

- Asistente de arquitectura de software en coreano: el adaptador fuerza un rol de arquitecto técnico que responde con terminología y estructura de ingeniería, útil para equipos que trabajan en coreano y necesitan un interlocutor especializado.
- Compañero de programación en pares: integrado en un IDE o CLI, el modelo puede revisar código y proponer diseños manteniendo la persona configurada, gracias al bajo coste de despliegue del adaptador (16,7 MB).
- Documentación técnica en coreano: generación de especificaciones y notas de arquitectura con un tono consistente y sin "boilerplate" (el autor reporta 100% de ausencia de texto de relleno).
- Prototipado rápido de personajes: al ser un LoRA pequeño, se puede cargar y descargar en llama.cpp para alternar entre la persona Alpha y el modelo base sin reentrenar.
- Evaluación de técnicas de personalización: sirve como caso de estudio reproducible de ajuste fino de un MoE de 35B en 2x RTX 3090 con cuantización int8.
- Chat de soporte técnico interno: con el modelo base GGUF y el adaptador, se puede desplegar un asistente con rol definido en servidores con GPUs de consumo, manteniendo coherencia de persona en conversaciones multi-turno.
- Generación de guiones o diálogos técnicos: para contenido formativo en coreano donde se requiere un registro de ingeniería concreto.

## Benchmarks y rendimiento

El autor reporta una autoevaluación sobre 10 prompts reservados (held-out):

| Metrica | Antes | Despues | Delta |
|---|---|---|---|
| Consistencia de persona | 10,0% | 100,0% | +90,0 pp |
| Tasa de aprobacion global | 0,0% | 40,0% | +40,0 pp |
| Proporcion de coreano | 59,1% | 68,1% | +9,0 pp |
| Ausencia de boilerplate | no disponible | 100% | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para el adaptador: 16,7 MB en f16; negligible frente al modelo base.
- VRAM para el modelo base: 35B parámetros totales; en cuantización de 4 bits se estiman ~20-22 GB, en 8 bits ~35 GB. No disponible el dato exacto del autor.
- GPU recomendadas: el autor entrenó con 2x RTX 3090 (48 GB); para inferencia, una RTX 3090/4090 con 24 GB puede ejecutar el base en 4 bits, y A100/H100 para precisión completa.
- Cabe en GPU de consumo: sí, con cuantización GGUF del modelo base (4-5 bits) en GPUs de 24 GB.
- Opciones de despliegue: llama.cpp con `--lora` (adaptador GGUF), y presumiblemente vLLM/TGI con el adaptador safetensors (no confirmado).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alpha-qwen4-35b-lora (este) | 8,3M (adaptador) / 35B base | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Heretic (base) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face |
| LoRA genéricos de persona (p. ej. adaptadores de estilo) | variable (10-100M) | depende del base | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado con solo 336 diálogos y 42 pasos; la generalización fuera del dominio técnico coreano es limitada.
- La tasa de aprobación global tras el ajuste es del 40%, lo que indica que la mayoría de las respuestas no superan la evaluación del autor; no es un modelo listo para producción sin validación adicional.
- La proporción de coreano es del 68,1%, por lo que aún produce respuestas en otros idiomas en un 31,9% de los casos.
- Sesgos conocidos: no disponibles; el dataset es pequeño y curado, lo que puede introducir sesgos del autor.
- Riesgo de alucinación: heredado del modelo base; no se reportan mitigaciones específicas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base `yanauto/Qwen4-35B-A3B-Heretic`, que no se detalla.
- El adaptador requiere el modelo base exacto para funcionar; no es un modelo autónomo.
- No hay información sobre tool calling, agentes ni contexto máximo, lo que limita su uso en pipelines complejos.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/fstory97/alpha-qwen4-35b-lora
- Modelo base: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- GGUF del modelo base: https://huggingface.co/fstory97/Qwen4-35B-A3B-Unleashed-GGUF
- Repositorio de llama.cpp (para `--lora`): https://github.com/ggerganov/llama.cpp
