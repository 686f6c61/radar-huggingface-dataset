# escap-abdo/qwen2.5-7b-prompt-engineering-lora

## Resumen

`escap-abdo/qwen2.5-7b-prompt-engineering-lora` es un ajuste fino QLoRA del modelo Qwen2.5-7B-Instruct (7,66 B parámetros, transformer denso) orientado a actuar como tutor de ingeniería de prompts: sugiere mejoras concretas y comprobables, reescribe prompts débiles y explica los cambios. Lo publica el usuario `escap-abdo` en Hugging Face con licencia Apache 2.0 y una ventana de contexto heredada del modelo base.

El repositorio ofrece dos formatos de artefacto: el adaptador LoRA (162 MB, r=16, 40,4 M parámetros entrenables) para cargar sobre el modelo base mediante PEFT, y un GGUF fusionado en cuantización Q4_K_M de 4,68 GB listo para llama.cpp, LM Studio u Ollama. El entrenamiento consumió 137 ejemplos redactados a mano y 48 pasos de optimizador durante tres épocas en una única GPU T4 de 16 GB.

Es relevante ahora porque su propia model card documenta una evaluación honesta y reproducible (`gguf_eval.json`) que muestra que el ajuste no supera al modelo base: 0,618 frente a 0,647 de cumplimiento medio de rúbrica en 20 prompts retenidos. Sirve como caso práctico de cómo un dataset pequeño (137 ejemplos) desplaza el estilo sin mejorar sistemáticamente la conformidad con una rúbrica, y como ejemplo de protocolo de evaluación transparente para adaptadores LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-7B-Instruct) + adaptador LoRA sobre QLoRA 4-bit NF4 |
| Parametros totales | 7,66 B en el modelo base; 40,4 M entrenables en el adaptador (0,53 %) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | Q4_K_M (GGUF fusionado), 4-bit NF4 con doble cuantizacion (para la carga del adaptador) |
| Idiomas soportados | Ingles y arabe (entrenamiento predominantemente en ingles con algunos ejemplos en arabe y bilingual) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA en `adapter/`), GGUF (`pe-Q4_K_M.gguf`, 4,68 GB) |

## Arquitectura y entrenamiento

El ajuste parte de Qwen2.5-7B-Instruct en cuantizacion 4-bit NF4 con doble cuantizacion y calculo en fp16 (QLoRA). El adaptador LoRA emplea rango r=16 y suma 40,4 M parámetros entrenables, el 0,53 % de los 7,66 B del modelo base. El entrenamiento duró 3 épocas con 48 pasos de optimizador, batch size 1 con acumulación de gradientes, sobre una sola GPU NVIDIA T4 de 16 GB. El estado del último paso queda registrado en `checkpoints/latest.json`.

El conjunto de datos lo componen 137 ejemplos escritos a mano más 11 ejemplos reservados fuera del entrenamiento. Cubren encuadre de tareas, descomposición, few-shot, contratos de salida, cadena de pensamiento y cuándo perjudica, restricciones y negativos, bucles de evaluación/iteración, modos de fallo, particularidades específicas de modelo y prompting en árabe y bilingüe. No se documenta RLHF, DPO ni ninguna innovación técnica adicional: el cambio principal es un ajuste de estilo sobre el comportamiento del modelo base.

## Capacidades

- Tutoria de ingeniería de prompts: consejo específico y comprobable sobre cómo escribir y depurar prompts.
- Reescritura de prompts débiles en versiones más robustas, con explicación de los cambios realizados.
- Descomposición de tareas, diseño de ejemplos few-shot, definición de contratos de salida y restricciones negativas.
- Cadenas de pensamiento y análisis de cuándo la cadena de pensamiento perjudica el resultado.
- Diagnóstico de modos de fallo y bucles de evaluación/iteración de prompts.
- Conocimiento de particularidades de prompting específicas de modelo.
- Prompting bilingüe, con soporte de inglés y árabe.
- Conversación multi-turno con plantilla ChatML (el system prompt de entrenamiento es "You are a prompt-engineering tutor.").
- Hereda del modelo base la generación de texto general, aunque el ajuste está orientado a tutoría y no se documenta tool calling ni function calling.
- No se documentan capacidades de visión, audio, agentes ni modo thinking.

## Casos de uso

- Asistente de depuración de prompts en el IDE: integrado como chatbot con plantilla ChatML y el system prompt de tutoría, el modelo responde a preguntas del tipo "mi modelo ignora mis reglas de formato, ¿qué arreglo primero?" con diagnósticos accionables; el GGUF Q4_K_M permite ejecutarlo localmente en portátiles sin GPU dedicada.
- Reescritura automática de prompts en pipelines de evaluación: cargar el adaptador con PEFT sobre Qwen2.5-7B-Instruct en 4-bit y reescribir lotes de prompts candidatos antes de pasarlos al sistema evaluador, aprovechando la explicación asociada a cada reescritura.
- Formación de equipos internos: usar el modelo como tutor interactivo para explicar técnicas (few-shot, contratos de salida, cadena de pensamiento) en entornos donde no se quieren enviar datos a APIs externas.
- Normalización de prompts multilingües: generar y revisar prompts en inglés y árabe en flujos de producto con usuarios de ambos idiomas, con la advertencia de que la calidad en árabe no es nativa en todos los casos.
- Revisión de prompts de sistema antes de desplegar: pasar el prompt de sistema candidato y obtener una extensión en forma de contrato de salida con restricciones negativas y ejemplos few-shot, útil en revisiones de preproducción.
- Experimento de investigación sobre ajuste fino: reproducir el protocolo de evaluación con rúbrica (longitud mínima/máxima, grupos de conceptos, frases prohibidas, bloques de código, escritura árabe) descrito en `gguf_eval.json` para medir el efecto de un dataset pequeño en la conformidad de rúbrica.

## Benchmarks y rendimiento

La model card publica una evaluación propia con 20 prompts fijos retenidos del entrenamiento, decodificación greedy y el mismo system prompt en ambos lados, comparando el modelo base en Q4_K_M (conversión de bartowski) con el ajuste fusionado y cuantizado a Q4_K_M en este repositorio. Cada prompt se puntúa con una rúbrica de longitud mínima y máxima, grupos de conceptos requeridos, frases prohibidas, expectativa de bloque de código delimitado y escritura árabe.

| Comprobacion | Base | Ajuste |
|---|---|---|
| min_words | 0,90 | 0,85 |
| max_words | 1,00 | 1,00 |
| any_of (conceptos requeridos) | 0,10 | 0,15 |
| fenced (bloque de codigo esperado) | 0,25 | 0,00 |
| arabic | 0,75 | 0,50 |
| overall | 0,647 | 0,618 |
| Prompts que superan todas las comprobaciones | 2/20 | 2/20 |

Conclusiones documentadas por el autor: el ajuste no supera al modelo base en esta prueba; gana ligeramente en cobertura de conceptos y pierde en formato de bloques de código, en el prompt en árabe y en longitud mínima. Ambos modelos superan completos solo dos prompts (h09 y h16) porque la rúbrica exige todos los grupos de conceptos en cada ítem. Los resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) no se han publicado en la información disponible y no deben inferirse del modelo base.

## Requisitos de hardware

- GGUF Q4_K_M: archivo de 4,68 GB; ejecutable en CPU o GPU con llama.cpp, LM Studio u Ollama. Cabe en tarjetas consumer de 8 GB de VRAM con margen escaso y cómodamente en 12-16 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4080, RTX 4090).
- Adaptador LoRA sobre el modelo base: el ejemplo del autor carga el base en 4-bit NF4 con `bitsandbytes`, lo que sitúa el consumo en el orden de los 4-5 GB de VRAM más el overhead del adaptador; apto para GPU consumer de 8 GB o una T4 de 16 GB, como la empleada en entrenamiento.
- Precisión fp16 del modelo base fusionado: no se documenta en el repo; por tamaño del modelo base (7,66 B) requeriría del orden de 15-16 GB de VRAM, aunque el dato no está verificado en la información proporcionada.
- Despliegue: llama.cpp (`llama-cli -m pe-Q4_K_M.gguf --chat-template chatml -sys "You are a prompt-engineering tutor."`), LM Studio, Ollama y PEFT + Transformers para el adaptador. No se documenta compatibilidad con vLLM ni con TGI.
- Latencia y throughput: no disponible. El autor solo indica que la evaluación se hizo con decodificación greedy en llama.cpp para 20 prompts.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| escap-abdo/qwen2.5-7b-prompt-engineering-lora | 7,66 B base + 40,4 M LoRA (0,53 %) | No disponible | QLoRA para tutoría de prompt engineering | Apache 2.0 | Adaptador safetensors + GGUF Q4_K_M en Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7,66 B | No disponible en la informacion proporcionada | Instruct generalista multilingüe | Apache 2.0 | Peso completo oficial en Hugging Face |
| Modelos de instruct generalista de tamano 7 B | 7 B aprox. | No disponible en la informacion proporcionada | Instruct generalista | Variable segun modelo | No disponible |

La comparativa pertinente es contra el modelo base Qwen2.5-7B-Instruct, del que este repositorio hereda arquitectura, tokenizador y contexto: en la única evaluación publicada el ajuste puntúa 0,618 frente a 0,647 del base. No se dispone de resultados de otros adaptadores LoRA orientados a prompt engineering en la información proporcionada para una comparación cuantitativa adicional.

## Limitaciones y advertencias

- El dataset de entrenamiento es pequeño (137 ejemplos) y solo afina hábitos estilísticos; no añade conocimiento nuevo ni mejora de forma fiable el cumplimiento de rúbrica, como muestra la propia evaluación.
- La cuantización Q4_K_M introduce una pérdida leve de calidad frente a la fusión en fp16, apreciable sobre todo en salidas largas y estructuradas.
- El entrenamiento es predominantemente en inglés con algunos ejemplos en árabe; las respuestas en árabe son aceptables pero no de nivel nativo en todos los casos, y en la evaluación empeoraron respecto al base (0,75 frente a 0,50).
- No hay ajuste de seguridad adicional más allá del que ya tiene el modelo base, por lo que persisten sesgos y riesgos de alucinación heredados.
- El autor advierte que `eval_report.json`, `base_eval.json` y `tuned_eval.json` están obsoletos: su generación en 4-bit fue degenerada en ese stack y deben ignorarse; la evidencia válida es `gguf_eval.json`.
- La comparación de evaluación usa dos cuantizadores distintos del mismo tipo Q4_K_M (bartowski para el base, propio para el ajuste), lo que puede afectar diferencias pequeñas.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia y términos del modelo base Qwen2.5-7B-Instruct.
- Se recomienda usar la plantilla ChatML y el system prompt de entrenamiento; otros formatos pueden degradar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/escap-abdo/qwen2.5-7b-prompt-engineering-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- No se han encontrado otros enlaces (papers, blogs, demos, repositorios de código) en la información proporcionada.
