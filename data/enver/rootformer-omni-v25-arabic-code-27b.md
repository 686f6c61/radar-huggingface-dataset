# enver/rootformer-omni-v25-arabic-code-27b

## Resumen

Rootformer-Omni v25.3 es un modelo de lenguaje de 27 781 millones de parámetros publicado por el usuario enver en Hugging Face. Se presenta como un modelo bilingüe árabe-inglés con capacidades de código, construido mediante la fusión ortogonal de tres componentes: el modelo base Qwen/Qwen3.8-27B en BF16 sin pérdida, un LoRA de traducción árabe clásico y árabe estándar moderno hacia inglés (Rootformer Stage 17.12) y un LoRA de código sobre repositorios reales con el agente KhalilSWE (Rootformer-Code v25, Stage 25.2). El resultado es un único checkpoint que pretende conservar simultáneamente competencia en traducción árabe-inglés y en ingeniería de software agéntica.

La innovación declarada por el autor es la fusión ortogonal de los adaptadores LoRA: midió la geometría de las 168 matrices LoRA implicadas y reporta un coseno medio entre las direcciones de actualización del árabe y del código de 0,00152, lo que justifica un merge sin interferencia entre tareas. Además, atenúa el LoRA árabe con un peso de 0,35 para evitar sobreajuste sobre el base BF16 sin ruido de cuantización.

El modelo es relevante para quienes necesitan un único checkpoint que cubra simultáneamente traducción árabe-inglés de alta calidad y resolución de issues en repositorios reales (SWE-bench Verified), con licencia Apache 2.0 y soporte multimodal image-text-to-text según los tags del repositorio. El contexto, la composición exacta del dataset y los detalles de entrenamiento no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.8 (tag qwen3_5/qwen3.8); detalles no disponibles |
| Parametros totales | 27 781 427 952 (27,78 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; GGUF Q4_K_M (15,84 GiB) + mmproj-BF16 (888 MiB) |
| Idiomas soportados | ar, en, code |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B en BF16 y aplica dos LoRA fusionados de forma ortogonal. El primero, Rootformer Stage 17.12, es un LoRA de rango 48 sobre las capas L0..63 orientado a traducción de árabe clásico y árabe estándar moderno a inglés, aplicado con peso 0,35. El segundo, Rootformer-Code v25 (Stage 25.2), es un LoRA de rango 32 sobre las capas L48..63 entrenado para código en repositorios reales con el agente KhalilSWE, aplicado con peso 1,00. El autor reporta que la norma de Frobenius del LoRA árabe es 16,56 veces mayor que la del LoRA de código (1,809 frente a 0,109), lo que motiva el amortiguamiento.

La justificación del merge se basa en la medición de 168 matrices LoRA (96 solo árabe en L0..47, 40 solo código en L48..63 y 32 solapadas en L48..63), con un coseno medio entre actualizaciones de 0,00152 y un máximo de 0,00987. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. El modelo se distribuye con el código fuente del agente KhalilSWE v4.4.0 (29/29 tests unitarios) y soporte declarado para vLLM.

## Capacidades

- Generación de texto conversacional en árabe e inglés.
- Traducción automática árabe-inglés, incluyendo árabe clásico y estándar moderno.
- Generación y edición de código en repositorios reales, con resolución de issues al estilo SWE-bench.
- Razonamiento agéntico multi-paso mediante el agente KhalilSWE (K=1 y Adaptive K=2).
- Soporte multimodal image-text-to-text según los tags del repositorio (pipeline declarado como text-generation).
- Capacidad bilingüe con etiquetas de idioma ar, en y code.
- Compatibilidad con endpoints y despliegue en vLLM.
- No se documenta en la información disponible soporte explícito de tool calling ni modo thinking.

## Casos de uso

- Traducción de documentación técnica y textos árabes a inglés: el modelo integra un LoRA específico de traducción árabe-inglés con resultados reportados en FLORES-200 y NTREX-128, adecuado para pipelines de localización.
- Traducción de árabe clásico: el LoRA Stage 17.12 cubre árabe clásico y gramática clásica, útil para digitalización de textos históricos o religiosos.
- Resolución automática de issues en repositorios: con el agente KhalilSWE v4.4.0 incluido, el modelo puede generar parches sobre repositorios Python reales, con una tasa reportada de 63/100 en SWE-bench Verified 100.
- Asistencia a desarrolladores en entornos bilingües: un único checkpoint permite alternar entre consultas de código y consultas en árabe sin cambiar de modelo.
- Automatización de CI/CD con agentes: el agente puede integrarse en pipelines para generar parches y validarlos, con re-muestreo adaptativo en tareas inciertas.
- Investigación en fusión de modelos: el checkpoint sirve como referencia reproducible de merge ortogonal de LoRA sobre base BF16, con pesos y métricas de geometría publicados.
- Despliegue en hardware de consumo: la variante GGUF Q4_K_M (15,84 GiB) permite ejecución local en GPU de 24 GB o Mac de 32 GB mediante Ollama o llama.cpp.

## Benchmarks y rendimiento

Resultados reportados por el autor en SWE-bench Verified 100 (66 Django + 34 SymPy):

| Sistema y harness | SWE-100 | Unseen-76 | SWE-34 | Expand-66 | Non-empty | Blocked turns |
|---|---|---|---|---|---|---|
| Base Qwen3.8-27B + ReAct (K=1) | 10/100 (10,0 %) | 6/76 | 4/34 | 6/66 | — | — |
| Standalone Stage 25.2 + v3.6 | 49/100 (49,0 %) | 35/76 | 18/34 | 31/66 | — | — |
| Base Qwen3.8-27B + KhalilSWE v3.6 (K=1) | 60/100 (60,0 %) | 47/76 | 20/34 | 40/66 | — | — |
| Omni v25.3 + KhalilSWE v4.1 (K=1) | 62/100 (62,0 %) | 48/76 | 20/34 | 42/66 | 86/100 | 149 |
| Omni v25.3 + KhalilSWE v4.4.0 (K=1) | 59/100 (59,0 %) | 44/76 | 20/34 | 39/66 | 88/100 | 98 |
| Omni v25.3 + KhalilSWE v4.4.0 (Adaptive K=2) | 63/100 (63,0 %) | 48/76 (63,2 %) | 21/34 (61,8 %) | 42/66 (63,6 %) | 95/100 | 66 |

Resultados de traducción árabe-inglés reportados (parciales en la información disponible):

| Modelo | Precisión base | FLORES-200 BLEU / chrF++ | NTREX-128 BLEU / chrF++ | Classical-200 BLEU / chrF++ |
|---|---|---|---|---|
| Stage 25.2 (w_ar=0,00) | BF16 sin pérdida | 38,56 / 62,85 | — | 23,57 / 50,90 |
| Standalone v17.12 | base de 4 bits | 39,56 / 63,45 | 33,80 / 59,59 | — |

Los resultados de Omni v25.3 en FLORES-200, NTREX-128 y Classical-200 no están completos en la información disponible. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: BF16 requiere aproximadamente 55,6 GB de pesos (tamaño del repo); GGUF Q4_K_M ocupa 15,84 GiB más 888 MiB del proyector multimodal.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- GPU de consumo: la variante Q4_K_M permite ejecución en GPU de 24 GB (RTX 3090, RTX 4090) y en Mac de 32 GB.
- Opciones de despliegue: vLLM (soporte declarado), llama.cpp, Ollama y LM Studio mediante GGUF; transformers para BF16.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rootformer-Omni v25.3 | 27,78 B | no disponible | 63/100 (Adaptive K=2) | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen3.8-27B (base) | 27 B (aprox.) | no disponible | 10/100 (ReAct K=1) | no disponible | Hugging Face |
| Rootformer-Code v25 (Stage 25.2) | 27 B (aprox.) | no disponible | 49/100 | Apache 2.0 | Hugging Face, GGUF |

La comparación con alternativas de código abierto de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo publicado por un autor individual (enver) sin proceso de revisión por pares documentado; los benchmarks son autoinformados y no verificados de forma independiente.
- Los resultados de SWE-bench Verified 100 se basan en un subconjunto de 100 tareas (66 Django, 34 SymPy), no en el conjunto completo de 500 tareas.
- El autor reconoce que la ventaja de +1/100 sobre v4.1 y +3/100 sobre Base + v3.6 está estadísticamente empatada en tasa de resolución.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad.
- Cobertura limitada a árabe, inglés y código; el rendimiento en otros idiomas no está documentado.
- La longitud de contexto no está especificada, lo que dificulta planificar casos de uso con entradas largas.
- El merge ortogonal se justifica con métricas de geometría de pesos, pero no se aportan evaluaciones independientes de interferencia entre tareas.
- La variante GGUF Q4_K_M introduce cuantización de 4 bits, en contraste con el BF16 sin pérdida que el autor promociona; el rendimiento puede degradarse respecto al checkpoint original.
- Licencia Apache 2.0 permite uso comercial, pero la procedencia de los datos de entrenamiento de los LoRA no está documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enver/rootformer-omni-v25-arabic-code-27b
- GGUF oficial: https://huggingface.co/enver/rootformer-omni-v25-arabic-code-27b-GGUF
- Código del agente KhalilSWE: https://huggingface.co/enver/rootformer-omni-v25-arabic-code-27b/tree/main/khalil_swe
- Repositorio GitHub: https://github.com/ihyatafsir/rootformer-code-v25
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Standalone de código Stage 25.2: https://huggingface.co/enver/rootformer-code-v25-khalilswe-27b
- GGUF del standalone de código: https://huggingface.co/enver/rootformer-code-v25-khalilswe-27b-GGUF
- Traductor árabe clásico v17.12: https://huggingface.co/enver/rootformer-v17.12-muhaqqiq-musaddiq
- Demo interactiva: https://huggingface.co/spaces/enver/rootformer-code-v25-showcase
