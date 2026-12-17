# kiel2/kiel-2-codex

## Resumen

kiel-2-codex es un modelo multimodal de visión y lenguaje derivado de Qwen/Qwen3-VL-4B-Instruct, publicado por el usuario kiel2 en Hugging Face. Se trata de un fine-tuning mediante adaptadores LoRA (PEFT, entrenado con Unsloth y TRL) orientado a generación de código a partir de imágenes, traducción de layouts y seguimiento de instrucciones técnicas. El modelo base tiene 4.000 millones de parámetros y arquitectura transformer multimodal con codificador visual, aunque la model card no detalla la arquitectura interna.

El repositorio distribuye tres artefactos: los adaptadores LoRA en la raíz (adapter_model.safetensors), pesos pre-cuantizados en 4 bits en el subdirectorio `4bit/` y pesos completos en 16 bits en `16bit/`. El tamaño total del repositorio es de 34,3 GB, lo que refleja la coexistencia de ambas variantes junto con los adaptadores. La licencia declarada es Apache 2.0, heredada del modelo base.

Su relevancia radica en que combina percepción visual con generación de código en un modelo de 4B parámetros, lo que permite desplegarlo en GPUs de consumo o en instancias con VRAM limitada (la propia model card menciona Tesla T4) para tareas como convertir capturas de interfaz en código, analizar diagramas técnicos o transcribir estructuras de layout. El modelo está etiquetado únicamente en inglés y cuenta con 124 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language (base Qwen3-VL-4B-Instruct); detalles internos no disponibles |
| Parametros totales | 4.000 millones (modelo base Qwen3-VL-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (subdirectorio `4bit/`) y 16 bits (subdirectorio `16bit/`); adaptadores LoRA en la raiz |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA en raiz; pesos completos en `4bit/` y `16bit/`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-4B-Instruct, un modelo vision-language de 4.000 millones de parámetros con codificador visual y decoder de lenguaje. Sobre esa base se aplicó un fine-tuning con adaptadores LoRA usando el framework Unsloth junto con Hugging Face TRL y PEFT. La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO.

El foco declarado del ajuste es la generación de código multimodal y el análisis estructural de layouts. El repositorio conserva los adaptadores LoRA originales (`adapter_model.safetensors`) además de las versiones fusionadas y cuantizadas, lo que permite tanto cargar el adaptador sobre el modelo base como usar directamente los pesos empaquetados. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de código a partir de imágenes: la model card indica que el modelo "bridges advanced visual perception with deep code generation", es decir, convierte información visual en código.
- Traducción de layouts: análisis de estructuras visuales (interfaces, diagramas) y su traducción a representaciones técnicas.
- Seguimiento de instrucciones técnicas complejas en contexto multimodal.
- Comprensión de imágenes y texto combinados (visión multimodal heredada de Qwen3-VL).
- Generación de texto general y razonamiento, heredados del modelo base.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la información proporcionada.

## Casos de uso

- Conversión de capturas de interfaz a código frontend: el modelo recibe una imagen de una pantalla o mockup y genera el código HTML/CSS o de componente correspondiente, aprovechando su especialización en generación de código multimodal.
- Digitalización de diagramas técnicos: a partir de una imagen de un diagrama de arquitectura o de flujo, el modelo puede generar representaciones textuales o código que reproduzca la estructura, gracias a su enfoque en análisis de layouts.
- Asistencia en documentación técnica: extraer información de capturas de documentación, tablas o esquemas y convertirla en fragmentos de código o documentación estructurada.
- Prototipado rápido en entornos con VRAM limitada: la variante de 4 bits permite ejecutar el modelo en GPUs de consumo o Tesla T4, adecuado para equipos de desarrollo sin acceso a GPUs de datacenter.
- Automatización de tareas de OCR estructurado con salida en código: transcribir formularios, tablas o paneles visuales a estructuras de datos o código de parsing.
- Evaluación e investigación en modelos vision-language pequeños: con 4B parámetros y licencia Apache 2.0, sirve como base para experimentos de fine-tuning adicional o comparativas de eficiencia en tareas de visión-código.
- Integración en pipelines de revisión de UI: analizar capturas de aplicaciones para detectar discrepancias entre el diseño y la implementación, generando sugerencias de código correctivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante de 4 bits está pensada para configuraciones de baja VRAM como una Tesla T4 (16 GB); la variante de 16 bits requiere aproximadamente 8-10 GB solo para pesos, más overhead de activaciones y del codificador visual.
- GPU recomendadas: la model card menciona explícitamente la Tesla T4 para la versión 4 bits; la versión 16 bits apunta a GPUs de mayor VRAM para entrenamiento e inferencia (no se especifican modelos concretos).
- Cabe en GPU de consumo: sí, la variante 4 bits es adecuada para GPUs de consumo con 8-16 GB de VRAM; la variante 16 bits puede caber en GPUs de 12-16 GB con cuantización adicional o en GPUs de 24 GB (RTX 3090/4090) con margen.
- Opciones de despliegue: carga directa con Hugging Face `transformers` mediante `AutoModelForVision2Seq` y `AutoProcessor`, especificando el subdirectorio `4bit` o `16bit`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kiel-2-codex | 4B (base Qwen3-VL-4B) | No disponible | Apache 2.0 | Hugging Face (PEFT, 4bit/16bit) |
| Qwen/Qwen3-VL-4B-Instruct | 4B | No disponible | Apache 2.0 | Hugging Face |
| Modelos vision-language de 4B de otros autores | No disponible | No disponible | No disponible | No disponible |

La comparativa más directa es con el modelo base Qwen/Qwen3-VL-4B-Instruct, del que hereda arquitectura, tamaño y licencia; kiel-2-codex añade un ajuste LoRA específico para generación de código y análisis de layouts. No se dispone de datos de benchmarks que permitan comparar el rendimiento frente al modelo base ni frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al estar entrenado únicamente en inglés, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinación: como todo modelo generativo, puede producir código o descripciones visuales incorrectas; no se han publicado evaluaciones de fiabilidad.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada y el soporte multilingüe se limita al inglés según las etiquetas del repositorio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base Qwen3-VL-4B-Instruct.
- Caveats para producción: el repositorio tiene un tamaño de 34,3 GB por incluir múltiples variantes; el pipeline no está declarado en Hugging Face; el modelo tiene muy poca tracción (124 descargas, 1 like) y no se han publicado benchmarks, por lo que se recomienda validación propia antes de uso en producción.
- La model card no documenta el dataset de entrenamiento ni el proceso de evaluación, lo que dificulta estimar su comportamiento fuera de las tareas declaradas.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/kiel-2-codex
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
