# AdamLangePL/Swift-Qwen4-35B-A3B-oQ8h-mtp

## Resumen

Swift-Qwen4-35B-A3B-oQ8h-mtp es una versión cuantizada del modelo Qwen4-35B-A3B, publicada por el usuario AdamLangePL en Hugging Face. Se trata de una conversión de precisión mixta realizada con la herramienta oQ (oMLX v0.8.6rc1), pensada para ejecutarse en el framework MLX de Apple. El modelo conserva la arquitectura MoE (mixture of experts) del original, con 33.167.571.603 parámetros totales según los pesos safetensors, e incorpora componentes adicionales como un codificador visual y una cabeza MTP (multi-token prediction).

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización mixta poco habitual que combina capas en 8 bits con otras en BF16 y U32, logrando un promedio efectivo de 14,725 bits por peso en el checkpoint completo; por otro, expone las limitaciones de trazabilidad de las conversiones comunitarias, ya que el autor no publica información sobre licencia, idiomas, benchmarks ni detalles del entrenamiento original. El repositorio ocupa 61,1 GB y está etiquetado con los identificadores `mlx`, `oq`, `quantized`, `mtp` y `8-bit`.

Al tratarse de una conversión derivada, cualquier evaluación de capacidades debe remitirse al modelo base Qwen4-35B-A3B, del cual no se incluyen datos en la información disponible. Esta ficha se limita a describir lo que el repositorio declara explícitamente y marca como "no disponible" todo aquello que no aparece en la model card ni en los metadatos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), etiqueta `qwen4_moe`; incluye codificador visual y cabeza MTP |
| Parámetros totales | 33.167.571.603 (33,168B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Mixta: affine 8-bit grupo 128, affine 8-bit grupo 64, BF16, U32, N-gram affine 8-bit grupo 32; promedio efectivo de 14,725 bits/peso en el checkpoint completo (23,966 bits/peso excluyendo la tabla de embeddings N-gram) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería MLX) |

Desglose de almacenamiento declarado por el autor:

| Componente | Pesos lógicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 11,382B | 36,201 GB / 33,715 GiB |
| Embedding N-gram | 20,480B | 23,041 GB / 21,458 GiB |
| Visión | 0,447B | 0,893 GB / 0,832 GiB |
| Cabeza MTP | 0,859B | 0,912 GB / 0,849 GiB |
| Total | 33,168B | 61,047 GB / 56,855 GiB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de la etiqueta `qwen4_moe` y del desglose de componentes. Se sabe que el modelo combina un tronco de lenguaje de 11,382B de pesos lógicos con una tabla de embeddings N-gram de 20,480B, un codificador visual de 0,447B y una cabeza MTP de 0,859B. La presencia de esta última sugiere soporte para decodificación multi-token, aunque el autor no detalla cómo se activa ni qué ganancia de throughput ofrece.

El proceso de cuantización sí está documentado: se aplicó oQ (oMLX v0.8.6rc1) con precisión mixta, asignando affine 8-bit grupo 128 a 1,336B de pesos, affine 8-bit grupo 64 a 2,325B, BF16 a 0,973B, U32 a 8,053B y N-gram affine 8-bit grupo 32 a 20,480B. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones de atención o decodificación especulativa más allá de la mencionada cabeza MTP.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, sin datos específicos en la información disponible.
- Procesamiento visual: el checkpoint incluye un componente de visión de 0,447B de pesos lógicos, lo que indica soporte de entrada de imágenes.
- Predicción multi-token: la cabeza MTP de 0,859B está diseñada para generar varios tokens por paso, aunque no se especifica la implementación práctica.
- Capacidades multilingües: no disponible.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: al estar empaquetado en formato MLX, el modelo puede cargarse con la librería `mlx` en equipos con memoria unificada suficiente, aprovechando la cuantización mixta para reducir el espacio ocupado frente a un checkpoint BF16.
- Investigación sobre cuantización mixta: el desglose por grupos (8-bit grupo 128, grupo 64, N-gram grupo 32, BF16, U32) sirve como caso de estudio para evaluar el impacto de distintas precisiones por tipo de tensor en modelos MoE.
- Evaluación de decodificación multi-token: la cabeza MTP permite experimentar con generación especulativa o multi-token en entornos MLX, midiendo latencia y calidad frente a decodificación autoregresiva estándar.
- Prototipado multimodal: el codificador visual incluido permite probar tareas de imagen a texto en local, siempre que se valide la calidad frente al modelo original.
- Despliegue en estaciones de trabajo con memoria unificada: los 56,855 GiB de almacenamiento efectivo encajan en configuraciones de Apple Silicon de gama alta, lo que facilita pruebas sin GPU dedicada.
- Reproducción de pipelines oQ: el repositorio documenta la versión de oMLX y la distribución de bits, lo que permite replicar el proceso de cuantización sobre otros checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 56,855 GiB en disco; en MLX la carga requiere al menos esa cantidad de memoria unificada, más overhead de ejecución.
- GPU recomendadas: no disponible. El formato MLX está orientado a Apple Silicon (series M1, M2, M3, M4 y superiores con memoria unificada amplia).
- Compatibilidad con GPU consumer: no se documenta soporte para CUDA ni para GPUs NVIDIA. En Apple Silicon, se necesitan configuraciones de 64 GB o más para acomodar el checkpoint completo.
- Opciones de despliegue: librería `mlx` (formato nativo del repo). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-oQ8h-mtp | 33,168B | no disponible | no disponible | safetensors (MLX) | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |
| Otras conversiones oQ de la misma familia | no disponible | no disponible | no disponible | safetensors (MLX) | no disponible |

No se dispone de datos de benchmarks ni de especificaciones del modelo base en la información proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican términos de uso comercial, lo que impide asumir permisos de redistribución o explotación en producción.
- Idiomas no declarados: se desconoce la cobertura lingüística real del checkpoint.
- Sin benchmarks: no hay métricas que permitan validar la calidad tras la cuantización mixta frente al modelo original.
- Trazabilidad limitada: el autor es un usuario comunitario y no se enlaza el checkpoint base ni el proceso de conversión completo.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluación específica en este repositorio.
- Sesgos: no documentados.
- Compatibilidad restringida: el formato MLX limita el uso a ecosistema Apple; no hay garantías de funcionamiento en CUDA, ROCm ni CPU convencional.
- Requisitos de memoria elevados: 56,855 GiB efectivos exigen hardware de gama alta con memoria unificada, lo que excluye la mayoría de equipos consumer.
- La cuantización mixta con tensores en U32 (8,053B de pesos lógicos, 30 GiB) puede introducir comportamientos distintos a los de una cuantización uniforme; no se documenta validación de calidad.
- Fecha de creación futura (2026-12-12) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/AdamLangePL/Swift-Qwen4-35B-A3B-oQ8h-mtp
- Repositorio de la herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
