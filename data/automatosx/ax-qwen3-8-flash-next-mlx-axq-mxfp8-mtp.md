# AutomatosX/AX-Qwen3.8-Flash-Next-MLX-AXQ-MXFP8-MTP

## Resumen

AX-Qwen3.8-Flash-Next-MLX-AXQ-MXFP8-MTP es un checkpoint cuantizado de precisión mixta desarrollado por AutomatosX para ejecución en Apple Silicon mediante MLX. Se deriva directamente del modelo base Qwen/Qwen3.8-Flash-Next (familia `qwen4-exp`, arquitectura `Qwen4ExpForConditionalGeneration` de tipo mixture of experts) y aplica el toolkit propietario AXQuant en su versión 1.9.0. El resultado es un pack de 177.390 millones de parámetros lógicos con un tamaño en disco de 189,21 GB y un BPW medido de 8,4092 incluyendo la cabeza MTP.

El modelo resuelve un problema concreto: permitir que un modelo de escala frontier (177B parámetros) se pueda cargar y ejecutar en hardware Apple Silicon con memoria unificada, algo inviable en BF16 (que requeriría aproximadamente 355 GB). La cuantización mantiene la torre de visión y la cabeza de multi-token-prediction (MTP) en BF16 mientras comprime la ruta de lenguaje, preservando capacidades multimodales y de decodificación especulativa.

Es relevante ahora porque representa uno de los primeros empaquetados MXFP8 para el ecosistema MLX de un modelo de esta escala, aunque el propio autor lo etiqueta explícitamente como "evidencia de desarrollo" y no como release certificado. La licencia Apache 2.0 facilita su uso comercial, pero la ausencia de benchmarks publicados y de validación de runtime nativo limita su adopción en producción sin evaluación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4ExpForConditionalGeneration (mixture of experts, MoE); ruta de texto optimizada |
| Parametros totales | 177.392.830.611 (177,39B lógicos) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens configurados (límite práctico dependiente de memoria unificada) |
| Tipos de cuantizacion | MXFP8 (8 bits) con precisión mixta AXQuant; clase base 16p0bpw; BPW planificado 9,1438; BPW medido del modelo principal 8,2977; BPW total medido con MTP 8,4092 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX Safetensors (no incluye PyTorch ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura de mezcla de expertos (MoE) bajo la clase `Qwen4ExpForConditionalGeneration`, con una ruta de texto optimizada y componentes adicionales de visión y de predicción multi-token (MTP). La cabeza MTP permite decodificación especulativa, acelerando la generación al predecir varios tokens por paso. La torre de visión está presente y se conserva en BF16 dentro del checkpoint (o en un sidecar vinculado cuando existe), lo que habilita entrada multimodal de imágenes.

El proceso de cuantización lo realiza AXQuant 1.9.0, que aplica un esquema de precisión mixta: no todos los tensores reciben el mismo tratamiento. Los tensores protegidos permanecen en mayor precisión (hasta BF16) mientras el resto se comprime a MXFP8, dando como resultado un BPW efectivo de 8,30 en el modelo principal. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. Tampoco se documentan innovaciones de atención específicas más allá de la mencionada MTP.

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline `text-generation`).
- Razonamiento y respuesta multi-turno gracias a una ventana de contexto configurada de 262.144 tokens.
- Procesamiento de visión: la torre visual se preserva en BF16, por lo que el modelo conserva capacidad de entender imágenes (aunque el runtime MLX-LM estándar puede ignorar el sidecar de visión).
- Decodificación especulativa mediante cabeza MTP, que en teoría acelera la generación (no validada en este pack).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no (campo `Audio present: False`).

## Casos de uso

- Investigación en cuantización para Apple Silicon: el pack sirve como evidencia reproducible para estudiar cómo se comporta un modelo MoE de 177B bajo un esquema MXFP8 de precisión mixta, comparando BPW medido (8,30) frente a planificado (9,14).
- Prototipado local de asistentes conversacionales en Mac Studio con memoria unificada alta: permite ejecutar un modelo de escala frontier sin GPU dedicada, usando MLX-LM como runtime de referencia.
- Evaluación de decodificación especulativa: la cabeza MTP empaquetada permite experimentar con generación acelerada, siempre que se use oMLX o MTPLX y se valide el rendimiento real (no establecido en este release).
- Procesamiento de documentos largos: la ventana de 262.144 tokens facilita tareas de resumen y extracción sobre corpus extensos, condicionado a la memoria disponible.
- Análisis de imágenes con texto asociado: la torre de visión en BF16 permite tareas de image captioning o VQA, aunque requiere un runtime que cargue el sidecar de visión.
- Benchmarking de toolchains de cuantización: comparar AXQuant frente a otras herramientas (llama.cpp, MLX nativo) en términos de integridad de artefactos y fidelidad de pesos.
- Desarrollo de pipelines de CI para validación de packs cuantizados: el repo incluye `runtime_audit.json` con bindings de configuración, índice y cabeceras, útil como plantilla de verificación automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el pack "no publica evidencia medida de calidad, contexto largo, velocidad de kernels ni velocidad de MTP" y que la etiqueta AXQ "no debe interpretarse como una afirmación de benchmark".

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 189,24 GB libres en disco para la descarga; para inferencia se necesita memoria unificada suficiente para cargar los pesos (aproximadamente 190 GB) más el espacio de activaciones y KV cache, que con 262.144 tokens de contexto puede ser muy elevado.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M2 Ultra 192 GB, M3 Ultra 512 GB, o superiores). No es ejecutable en GPUs NVIDIA/AMD mediante MLX.
- Cabe en consumer GPU: no en el sentido tradicional; requiere Apple Silicon de gama alta con memoria unificada. No cabe en RTX 4090 (24 GB) ni en A100 (80 GB) por tamaño de pesos.
- Opciones de despliegue: MLX-LM (runtime principal documentado, versiones MLX 0.32.1 y MLX-LM 0.31.3 registradas en la conversión); oMLX/MTPLX para usar la cabeza MTP (no validado para este pack exacto); AX Engine nativo no establecido (sin `model-manifest.json` validado).
- Latencia y throughput: no disponibles; el autor no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AX-Qwen3.8-Flash-Next-MLX-AXQ-MXFP8-MTP | 177,39B | 262.144 | MLX Safetensors (MXFP8) | Apache 2.0 | Evidencia de desarrollo; sin benchmarks |
| AX-Qwen3.8-Flash-Next-MLX-AXQ-6bit-MTP (hermano) | 177,39B | 262.144 | MLX Safetensors | Apache 2.0 | Mayor precisión media, mayor tamaño; BPW exacto no disponible |
| AX-Qwen3.8-Flash-Next-MLX-AXQ-4bit-MTP (hermano) | 177,39B | 262.144 | MLX Safetensors | Apache 2.0 | Menor almacenamiento; BPW exacto no disponible |
| Qwen/Qwen3.8-Flash-Next (base) | 177,39B | 262.144 | Safetensors BF16 | no disponible | Modelo original sin cuantizar; requiere ~355 GB |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El autor califica el pack como "evidencia de desarrollo, no un certificado de calidad"; no hay benchmarks de calidad, contexto largo, velocidad de kernels ni velocidad de MTP.
- La auditoría de formato de runtime (2026-10-06) indica que la exportación MXFP8 a MTPLX "permanece bloqueada" y que "la carga entre pares y la generación MTP nativa no se han establecido para este pack exacto".
- No se incluye un `model-manifest.json` nativo validado, por lo que la ejecución en AX Engine no está demostrada; los campos de AX Engine en `axquant_runtime.json` describen un contrato de compatibilidad, no evidencia observada.
- Aviso de reconstrucción (2026-11-25): el pack se reconstruirá con el toolkit AXQuant mejorado y se reemplazará como nueva revisión; se recomienda fijar un commit en despliegues reproducibles.
- MLX-LM estándar puede ignorar metadatos de runtime AXQuant y sidecars opcionales (`vision.safetensors`, `mtp.safetensors`), por lo que el comando de ejemplo no garantiza aceleración MTP ni calidad visión-lenguaje.
- Riesgo de alucinación: no cuantificado en la información disponible, pero inherente a modelos de lenguaje de esta escala.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la falta de validación de calidad y la naturaleza de "evidencia de desarrollo" desaconsejan producción sin evaluación propia.
- El tamaño de 189,24 GB exige hardware Apple Silicon de gama muy alta; no es viable en equipos con menos memoria unificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutomatosX/AX-Qwen3.8-Flash-Next-MLX-AXQ-MXFP8-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/tree/de4b8e4d43b917e7706784d8bb445c9af86a3540
- Hermano 4bit: https://huggingface.co/AutomatosX/AX-Qwen3.8-Flash-Next-MLX-AXQ-4bit-MTP
- Hermano 6bit: https://huggingface.co/AutomatosX/AX-Qwen3.8-Flash-Next-MLX-AXQ-6bit-MTP
- Colecciones de AutomatosX: https://huggingface.co/AutomatosX/collections
- Índice completo del catálogo MLX: https://huggingface.co/collections/AutomatosX/automatosx-mlx-model-catalog
- Auditoría de runtime (referenciada en la model card): `runtime_audit.json` dentro del repositorio
