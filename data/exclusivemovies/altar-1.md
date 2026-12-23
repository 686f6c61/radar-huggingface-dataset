# ExclusiveMovies/altar-1

## Resumen
Altar-1 es un modelo de lenguaje de tipo mixture-of-experts (MoE) derivado de GLM-5.3 (Z.AI), publicado por ExclusiveMovies y basado en la cuantización AWQ INT4 de cyankiwi. Se trata de un prune del modelo original mediante REAP (Router-weighted Expert Activation Pruning): se eliminan 88 de los 256 expertos enrutados por capa (un 34 % menos), conservando 168 expertos, sin reentrenamiento. El resultado pesa 328 GB y está pensado para servirse en vLLM sobre 4× H200 (Hopper).

La relevancia de Altar-1 radica en que reduce el huella de memoria de un modelo de 753 B parámetros hasta un tamaño desplegable en infraestructura Hopper de 4 GPUs, manteniendo el enrutamiento original (8 expertos activos por token, ~40 B parámetros activos) y una divergencia KL frente al BF16 completo de 0,506 nats. La cuantización W4A16 (compressed-tensors, AWQ) afecta solo a los expertos enrutados; atención, experto compartido, capas densas y cabeza permanecen en BF16.

El modelo está calibrado con trazas de ciberseguridad, código, tool calling, razonamiento, inglés y artículos multilingües de Wikipedia. La licencia es la GLM-5.3 License (Z.AI), redistribuida con su texto íntegro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM MoE DSA (GlmMoeDsaForCausalLM, model_type glm_moe_dsa) |
| Parametros totales | ~504 B (prune de 753 B) |
| Parametros activos | ~40 B (8 expertos enrutados por token de 168) |
| Longitud de contexto | 131 072 tokens (max-model-len en vLLM) |
| Tipos de cuantizacion | W4A16 INT4 (compressed-tensors, AWQ, pack-quantized) en expertos enrutados; BF16 en atención, experto compartido, capas densas y cabeza |
| Idiomas soportados | no disponible (calibrado con inglés y artículos multilingües de Wikipedia) |
| Licencia | GLM-5.3 License (Z.AI), redistribuida como "other" |
| Formato de pesos | safetensors (39 archivos, 328 GB) |

## Arquitectura y entrenamiento
Altar-1 es un transformer MoE con 78 capas y hidden_size 6144, idéntico en configuración a zai-org/GLM-5.3 salvo en el número de expertos enrutados (168 frente a 256) y en la cuantización (compressed-tensors W4A16 frente a FP8). El prune se realizó con REAP (Cerebras Research, arXiv:2510.13999): cada experto se puntúa por su mayor cuota de trabajo enrutado en un único dominio, de modo que cada dominio (código, lenguajes raros, salida estructurada) conserva sus especialistas, en lugar de aplicar un prune por frecuencia global. No hay reentrenamiento.

La cuantización W4A16 se tomó del modelo base cyankiwi/GLM-5.3-AWQ-INT4. Solo los expertos enrutados son 4-bit; el resto de componentes permanece en BF16. El enrutamiento no se modifica: 8 expertos por token de los 168 restantes, con ~40 B parámetros activos. vLLM selecciona automáticamente el kernel Marlin MoE. La calibración se hizo con trazas de ciberseguridad, código, tool calling, razonamiento, inglés y artículos multilingües de Wikipedia. La construcción se realizó en 8× NVIDIA RTX PRO 6000 Blackwell.

## Capacidades
- Generación de texto y razonamiento multi-paso.
- Generación de código y análisis de código (calibrado con trazas de ciberseguridad y coding).
- Tool calling / function calling.
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingües parciales (calibrado con Wikipedia multilingüe; idiomas exactos no disponibles).
- Contexto largo de hasta 131 072 tokens.
- Dominio de ciberseguridad y análisis de código (productos de Aikido ya lo usan).
- No se indica soporte de visión ni audio.

## Casos de uso
- Análisis de código y auditoría de seguridad: el modelo está calibrado con trazas de ciberseguridad y coding, y se usa en productos como AI Code Analysis y Deep Review de Aikido; su contexto de 128k permite revisar repositorios o ficheros completos en una sola pasada.
- Atención al cliente automatizada: conversaciones multi-turno con contexto de 128k tokens, útil para mantener historial largo y documentos de referencia en el prompt.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión automática, generación de parches y validación de cambios.
- Agentes autónomos con tool calling: el enrutamiento de 8 expertos por token y ~40 B activos ofrece latencia contenida para bucles de razonamiento multi-paso con llamadas a herramientas.
- Procesamiento de documentos largos y salida estructurada: el prune conserva especialistas de structured output, adecuado para extracción de datos y generación de JSON a partir de contratos o informes extensos.
- Investigación en eficiencia de inferencia: como caso de estudio reproducible de REAP + cuantización W4A16, con estudio de fidelidad publicado (KL 0,506 nats frente a BF16).
- Despliegue en infraestructura Hopper de 4 GPUs: sustitución de GLM-5.3 completo en entornos con 4× H200, manteniendo el enrutamiento y la ventana de 128k.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la divergencia KL frente al BF16 completo: 0,506 nats (panel sellado de 25 prompts, vocabulario completo de 154k). Como referencia, un build EXL3 del mismo corte de 168 expertos mide 0,511 nats.

## Requisitos de hardware
- VRAM estimada para inferencia: 328 GB de pesos; con 4× H200 queda espacio para caché KV de 128k a batch de producción.
- GPU recomendadas: 4× NVIDIA H200 (Hopper); requiere Hopper (H100/H200) por el kernel Marlin MoE.
- No cabe en GPU consumer.
- Opciones de despliegue: vLLM con `--tensor-parallel-size 4 --trust-remote-code --max-model-len 131072`; vLLM selecciona Marlin MoE automáticamente. No se indica soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| Altar-1 (este) | ~504 B (168 expertos) | 131 072 | W4A16 INT4 | GLM-5.3 (Z.AI) | KL 0,506 nats vs BF16 |
| GLM-5.3 (original) | 753 B (256 expertos) | no disponible | FP8 | GLM-5.3 (Z.AI) | Base sin prune |
| 0xSero/GLM-5.3-569B-W4A16 | 569 B | no disponible | W4A16 | GLM-5.3 (Z.AI) | Mismo corte REAP |
| 0xSero/GLM-5.3-500B-EXL3-3.0bpw | 500 B | no disponible | EXL3 3.0 bpw | GLM-5.3 (Z.AI) | Mismo corte, KL 0,511 nats |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles explícitamente; el modelo hereda los sesgos de GLM-5.3.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas.
- Limitaciones de contexto o idioma: idiomas exactos no disponibles; calibración multilingüe limitada a Wikipedia.
- Restricciones de licencia: GLM-5.3 License (Z.AI); la licencia propia del publicador no aplica a los pesos. Revisar el texto íntegro antes de uso comercial.
- Caveats para producción: requiere Hopper (H100/H200); no es un mirror byte a byte del upstream (ningún archivo comparte nombre ni sha256); el prune elimina 88 expertos por capa, con posible pérdida en dominios poco representados en la calibración.
- El recuento de parámetros no está verificado; el tamaño de 328 GB corresponde al repo.

## Enlaces
- Hugging Face: https://huggingface.co/ExclusiveMovies/altar-1
- Licencia: https://huggingface.co/ExclusiveMovies/altar-1/blob/main/altar-1-LICENSE-ZAI.txt
- Mirror notice: https://huggingface.co/ExclusiveMovies/altar-1/blob/main/MIRROR-NOTICE.md
- Modelo base: https://huggingface.co/cyankiwi/GLM-5.3-AWQ-INT4
- Upstream: https://huggingface.co/zai-org/GLM-5.3
- Paper REAP: https://arxiv.org/abs/2510.13999
- Repo REAP: https://github.com/CerebrasResearch/reap
- Estudio de fidelidad: https://huggingface.co/datasets/0xSero/glm-5.3-reap-fidelity-study
- Observaciones: https://huggingface.co/datasets/0xSero/glm-5.3-reap-observations-v1
- Build 569B: https://huggingface.co/0xSero/GLM-5.3-569B-W4A16
- Build EXL3: https://huggingface.co/0xSero/GLM-5.3-500B-EXL3-3.0bpw
- Productos Aikido: https://www.aikido.dev/platform/attack · https://www.aikido.dev/code/code-audit · https://help.aikido.dev/deep-review/how-deep-review-works
