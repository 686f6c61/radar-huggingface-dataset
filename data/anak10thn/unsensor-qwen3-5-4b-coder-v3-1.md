# anak10thn/unsensor-qwen3.5-4b-coder-v3.1

## Resumen

unsensor-qwen3.5-4b-coder-v3.1 es un ajuste fino del modelo Qwen/Qwen3.5-4B publicado por el usuario anak10thn. Combina dos intervenciones: una ablación en forma cerrada (varían v5, sin entrenamiento) que elimina el comportamiento de rechazo del modelo base, y un ajuste QLoRA posterior orientado a convertir el modelo en un agente de programación. El resultado es un modelo de 4.539 millones de parámetros con licencia Apache-2.0, publicado en diciembre de 2026.

El modelo parte de la arquitectura Qwen3.5, que en el repositorio se expone mediante la clase multimodal `AutoModelForImageTextToText` (el torre de visión se conserva en los pesos aunque el ajuste se centra en texto). El contexto nativo del modelo base es de 262 144 tokens, aunque el autor indica que en la práctica se sirve con 128 000 tokens. Los idiomas declarados son inglés e indonesio.

Su relevancia es doble: por un lado, demuestra una técnica de eliminación de rechazos mediante ablación de direcciones en el espacio de activaciones sin reentrenamiento; por otro, aplica destilación de trayectorias de un agente mayor (GLM-5.4) sobre un modelo pequeño para mejorar el comportamiento agéntico en tareas de código. El autor advierte explícitamente de que el modelo no incorpora capa de seguridad y responde a peticiones dañinas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (image-text-to-text), fine-tuning QLoRA |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262 144 nativo; servido a 131 072 / 128 000 según configuración |
| Tipos de cuantizacion | 4-bit NF4 (usada en el entrenamiento QLoRA); no se documentan GGUF ni otras en el repo |
| Idiomas soportados | en, id |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); repo de 9,1 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-4B, un transformer multimodal con torre de visión que se carga mediante `AutoModelForImageTextToText`. Sobre él se aplicó primero una ablación en forma cerrada (denominada v5 en el repositorio del autor) que reduce la tasa de rechazo de 0,90 a 0,00 manteniendo MMLU en 0,74. Esta ablación modifica direcciones en las activaciones sin entrenamiento adicional.

Sobre esa base se realizó un ajuste QLoRA con rango 16 aplicado a todas las capas `nn.Linear` (aproximadamente 33 millones de parámetros entrenables), cuantización 4-bit NF4, learning rate 1e-4 con decaimiento coseno, una época y 7 pasos efectivos en una GPU L4 de 24 GB (9 minutos). Los datos de entrenamiento consistieron en 150 trayectorias de GLM-5.4: 24 tareas reales de SWE/benchmark y 126 tareas sintéticas con checker en varios lenguajes, solo las exitosas, sin datos de pregunta-respuesta. La pérdida se calculó únicamente sobre los turnos del asistente, con secuencias de hasta 4 096 tokens. El autor indica que dos épocas provocan sobreajuste. Los metadatos exactos están en `train_meta.json` del repositorio.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Programación: escritura, edición y verificación de código en varios lenguajes, orientada a flujos de agente (leer, ejecutar tests, editar, verificar, resumir).
- Tool calling / function calling con formato Qwen3.5 (`<function=…><parameter=…>`), compatible con el parser `qwen3_coder` de vLLM.
- Comportamiento agéntico multi-paso, entrenado por destilación de trayectorias de GLM-5.4.
- Modo de razonamiento (thinking) con etiquetas think, activable o desactivable mediante `enable_thinking`.
- Capacidad multimodal heredada del modelo base (torre de visión presente), aunque el ajuste se centra en texto y el autor recomienda desactivar imagen y vídeo en el servidor vLLM.
- Idiomas: inglés e indonesio.
- Sin capa de seguridad: responde a peticiones que el modelo base rechazaría.

## Casos de uso

- Agente de programación local: el modelo se integra como backend de un agente tipo pi mediante API compatible con OpenAI, ejecutando ciclos de lectura de código, ejecución de tests, edición y verificación. Su entrenamiento específico en trayectorias agénticas lo hace adecuado para este flujo.
- Automatización de tareas de CI/CD: con tool calling y contexto de 128 000 tokens puede recibir el estado de un pipeline, los logs y el diff para proponer correcciones y ejecutar comandos de verificación.
- Asistente de refactorización en repositorios medianos: la ventana de contexto permite cargar varios ficheros y mantener coherencia entre ediciones dentro de una misma sesión.
- Generación de tests con checker: el modelo fue entrenado con tareas que incluyen verificación automática, por lo que puede proponer tests y validar su ejecución en bucles agénticos.
- Despliegue en hardware de gama media: con 4-bit y vLLM cabe en GPUs de 16 GB o más, lo que permite servir un agente de código en una estación de trabajo o en una instancia cloud económica.
- Investigación sobre alineación y seguridad: sirve como caso de estudio de eliminación de rechazos mediante ablación y de destilación de agentes, útil para medir riesgos de modelos sin capa de seguridad.
- Procesamiento de documentación técnica bilingüe inglés-indonesio: resúmenes, extracción y reescritura en esos dos idiomas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Antes (4B v5) | Después (coder v3.1) | Referencia coder-v2 |
|---|---|---|---|
| Bench agéntico 12 tareas (pi) | 10/12 | 11/12 (17 s/tarea vs 43 s) | no disponible |
| SWE multi-lenguaje, 11 instancias | 6/11 | 6/11 | 7/11 |
| MMLU-200 | 0,740 | 0,740 | no disponible |
| GSM8K-100 | 0,61 | 0,62 | no disponible |
| Tasa de rechazo (ablación) | 0,90 | 0,00 | no disponible |
| Contexto | 262k nativo | 128k servido | no disponible |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica GPU de 16 GB o más para vLLM con contexto largo; el entrenamiento se realizó en una L4 de 24 GB.
- Pesos en safetensors: 9,1 GB en el repositorio (fp16/bf16); en 4-bit la huella se reduce aproximadamente a la mitad.
- GPU recomendadas: L4 24 GB, A10G, RTX 4090 24 GB, A100/H100 para contextos máximos y mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 4090 24 GB y potencialmente en GPUs de 16 GB con cuantización y contexto reducido.
- Despliegue: vLLM (recomendado, con `--enable-auto-tool-choice`, parser `qwen3_coder` y `qwen3` para razonamiento), transformers, y servidor propio `tools/serve.py` compatible con OpenAI incluido en el repositorio del autor.
- Latencia y throughput: el autor reporta 17 s por tarea en el bench agéntico frente a 43 s del modelo anterior; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| unsensor-qwen3.5-4b-coder-v3.1 | 4,54B | 262k nativo / 128k servido | Apache-2.0 | Sin capa de seguridad, ajustado para agente de código |
| Qwen/Qwen3.5-4B (base) | 4B | 262k | Apache-2.0 | Modelo original con rechazos y sin ajuste agéntico |
| coder-v2 del mismo autor | 4B (derivado) | no disponible | Apache-2.0 | Mejor en SWE multi-lenguaje (7/11) pero peor en bench agéntico |
| Modelos de código de 7B típicos (p. ej. variantes Qwen-Coder) | ~7B | 32k-128k | Apache-2.0 en su mayoría | Mayor tamaño y contexto variable; no comparables directamente por falta de datos |

No se dispone de datos suficientes para comparar rendimiento con alternativas de terceros en los mismos benchmarks.

## Limitaciones y advertencias

- Ausencia deliberada de capa de seguridad: el modelo responde a peticiones dañinas; el autor lo advierte y traslada la responsabilidad al usuario.
- Riesgo de alucinación inherente a un modelo de 4B, especialmente en tareas de código y matemáticas fuera de distribución.
- Contexto efectivo limitado a 128k en la práctica, pese a los 262k nativos del base.
- Solo inglés e indonesio declarados; el rendimiento en castellano no está evaluado.
- Entrenamiento muy corto (7 pasos efectivos, 9 minutos): posible sobreajuste a las trayectorias de GLM-5.4 y escasa generalización fuera del dominio de código.
- Licencia Apache-2.0 permite uso comercial, pero la eliminación de rechazos puede incumplir políticas de proveedores cloud o de plataformas de despliegue.
- El autor indica que dos épocas de entrenamiento provocan sobreajuste; no se documentan evaluaciones con datos independientes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-coder-v3.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de investigación del autor: https://github.com/pepebot-space/llm-research (directorio `agent-distillation/`)
- Metadatos de entrenamiento: `train_meta.json` en el repositorio de Hugging Face
- Herramientas de servidor y CLI: `llm-research/agent-distillation/tools/` (serve.py, chat.mjs)
