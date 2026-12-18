# IteraCompute/Qwen3-Coder-Next-MXFP4

## Resumen

Qwen3-Coder-Next-MXFP4 es una cuantización en formato OCP MXFP4 de Qwen/Qwen3-Coder-Next, un modelo MoE híbrido de 80B de parámetros totales con 3B activos, desarrollado por Qwen (Alibaba) y cuantizado por IteraCompute. El modelo base está orientado a generación de código, razonamiento sobre repositorios completos y agentes de ingeniería de software (SWE-agent), con una ventana de contexto de 256K tokens.

La relevancia de esta variante es que comprime el checkpoint BF16 original de 148,41 GiB hasta 42,67 GiB (-71,2 %), lo que permite desplegar el modelo en una única GPU de 80–96 GB (Blackwell, Marlin W4A16 en Ampere/Hopper y AMD ROCm) en lugar de requerir 2–4 GPUs de 80 GB. La cuantización aplica MXFP4 con bloques de 32 pesos y búsqueda de escalas E8M0 sobre 73.728 proyecciones lineales, manteniendo en BF16 nativo los módulos sensibles: las 48 capas híbridas (Gated DeltaNet y atención completa), los 196 expertos compartidos, los 48 routers MoE, embeddings, lm_head y normalizaciones.

El modelo está publicado bajo licencia Apache-2.0, con librería vllm y formato compressed-tensors, y se distribuye con verificación estructural (SHA256SUMS y quantization-run.json) sobre un commit fijado del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 48 capas (Gated DeltaNet + Gated Full-Attention), 512 expertos enrutados, 196 expertos compartidos y 48 routers MoE |
| Parámetros totales | 80B (según descripción del modelo base "80B-A3B") |
| Parámetros activos | 3B |
| Longitud de contexto | 256K tokens |
| Tipos de cuantización | OCP MXFP4 (W4A16, group_size=32, escalas E8M0 con búsqueda MSE de 3 candidatos) con módulos sensibles en BF16 nativo; compatible con Marlin y ROCm |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 10 shards, 148.119 tensores |

## Arquitectura y entrenamiento

El modelo base Qwen3-Coder-Next (Qwen3NextForCausalLM) emplea una arquitectura híbrida de 48 capas que combina Gated DeltaNet (atención lineal) con Gated Full-Attention, y una capa MoE con 512 expertos enrutados (3B activos de 80B totales), 196 expertos compartidos y 48 routers. El contexto alcanza 256K tokens, pensado para razonamiento sobre repositorios completos.

Esta variante de IteraCompute no reentrena el modelo: aplica cuantización post-entrenamiento en streaming desde el commit a7fbcb5c0e12d62a448eaa0e260346bf5dcc0feb del modelo base. Cada micro-bloque de 32 pesos en las 73.728 proyecciones lineales 2D busca la escala E8M0 óptima entre tres candidatos (E_base-1, E_base, E_base+1) minimizando el error cuadrático medio, con un SQNR medio de 19,050 dB y mínimo de 16,82 dB (RMSE aproximado del 11,16 %). Las capas de atención híbrida, expertos compartidos, routers, embeddings, lm_head y normalizaciones se preservan en BF16 nativo para no degradar el enrutamiento disperso ni el recuerdo en contexto largo. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento orientado a código.
- Generación y edición de código a escala de repositorio gracias a la ventana de 256K tokens.
- Razonamiento multi-paso y comportamiento de agente SWE (resolución de incidencias sobre repositorios).
- Soporte de tool calling / function calling y flujos de agente (tags: swe-agent, coding).
- Capacidades multilingües con foco en inglés y chino.
- Modo de razonamiento extendido (etiquetas think) heredado del modelo base.
- No se documentan capacidades de visión ni audio en la información disponible.

## Casos de uso

- Agentes de resolución de incidencias (SWE-agent): el modelo puede navegar repositorios de múltiples archivos y proponer parches gracias a sus 256K tokens de contexto y su entrenamiento orientado a tareas SWE.
- Asistencia de programación en IDE: generación y refactorización de código con contexto de proyecto completo, con tool calling para consultar ficheros o ejecutar comandos.
- Revisión de código automatizada en CI/CD: análisis de diffs y detección de errores en pipelines, aprovechando el formato compatible con vLLM para servir el modelo como endpoint.
- Migración y modernización de bases de código: el contexto largo permite cargar módulos completos y razonar sobre dependencias entre ficheros.
- Generación de tests y documentación técnica: producción de pruebas unitarias y documentación a partir del código fuente con razonamiento multi-paso.
- Despliegue en infraestructura de una sola GPU: al ocupar 42,67 GiB, es viable servir el modelo en una H100 80 GB, RTX PRO 6000 96 GB o GPU AMD con ROCm, reduciendo coste frente al BF16.
- Evaluación e investigación de cuantización: el checkpoint incluye telemetría de SQNR y scripts de validación, útil para estudiar el impacto de MXFP4 en modelos MoE híbridos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad de cuantización:

| Métrica | Valor |
|---|---|
| SQNR medio (proyecciones lineales) | 19,050 dB |
| SQNR mínimo | 16,82 dB |
| RMSE aproximado | 11,16 % |
| Tamaño del checkpoint | 42,67 GiB (45,82 GB) |
| Reducción frente a BF16 | -71,2 % (148,41 GiB → 42,67 GiB) |
| Proyecciones cuantizadas | 73.728 (38,25 GiB) |
| Módulos preservados en BF16 | 4,41 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: 42,67 GiB de pesos más overhead de KV cache y activaciones; el modelo está diseñado para caber en 1× 80–96 GB.
- GPU recomendadas: NVIDIA Blackwell (soporte nativo MXFP4), Ampere/Hopper mediante Marlin W4A16 (por ejemplo H100 80 GB, A100 80 GB), RTX PRO 6000 96 GB y GPUs AMD con ROCm.
- En GPU de consumo: no se indica soporte; el tamaño de pesos (42,67 GiB) excede la VRAM de tarjetas consumer habituales (24 GB), por lo que no cabe en una RTX 4090 sin offloading.
- Opciones de despliegue: vLLM (librería declarada) con compressed-tensors; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño de pesos | SQNR | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen/Qwen3-Coder-Next (BF16) | 80B totales / 3B activos | 256K | 148,41 GiB | Referencia | Apache-2.0 | Hugging Face |
| IteraCompute/Qwen3-Coder-Next-MXFP4 | 80B totales / 3B activos | 256K | 42,67 GiB | 19,050 dB | Apache-2.0 | Hugging Face (este repo) |
| IteraCompute/Qwen3-Coder-Next-NVFP4 | 80B totales / 3B activos | 256K | 44,93 GiB | 20,449 dB | Apache-2.0 | Hugging Face |

La variante NVFP4 ofrece mayor fidelidad (group_size=16, SQNR 20,449 dB) pero está orientada a NVIDIA Blackwell y H100/RTX PRO 6000, mientras que MXFP4 prioriza compatibilidad cruzada (Blackwell, Marlin en Ampere/Hopper y ROCm) con un tamaño ligeramente menor.

## Limitaciones y advertencias

- La cuantización introduce un error de reconstrucción aproximado del 11,16 % RMSE en las proyecciones lineales; el impacto exacto en tareas de código y agentes SWE no está medido con benchmarks en la información disponible.
- Los módulos sensibles (atención híbrida, routers, expertos compartidos, embeddings y normalizaciones) se mantienen en BF16, pero las proyecciones de los expertos enrutados sí están cuantizadas, lo que puede afectar al enrutamiento en casos límite.
- Riesgo de alucinación de código y APIs no verificado empíricamente en esta variante.
- El soporte de idiomas se limita a inglés, chino y multilingüe genérico; el rendimiento en castellano no está documentado.
- Aunque la licencia Apache-2.0 permite uso comercial, conviene revisar las condiciones del modelo base Qwen/Qwen3-Coder-Next.
- El despliegue requiere vLLM con soporte de compressed-tensors y kernels MXFP4/Marlin; no se documenta compatibilidad con otros runtimes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de producción.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/IteraCompute/Qwen3-Coder-Next-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Variante NVFP4: https://huggingface.co/IteraCompute/Qwen3-Coder-Next-NVFP4
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
