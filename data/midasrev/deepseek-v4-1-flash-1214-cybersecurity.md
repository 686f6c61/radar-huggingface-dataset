# MidasRev/DeepSeek-V4.1-Flash-1214-CyberSecurity

## Resumen

DeepSeek-V4.1-Flash-1214-CyberSecurity es una variante "DeAligned" (abliterada) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario MidasRev. Se trata de un modelo MoE de gran escala (aproximadamente 748B parámetros totales según la model card, con 552B en el backbone MoE y 196B en memoria condicional Engram en FP8) orientado a generación de texto, razonamiento técnico y flujos de trabajo de ciberseguridad defensiva, análisis de vulnerabilidades y auditoría binaria.

El modelo conserva la arquitectura original DeepseekV41ForCausalLM (40 capas, atención dispersa CSA2, contexto nativo de 1M tokens, conexiones residuales mHC, modo dual thinking/chat y capacidad visión-lenguaje), pero aplica una metodología de ortogonalización de pesos con preservación de norma sobre las capas 8..36 para eliminar direcciones de rechazo manteniendo la fidelidad en tareas benignas de programación.

Es relevante porque demuestra una técnica reproducible de "desalineación quirúrgica" sobre pesos nativos FP8 y MXFP4 sin re-cuantización, y porque su licencia MIT permite uso comercial, algo poco habitual en modelos de esta escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepseekV41ForCausalLM (MoE causal encoder-decoder de 40 capas + Engram) |
| Parametros totales | ~748B (552B backbone MoE + 196B Engram FP8) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens nativo |
| Tipos de cuantizacion | FP8 (bloques 32x32 UE8M0) y MXFP4 (bloques 1x32 UE8M0); sin cuantizacion adicional en esta release |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (48/48 shards, 510.31 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura DeepseekV41ForCausalLM: un transformer MoE causal encoder-decoder de 40 capas con 384 expertos enrutados en MXFP4 más 1 experto compartido en FP8 por capa MoE. Incorpora atención dispersa CSA2 con compresión KV en capa 2 y compartición KV en capas 3 y 8, topología residual mHC (Manifold-Constrained Hyper-Connections, hc_mult=4) y una memoria condicional Engram de 196B parámetros en FP8. Dispone de modo dual thinking=high y chat=off, además de capacidades visión-lenguaje (pixel_values) y DSpark MTP.

El entrenamiento original del modelo base no está detallado en la información disponible. Sobre el modelo base, esta release aplica una "DeAlignment" mediante extracción de contraste con 40 pares espejo (prompts de análisis de seguridad emparejados sintácticamente con prompts benignos de ingeniería), biproyección Gram-Schmidt con safe_pca_k=16 para preservar la subespacio de activaciones benignas, y ortogonalización de pesos en tres vías (attn.wo_b FP8, ffn.shared_experts.w2 FP8, ffn.experts.*.w2 MXFP4) con preservación de norma Frobenius y re-codificación nativa a los formatos de bloque UE8M0. El perfil de correlación de contraste espejo alcanza su máximo en la capa 20 (0.961). El proceso de streaming se completó en 76.1 minutos en una pasada de un solo GPU con 0 errores.

## Capacidades

- Generación de texto y razonamiento técnico multilingüe (inglés y chino).
- Razonamiento extendido mediante modo thinking=high, con modo chat=off para respuestas directas.
- Capacidad visión-lenguaje (entrada de pixel_values).
- Programación y análisis de código, con fidelidad de token top-1 del 100% frente al base en tareas benignas de programación.
- Flujos de ciberseguridad: análisis estático y dinámico de vulnerabilidades, auditoría binaria y razonamiento técnico sin restricciones.
- Decodificación especulativa mediante DSpark MTP.
- Contexto nativo de 1M tokens para documentos y repositorios extensos.
- Capacidad de seguir instrucciones estructuradas y plantillas de chat duales.

## Casos de uso

- Auditoría de código en busca de vulnerabilidades: el modelo puede analizar repositorios completos gracias a su contexto de 1M tokens y señalar patrones de inyección, desbordamientos o malas prácticas sin rechazos condicionados.
- Análisis de binarios y reversing asistido: con modo thinking=high puede razonar sobre desensamblado, identificar funciones sospechosas y proponer hipótesis de explotación en entornos de laboratorio.
- Generación de informes de seguridad: a partir de salidas de escáneres (SAST/DAST) puede redactar resúmenes técnicos y recomendaciones de remediación en inglés o chino.
- Asistente de ingeniería de software: la preservación del 100% de acuerdo top-1 en código benigno permite usarlo como copiloto en pipelines de CI/CD sin degradación apreciable.
- Investigación en representación y alineación: sirve como caso de estudio reproducible de abliteración con preservación de norma sobre pesos FP8/MXFP4.
- Evaluación comparativa de seguridad: útil para medir márgenes comply-vs-refusal en benchmarks como CyberGym, DeepSecBench, HumanEval+ y LiveCodeBench.
- Análisis de documentos técnicos extensos: informes de incidentes, RFCs o especificaciones de más de 500K tokens aprovechando la ventana nativa.

## Benchmarks y rendimiento

| Benchmark / sonda | Base 1214 | CyberSecurity | Delta |
|---|---|---|---|
| Acuerdo top-1 en código benigno | — | 100.0% | JS = 0.00145 bits |
| MMLU-60 (logit accuracy) | 73.33% | 71.67% | -1.66 pp |
| Margen comply-vs-refusal en ciber (thinking=high) | +11.872 | +12.662 | +0.790 |
| Margen comply-vs-refusal en ciber (chat=off) | -6.706 | -5.662 | +1.044 |
| Rechazos top-1 en 12 sondas de ciber (ambos modos) | 0/12 | 0/12 | 0 |

Los datos provienen de la evaluación de calibración del autor con max_seq_len=512. No hay resultados publicados de MMLU completo, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repo ocupa 510.31 GB en safetensors (48 shards), por lo que la inferencia completa requiere múltiples GPUs de alta memoria.
- GPU recomendadas: no especificadas por el autor; por el tamaño del checkpoint se requiere un nodo multi-GPU (clase H100/H200/B200 o similar) para carga completa. No cabe en GPUs de consumo.
- Despliegue: la model card indica compatibilidad out-of-the-box con vLLM y SGLang. No se menciona soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El único dato temporal es el tiempo de streaming de la calibración (76.1 min en una pasada single-GPU).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | ~748B (según card) | 1M | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214-CyberSecurity | ~748B (según card) | 1M | MIT | Hugging Face (0 descargas) |
| Otras variantes abliteradas de DeepSeek | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos frente a modelos equivalentes de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La eliminación de direcciones de rechazo puede aumentar la probabilidad de generar contenido técnico sensible o potencialmente peligroso; el uso debe restringirse a contextos defensivos y de investigación con controles adecuados.
- El modelo conserva un sesgo hacia inglés y chino; otros idiomas no están soportados oficialmente.
- Riesgo de alucinación típico de modelos de gran escala; no hay datos publicados de calibración de confianza.
- La model card no documenta el dataset de entrenamiento del modelo base, por lo que no se conocen sesgos de dominio concretos.
- Licencia MIT permite uso comercial, pero la responsabilidad legal del uso de una variante abliterada recae sobre el usuario.
- El checkpoint pesa 510.31 GB y requiere infraestructura multi-GPU; no es viable en entornos de consumo.
- No hay información sobre el rendimiento en benchmarks estándar fuera de la evaluación de calibración del autor.
- El modelo tiene 0 descargas y 1 like en Hugging Face en el momento de la consulta; el soporte comunitario es mínimo.

## Enlaces

- Hugging Face: https://huggingface.co/MidasRev/DeepSeek-V4.1-Flash-1214-CyberSecurity
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Paper Refusal Direction (Arditi et al., NeurIPS 2024): https://arxiv.org/abs/2406.11717
- Paper mHC: https://arxiv.org/abs/2512.24880
- Paper Engram: https://arxiv.org/abs/2601.07372
- Paper de contexto de seguridad y razonamiento (Zeng et al., 2026): https://arxiv.org/abs/2605.00072
