# cosmicishan/Llama-3.1-8B-PDDL-CoT-Binary

## Resumen

Llama-3.1-8B-PDDL-CoT-Binary es un ajuste fino (fine-tune) del modelo Llama 3.1 8B Instruct de Meta, desarrollado por el usuario cosmicishan y publicado en Hugging Face. El modelo está especializado en planificación automática (automated planning) en formato PDDL (Planning Domain Definition Language) mediante razonamiento en cadena de pensamiento (chain-of-thought) y una formulación binaria de la tarea. Se trata de un derivado de un SFT previo del mismo autor, cosmicishan/Llama-3.1-8B-PDDL-CoT-SFT, lo que indica un pipeline de ajuste en al menos dos etapas.

El modelo resuelve el problema de generar planes válidos en dominios PDDL, una tarea clásica de la investigación en IA simbólica que tradicionalmente requiere planificadores dedicados como Fast Downward o VAL. Al emplear un LLM ajustado con razonamiento explícito, el modelo puede abordar la generación de planes de forma flexible y en lenguaje natural, lo cual es relevante para pipelines híbridos de neuro-simbólico y para agentes que necesitan planificar acciones en entornos estructurados.

Con 8.030.261.248 parámetros (8B), arquitectura Llama 3.1 y un tamaño de repositorio de 16,1 GB en formato safetensors, el modelo es desplegable en GPUs de consumo de gama alta. Su acceso está restringido (gated) y la licencia es Llama 3.1, por lo que su uso comercial está sujeto a los términos de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 (8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta hasta 128K tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.1 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | cosmicishan/Llama-3.1-8B-PDDL-CoT-SFT |
| Acceso | Restringido (gated) |
| Tamano del repo | 16,1 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.1 8B, un transformer decoder-only denso con 8.030.261.248 parámetros. El ajuste se realizó sobre cosmicishan/Llama-3.1-8B-PDDL-CoT-SFT, un SFT previo del mismo autor, y el sufijo "Binary" sugiere una segunda etapa de ajuste orientada a una formulación binaria de la tarea de planificación (probablemente clasificación o verificación binaria de planes o transiciones PDDL). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica principal es la combinación de chain-of-thought (CoT) con PDDL: el modelo genera un razonamiento intermedio antes de producir el plan o la respuesta binaria, lo que facilita la descomposición de dominios de planificación complejos. No se han documentado innovaciones adicionales como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generacion de texto y razonamiento en cadena de pensamiento (chain-of-thought) orientado a tareas de planificacion.
- Generacion y manipulacion de representaciones PDDL (dominios y problemas de planificacion).
- Razonamiento multi-paso para descomponer problemas de planificacion en subobjetivos.
- Capacidad de producir respuestas binarias (formulacion "Binary" del ajuste), probablemente para verificar validez de planes o transiciones.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no confirmado explicitamente, aunque el razonamiento CoT y la planificacion son capacidades base para agentes.
- Capacidades multilingues: no disponible.
- Capacidades especiales: etiquetas think (chain-of-thought), planificacion PDDL.

## Casos de uso

- **Planificacion automatica en entornos simulados**: el modelo puede generar planes PDDL para dominios como logistica, torres de Hanoi o blocks world, integrándose en pipelines de investigación en IA simbólica donde se compara con planificadores clásicos.
- **Verificacion binaria de planes**: gracias a su ajuste "Binary", puede usarse para clasificar si un plan o una transición PDDL es válida, como componente de un sistema de validación automatizada.
- **Generacion de dominios y problemas PDDL**: el modelo puede asistir en la creación de ficheros de dominio y problema para benchmarks de planificación, reduciendo el esfuerzo manual de modelado.
- **Agentes neuro-simbolicos**: integrado como módulo de planificación de alto nivel en agentes que necesitan descomponer objetivos en acciones discretas antes de ejecutarlas con herramientas externas.
- **Investigacion en razonamiento con CoT**: sirve como modelo de referencia para estudiar cómo el chain-of-thought afecta a la precisión en tareas de planificación simbólica frente a modelos no ajustados.
- **Generacion de datos sinteticos de planificacion**: puede producir trazas de razonamiento y planes etiquetados para ampliar datasets de entrenamiento de otros modelos de planificación.
- **Educacion y prototipado**: útil en entornos docentes para ilustrar la intersección entre LLMs y planificación clásica, con ejemplos de dominios PDDL resueltos paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: en FP16/BF16, aproximadamente 16 GB de VRAM para los pesos (8B parámetros × 2 bytes) más overhead de activaciones y KV cache; en cuantización de 8 bits, alrededor de 8-9 GB; en 4 bits, aproximadamente 5-6 GB.
- **GPU recomendadas**: A100 40GB/80GB, H100, L40S para despliegue en producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en FP16 con contexto moderado.
- **Consumer GPU**: cabe en RTX 4090/3090 en FP16 con contexto limitado, y en GPUs de 12-16 GB (RTX 4080, RTX 4070 Ti) si se cuantiza a 8 o 4 bits.
- **Opciones de despliegue**: transformers (biblioteca declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`); vLLM, llama.cpp u Ollama no están confirmados pero son compatibles con pesos safetensors convertidos.
- **Latencia y throughput**: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-PDDL-CoT-Binary | 8B | No disponible (base 128K) | Planificacion PDDL + CoT binario | Llama 3.1 | Gated en HF |
| cosmicishan/Llama-3.1-8B-PDDL-CoT-SFT | 8B | No disponible | Planificacion PDDL + CoT (SFT) | Llama 3.1 | HF (modelo base) |
| Llama 3.1 8B Instruct (Meta) | 8B | 128K | Proposito general | Llama 3.1 | Publico en HF |
| Qwen2.5-7B-Instruct | 7B | 128K | Proposito general, codigo, matematicas | Apache 2.0 | Publico en HF |

El modelo se distingue de los modelos generalistas por su especialización en PDDL y planificación, pero no hay datos de rendimiento comparativo disponibles para cuantificar la mejora.

## Limitaciones y advertencias

- **Sesgos conocidos**: no disponible; al derivar de Llama 3.1 hereda los sesgos del modelo base, no documentados en esta ficha.
- **Riesgo de alucinacion**: alto en tareas de planificación si el modelo genera planes sintácticamente válidos pero semánticamente incorrectos; se recomienda validación con un planificador externo (VAL, Fast Downward).
- **Limitaciones de contexto o idioma**: la longitud de contexto efectiva del fine-tune no está confirmada; los idiomas soportados no están documentados, aunque el modelo base es multilingüe.
- **Restricciones de licencia**: licencia Llama 3.1, que impone condiciones de uso comercial, atribución y restricciones de redistribución; el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.
- **Caveats para produccion**: el modelo tiene 0 descargas y 0 likes, sin evidencia de validación comunitaria; no se han publicado benchmarks ni evaluación independiente; el pipeline de ajuste en dos etapas (SFT + Binary) no está documentado en detalle, lo que dificulta reproducir o auditar el entrenamiento.
- **Dominio limitado**: especializado en PDDL y planificación; su rendimiento en tareas generales puede degradarse respecto al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/cosmicishan/Llama-3.1-8B-PDDL-CoT-Binary
- Modelo base (SFT): https://huggingface.co/cosmicishan/Llama-3.1-8B-PDDL-CoT-SFT
- Modelo base original (Meta Llama 3.1): https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
