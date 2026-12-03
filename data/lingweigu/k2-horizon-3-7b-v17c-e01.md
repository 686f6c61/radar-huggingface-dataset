# LingweiGu/K2-Horizon-3.7B-v17c-e01

## Resumen

K2-Horizon-3.7B-v17c-e01 es un ajuste fino supervisado (SFT) del modelo base IFM/K2-Horizon-3.7B, publicado por el usuario LingweiGu en Hugging Face. Se trata de un checkpoint de inferencia resultante de una época de entrenamiento sobre una mezcla de trayectorias de código denominada "v17c", finalizada en el paso 1251 del optimizador. El modelo conserva la arquitectura original del modelo base y se distribuye con licencia Apache 2.0.

El modelo está orientado a generación de texto y conversación, con un sesgo claro hacia tareas de programación derivado de su dataset de ajuste. Su tamaño real en safetensors es de 5.058.255.360 parámetros (aproximadamente 5,06 mil millones), pese a que el nombre comercial indique 3.7B, lo que sugiere que el identificador hace referencia a los parámetros activos o a una convención del modelo base y no al total. El repositorio ocupa 10,1 GB.

La relevancia de esta ficha es limitada pero concreta: se trata de un fine-tune comunitario de un modelo poco documentado, sin benchmarks publicados ni model card detallada, por lo que su evaluación debe hacerse con cautela. Es útil para quienes ya trabajan con la familia K2-Horizon y quieren un checkpoint afinado para código, pero no dispone de información pública sobre contexto, idiomas o rendimiento medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (implementación upstream de Transformers, requiere `trust_remote_code=True`); detalles internos no disponibles |
| Parametros totales | 5.058.255.360 (según safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint IFM/K2-Horizon-3.7B (revisión 364e884e27fad049a325b9246902a28d25f2da11). La arquitectura subyacente es la del modelo base, implementada mediante código personalizado de Transformers, lo que obliga a cargar el modelo con `trust_remote_code=True`. No se especifica en la información disponible si se trata de un transformer denso, un MoE o una arquitectura híbrida; el número de parámetros totales (5,06B) frente a la denominación "3.7B" del nombre es un dato que no se aclara en la model card.

El entrenamiento consistió en una época de SFT sobre la mezcla "v17c coding trajectory mix", es decir, un conjunto de trayectorias de código, y finalizó en el paso 1251 del optimizador. No se documentan el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo fases posteriores de RLHF o DPO. Tampoco se describen innovaciones técnicas como decodificación especulativa o atención lineal. Los safetensors, la configuración, el tokenizer y la plantilla de chat corresponden al checkpoint de fin de época guardado.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado (`text-generation`, `conversational`).
- Especialización probable en código: el ajuste se realizó sobre una mezcla de trayectorias de programación, aunque no se detallan las tareas concretas cubiertas.
- Soporte de plantilla de chat incluida en el repositorio, lo que facilita el uso conversacional.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Asistencia a la programación en editor: el modelo puede integrarse en extensiones tipo copiloto para autocompletar y explicar fragmentos de código, aprovechando su ajuste sobre trayectorias de código. Requiere validar antes la longitud de contexto real del modelo base.
- Generación de tests unitarios: dado un fragmento de código, el modelo puede proponer casos de prueba, una tarea típica de los datasets de trayectorias de programación. Es adecuado por su naturaleza de fine-tune sobre código, aunque sin benchmarks que confirmen calidad.
- Refactorización asistida: uso en pipelines internos que reciben un bloque de código y devuelven una versión reescrita, con revisión humana obligatoria dado el riesgo de alucinación.
- Chat técnico de soporte: conversaciones multi-turno sobre dudas de programación, usando la plantilla de chat incluida y desplegando con Transformers o vLLM si el modelo base lo soporta.
- Generación de documentación técnica: a partir de firmas de funciones o módulos, producir docstrings y comentarios, un caso de bajo riesgo donde los errores son fáciles de detectar.
- Experimentación e investigación: como punto de partida para nuevos fine-tunes sobre la familia K2-Horizon, dado que es un checkpoint intermedio de una cadencia de versiones (v17c, e01) que sugiere iteración continua.
- Prototipado de agentes de código: si el modelo base soporta tool calling (no confirmado), podría usarse en bucles de agente para editar ficheros y ejecutar comandos, siempre con sandboxing.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 10-11 GB solo para pesos (5,06B parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomienda 16 GB o más.
- VRAM estimada en cuantización de 8 bits: alrededor de 5-6 GB para pesos, más overhead; en 4 bits, alrededor de 3 GB, aunque no se publican versiones GGUF ni AWQ/GPTQ oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en producción con contexto largo; RTX 4090 (24 GB) para FP16 con margen; RTX 3090/4080 (16-24 GB) para FP16 ajustado o 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 y previsiblemente en RTX 3090 en FP16; en GPUs de 8-12 GB requeriría cuantización, que no está publicada y habría que generar.
- Opciones de despliegue: Transformers con `trust_remote_code=True` es la vía documentada; vLLM, TGI, llama.cpp u Ollama no están confirmados para esta arquitectura personalizada y requerirían verificación.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| K2-Horizon-3.7B-v17c-e01 | 5,06B | no disponible | Apache 2.0 | Hugging Face, 202 descargas | Fine-tune SFT sobre código; sin benchmarks |
| IFM/K2-Horizon-3.7B (base) | ~3,7B (según nombre) | no disponible | no disponible | Hugging Face | Modelo base del que deriva este checkpoint |
| Alternativas de ~7B para código (p. ej. Qwen2.5-Coder-7B) | ~7B | 32k o superior según variante | Apache 2.0 en varias variantes | Amplia, con GGUF y AWQ | Benchmarks públicos y ecosistema maduro |

La comparación con modelos de código ampliamente adoptados es desfavorable en trazabilidad: este checkpoint no publica métricas, no ofrece cuantizaciones y depende de código personalizado. No se dispone de datos suficientes para comparar rendimiento de forma rigurosa.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia pública de calidad en código, matemáticas o razonamiento; cualquier uso en producción debe precederse de una evaluación propia.
- Model card mínima: no se documentan datos de entrenamiento, composición del dataset, número de tokens ni procesos de alineación, lo que impide auditar sesgos.
- Riesgo de alucinación: al ser un fine-tune sobre trayectorias de código sin datos de preferencia documentados, puede generar APIs, funciones o dependencias inexistentes.
- Idiomas no declarados: no se garantiza un buen rendimiento en castellano ni en otros idiomas distintos del inglés, idioma probable del dataset de código.
- Contexto desconocido: se desconoce la ventana real del modelo base, lo que limita el diseño de aplicaciones con documentos largos.
- Dependencia de `trust_remote_code=True`: implica ejecutar código del repositorio, con el riesgo de seguridad asociado; conviene revisar el código antes de cargarlo.
- Licencia Apache 2.0: permite uso comercial, pero al ser un fine-tune conviene verificar la licencia y las condiciones del modelo base IFM/K2-Horizon-3.7B, que no se detallan en la información disponible.
- Madurez baja: 202 descargas y 0 likes en el momento de la consulta, sin comunidad ni issues documentados; no hay garantía de mantenimiento.
- Discrepancia de tamaño: el nombre indica 3.7B pero los safetensors suman 5,06B; conviene confirmar la configuración real antes de dimensionar hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LingweiGu/K2-Horizon-3.7B-v17c-e01
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B/tree/364e884e27fad049a325b9246902a28d25f2da11
- Repositorio del autor: https://huggingface.co/LingweiGu
- Paper, blog o demo: no disponible en la información proporcionada.
