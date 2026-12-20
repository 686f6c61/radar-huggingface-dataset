# Beling86/Nemotron-Bolt-6.01BPW

## Resumen

Nemotron-Bolt-6.01BPW es una cuantización de precisión mixta generada con AutoRound (algoritmo SignRound, versión 0.16.1) sobre el modelo NVIDIA Nemotron-3.5-Bolt-74B-A9B en BF16. El autor, Beling86, publica el artefacto en Hugging Face como `NemotronHPuzzleForCausalLM`, una variante de solo texto en la que se han eliminado el codificador de visión y el proyector del modelo original. El resultado pesa 51,9 GiB en disco (55,7 GB de repositorio) con una media de 6,01 bits por peso, incluyendo pesos empaquetados, escalas, puntos cero y tensores BF16 retenidos.

El modelo conserva la arquitectura híbrida Nemotron H (Mamba-2 + atención + capas MoE) y los 14.763.336.192 parámetros de los metadatos del Hub, con un diseño de cuantización selectiva: 16 capas MoE en W8A16 y las 24 restantes en W4A16, proyecciones Mamba/atención y experto compartido en W8A16, y routers, normas, embeddings y `lm_head` en BF16/FP32. La ficha es relevante para quien necesite desplegar un modelo MoE híbrido de gran tamaño en hardware con VRAM limitada manteniendo una fidelidad alta respecto al BF16 de referencia (KL media de 0,021 y acuerdo top-1 del 95,3 % en evaluación teacher-forced).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H híbrida: Mamba-2 + atención + MoE (`NemotronHPuzzleForCausalLM`) |
| Parametros totales | 14.763.336.192 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AutoRound mixta: W8A16 y W4A16, grupo 128, simétrica; BF16/FP32 en routers, normas, controles de estado, embeddings y `lm_head` |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors, formato `auto_round:auto_gptq`, con código remoto (`modeling_nemotron_h.py`) |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron-3.5-Bolt-74B-A9B, una arquitectura híbrida que combina capas Mamba-2 (modelo de espacio de estados) con capas de atención y capas MoE (mixture of experts). La cuantización se realizó con AutoRound 0.16.1 mediante el algoritmo SignRound, exportando en formato `auto_round:auto_gptq`. La distribución de precisión es selectiva: las capas MoE enrutadas 1, 3, 5, 8, 10, 12, 14, 17, 26, 67, 70, 79, 81, 83, 85 y 87 se mantienen en W8A16 (grupo 128, simétrica), mientras que las 24 capas MoE restantes bajan a W4A16. Las proyecciones Mamba y de atención, las FC latentes y el experto compartido también quedan en W8A16. Los routers, normas, controles de estado (`A_log`, `D`, `dt_bias`, `conv1d`), embeddings y `lm_head` se conservan en BF16/FP32. La selección de capas W8 se hizo con un heurístico de respaldo ("heuristic fallback").

El código remoto exportado (`modeling_nemotron_h.py`) incluye correcciones específicas: dispatch CUDA de Mamba-2 para `QuantLinear`, corrección de dimensión en el `einsum` de reducción de estado por chunks y comprobaciones de dtype para expertos vacíos en `NemotronHMoE`. No se dispone de información sobre los datos de entrenamiento del modelo base, el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Razonamiento y matemáticas: la evaluación de fidelidad incluye dominios de math y prose con PPL cercanas al BF16.
- Generación de código: dominio evaluado con PPL 2,104 → 2,105 y acuerdo top-1 del 98,2 %.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Capacidades de visión: eliminadas explícitamente (codificador de visión y proyector retirados).
- Capacidades de audio: no disponibles.
- Modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en el dominio chat, donde la evaluación muestra una PPL de 4,451 (BF16) frente a 4,444 (cuantizado) y un acuerdo top-1 del 95,0 %, lo que indica que la cuantización no degrada la calidad conversacional.
- Generación de código en producción: con un acuerdo top-1 del 98,2 % en el dominio code y PPL prácticamente idéntica (2,104 → 2,105), es adecuado para asistentes de código o pipelines de revisión donde se requiere fidelidad alta respecto al modelo original.
- Razonamiento matemático: el dominio math mantiene PPL 2,943 → 2,920 y acuerdo top-1 del 96,4 %, por lo que sirve para resolución de problemas y tutores matemáticos.
- Despliegue en hardware con VRAM limitada: al ocupar 51,9 GiB en disco con 6,01 BPW medios, permite servir un modelo MoE híbrido de gran tamaño en GPUs de 80 GB (A100/H100) o en configuraciones multi-GPU consumer, algo inviable con el BF16 completo.
- Evaluación de técnicas de cuantización: el artefacto incluye métricas detalladas de fidelidad (KL media, mediana, P99, acuerdo top-1 por dominio) que lo convierten en referencia para comparar esquemas de cuantización mixta en arquitecturas Mamba+MoE.
- Investigación en modelos de espacio de estados: al conservar las capas Mamba-2 con correcciones de dispatch CUDA, es útil para estudiar el comportamiento de SSM cuantizados en inferencia.
- Servido con vLLM: el export nativo de `model.layers.*` es compatible con `NemotronHForCausalLM` en vLLM, lo que facilita su integración en infraestructura de serving existente.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), pero sí métricas de fidelidad teacher-forced con vocabulario completo frente al BF16:

| Dominio | Posiciones | KL media | KL mediana | KL P99 | Acuerdo top-1 | PPL BF16 → cuant |
|---|---:|---:|---:|---:|---:|---:|
| chat | 10230 | 0,017 | 0,007 | 0,15 | 95,0 % | 4,451 → 4,444 |
| code | 5115 | 0,013 | 0,000 | 0,21 | 98,2 % | 2,104 → 2,105 |
| math | 5115 | 0,016 | 0,002 | 0,19 | 96,4 % | 2,943 → 2,920 |
| prose | 4092 | 0,044 | 0,016 | 0,37 | 91,2 % | 4,971 → 4,895 |

Global: KL media 0,021 (±0,0003), mediana 0,004, acuerdo top-1 del 95,3 %, P99,9 KL 0,56 y máximo KL 2,19.

## Requisitos de hardware

- VRAM estimada para inferencia: 51,9 GiB de pesos en disco (6,01 BPW medios); en VRAM se requiere aproximadamente esa cifra más el overhead de KV cache y activaciones, por lo que se recomienda un mínimo de 64 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB para servido en una sola GPU; configuraciones multi-GPU (2× RTX 4090 de 24 GB o 2× A6000 de 48 GB) para reparto de pesos.
- Cabe en consumer GPU: no en una sola GPU de 24 GB; sí en configuraciones multi-GPU consumer con reparto de capas.
- Opciones de despliegue: transformers (con código remoto `modeling_nemotron_h.py`) y vLLM (`NemotronHForCausalLM`). No se mencionan soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada para establecer una tabla frente a alternativas. Como referencia estructural, el modelo base es NVIDIA Nemotron-3.5-Bolt-74B-A9B en BF16 (74B totales, 9B activos según el nombre), del que esta ficha es una cuantización de solo texto; no se dispone de información sobre otras cuantizaciones del mismo modelo ni sobre modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo base NVIDIA Nemotron-3.5-Bolt-74B-A9B antes de usarlo en producción.
- Idiomas no especificados: se desconoce el soporte multilingüe real.
- Eliminación de visión: el codificador de visión y el proyector se han retirado, por lo que no hay capacidades multimodales.
- Selección de capas W8 por heurístico de respaldo: la asignación de precisión W8/W4 en las capas MoE no se optimizó con un criterio basado en sensibilidad, lo que puede dejar margen de mejora en la fidelidad.
- Riesgo de alucinación: inherente a los modelos generativos; la cuantización introduce un KL máximo de 2,19 en posiciones puntuales, lo que puede amplificar errores en casos aislados.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en ventanas largas sin verificar la especificación del modelo base.
- Dependencia de código remoto: requiere confiar en `modeling_nemotron_h.py` del repositorio, con correcciones específicas de Mamba-2 y MoE, lo que añade superficie de riesgo en producción.
- Repositorio con 61 descargas y 0 likes: no hay evidencia comunitaria de validación independiente del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/Beling86/Nemotron-Bolt-6.01BPW
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
