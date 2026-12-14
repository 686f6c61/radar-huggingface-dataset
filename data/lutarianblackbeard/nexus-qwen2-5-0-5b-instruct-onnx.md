# LutarianBlackBeard/nexus-qwen2.5-0.5b-instruct-onnx

## Resumen

NEXUS es un ajuste fino con LoRA de Qwen2.5-0.5B-Instruct, fusionado y exportado a ONNX con pesos de 4 bits para su ejecución en el navegador mediante transformers.js. Lo desarrolla LutarianBlackBeard (Ratul Chakraborty) como componente de un asistente on-device integrado en su portfolio personal. No es un modelo de chat general: su función es reescribir respuestas previamente seleccionadas de un conjunto aprobado por el propio sitio, adaptándolas a la pregunta del visitante sin introducir hechos nuevos.

El modelo resuelve un problema acotado de generación controlada: dado un par formado por la pregunta del usuario y una respuesta canónica extraída del contenido público del sitio, produce una reformulación que emplea únicamente los hechos contenidos en esa respuesta. Con 0,5 mil millones de parámetros y una ventana de contexto heredada de Qwen2.5, está pensado para inferencia local en el cliente, sin dependencia de servidores externos.

Su relevancia radica en el enfoque de despliegue: un modelo de 4 bits (~775 MB en ONNX) que corre en el navegador con una capa de verificación programática sobre cada respuesta y fallback a la respuesta fija si la comprobación falla. Es un ejemplo de integración de un LLM pequeño como post-procesador lingüístico dentro de un pipeline determinista, más que como generador autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste LoRA fusionado y exportado a ONNX |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | 4 bits asimetrica (MatMulNBits, block size 32) en `onnx/model_q4.onnx` |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_q4.onnx`, ~775 MB), tokenizer y config incluidos |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2. Sobre él se aplicó un ajuste fino con LoRA, posteriormente fusionado en los pesos base y exportado a ONNX con cuantización de 4 bits asimétrica (MatMulNBits, block size 32). El artefacto resultante ocupa aproximadamente 775 MB y está diseñado para ejecutarse con transformers.js en el navegador.

El conjunto de entrenamiento consta de 148 pares pregunta/respuesta generados a partir del contenido público del sitio. Cada entrada combina la pregunta del visitante y la respuesta canónica del sitio; cada objetivo es una reformulación que utiliza exclusivamente los hechos presentes en esa respuesta. No se emplearon datos privados. La evaluación se realizó sobre 98 preguntas reservadas, incluyendo tres proyectos excluidos del entrenamiento, con una capa de verificación automática (números, enlaces, pronombres, vocabulario, pares ítem/detalle, repetición) y fallback a la respuesta fija.

## Capacidades

- Reformulación controlada de respuestas: reescribe una respuesta canónica para adaptarla a la pregunta del visitante usando solo los hechos de esa respuesta.
- Generación de texto en inglés con estilo conversacional breve.
- Inferencia on-device en el navegador mediante transformers.js y ONNX Runtime Web.
- Ejecución con pesos de 4 bits (~775 MB), apta para entornos con memoria limitada.
- Integración en pipelines con verificación programática posterior y fallback determinista.
- No soporta tool calling, function calling ni razonamiento multi-paso de forma nativa para este fine-tune.
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).
- No está diseñado para responder desde memoria ni como chat general.

## Casos de uso

- Asistente de portfolio web: el sitio selecciona una respuesta aprobada de su propio contenido y NEXUS la reformula para la pregunta del visitante, ejecutándose íntegramente en el navegador sin enviar datos a un servidor.
- Reformulación de FAQs en sitios estáticos: dado un conjunto cerrado de respuestas canónicas, el modelo adapta el tono y la estructura a la formulación concreta del usuario, con verificación posterior de fidelidad.
- Post-procesador lingüístico en pipelines deterministas: se coloca tras un sistema de recuperación o reglas que elige la respuesta, y NEXUS actúa solo como capa de redacción, nunca como fuente de hechos.
- Demostraciones de IA en el cliente: sirve como ejemplo reproducible de despliegue de un LLM de 0,5B cuantizado a 4 bits en navegador con transformers.js, útil para prototipos de asistentes sin backend.
- Atención al cliente con respuestas preaprobadas: en dominios donde las respuestas están validadas por negocio, el modelo reescribe la respuesta seleccionada para hacerla más natural manteniendo los hechos verificados.
- Generación de variantes de texto controladas: producción de paráfrasis de un texto fuente con restricciones estrictas de fidelidad (números, enlaces, pronombres), útil en tareas de adaptación de contenido editorial.
- Evaluación de técnicas de verificación y fallback: el modelo y su capa de comprobación sirven como banco de pruebas para estudiar cómo detectar y corregir derivas en modelos pequeños en producción.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las tasas de aprobación de la evaluación propia del autor, sobre 98 preguntas reservadas y ejecutadas con transformers.js sobre el archivo de 4 bits:

| Metrica | NEXUS 4-bit | Modelo base |
|---|---|---|
| Tasa de aprobación global (98 preguntas) | 96% (94/98) | 13% |
| Temas vistos en entrenamiento | 92% | no disponible |
| Proyectos reservados (no vistos en entrenamiento) | 100% | no disponible |

Los cuatro rechazos corresponden a dos casos que acortaron un número de versión (v0.1.0 a v0.1) y dos que copiaron una frase en primera persona del texto fuente. Una revisión manual de las respuestas aprobadas no encontró hechos inventados, aunque algunas resultaron más escuetas que las del modelo en precisión completa o omitieron un detalle. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo de 4 bits ocupa ~775 MB; en la práctica requiere aproximadamente 1-1,5 GB de memoria disponible en el navegador o en el runtime de ONNX.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU con ONNX Runtime Web y, si está disponible, acelerar con WebGPU.
- Compatibilidad con GPU de consumo: sí, cualquier equipo con navegador moderno y suficiente memoria; no necesita RTX 4090, A100 ni H100.
- Opciones de despliegue: transformers.js con ONNX Runtime Web; también puede ejecutarse en Node.js con ONNX Runtime, aunque el formato está optimizado para el navegador.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del dispositivo y del backend (WebGPU frente a WASM).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Enfoque |
|---|---|---|---|---|---|
| NEXUS (este modelo) | 0,5B | no disponible | ONNX 4-bit, transformers.js | Apache 2.0 | Reformulación controlada on-device |
| Qwen2.5-0.5B-Instruct | 0,5B | no disponible en la informacion | safetensors, GGUF, ONNX (multiformato) | Apache 2.0 | Chat general instruido |
| Qwen2.5-1.5B-Instruct | 1,5B | no disponible en la informacion | safetensors, GGUF, ONNX | Apache 2.0 | Chat general instruido, mayor capacidad |
| SmolLM2-360M-Instruct | 0,36B | no disponible en la informacion | safetensors, GGUF, ONNX | Apache 2.0 | Chat general de muy pequeño tamaño |

La comparación directa con el modelo base es la más informativa: NEXUS pasa del 13% al 96% en la tarea específica de reformulación con fidelidad, a costa de perder generalidad y de estar limitado al inglés y a un dominio cerrado.

## Limitaciones y advertencias

- Modelo pequeño: puede combinar detalles de forma incorrecta, por lo que el autor exige verificación programática de cada respuesta y fallback a la respuesta fija.
- Solo inglés; no soporta otros idiomas.
- No es un modelo de chat general ni debe usarse para responder desde memoria o conocimiento propio.
- Entrenado con solo 148 pares del contenido de un sitio concreto; la generalización fuera de ese dominio no está evaluada.
- Riesgo de alucinación mitigado por la capa de verificación, no eliminado: el propio autor documenta rechazos por alteración de números de versión y copia de frases en primera persona.
- Algunas respuestas aprobadas son más escuetas que las del modelo en precisión completa u omiten detalles.
- No permite elegir acciones ni ejecutar herramientas; su función está restringida a la redacción.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct conserva su propia licencia Apache 2.0, que debe respetarse.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay validación externa independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LutarianBlackBeard/nexus-qwen2.5-0.5b-instruct-onnx
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
