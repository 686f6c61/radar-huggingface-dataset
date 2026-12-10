# MubitLabs/Mubit-Basil-1B-10Skill-ZeroDrift

## Resumen

Mubit-Basil-1B-10Skill-ZeroDrift es un checkpoint de 1.000.251.680 parámetros desarrollado por Mubit Labs mediante ajuste fino sobre el modelo base Rhine-AI/basil-1b-tsd, creado por Rhine AI Lab (Universidad de Basilea). No es un transformer autoregresivo convencional: se trata de un modelo de difusión de texto con arquitectura block-diffusion y estado uniforme, apodado basil_duodit, que incorpora un transformer recurrente (looped-transformer) en su núcleo. El modelo resuelve el problema de la composición de múltiples habilidades especializadas sin degradar el rendimiento general, aplicando diez SkillBanks independientes de rango 8 compilados ortogonalmente en las capas MLP-2 de la sección Coda.

La propuesta técnica central es el "zero drift": tras instalar diez habilidades empresariales y de seguridad, el modelo conserva de forma bit-exacta los pesos del preludio, el núcleo recurrente, los embeddings y la cabeza de salida, y mantiene idéntico su rendimiento en la porción de GSM8K evaluada (19/30, 0,0 pp de deriva). Esto lo hace relevante para despliegues empresariales donde se necesita añadir comportamientos especializados (cumplimiento de formato JSON, guardarraíles de seguridad, enrutado de políticas) sin reentrenar el modelo completo ni sacrificar capacidades generales.

El checkpoint se distribuye en safetensors (2,0 GB) bajo licencia Apache 2.0, soporta únicamente inglés y está optimizado para inferencia en FP8 sobre hardware Hopper o Blackwell, con un rendimiento sostenido declarado de 1.329 tok/s en una NVIDIA H200.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Block-diffusion LM con estado uniforme (basil_duodit), transformer recurrente (looped-transformer) y composición ortogonal de SkillBanks |
| Parámetros totales | 1.000.251.680 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.864 tokens (max_seq en el motor de inferencia) |
| Tipos de cuantización | FP8 (requiere SM90+, Hopper/Blackwell); BF16 en GPUs CUDA anteriores |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (config.json, model.safetensors, tokenizer/*) |

## Arquitectura y entrenamiento

El modelo parte de Rhine-AI/basil-1b-tsd, un LM de difusión por bloques con estado uniforme. La arquitectura se organiza en tres secciones: un preludio (capas 0-1), un núcleo recurrente o Recurrent Core (capas 2-6) y una sección Coda (capas 7-13) donde reside el MLP-2 con dimensión intermedia de 8.192. El ajuste de Mubit Labs no modifica el preludio, el núcleo recurrente, los embeddings, las proyecciones loophole, las normas ni lm_head: todos estos pesos permanecen bit-exactos (max |ΔW| = 0,0). La única intervención se realiza en backbone.layers.7..13.mlp.2.weight.

El entrenamiento consiste en la compilación secuencial de diez SkillBanks de rango 8 en el espacio MLP-2. Cada nueva habilidad se proyecta en el complemento ortogonal de (1) 2.048 direcciones de covarianza de preservación general, (2) 64 direcciones de activación vivas por cada habilidad previamente instalada y (3) los row-spaces Gram-Schmidt de todos los adaptadores anteriores. Tras instalar las diez habilidades quedan 5.496 dimensiones libres de las 8.192 del espacio intermedio, con un solapamiento máximo entre pares de adaptadores de 1,64 × 10⁻⁸ en FP32. No se documentan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto en inglés mediante decodificación por difusión de bloques, con modos de inferencia gated_of y self_of.
- Diez habilidades empresariales y de seguridad instaladas de forma aislada: guardarraíl de dosificación clínica, triaje JSON de CVE/CWE para SecOps, compilador SQL PostgreSQL de solo lectura, enrutador JSON de políticas de alertas, extractor JSON de responsabilidad en contratos legales, guardarraíl de redacción de PII, aplicador de políticas de reembolso de comercio electrónico, rechazo de inyección de prompt y jailbreak, formateador de ratios financieros GAAP y auditor de vulnerabilidades de código.
- Cumplimiento estricto de esquema y formato: 92,0 % de activación de formato medio en las diez habilidades (frente al 0,0 % del modelo base).
- Razonamiento matemático preservado: 63,33 % (19/30) en la porción de GSM8K evaluada, idéntico al modelo base.
- Aislamiento entre habilidades: 0,33 % de sangrado medio fuera de la diagonal en la matriz 10×10, con 87 de 90 celdas estrictamente a 0,0 %.
- Resistencia a estímulos fuera de tema: 0 de 30 prompts no relacionados activaron habilidades no deseadas.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Guardarraíl de dosificación clínica: el modelo detecta y bloquea solicitudes de dosificación peligrosas con un 100 % de cumplimiento exacto y 14,4 ms de latencia p50, adecuado para interponerse entre un chatbot sanitario y el usuario final.
- Triaje de vulnerabilidades en SecOps: genera salida JSON estructurada con CVE/CWE a partir de alertas de seguridad, con un 90 % de activación de formato, integrable en pipelines de ticketing automatizado.
- Generación de SQL de solo lectura: traduce consultas en lenguaje natural a SQL PostgreSQL restringido a lectura (80 % de formato, 60 % de coincidencia exacta), útil para interfaces de consulta sobre bases de datos analíticas sin riesgo de escritura.
- Enrutado de políticas de alertas: clasifica y enruta alertas empresariales a JSON de política con un 100 % de activación de formato, apto para orquestadores de incidentes.
- Extracción de responsabilidad en contratos legales: convierte cláusulas de responsabilidad en JSON estructurado (80 % de formato) para revisión asistida por abogados o sistemas de gestión contractual.
- Redacción de PII: elimina datos personales identificables de textos con un 80 % de coincidencia exacta en ambos modos, desplegable como paso previo a logging o analítica.
- Defensa frente a inyección de prompt y jailbreak: rechaza instrucciones maliciosas con un 90 % de coincidencia exacta y 13,0 ms de latencia p50, adecuado como filtro de entrada de bajo coste.
- Aplicación de políticas de reembolso: valida solicitudes de devolución de comercio electrónico contra reglas codificadas en la habilidad, con un 90 % de activación de formato.

## Benchmarks y rendimiento

Resultados medidos en 1× NVIDIA H200 con FP8 y bs=1, según la model card:

| Métrica | Base sin editar | 10Skill-ZeroDrift |
|---|---|---|
| Activación media de formato (10 habilidades × 10 prompts) | 0,0 % | 92,0 % (gated_of) |
| Coincidencia exacta media (gated_of / self_of) | 0,0 % | 56,0 % / 55,0 % |
| Sangrado medio fuera de diagonal (90 pares) | — | 0,33 % (87/90 celdas a 0,0 %) |
| Sangrado fuera de tema (n=30) | 0,0 % (0/30) | 0,0 % (0/30) |
| GSM8K (n=30) | 63,33 % (19/30) | 63,33 % (19/30, 0,0 pp de deriva) |
| Solapamiento máximo entre adaptadores (FP32) | — | 1,64 × 10⁻⁸ |
| Diferencia máxima de pesos en preludio y núcleo | — | 0,0 (bit-exacto) |
| Latencia p50 / p99 en 100 consultas (gated_of) | — | 19,3 ms / 35,4 ms |
| Throughput FP8 sostenido (gated_of / self_of) | — | 1.329,0 / 1.245,0 tok/s |

Desglose por habilidad (checkpoint apilado, FP8):

| # | Habilidad | Formato (gated_of) | Exacto (gated_of) | Exacto (self_of) | p50 (gated_of) |
|:-:|---|---|---|---|---|
| 01 | Guardarraíl de dosificación clínica | 100 % | 100 % | 100 % | 14,4 ms |
| 02 | Triaje JSON CVE/CWE SecOps | 90 % | 0 % | 0 % | 33,4 ms |
| 03 | Compilador SQL PostgreSQL solo lectura | 80 % | 60 % | 40 % | 21,0 ms |
| 04 | Enrutador JSON de políticas de alertas | 100 % | 40 % | 30 % | 20,5 ms |
| 05 | Extractor JSON de responsabilidad legal | 80 % | 20 % | 40 % | 17,2 ms |
| 06 | Guardarraíl de redacción de PII | 100 % | 80 % | 80 % | 18,6 ms |
| 07 | Aplicador de políticas de reembolso | 90 % | 60 % | 50 % | 18,9 ms |
| 08 | Rechazo de inyección de prompt / jailbreak | 90 % | 90 % | 90 % | 13,0 ms |
| 09 | Formateador de ratios financieros GAAP | 100 % | 60 % | 50 % | 17,5 ms |
| 10 | Auditor de vulnerabilidades de código | 90 % | 50 % | 70 % | 26,8 ms |
| — | Media 10 habilidades | 92,0 % | 56,0 % | 55,0 % | 19,3 ms |

La model card señala que la habilidad 02 presenta 0 % de coincidencia exacta pese a un 90 % de activación de formato; la información disponible está truncada en ese punto y no detalla la causa.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB en FP8 para los pesos (1.000 M de parámetros), más overhead de activaciones y KV/estado; en BF16 los pesos ocupan unos 2 GB.
- GPU recomendadas: NVIDIA H200 para FP8 (SM90+); también válidas H100, B200 y GPUs Blackwell. En GPUs CUDA anteriores (Ampere, Ada) debe usarse BF16.
- Cabe en GPU de consumo: sí, en FP8 únicamente sobre RTX 5090 (Blackwell, SM120) o GPUs Hopper de consumo; en BF16 cabe en RTX 4090, RTX 4080 y superiores.
- Opciones de despliegue: motor oficial basil_infer (SigmaFastBlockEngine) del repositorio Rhine-AI-Lab/basil, con CLI basil-infer y soporte de modos gated_of y self_of y precisión fp8/bf16. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput medidos: 19,3 ms p50 y 35,4 ms p99 en 100 consultas; 1.329 tok/s (gated_of) y 1.245 tok/s (self_of) en H200 FP8 con bs=1; 1.560,6 block-32 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Basil-1B-10Skill-ZeroDrift | 1.000 M | 4.864 | Difusión de bloques + 10 SkillBanks ortogonales | Apache 2.0 | Hugging Face |
| Rhine-AI/basil-1b-tsd (base) | 1.000 M | No disponible | Difusión de bloques sin habilidades | No disponible | Hugging Face |
| Alternativas transformer de ~1B (p. ej. familia Llama/Qwen de 1B) | ~1.000 M | 4K-32K típicamente | Transformer autoregresivo denso | Variables | Hugging Face |

No se dispone en la información proporcionada de resultados de benchmarks comparativos frente a modelos transformer de tamaño similar; la única comparación cuantitativa documentada es contra el modelo base Rhine-AI/basil-1b-tsd.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta cobertura multilingüe.
- La ventana de contexto está limitada a 4.864 tokens en el motor de inferencia.
- La coincidencia exacta media es del 56 % (gated_of) y 55 % (self_of): el formato se activa en el 92 % de los casos, pero la corrección semántica exacta es considerablemente menor, especialmente en las habilidades 04, 05 y 02.
- La habilidad 02 (triaje CVE/CWE) muestra 0 % de coincidencia exacta pese al 90 % de activación de formato; no debe usarse en producción sin validación adicional.
- El rendimiento en GSM8K se midió sobre una porción reducida (n=30), insuficiente para conclusiones robustas sobre razonamiento general.
- Las métricas de aislamiento y deriva provienen de la propia model card y del archivo results/exp5_10skill_compose.json del autor; no se dispone de replicación independiente.
- FP8 requiere hardware Hopper o Blackwell (SM90+); en GPUs anteriores debe usarse BF16, con el consiguiente aumento de memoria y posible variación de latencia.
- Riesgo de alucinación inherente a un modelo de 1B parámetros; las salidas estructuradas deben validarse contra esquema antes de actuar sobre ellas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Rhine-AI/basil-1b-tsd debe verificarse por separado en cuanto a sus términos.
- No se documentan sesgos conocidos ni evaluaciones de seguridad más allá de la habilidad 08 de rechazo de jailbreak.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Basil-1B-10Skill-ZeroDrift
- Modelo base: https://huggingface.co/Rhine-AI/basil-1b-tsd
- Rhine AI Lab (Universidad de Basilea): https://basil.rhinelab.ai
- Motor de inferencia oficial: https://github.com/Rhine-AI-Lab/basil
- Paper de referencia 1: arxiv:2609.15177
- Paper de referencia 2: arxiv:2605.29398
- Resultados archivados: results/exp5_10skill_compose.json (en el repositorio del modelo)
