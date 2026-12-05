# AutomatosX/AX-Tiel-Coder-35B-A3B-MLX-AXQ-MXFP8-MTP

## Resumen

AX-Tiel-Coder-35B-A3B-MLX-AXQ-MXFP8-MTP es un checkpoint cuantizado de precisión mixta en formato MLX, desarrollado por AutomatosX para ejecución en Apple Silicon. Se deriva del modelo Tiel-Coder-35B-A3B, una variante de la familia Qwen3.5 MoE (arquitectura `Qwen3_5MoeForConditionalGeneration`) con 35.107 millones de parámetros lógicos totales y una ruta de texto optimizada. El paquete aplica el toolkit propietario AXQuant (versión 1.9.0) para comprimir el modelo original en BF16 a un presupuesto de almacenamiento denominado MXFP8, manteniendo la cabeza de predicción multi-token (MTP) y la torre de visión en BF16.

El resultado es un artefacto de 38,82 GB de pesos safetensors (38,85 GB de descarga completa) con un BPW medido de 8,4611 en el modelo principal y 8,6383 incluyendo la cabeza MTP. De los 35,11B de parámetros, 34,15B (94,99%) se almacenan a 8 bits y 1,80B (5,01%) permanecen en BF16 como tensores protegidos. El contexto máximo configurado es de 262.144 tokens, si bien el límite práctico depende de la memoria unificada disponible en el equipo.

Es relevante porque ejemplifica el ecosistema emergente de cuantización de precisión mixta específica para MLX, orientado a ejecutar modelos MoE de gran tamaño en hardware de Apple. No obstante, el propio autor lo etiqueta explícitamente como "evidencia de desarrollo", no como un release certificado: no publica mediciones de calidad, contexto largo, velocidad de kernel ni exactitud de MTP. La ficha debe leerse con esa cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5MoeForConditionalGeneration (mixture of experts, MoE); ruta de texto optimizada |
| Parametros totales | 35.107.180.016 (35,11B lógicos) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens configurados (límite práctico según memoria unificada) |
| Tipos de cuantizacion | Precisión mixta AXQuant: 8 bits (34,15B parámetros, 94,99%) y BF16 (1,80B parámetros, 5,01%); BPW medido 8,4611 en modelo principal, 8,6383 total con MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX (no contiene pesos PyTorch ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE de la familia Qwen3.5 con capacidad de generación condicional (`Qwen3_5MoeForConditionalGeneration`), que incluye una torre de visión y una cabeza de predicción multi-token (MTP). El checkpoint aquí descrito no es un modelo entrenado desde cero, sino una conversión cuantizada del modelo BF16 original realizada con AXQuant 1.9.0. La ruta de lenguaje se cuantiza a 8 bits, mientras que la cabeza MTP y la torre de visión se preservan en BF16, ya sea en el propio checkpoint o en un sidecar vinculado (`vision.safetensors`, `mtp.safetensors`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. La innovación técnica destacable es el esquema de cuantización de precisión mixta AXQuant, que asigna precisiones por tensor para cumplir un presupuesto de almacenamiento (clase MXFP8) en lugar de aplicar una precisión uniforme. El autor advierte que los nombres de producto AXQ describen una clase de presupuesto de almacenamiento, no una precisión uniforme, y que el BPW medido es el dato autoritativo. El artefacto registra MLX 0.32.1 y MLX-LM 0.31.3 en el momento de la conversión, y una auditoría de formato de runtime fechada el 2026-10-06 corrigió el modo de contenedor de cuantización de `affine` a `mxfp8` en ambos bloques de configuración, sin alterar los bytes de pesos ni las asignaciones de precisión.

## Capacidades

- Generación de texto conversacional y de propósito general sobre la ruta de lenguaje cuantizada.
- Capacidades de visión declaradas presentes (`vision: True`) mediante torre preservada en BF16, aunque MLX-LM puede ignorar el sidecar de visión en inferencia estándar.
- Predicción multi-token (MTP) declarada presente, orientada a decodificación especulativa, si bien el autor no publica evidencia de velocidad ni de exactitud MTP.
- Especialización en desarrollo y código, según los tags del repositorio (`development`, `Tiel-Coder`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (el campo de idiomas no está poblado).
- Modo thinking: no disponible en la información proporcionada.
- Audio: no soportado (`audio: False`).

## Casos de uso

- Asistencia de código en local sobre Mac: el modelo puede emplearse para autocompletado, explicación y refactorización de código en un flujo de trabajo de desarrollo, aprovechando su orientación a tareas de programación y su ejecución nativa en Apple Silicon mediante MLX-LM.
- Prototipado de agentes de código en estación de trabajo: con 262.144 tokens de contexto configurado, permite cargar repositorios o documentación extensa en una sola ventana para tareas de análisis y generación, siempre que la memoria unificada del equipo lo permita.
- Evaluación de cuantización de precisión mixta: sirve como artefacto de referencia para investigadores que comparan el impacto de esquemas AXQ (8 bits frente a los hermanos 4bit y 6bit) en la calidad de salida de un MoE de 35B.
- Experimentación con decodificación especulativa MTP: el paquete incluye la cabeza MTP en BF16, lo que permite a desarrolladores de runtimes MLX probar aceleración por predicción multi-token, aunque sin garantías de exactitud publicadas.
- Procesamiento de documentos con componente visual: la torre de visión preservada habilita, en runtimes que la soporten, tareas de comprensión de imágenes combinadas con texto, como extracción de información de capturas o diagramas técnicos.
- Despliegue de un asistente conversacional privado en hardware Apple: al ejecutarse localmente con MLX-LM, permite mantener conversaciones multi-turno sin enviar datos a servicios externos, adecuado para entornos con requisitos de confidencialidad.
- Banco de pruebas de pipelines de conversión: útil para ingenieros que validan herramientas de cuantización y auditoría de formato (como el `runtime_audit.json` incluido) antes de adoptar un pack en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el paquete no publica evidencia medida de calidad, contexto largo, velocidad de kernel ni velocidad de MTP, y que la etiqueta de producto AXQ no debe interpretarse como una afirmación de benchmark.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 38,85 GB de espacio en disco para la descarga; en ejecución se requiere memoria unificada suficiente para cargar los pesos (aproximadamente 38,82 GB de safetensors) más el overhead de activaciones y caché KV, por lo que se recomienda un equipo con 64 GB o más de memoria unificada.
- GPU recomendadas: hardware Apple Silicon con memoria unificada amplia (familias M2/M3/M4 Pro, Max y Ultra). No aplica a GPU NVIDIA o AMD, dado que el formato es MLX.
- ¿Cabe en GPU de consumo? No en el sentido tradicional: requiere Apple Silicon con memoria unificada; no es compatible con tarjetas gráficas discretas convencionales.
- Opciones de despliegue: MLX-LM (ruta de runtime principal y única validada). El autor indica que AX Engine no está establecido para este release al no incluir un `model-manifest.json` nativo validado. No se proporcionan pesos GGUF, por lo que llama.cpp u Ollama no son aplicables directamente.
- Latencia y throughput: no disponible. No se publican mediciones de velocidad de kernel ni de MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Formato |
|---|---|---|---|---|---|
| AX-Tiel-Coder-35B-A3B-MLX-AXQ-MXFP8-MTP | 35,11B lógicos (MoE) | 262.144 tokens | Precisión mixta AXQ, 8,46 BPW principal | Apache 2.0 | Safetensors MLX |
| AX-Tiel-Coder-35B-A3B-MLX-AXQ-6bit-MTP (hermano) | 35,11B lógicos (MoE) | no disponible | AXQ clase 6bit, BPW exacto a consultar | Apache 2.0 | Safetensors MLX |
| AX-Tiel-Coder-35B-A3B-MLX-AXQ-4bit-MTP (hermano) | 35,11B lógicos (MoE) | no disponible | AXQ clase 4bit, BPW exacto a consultar | Apache 2.0 | Safetensors MLX |
| peculiar-ragdoll/Tiel-Coder-35B-A3B-MLX-oQ6e-MTP (base) | 35,11B lógicos (MoE) | no disponible | oQ6e (6 bits) | no disponible | Safetensors MLX |

Los tres hermanos AXQ y el modelo base comparten arquitectura y tamaño; la diferencia principal es el presupuesto de almacenamiento y la precisión resultante. No se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- El autor califica el paquete como "evidencia de desarrollo, no un certificado de calidad". No hay mediciones publicadas de calidad, contexto largo, velocidad ni exactitud MTP.
- Aviso de reconstrucción (2026-11-25): el pack será reconstruido con una versión mejorada de AXQuant y reemplazado en el repositorio como nueva revisión. Los archivos actuales permanecen en el historial; se recomienda fijar un commit si se depende de ellos.
- MLX-LM puede ignorar los metadatos de runtime AXQuant y los sidecars opcionales de visión y MTP, por lo que la inferencia estándar no garantiza aceleración MTP ni calidad visión-lenguaje.
- AX Engine no está validado para este release: no se incluye `model-manifest.json` nativo, y los campos de AX Engine en `axquant_runtime.json` describen un contrato de compatibilidad intencionado, no evidencia observada.
- El contexto de 262.144 tokens es una configuración máxima; el límite práctico depende de la memoria unificada y puede degradarse mucho antes.
- Los idiomas soportados no están documentados, lo que impide garantizar calidad multilingüe.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben asumirse los del modelo base, no evaluados aquí.
- Licencia Apache 2.0 permite uso comercial, pero al ser un artefacto de desarrollo sin certificación de calidad, su uso en producción conlleva riesgo no cuantificado.
- No se proporcionan pesos GGUF ni PyTorch, lo que limita el despliegue a entornos Apple Silicon con MLX.
- El modelo no soporta audio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AutomatosX/AX-Tiel-Coder-35B-A3B-MLX-AXQ-MXFP8-MTP
- Modelo base: https://huggingface.co/peculiar-ragdoll/Tiel-Coder-35B-A3B-MLX-oQ6e-MTP/tree/88625754ac91b542280a5602239ce6b2166366f0
- Hermano 4bit: https://huggingface.co/AutomatosX/AX-Tiel-Coder-35B-A3B-MLX-AXQ-4bit-MTP
- Hermano 6bit: https://huggingface.co/AutomatosX/AX-Tiel-Coder-35B-A3B-MLX-AXQ-6bit-MTP
- Colecciones de AutomatosX: https://huggingface.co/AutomatosX/collections
- Índice completo del catálogo: https://huggingface.co/collections/AutomatosX/automatosx-mlx-model-catalog
