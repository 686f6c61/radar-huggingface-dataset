# karwin7664/VX-Qwen4-35B-A3B-Uncensored-VTQ-5.1bpw

## Resumen

VX-Qwen4-35B-A3B-Uncensored-VTQ-5.1bpw es una cuantización en formato GGUF v3 realizada con el esquema VTQ 1.0 (vector/lattice quantization, 5.1 bits por peso) del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, a su vez un ajuste sin censura del Qwen4-35B-A3B de Qwen. El autor de la conversión es karwin7664 y el objetivo es ofrecer una versión sensiblemente más pequeña (36,6 GB en el repositorio, frente a los pesos completos BF16) del modelo base para poder ejecutarla en GPUs NVIDIA de gama Volta y Turing, que carecen de unidades Tensor Core de cuarta generación.

El modelo base emplea una arquitectura MoE experimental etiquetada como "qwen4exp": 40 capas corporales (30 GDN + 10 QSA) más una capa MTP embebida, con 256 expertos enrutados y 8 activos por token, una tabla PLE de n-gramas en la capa 1 y una ventana de contexto de 1 millón de tokens. La cuantización se apoya en el motor CUDAXceed, que ofrece variantes por arquitectura (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed) y promete ejecución nativa en Tensor Cores.

Es relevante ahora porque combina tres tendencias simultáneas: modelos MoE de activación dispersa con contexto extremadamente largo, cuantizaciones de muy bajo bitrate (5,1 bpw) sin calibración y runtimes especializados para GPUs que el ecosistema convencional (llama.cpp, vLLM) deja de lado. El precio a pagar es un ecosistema pequeño y un formato propietario que exige instalar el toolkit del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido ("qwen4exp"): 40 capas corporales (30 GDN + 10 QSA) + 1 capa MTP embebida (`blk.40`), tabla PLE de n-gramas en la capa 1 |
| Parámetros totales | 56.376.626.816 (según metadatos del Hub; el nombre del modelo indica 35B-A3B) |
| Parámetros activos | 8 de 256 expertos enrutados por token (el nombre indica ~3B activos) |
| Longitud de contexto | 1.000.000 tokens (según la model card del modelo base) |
| Tipos de cuantización | VTQ 1.0 (`VTQ_T5`, 5.1 bpw) en las 40 capas MoE; `Q8_0` en proyecciones densas y `output.weight`; `IQ4_NL` en la tabla PLE; `BF16` en `token_embd`, HyperConnection (`hc_*`), router (`ffn_gate_inp`), `indexer.{q,k}_proj`, normas, `ssm_a`, `ssm_conv1d`, `ssm_dt.bias`, `ssm_{alpha,beta}` y `ffn_gate_inp_shexp` |
| Idiomas soportados | inglés, coreano, chino y japonés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (3 shards; tronco 24.484 GB / 22.803 GiB a 5,5904 bpw + shard de tabla PLE de 11.520 GB en `IQ4_NL`) |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo transformer con dos mecanismos de atención alternados: 30 capas GDN (atención lineal de tipo gated delta) y 10 capas QSA, lo que configura una arquitectura híbrida pensada para sostener contextos de 1 millón de tokens con coste sublineal. Encima se añade una capa de predicción multi-token (MTP) embebida en `blk.40`, técnica habitual para decodificación especulativa, y una tabla PLE de n-gramas en la primera capa que actúa como memoria de secuencia corta. El enrutamiento selecciona 8 expertos de 256 por token, lo que reduce el coste de inferencia frente a un modelo denso de 56.000 millones de parámetros.

Sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no hay datos en la información proporcionada; más allá de la etiqueta "uncensored", que en este tipo de ajustes suele implicar la eliminación de rechazos mediante fine-tuning o abliteration, no se documenta ninguna metodología concreta.

La aportación técnica de esta versión es la cuantización: VTQ 1.0 se aplica directamente desde safetensors BF16 mediante la librería GPU `libvtq_enc.so`, sin pasar por llama.cpp y sin calibración. Los 10.240 expertos enrutados de las 40 capas se codifican en superbloques canónicos de 128 elementos; el autor reporta un SQNR medido de 28,367 dB para gate/up y 28,368 dB para down frente al BF16 original. Las proyecciones densas y `output.weight` se cuantizan a `Q8_0` (SQNR medio de 43,499 dB) y los componentes sensibles (embeddings, router, normas y parámetros de estado SSM) se mantienen en BF16. La inferencia debe hacerse con el motor del propio autor, CUDAXceed o sus forks por arquitectura.

## Capacidades

- Generación de texto conversacional y completado en inglés, coreano, chino y japonés.
- Razonamiento de múltiples pasos gracias a la capa MTP embebida y a la arquitectura MoE.
- Contexto de hasta 1.000.000 de tokens con atención híbrida GDN/QSA, adecuado para documentos extensos.
- Modelo "uncensored": responde sin los filtros de rechazo habituales del modelo original, lo que amplía el espacio de respuestas en temas sensibles.
- Formato GGUF con metadatos conversacionales, compatible con endpoints de inferencia ("endpoints_compatible").
- No hay evidencia en la información disponible de soporte de tool calling, function calling, visión, audio ni modo "thinking" explícito, aunque al derivar de Qwen4 es probable que el base lo herede; no se confirma.

## Casos de uso

- Análisis de documentos largos: el contexto de 1 millón de tokens permite ingerir libros completos, expedientes o bases de código sin troceado, y la atención híbrida mantiene un coste de inferencia razonable frente a un transformer denso.
- Ejecución en hardware heredado: al estar cuantizado para Volta (V100, Titan V) y Turing (2080 Ti, T4), permite desplegar un MoE de 56.000 millones de parámetros en GPUs que no admiten las cuantizaciones modernas de llama.cpp ni las kernels de vLLM para arquitecturas recientes.
- Investigación sobre cuantización extrema: el formato VTQ 1.0 sin calibración y las métricas SQNR reportadas lo convierten en un objeto de estudio para comparar cuantización vectorial frente a cuantización escalar (Q4_K_M, IQ4_XS) en modelos MoE.
- Generación de contenido sin filtros editoriales: escenarios de escritura creativa, guiones o diálogo donde los rechazos del modelo original son un obstáculo; siempre con revisión humana por el riesgo de contenido dañino.
- Soporte multilingüe en asiático: inglés, coreano, chino y japonés en un único modelo, útil para atención al cliente o traducción asistida en esos mercados.
- Inferencia multiusuario con MoE disperso: al activar solo 8 de 256 expertos por token, el modelo puede servir varias peticiones concurrentes con un coste de cómputo por token muy inferior al de un denso de tamaño equivalente.
- Ajuste fino ligero sobre la versión sin censura: el modelo base Apache 2.0 permite reentrenar sobre dominios específicos; esta cuantización sirve para validar el modelo antes de optar a una versión BF16 o de menor pérdida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad de la cuantización: SQNR 28,367 dB (gate/up) y 28,368 dB (down) en los expertos MoE, y SQNR medio de 43,499 dB en las proyecciones densas y `output.weight` en `Q8_0`. No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: 36,6 GB de tamaño de repositorio; la model card desglosa 24,484 GB para el tronco VTQ y 11,520 GB para el shard de tabla PLE en `IQ4_NL`. Para cargar el modelo completo con margen de trabajo se recomienda al menos 48 GB de VRAM, y 40-44 GB como mínimo ajustado.
- GPUs objetivo declaradas: Volta (V100, Titan V, `sm_70`) como destino principal, y Turing (Quadro RTX 6000/8000, 2080 Ti, T4, `sm_75`) como compatibles. También existen forks para Ampere (A100, RTX 30), Ada (RTX 40, L40S), Hopper (H100/H200) y Blackwell (B200, RTX 50).
- Cabe en GPU de consumo: sí, en tarjetas con 48 GB o más (RTX A6000, RTX 6000 Ada, RTX PRO 6000). En tarjetas de 24 GB (RTX 4090, 3090) no entra el modelo completo, aunque parte de los shards podría descargarse a memoria del sistema si el runtime lo soporta.
- Opciones de despliegue: CUDAXceed como hub unificado o los forks por arquitectura del autor (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed). No hay indicación de que funcione con llama.cpp, vLLM, TGI ni Ollama, ya que el formato VTQ 1.0 no es un GGUF estándar y requiere el runtime propietario.
- Despliegue en nube: la model card incluye plantillas de un clic para Vast.ai y RunPod.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Runtime |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-Uncensored-VTQ-5.1bpw | 56,4 B totales, 8/256 expertos activos | 1 M tokens | VTQ 1.0 5,1 bpw + Q8_0 + IQ4_NL, GGUF v3 | Apache 2.0 | CUDAXceed / forks por arquitectura |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 56,4 B totales, misma arquitectura | 1 M tokens | safetensors BF16 | Apache 2.0 (según modelo base) | Transformers, vLLM, SGLang (a confirmar) |
| Qwen/Qwen4-35B-A3B | 56,4 B totales | 1 M tokens | safetensors BF16 | Apache 2.0 | Transformers, vLLM, SGLang |
| Cuantizaciones GGUF estándar del base (p. ej. Q4_K_M) | 56,4 B totales | 1 M tokens | GGUF estándar (llama.cpp) | Apache 2.0 | llama.cpp, Ollama |

No hay datos de rendimiento comparado en la información disponible, por lo que la comparativa se limita a características técnicas y de despliegue.

## Limitaciones y advertencias

- La etiqueta "uncensored" implica que el modelo ha sido ajustado para eliminar rechazos; puede producir contenido sensible, dañino o ilegal según la jurisdicción y requiere moderación propia en producción.
- Riesgo de alucinación no medido: no se han publicado evaluaciones de fidelidad factual del modelo base ni de las versiones cuantizadas.
- La cuantización a 5,1 bpw introduce pérdida de calidad inevitable; el SQNR reportado (~28 dB en expertos) es moderado y no hay benchmarks que cuantifiquen el impacto real en tareas.
- Idiomas limitados a inglés, coreano, chino y japonés; no se documenta soporte de español ni de otros idiomas europeos.
- El formato VTQ 1.0 y el runtime CUDAXceed son específicos del autor; dependen de una única parte y no tienen respaldo de la comunidad estándar. No hay garantía de compatibilidad con el resto del ecosistema GGUF.
- Aunque la licencia declarada es Apache 2.0, hereda la condición de derivado de Qwen4-35B-A3B; conviene verificar que la licencia del modelo original permita el uso comercial en el caso concreto.
- No se documentan evaluaciones de seguridad, sesgo ni robustez en el material proporcionado.
- No hay evidencia de que el modelo funcione con tool calling, function calling o flujos de agentes, por lo que no debería asumirse en producción.
- El tamaño real (56,4 B de parámetros según metadatos, aunque el nombre indica 35B-A3B) sugiere que las cifras del nombre comercial no coinciden con los pesos almacenados; conviene dimensionar el hardware a partir de los 56,4 B.
- El autor de la conversión no tiene "likes" ni validación de la comunidad; 2.327 descargas no son una garantía de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-Uncensored-VTQ-5.1bpw
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Repositorio VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Repositorio TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Repositorio VTQ (cuantizador): https://github.com/wjsghk7664/VTQ
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla de despliegue en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-Qwen4-35B-A3B-Uncensored-VTQ-5.1bpw
- Repositorio de plantillas cloud: https://github.com/wjsghk7664/cudaxceed-cloud
