# IteraCompute/Qwen3-30B-A3B-Instruct-2507-MXFP4

## Resumen

IteraCompute/Qwen3-30B-A3B-Instruct-2507-MXFP4 es una cuantización en formato OCP MXFP4 (4 bits de peso con escalas E8M0 por micro-bloque de 32 pesos) del modelo Qwen/Qwen3-30B-A3B-Instruct-2507, un transformer MoE de 30B parámetros totales y 3,3B activos con ventana de contexto nativa de 256K. Lo publica IteraCompute, un tercero que produce builds cuantizados verificables bajo licencia Apache-2.0, y no el equipo de Qwen.

El objetivo del modelo es reducir el checkpoint BF16 original de 56,87 GiB a 17,22 GiB (-69,7 %), de modo que un MoE de 30B con contexto de 256K quepa en una única GPU de 24 GB (Blackwell, Marlin W4A16 o AMD ROCm). Para preservar la fidelidad en tareas sensibles, mantiene en BF16 nativo todas las proyecciones de self-attention (48 capas), los 96 QK-Norms, los 48 routers MoE, los embeddings desacoplados (152K), el `lm_head` y todos los RMSNorms.

Es relevante porque demuestra una cuantización FP4 abierta y verificable (SHA256SUMS, `quantization-run.json`, preflight estructural) compatible con el ecosistema `compressed-tensors` de vLLM, y porque ofrece una alternativa a NVFP4 para despliegues que no sean exclusivamente Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3MoeForCausalLM), 48 capas, 128 expertos enrutados, QK-Norm GQA |
| Parametros totales | 30B (A3B) |
| Parametros activos | 3,3B |
| Longitud de contexto | 256K tokens (nativa) |
| Tipos de cuantizacion | OCP MXFP4 W4A16 (group_size=32, escalas E8M0 con búsqueda MSE de 3 candidatos), módulos sensibles en BF16 nativo |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, 37.299 tensores), librería vllm, `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo base es Qwen3-30B-A3B-Instruct-2507, un transformer MoE con 48 capas y 128 expertos enrutados por capa, con 3,3B parámetros activos por token. La cuantización de IteraCompute afecta a 18.432 proyecciones lineales 2D (14,34 GiB en FP4) y deja 2,87 GiB en BF16 nativo distribuidos entre attention, routers, QK-Norms, embeddings, `lm_head` y RMSNorms. Cada micro-bloque de 32 pesos busca entre tres escalas E8M0 candidatas (`E_base - 1`, `E_base`, `E_base + 1`) minimizando el error cuadrático medio; el resultado reportado es una SQNR lineal media de 18,947 dB y mínima de 17,56 dB (RMSE ≈ 11,29 %).

El build se generó por cuantización en streaming desde el commit fijado `0d7cf23991f47feeb3a57ecb4c9cee8ea4a17bfe` del modelo base, con preflight estructural (`scripts/validate_artifact.py`), `SHA256SUMS` y `quantization-run.json` como artefactos de verificación. No se aportan datos sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto conversacional e instruct en inglés, chino y multilingüe.
- Razonamiento y matemáticas (capacidades heredadas del modelo base Qwen3-30B-A3B-Instruct-2507).
- Generación de código, etiquetado como `coding` en los tags del repositorio.
- Contexto largo de 256K tokens con atención preservada en BF16 para mantener el recall.
- Soporte de tool calling / function calling y razonamiento multi-paso (heredado del modelo base; no se detalla en la model card de esta cuantización).
- Despliegue nativo en vLLM mediante `compressed-tensors`, con kernels Marlin W4A16 en Ampere/Hopper y soporte ROCm en AMD.
- No se documentan capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Despliegue de un MoE de 30B en una única GPU de 24 GB: el checkpoint de 17,22 GiB permite servir el modelo en RTX 4090, RTX 5090, L4 o GPUs AMD con ROCm, algo inviable con el BF16 de 56,87 GiB.
- Análisis de documentos largos: la ventana de 256K con attention en BF16 permite procesar contratos, informes o bases de código completas en una sola pasada sin truncar.
- Asistencia de código en IDE o pipelines CI/CD: el modelo puede integrarse vía vLLM como endpoint de generación y revisión de código en inglés y chino.
- Atención al cliente multi-turno: conversaciones largas con historial extenso aprovechando el contexto de 256K y el modo instruct.
- Agentes con tool calling: integración en flujos multi-paso donde el modelo decide llamadas a funciones, con latencia reducida al activar solo 3,3B parámetros por token.
- Evaluación e investigación de cuantización FP4: el repositorio incluye artefactos de verificación (SQNR, SHA256SUMS) útiles para estudiar el impacto de MXFP4 en MoE.
- Razonamiento y matemáticas en entornos con VRAM limitada: alternativa al BF16 cuando no hay GPU de 80 GB disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| Tamano del checkpoint | 17,22 GiB (vs 56,87 GiB BF16, -69,7 %) |
| SQNR lineal medio | 18,947 dB |
| SQNR lineal minimo | 17,56 dB |
| RMSE de cuantizacion | ≈ 11,29 % |
| Proyecciones cuantizadas | 18.432 |
| Modulos preservados en BF16 | 2,87 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: 17,22 GiB de pesos más overhead de KV cache; cabe en 1× 24 GB.
- GPU recomendadas: Blackwell (kernels nativos MXFP4), Ampere/Hopper con Marlin W4A16, AMD con ROCm.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) y RTX 5090 (32 GB); el modelo base BF16 requería 1× 80 GB o 2× 32–48 GB.
- Opciones de despliegue: vLLM con `compressed-tensors` (librería declarada); no se documentan builds GGUF ni soporte en llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano checkpoint | SQNR | Licencia | GPU objetivo |
|---|---|---|---|---|---|---|
| Qwen3-30B-A3B-Instruct-2507 (BF16) | 30B / 3,3B activos | 256K | 56,87 GiB | referencia | Apache-2.0 | 1× 80 GB |
| IteraCompute MXFP4 (este) | 30B / 3,3B activos | 256K | 17,22 GiB | 18,947 dB | Apache-2.0 | 1× 24 GB (Blackwell, Marlin, ROCm) |
| IteraCompute NVFP4 | 30B / 3,3B activos | 256K | 18,07 GiB | 20,455 dB | Apache-2.0 | 1× 24–32 GB (RTX 5090/4090, L4) |

La diferencia clave entre MXFP4 y NVFP4 es la portabilidad: MXFP4 usa el formato abierto OCP con escalas E8M0 y funciona en NVIDIA y AMD, mientras que NVFP4 ofrece mayor fidelidad pero está orientado a Blackwell. No se dispone de comparativas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce un RMSE de cuantización de aproximadamente el 11,29 % en las proyecciones lineales; puede degradar tareas sensibles a precisión numérica (cálculo fino, código complejo).
- Los benchmarks de calidad del modelo cuantizado no están publicados; no hay evidencia directa de la pérdida de rendimiento frente al BF16 en MMLU, HumanEval o GSM8K.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar obligaciones de atribución del modelo base Qwen.
- El repositorio tiene muy poca tracción (48 descargas, 0 likes) y fue creado en 2026-12-18; es un build de terceros, no oficial de Qwen.
- Soporte de despliegue limitado a vLLM con `compressed-tensors`; no hay GGUF ni integración con llama.cpp/Ollama documentada.
- Riesgo de alucinación y sesgos heredados del modelo base; no se documentan mitigaciones específicas.
- El contexto de 256K puede consumir VRAM significativa en KV cache según el batch y la longitud de secuencia; el tamaño de 17,22 GiB no incluye el KV cache.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Qwen3-30B-A3B-Instruct-2507-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Build hermano NVFP4: https://huggingface.co/IteraCompute/Qwen3-30B-A3B-Instruct-2507-NVFP4
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Sitio de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
