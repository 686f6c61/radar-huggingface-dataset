# nchapman/Apex-35B-V1.0-W4A16-HGPTQ

## Resumen

Apex-35B-V1.0-W4A16-HGPTQ es una versión cuantizada en 4 bits del modelo Apexintelligence-AI/Apex-35B-V1.0, un ajuste fino de propósito general y orientado a investigación desarrollado por Apex Intelligence sobre la base Qwen3.6-35B-A3B. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 36.468.770.672 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (35B-A3B), diseñado para tareas de programación, búsqueda, flujos de trabajo agénticos y tareas científicas y de ingeniería. La cuantización la firma nchapman mediante el pipeline GPTQ con rotaciones de Hadamard (HGPTQ) y el formato compressed-tensors.

El interés principal de esta ficha radica en que el checkpoint reduce el peso del modelo de 66,97 GiB en BF16 a 18,78 GiB en disco (factor 3,6×), lo que permite ejecutar un MoE de 35B con visión y decodificación especulativa integrada en una única GPU de 24 GB, como una RTX 3090 o RTX 4090. El modelo conserva cobertura completa de los 256 expertos enrutados, los expertos compartidos, las capas de atención y GDN, el codificador de visión y el drafter MTP interno, todo calibrado y cuantizado a 4 bits, con una cabeza de salida en 8 bits.

La relevancia actual del checkpoint es doble: por un lado, demuestra que la cuantización selectiva de MoE con cobertura total de expertos mantiene una fidelidad cercana a BF16 (97,4% de top-1 aislado en visión y 95,1% de acuerdo en el borrador MTP); por otro, está optimizado específicamente para el runtime warp34, que incluye rankings preperfilados de expertos calientes para acelerar el servicio MoE en una sola GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en Qwen3.6-35B-A3B, con atención/GDN, codificador de visión y drafter MTP |
| Parametros totales | 36.468.770.672 |
| Parametros activos | Aproximadamente 3B (35B-A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), GPTQ con Hadamard (HGPTQ), cabeza de salida en 8 bits, formato compressed-tensors |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parámetros totales con aproximadamente 3B activos, construido sobre Qwen3.6-35B-A3B e incluye un codificador de visión (pipeline image-text-to-text) y un drafter MTP (multi-token prediction) integrado para decodificación especulativa. La arquitectura combina capas de atención con capas GDN (gated delta network, según la nomenclatura de la model card) y 256 expertos enrutados más expertos compartidos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en el modelo base.

La contribución técnica de este checkpoint es la cuantización: se aplica GPTQ con rotaciones de Hadamard a los 256 expertos enrutados, expertos compartidos, capas de atención y GDN, codificador de visión y drafter MTP, dejando la cabeza de salida en 8 bits. El resultado es un checkpoint de 18,78 GiB en disco frente a 66,97 GiB en BF16. El autor reporta una fidelidad cercana a BF16: 97,4% de top-1 aislado en visión, 99,3% en la guarda de UI/OCR y 95,1% de acuerdo en el borrador MTP. Además, el repo incluye rankings preperfilados de expertos calientes (`static_hot_cache_rankings.json`) para el runtime warp34.

## Capacidades

- Generación de texto y razonamiento de propósito general, con orientación a tareas de investigación.
- Generación y asistencia de código, según la descripción del modelo base.
- Capacidades de búsqueda y flujos de trabajo agénticos multi-paso.
- Tareas científicas y de ingeniería.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con codificador de visión cuantizado y guarda específica para UI/OCR.
- Decodificación especulativa mediante drafter MTP integrado, con 95,1% de acuerdo respecto a BF16.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: no confirmado en la información disponible.

## Casos de uso

- Asistente de programación en estación de trabajo: con 18,78 GiB en disco, el modelo cabe en una RTX 4090 de 24 GB y puede usarse como asistente de código local con contexto largo, sin depender de APIs externas.
- Automatización agéntica de tareas de búsqueda: el modelo está descrito para flujos agénticos y búsqueda, por lo que puede orquestar consultas iterativas y síntesis de resultados en pipelines multi-paso.
- Procesamiento de documentación técnica con OCR: la guarda de UI/OCR (99,3% de retención) lo hace adecuado para extraer texto de capturas de interfaz y documentos escaneados en flujos de ingeniería.
- Investigación científica asistida: el modelo base está orientado a tareas científicas y de ingeniería, por lo que puede emplearse para resumir literatura, redactar borradores técnicos y resolver cálculos intermedios.
- Servicio de inferencia en una sola GPU con vLLM: el checkpoint es compatible con vLLM 0.34+ y con warp34, lo que permite desplegar un endpoint conversacional en hardware de consumo o en una única GPU de centro de datos pequeña.
- Prototipado rápido de aplicaciones multimodales: al incluir visión y texto en un solo checkpoint de 4 bits, sirve para validar productos image-text-to-text antes de escalar a modelos mayores.
- Evaluación de técnicas de cuantización MoE: el repo y el laboratorio warp34-quant-lab permiten reproducir y comparar la fidelidad de HGPTQ frente a BF16 en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas internas de fidelidad de la cuantización:

| Metrica | Resultado |
|---|---|
| Top-1 aislado en vision (vs. BF16) | 97,4% |
| Retencion en guarda UI/OCR | 99,3% |
| Acuerdo del borrador MTP | 95,1% |
| Tamano en disco (vs. BF16) | 18,78 GiB vs. 66,97 GiB (3,6× menor) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18,78 GiB de pesos en disco; cabe en una GPU de 24 GB dejando margen para contexto largo, entradas de visión y decodificación especulativa.
- GPU recomendadas: RTX 3090 y RTX 4090 (24 GB) para warp34; vLLM 0.34+ en GPUs de centro de datos (A100, H100) para mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090 de 24 GB.
- Opciones de despliegue: warp34 (`warp34 serve nchapman/Apex-35B-V1.0-W4A16-HGPTQ`) y vLLM 0.34+ (`vllm serve ... --trust-remote-code`). Compatible con transformers y compressed-tensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apex-35B-V1.0-W4A16-HGPTQ | 36,47B totales / ~3B activos | No disponible | W4A16 HGPTQ | Apache 2.0 | Hugging Face (77 descargas) |
| Apexintelligence-AI/Apex-35B-V1.0 (BF16) | 35B-A3B | No disponible | BF16 (66,97 GiB) | Apache 2.0 | Hugging Face |
| nchapman/Qwen3.6-35B-A3B-W4A16-HGPTQ | 35B-A3B | No disponible | W4A16 HGPTQ | No disponible | Hugging Face |

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las únicas métricas son de fidelidad de cuantización frente a BF16.
- La cuantización a 4 bits introduce divergencia respecto a BF16, aunque el autor la reporta como muy baja; conviene validar en el dominio concreto antes de producción.
- La longitud de contexto no está documentada en la información disponible.
- Los idiomas soportados no están documentados; no se puede garantizar un rendimiento multilingüe equilibrado.
- El soporte de tool calling y de modo thinking no está confirmado explícitamente en la información disponible.
- El modelo está optimizado para warp34 y vLLM 0.34+; otros runtimes pueden requerir configuración adicional o no soportar el formato compressed-tensors.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos de mitigación en la información disponible.
- Sesgos conocidos: no disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es un ajuste fino de Qwen3.6-35B-A3B; conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales.
- El número de descargas (77) y de likes (0) es bajo, lo que limita la validación comunitaria del checkpoint.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/nchapman/Apex-35B-V1.0-W4A16-HGPTQ
- Modelo base: https://huggingface.co/Apexintelligence-AI/Apex-35B-V1.0
- Licencia del modelo base: https://huggingface.co/Apexintelligence-AI/Apex-35B-V1.0/blob/main/LICENSE
- Runtime warp34: https://github.com/nchapman/warp34
- Laboratorio de cuantización: https://github.com/nchapman/warp34-quant-lab
- Checkpoint equivalente del modelo base cuantizado: https://huggingface.co/nchapman/Qwen3.6-35B-A3B-W4A16-HGPTQ
- Informe técnico: TECHNICAL.md (referenciado en la model card, sin URL directa disponible)
