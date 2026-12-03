# eaddario/IQ2_K-IQ6_K-Test-Models

## Resumen

Este repositorio no contiene un modelo entrenado, sino un conjunto de artefactos de cuantización experimental publicados por el usuario eaddario. Se trata de ficheros GGUF generados a partir de dos modelos base distintos —IFM/K2-Horizon-7B (denso) y LiquidAI/LFM2.5-8B-A1B (MoE)— usando cinco nuevos tipos de superbloque no lineales denominados JQ2_K, JQ3_K, JQ4_K, JQ5_K y JQ6_K, implementados en un fork de llama.cpp. El objetivo es comparar la calidad de estos formatos frente a los tipos K-quant estándar (Q2_K a Q6_K) y frente a la familia IQ*_K de ik_llama.cpp.

La relevancia es doble: por un lado, demuestra que se puede reducir el error de cuantización manteniendo exactamente el mismo tamaño de fichero en los niveles JQ3_K, JQ4_K y JQ5_K; por otro, documenta con métricas de divergencia (KLD media, KLD al percentil 99, RMS de diferencia de probabilidad y acuerdo top-1) las ganancias obtenidas. Los resultados son especialmente notables en el modelo denso, donde JQ3_K y JQ6_K reducen la KLD media más de un 50 %.

El repositorio tiene un carácter puramente experimental: los ficheros no funcionan con llama.cpp estándar y requieren el fork del autor. El tamaño del repo (440,5 GB) refleja que alberga múltiples variantes de cuantización de ambos modelos base, no un único modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Dos modelos base: transformer denso (K2-Horizon-7B) y transformer MoE (LFM2.5-8B-A1B); el repo contiene cuantizaciones GGUF de ambos |
| Parámetros totales | 8.999.178.240 (dato del safetensors del repo) |
| Parámetros activos | No disponible para LFM2.5-8B-A1B en la información proporcionada |
| Longitud de contexto | No disponible |
| Tipos de cuantización | JQ2_K, JQ3_K, JQ4_K, JQ5_K, JQ6_K (superbloques no lineales de 256 pesos); comparados con Q2_K–Q6_K estándar |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Bits por peso | JQ2_K: 2,3750; JQ3_K: 3,4375; JQ4_K: 4,5000; JQ5_K: 5,5000; JQ6_K: 6,6250 |
| Bytes por 256 pesos | JQ2_K: 76; JQ3_K: 110; JQ4_K: 144; JQ5_K: 176; JQ6_K: 212 |
| Niveles de codebook | JQ2_K: 4; JQ3_K: 8; JQ4_K: 16; JQ5_K: 32; JQ6_K: 64 |
| Dataset de calibración | eaddario/imatrix-calibration |
| Compatibilidad | Solo con el fork de llama.cpp del autor (rama iqX_k-cpu), no con llama.cpp estándar |

## Arquitectura y entrenamiento

No se ha entrenado ningún modelo nuevo: los pesos proceden de IFM/K2-Horizon-7B (denso) y LiquidAI/LFM2.5-8B-A1B (MoE). La contribución técnica es el formato de cuantización. Los cinco tipos JQ*_K son superbloques no lineales de 256 pesos que consumen exactamente la misma carga útil de índices que su equivalente K-quant: JQ3_K, JQ4_K y JQ5_K ocupan los mismos bytes por bloque que Q3_K, Q4_K y Q5_K respectivamente (110, 144 y 176 bytes), mientras que JQ2_K ocupa 76 bytes frente a los 84 de Q2_K y JQ6_K ocupa 212 frente a 210 de Q6_K.

La diferencia clave está en el diseño del codebook: cada tipo usa un número fijo de niveles (4, 8, 16, 32 y 64) sobre los que se distribuyen los pesos de forma no lineal, en lugar de la aproximación lineal de los K-quant. La receta de cuantización, la imatrix y los parámetros se mantienen idénticos entre la variante estándar y la del fork, de modo que la diferencia de calidad es atribuible únicamente al formato. El autor construye sobre la familia IQ*_K de Iwan Kawrakow (ik_llama.cpp), que a su vez sirve de referencia comparativa.

## Capacidades

Las capacidades son las de los modelos base, no las del repositorio de cuantización:

- Generación de texto conversacional en inglés, según el pipeline declarado (text-generation).
- Razonamiento y generación de código heredados de K2-Horizon-7B y LFM2.5-8B-A1B (no detallados en la información disponible).
- Soporte de cuantización con imatrix para preservar la calidad en niveles bajos de bits.
- Evaluación de calidad de cuantización mediante métricas de distribución: KLD media, KLD al 99 %, RMS de Δp y acuerdo top-1.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue vía API.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Evaluación de formatos de cuantización: usar los pares Q*_K/JQ*_K para medir empíricamente la degradación de un modelo bajo distintos presupuestos de bits, con KLD y acuerdo top-1 como métricas objetivas.
- Despliegue de modelos de 7-8B en hardware con VRAM limitada: JQ3_K ofrece 4,81 GiB en K2-Horizon-7B con una KLD media de 0,076 frente a 0,180 de Q3_K, lo que permite servir el modelo en GPUs de 8 GB con pérdida de calidad notablemente menor.
- Investigación en compresión de modelos: el repositorio sirve como referencia reproducible para comparar superbloques lineales y no lineales manteniendo fijos receta, imatrix y tamaño de fichero.
- Selección de cuantización para producción: las tablas de PPL y KLD permiten elegir el nivel (JQ4_K o JQ5_K) que mantiene el error por debajo de un umbral definido antes de desplegar.
- Validación de forks de llama.cpp: probar la rama iqX_k-cpu frente a llama.cpp estándar e ik_llama.cpp en tareas de inferencia reales, no solo en métricas de distribución.
- Benchmarking de modelos MoE cuantizados: LFM2.5-8B-A1B permite estudiar cómo se comportan los superbloques no lineales en arquitecturas con expertos, donde las ganancias de JQ6_K alcanzan el 29,6 % de reducción de KLD media.
- Formación y docencia: material práctico para explicar el impacto del número de niveles de codebook y del presupuesto de bits en la fidelidad de un modelo cuantizado.

## Benchmarks y rendimiento

Los datos publicados son métricas de calidad de cuantización, no benchmarks de tareas (MMLU, HumanEval, GSM8K no aparecen en la información disponible).

K2-Horizon-7B (denso):

| Cambio | Tamaño | KLD media | KLD 99 % | Δp RMS | Acuerdo top-1 |
|---|---|---|---|---|---|
| Q2_K → JQ2_K | −4,9 % | +26,2 % | +14,7 % | +10,6 % | −2,86 pp |
| Q3_K → JQ3_K | igual | −57,6 % | −50,9 % | −34,5 % | +6,74 pp |
| Q4_K → JQ4_K | igual | −22,5 % | −19,9 % | −11,3 % | +0,80 pp |
| Q5_K → JQ5_K | igual | −21,6 % | −15,4 % | −10,8 % | +0,44 pp |
| Q6_K → JQ6_K | +0,7 % | −60,2 % | −52,9 % | −36,3 % | +1,33 pp |

LFM2.5-8B-A1B (MoE):

| Cambio | Tamaño | KLD media | KLD 99 % | Δp RMS | Acuerdo top-1 |
|---|---|---|---|---|---|
| Q2_K → JQ2_K | −8,6 % | +5,0 % | +2,8 % | +2,5 % | −0,74 pp |
| Q3_K → JQ3_K | igual | −22,7 % | −16,6 % | −11,4 % | +3,09 pp |
| Q4_K → JQ4_K | igual | −14,7 % | −15,5 % | −10,0 % | +1,57 pp |
| Q5_K → JQ5_K | igual | −16,3 % | −14,9 % | −9,1 % | +1,27 pp |
| Q6_K → JQ6_K | +0,9 % | −29,6 % | −33,2 % | −15,5 % | +1,80 pp |

Detalle de PPL y KLD absolutas en K2-Horizon-7B:

| Métrica | Q3_K | JQ3_K | Q4_K | JQ4_K | Q5_K | JQ5_K |
|---|---|---|---|---|---|---|
| Tamaño (GiB) | 4,81 | 4,81 | 5,67 | 5,67 | 6,48 | 6,48 |
| PPL Δ% vs F16 | +17,17 % | +6,13 % | +1,62 % | +1,57 % | +0,39 % | +0,49 % |
| KLD media | 0,179783 | 0,076225 | 0,023664 | 0,018340 | 0,007991 | 0,006262 |
| KLD 99 % | 1,228516 | 0,603327 | 0,189978 | 0,152199 | 0,070236 | 0,059408 |
| Δp RMS | 10,888 % | 7,132 % | 3,895 % | 3,456 % | 2,290 % | 2,043 % |
| Acuerdo top-1 | 80,049 % | 86,786 % | 92,714 % | 93,509 % | 95,910 % | 96,351 % |

Detalle de PPL y KLD absolutas en LFM2.5-8B-A1B:

| Métrica | Q3_K | JQ3_K | Q4_K | JQ4_K | Q5_K | JQ5_K |
|---|---|---|---|---|---|---|
| Tamaño (GiB) | 3,55 | 3,55 | 4,56 | 4,56 | 5,52 | 5,52 |
| PPL Δ% vs F16 | +15,45 % | +9,16 % | +2,94 % | +3,14 % | +3,39 % | +0,52 % |
| KLD media | 0,459857 | 0,355572 | 0,179660 | 0,153322 | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada para K2-Horizon-7B: entre 4,81 GiB (JQ3_K) y 6,48 GiB (JQ5_K) de pesos; añadir el espacio de contexto y caché KV.
- VRAM estimada para LFM2.5-8B-A1B: entre 3,55 GiB (JQ3_K) y 5,52 GiB (JQ5_K) de pesos.
- Cabe en GPUs de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 admiten sin problema los niveles JQ3_K a JQ6_K de ambos modelos; una GPU de 8 GB cubre JQ3_K y JQ4_K.
- GPU profesionales: A100, H100 y L40S no son necesarias para estos tamaños, pero permitirían mayor paralelismo y contexto.
- Despliegue: exclusivamente con el fork de llama.cpp del autor (rama iqX_k-cpu). No compatible con llama.cpp estándar, por lo que tampoco con las distribuciones que lo empaquetan (Ollama, LM Studio, TGI) salvo que incorporen el fork.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo / formato | Parámetros | Formato | Tamaño (nivel comparable) | KLD media (K2-Horizon-7B) | Licencia |
|---|---|---|---|---|---|
| JQ3_K (este repo) | ~7B | GGUF no lineal | 4,81 GiB | 0,076225 | Apache 2.0 |
| Q3_K (llama.cpp estándar) | ~7B | GGUF K-quant | 4,81 GiB | 0,179783 | Apache 2.0 |
| IQ3_K (ik_llama.cpp) | ~7B | GGUF IQ | No disponible | No disponible | Apache 2.0 |
| JQ4_K (este repo) | ~7B | GGUF no lineal | 5,67 GiB | 0,018340 | Apache 2.0 |
| Q4_K (llama.cpp estándar) | ~7B | GGUF K-quant | 5,67 GiB | 0,023664 | Apache 2.0 |

La comparación con ik_llama.cpp se menciona en la model card, pero no se aportan cifras concretas de IQ*_K en la información disponible.

## Limitaciones y advertencias

- Los ficheros no funcionan con llama.cpp estándar; requieren el fork del autor (PR #30715 de ggml-org/llama.cpp), lo que limita su uso en producción con tooling convencional.
- JQ2_K empeora la calidad frente a Q2_K en todas las métricas de ambos modelos (KLD media +26,2 % en el denso y +5,0 % en el MoE); no debe usarse como sustituto.
- JQ5_K en K2-Horizon-7B y JQ4_K en LFM2.5-8B-A1B presentan PPL ligeramente peor que su equivalente estándar, aunque la KLD mejora.
- El repositorio es experimental y no documenta sesgos, riesgos de alucinación ni evaluaciones de seguridad de los modelos base.
- Idioma declarado: solo inglés; no hay información sobre cobertura multilingüe.
- No se especifican longitudes de contexto soportadas ni parámetros activos del modelo MoE.
- La licencia Apache 2.0 permite uso comercial, pero el estado experimental del formato y la dependencia de un fork no mantenido por el proyecto principal suponen un riesgo de soporte.
- El tamaño del repo (440,5 GB) implica que descargar el conjunto completo no es práctico; conviene bajar solo los ficheros GGUF necesarios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/eaddario/IQ2_K-IQ6_K-Test-Models
- Modelo base denso: https://huggingface.co/IFM/K2-Horizon-7B
- Modelo base MoE: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Dataset de calibración: https://huggingface.co/datasets/eaddario/imatrix-calibration
- Fork de llama.cpp del autor: https://github.com/EAddario/llama.cpp/tree/iqX_k-cpu
- Pull request de referencia: https://github.com/ggml-org/llama.cpp/pull/30715
- llama.cpp: https://github.com/ggml-org/llama.cpp
- ik_llama.cpp: https://github.com/ikawrakow/ik_llama.cpp
