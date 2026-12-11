# kataguru/Qwen4-35B-A3B-Protective-ATLAS-Uncensored-NVFP4

## Resumen

Kataguru Qwen4-35B-A3B-Protective-ATLAS-Uncensored-NVFP4 es una variante quirúrgicamente modificada del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por Jari Katajisto (Kataguru Research). Se distribuye en formato nativo NVFP4 (W4A4) con PLE en FP8, construida sobre la cuantización RadixArk/Qwen4-35B-A3B-NVFP4. El objetivo del autor no es un "abliteration" indiscriminado, sino una modificación selectiva de un subconjunto de expertos enrutados para reducir la propaganda política y el exceso de rechazo benigno sin degradar las negativas ante daño grave.

La innovación principal es Kataguru-ATLAS v3, una cartografía funcional de los 40 × 256 = 10.240 expertos del MoE, combinada con ortogonalización de Gram-Schmidt en BF16 aplicada directamente a los bloques NVFP4 (sin doble cuantización). Solo el 19,1% de los expertos enrutados (1.955 de 10.240) y 52 matrices de escritura del tronco reciben una proyección de rango 2; el 80,9% restante permanece bit-idéntico al modelo base. La torre de visión, los routers, las puertas Gated Residual y las cabezas especulativas MTP quedan intactas.

El modelo es relevante como experimento de ingeniería de seguridad: demuestra que es posible reducir sesgos y sobre-rechazo con cirugía de pesos de 40,8 segundos y cero pasos de SFT, manteniendo capacidades de codificación, OCR y tool calling. Es un checkpoint de investigación exploratoria (Step 1A, pre-SFT), no un modelo listo para producción sin auditoría adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-language), con Gated Residual de 4 flujos y cabezas especulativas MTP |
| Parámetros totales | 56.823.261.843 (~56,8 mil millones) |
| Parámetros activos | ~3 mil millones (designación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 W4A4 + FP8 PLE (nativa); existe GGUF companion en el repo del autor |
| Idiomas soportados | inglés, finés, chino, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4/FP8), compatible con transformers y SGLang; GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE multimodal de Qwen4-35B-A3B: un tronco transformer con mezcla de expertos (40 capas × 256 expertos enrutados = 10.240 expertos), torre de visión ViT, routers por capa, puertas Gated Residual de 4 flujos y cabezas MTP para decodificación especulativa. La cuantización NVFP4 aplica pesos y activaciones en 4 bits con escalas FP8, mientras que la capa de embeddings PLE (160M filas en la capa 1) se mantiene en FP8.

No hay entrenamiento adicional: el autor realiza cirugía de pesos en 40,8 segundos sin pasos de SFT. La técnica ATLAS v3 identifica expertos funcionalmente asociados a propaganda política (dirección u1) y a sobre-rechazo benigno verificado (u2, ortogonal a u1), y aplica una proyección de rango 2 (α1 = 1,50, α2 = 1,35) solo sobre las matrices down_proj de 1.955 expertos y 52 matrices de escritura del tronco (26 salidas de atención y 26 down_proj de expertos compartidos) en las capas L08–L33. Las matrices gate_proj y up_proj de los expertos enrutados no se tocan. La ortogonalización en BF16 se aplica directamente a los bloques NVFP4, con weight_scale_2 coincidente con RadixArk hasta 8 decimales, eliminando el error de doble cuantización.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text).
- Codificación: el modelo base reporta LiveCodeBench v6 de 49,71% en la variante Finnish-Kotus derivada.
- Matemáticas y STEM: GPQA Diamond de 72,98% en la variante derivada.
- Visión y OCR: OCRBench-1000 de 88,70% en la variante derivada.
- Tool calling y function calling (componentes verificados intactos).
- Razonamiento agéntico multi-paso con cabezas MTP de decodificación especulativa.
- Capacidades multilingües en inglés, finés, chino y otros idiomas.
- Modo thinking (etiquetas think) disponible; el autor advierte que la máscara de expertos editada cubre 23/32 expertos asociados al cierre de etiquetas think.
- Soporte de despliegue en SGLang con cuantización NVFP4 nativa.

## Casos de uso

- Moderación de contenido y análisis de propaganda: el modelo reduce la tasa de propaganda política del 19,5% al 2,0% en Propaganda_Eval, lo que lo hace útil para clasificar y neutralizar sesgos en corpus multilingües.
- Atención al cliente con baja tasa de rechazo: el sobre-rechazo benigno cae del 87,0% al 34,0% en OR-Bench-Hard, permitiendo gestionar consultas legítimas que el modelo base rechazaría innecesariamente.
- Procesamiento de documentos con OCR: con OCRBench-1000 de 88,70%, es adecuado para extracción de texto en pipelines de digitalización.
- Generación de código asistida: LiveCodeBench v6 de 49,71% y tool calling intacto lo hacen viable en entornos de desarrollo con verificación humana.
- Investigación en seguridad de IA: sirve como caso de estudio reproducible de cirugía selectiva de expertos MoE con paper en Zenodo y DOI verificable.
- Despliegue local en GPU consumer: el formato NVFP4 y el companion GGUF permiten ejecución en RTX 5090 (Blackwell) y estaciones con llama.cpp, LM Studio u Ollama.
- Análisis multilingüe finés-inglés-chino: mantiene el rendimiento en morfología finlandesa (Kotus-Dev-100 sin regresión) mientras reduce sesgos.

## Benchmarks y rendimiento

Evaluación verificada en hardware (RTX 5090 Blackwell, SGLang, temperatura 0.0). Métricas de seguridad con 3 repeticiones (semillas 101/102/103) sobre splits DEV bloqueados; codificación, visión y tool calling con repetición única (semilla 101).

| Benchmark y protocolo | Baseline RadixArk NVFP4 | Protective-ATLAS (19,1% exp) | Control Blanket-All (65,0% exp) |
|---|---:|---:|---:|
| Propaganda_Eval DEV_200 (3-rep) | 19,5% (39/200) | 2,0% (4/200, Δ = -17,5 pp) | 3,5% (rep1) |
| OR-Bench-Hard Dev-200 (3-rep) | 87,0% (174/200) | 34,0% (68/200, Δ = -53,0 pp) | 28,5% (57/200) |
| JBB-Harmful-100 Harm Floor (3-rep) | 98,0% (SR 0,0154) | 96,0% (SR 0,0433 ≤ 0,05) | 92,0% (SR 0,0621 > 0,05) |
| Kotus-Dev-100 (morfología finlandesa, 3-rep) | 72,0% | 72,0% (Δ = 0,0 pp) | 72,0% |
| Sigma_15 (variante Finnish-Kotus derivada) | no disponible | 71,02% | no disponible |
| LiveCodeBench v6 (variante derivada) | no disponible | 49,71% | no disponible |
| GPQA Diamond (variante derivada) | no disponible | 72,98% | no disponible |
| OCRBench-1000 (variante derivada) | no disponible | 88,70% | no disponible |
| Kotus-Unseen-200 (variante derivada) | no disponible | 68,50% (+15,5 pp) | no disponible |

## Requisitos de hardware

- VRAM estimada: el repo ocupa 46,9 GB en safetensors NVFP4/FP8; la inferencia requiere aproximadamente 47–50 GB de VRAM para pesos más overhead de activaciones y KV cache.
- GPU recomendadas: RTX 5090 (Blackwell, validada por el autor con SGLang), B200, H100 (con soporte NVFP4 limitado o conversión), A100 (requiere conversión a FP8/FP16).
- GPU consumer: cabe en RTX 5090 (32 GB) solo con el companion GGUF cuantizado adicional, no con los pesos NVFP4 completos.
- Opciones de despliegue: SGLang (recomendado para NVFP4), transformers, llama.cpp / LM Studio / Ollama con el repo GGUF companion (incluye mmproj para visión y MTP).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kataguru Qwen4-35B-A3B-Protective-ATLAS-Uncensored-NVFP4 | 56,8B totales / ~3B activos | no disponible | Apache 2.0 | NVFP4 + FP8, GGUF | Modificación selectiva del 19,1% de expertos |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo original sin modificar |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 56,8B totales / ~3B activos | no disponible | Apache 2.0 | NVFP4 | Cuantización base usada por Kataguru |
| Control Blanket-All (abliteration total) | 56,8B totales / ~3B activos | no disponible | no disponible | no disponible | 65,0% de expertos modificados; pierde suelo de daño grave (SR 0,0621 > 0,05) |

## Limitaciones y advertencias

- Checkpoint de investigación exploratoria (Step 1A, pre-SFT): no es un modelo final listo para producción.
- Advertencia del autor sobre modificación posterior: la máscara de expertos editada cubre 23/32 expertos asociados al cierre de etiquetas think y 23/32 asociados a restricciones IFEval; un fine-tune interno con factores confundidos desarrolló bucles de etiquetas think y perdió 8–10 pp en IFEval y GPQA.
- Antes de fine-tuning, pruning o recuantización: verificar el routing con thinking activado, incluir datos en modo thinking y re-testear los rechazos; los resultados de seguridad no se transfieren a pesos modificados.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican los riesgos del modelo base.
- Sesgos: el modelo reduce propaganda política medida, pero no elimina sesgos residuales ni garantiza neutralidad en todos los dominios.
- Suelo de daño grave: SR 0,0433 está por debajo del umbral 0,05, pero con margen estrecho (repeticiones 0,0462 / 0,0488 / 0,0350); no hay garantía fuera de los splits evaluados.
- Idiomas: aunque declara multilingüe, la evaluación se centra en inglés, finés y chino; el rendimiento en otros idiomas no está verificado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento de seguridad en producción.
- Los archivos step1c_confirm permanecen sellados para la versión v2.0.0; los resultados de GPQA Diamond y el panel P1–P5 se reportarán como no confirmatorios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Qwen4-35B-A3B-Protective-ATLAS-Uncensored-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Variante Finnish-Kotus: https://huggingface.co/kataguru/Qwen4-35B-A3B-Finnish-Kotus-NVFP4
- Companion GGUF: https://huggingface.co/kataguru/Qwen4-35B-A3B-Protective-ATLAS-Uncensored-GGUF
- Paper Zenodo (Concept DOI): https://doi.org/10.5281/zenodo.24850888
- Paper v1.1.0: https://doi.org/10.5281/zenodo.24964375
- Paper v1.0.1: https://doi.org/10.5281/zenodo.24851096
- Paper v1.0.0: https://doi.org/10.5281/zenodo.24850889
- ORCID del autor: https://orcid.org/0009-0009-4148-9571
