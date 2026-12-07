# mahan13900/Mahan-Nano-Base

## Resumen

Mahan Nano Base es un repositorio publicado por el usuario mahan13900 en Hugging Face bajo el identificador `mahan13900/Mahan-Nano-Base`. A pesar de estar etiquetado con la arquitectura `qwen3` y el pipeline `text-generation`, la propia model card aclara de forma explícita que el artefacto actual es únicamente un tokenizer: no se incluyen pesos de un modelo entrenado. Por tanto, no estamos ante un modelo listo para inferencia, sino ante la fase de preparación de vocabulario de un proyecto de modelo de lenguaje de pequeño tamaño.

El repositorio contiene archivos de tokenizer y un informe de entrenamiento en la subcarpeta `tokenizer/`, con un tokenizer de tipo byte-level BPE que declara soporte para persa (`fa`) e inglés (`en`). El recuento de parámetros reportado por safetensors asciende a 550.181.632, aunque este dato debe interpretarse con cautela dado que la model card niega la existencia de pesos entrenados; podría corresponder a una configuración de arquitectura declarada o a artefactos auxiliares.

La relevancia de esta ficha es limitada en términos prácticos: se trata de un proyecto incipiente, sin descargas ni interacciones, sin licencia declarada y sin benchmarks. Resulta útil como referencia para quien quiera reutilizar su tokenizer multilingüe persa-inglés o seguir el desarrollo del modelo, pero no como componente de producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | declarada como qwen3 (transformer); no se aportan pesos entrenados |
| Parametros totales | 550.181.632 (según safetensors) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | persa (fa), inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (declarado); el artefacto real es un tokenizer byte-level BPE |

## Arquitectura y entrenamiento

La información disponible no permite describir la arquitectura interna más allá de la etiqueta `qwen3` asociada al repositorio, que sugiere una familia de transformers decoder-only con atención causal estándar. No se especifican número de capas, dimensiones ocultas, cabezas de atención ni estrategias de atención lineal o decodificación especulativa. El dato de 550 millones de parámetros apunta a un modelo de escala pequeña, pero la model card insiste en que no se suministran pesos entrenados, por lo que no puede confirmarse que esa cifra corresponda a un modelo efectivamente construido.

En cuanto al entrenamiento, el único artefacto documentado es el tokenizer, entrenado presumiblemente sobre corpus en persa e inglés con un esquema byte-level BPE. No se detalla el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. La model card advierte además que los tokens especiales por sí solos no generan capacidad de razonamiento ni de rellenado intermedio (fill-in-the-middle), y recomienda evaluar el comportamiento downstream una vez entrenado el modelo.

## Capacidades

- Tokenización de texto en persa e inglés mediante un tokenizer byte-level BPE.
- Gestión de tokens especiales (incluido el token de fin de secuencia, `eos_token_id`).
- Soporte de `split_special_tokens` y de uso sin tokens especiales añadidos automáticamente.
- No se documenta generación de texto, razonamiento, código, matemáticas ni visión, al no existir pesos entrenados.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento explícito ni etiquetas think.
- Capacidades multilingües limitadas a los dos idiomas declarados.

## Casos de uso

- Preparación de pipelines de tokenización para un futuro modelo persa-inglés: el tokenizer puede integrarse ya en scripts de preprocesado para normalizar y segmentar corpus en ambos idiomas antes del entrenamiento.
- Reutilización del vocabulario en proyectos de investigación sobre modelos pequeños: sirve como base para experimentos de entrenamiento desde cero con una arquitectura tipo qwen3 de ~550 millones de parámetros.
- Análisis de cobertura léxica del persa: permite medir la tasa de compresión y la fragmentación de palabras persas para evaluar la calidad del vocabulario byte-level BPE.
- Evaluación comparativa de tokenizers: puede contrastarse con tokenizers multilingües de referencia para estudiar el equilibrio entre persa e inglés en el reparto de tokens.
- Docencia y prototipado: útil en entornos académicos para ilustrar el flujo `AutoTokenizer` con subcarpeta y tokens especiales en un caso real.
- Integración en pipelines de Hugging Face Endpoints compatible: el repositorio declara compatibilidad con endpoints, lo que permite desplegar el tokenizer como servicio auxiliar de preprocesado.
- No es adecuado para generación de texto, atención al cliente, generación de código en producción ni tareas de razonamiento, al carecer de pesos entrenados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No aplica inferencia de modelo: al no existir pesos entrenados, no requiere VRAM para generación.
- El tokenizer puede ejecutarse en CPU con un consumo de memoria del orden de decenas de megabytes, adecuado para cualquier portátil.
- Si en el futuro se materializa un modelo de ~550 millones de parámetros, cabría en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090 en cuantizaciones de 4 y 8 bits, y en A100 o H100 para entrenamiento o inferencia en precisión completa.
- Opciones de despliegue del tokenizer: `transformers` con `AutoTokenizer`, y potencialmente `tokenizers` de Hugging Face para uso nativo en Rust o Python.
- No se dispone de datos de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mahan Nano Base | 550 M (declarados) | no disponible | fa, en | no disponible | solo tokenizer |
| Qwen2.5-0.5B | ~494 M | 32 768 tokens | multilingüe | Apache 2.0 | pesos completos |
| SmolLM2-360M | ~360 M | 8 192 tokens | inglés principalmente | Apache 2.0 | pesos completos |
| Gemma 2 2B | ~2 600 M | 8 192 tokens | multilingüe | Gemma Terms | pesos completos |

La comparación es estructuralmente desigual: los modelos alternativos ofrecen pesos entrenados, contexto definido y licencia clara, mientras que Mahan Nano Base solo aporta el tokenizer. No se dispone de datos de rendimiento para una comparación cuantitativa.

## Limitaciones y advertencias

- Ausencia total de pesos entrenados: el repositorio no permite generar texto ni ejecutar ninguna tarea de inferencia.
- Licencia no declarada: no puede asumirse permiso para uso comercial ni para redistribución.
- Sin benchmarks ni evaluaciones publicadas, por lo que no hay evidencia de calidad en ninguna tarea.
- Idiomas limitados a persa e inglés; no se documenta cobertura de otras lenguas.
- El recuento de parámetros vía safetensors puede inducir a error al no corresponderse con un modelo funcional.
- Riesgo de alucinación no evaluable al no existir modelo generativo.
- Sesgos desconocidos: no se documenta la composición del corpus de entrenamiento del tokenizer.
- Proyecto con cero descargas y cero interacciones: sin comunidad ni mantenimiento verificable.
- La fecha de creación y actualización del repositorio (2026) resulta anómala y conviene verificar la procedencia antes de cualquier uso.

## Enlaces

- Hugging Face: https://huggingface.co/mahan13900/Mahan-Nano-Base
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
