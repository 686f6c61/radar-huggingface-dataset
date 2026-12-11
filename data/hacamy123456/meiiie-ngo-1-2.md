# hacamy123456/Meiiie-Ngo-1.2

## Resumen

Meiiie Ngo 1.2 es un modelo de lenguaje denso de tipo decoder-only con 991.053.824 parámetros (etiquetado internamente como `Meiiie-1B v4 · CISPO v2b`), desarrollado por Neko Core. Se trata de un entrenamiento realizado íntegramente desde inicialización aleatoria sobre 25.010 millones de tokens de texto en vietnamita, sin partir de ningún checkpoint preentrenado extranjero ni de logits de profesor externo. El objetivo declarado es capturar prosa literaria, modismos, matices culturales y diálogo natural en vietnamita auténtico.

La arquitectura combina 20 capas con anchura 2.048 y FFN de 5.632 (SwiGLU), atención GQA con proporción 16/4 y `head_dim` de 128, QK-Norm, RoPE con theta 100k, y una longitud de contexto de 4.096 tokens (preentrenada a 2K y adaptada a 4K). Incorpora mecanismos de memoria léxica (Engram-65.536 con hash de bigramas O(1)), SmearGate, Canon-4, Block AttnRes (4) y Value Residual. El tokenizador propietario `VN-BPE-32768-v2` alcanza 5,15 bytes/token en vietnamita.

El modelo es relevante por su enfoque de eficiencia ("Frugal SOTA") y por publicar resultados comparativos frente a modelos notablemente mayores, además de documentar explícitamente sus debilidades con intervalos de confianza. Se distribuye bajo licencia Apache 2.0 en formato PyTorch BF16 (2,12 GB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (GQA 16/4, head_dim=128, QK-Norm, RoPE theta=100k, SwiGLU) |
| Parámetros totales | 991.053.824 (991,05M) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (2K en preentrenamiento, adaptado a 4K) |
| Tipos de cuantización | No disponible (checkpoint publicado en BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`meiiie_ngo_1_2_bf16.pt`, BF16, 2,12 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 20 capas y anchura 2.048, con FFN de 5.632 y activación SwiGLU. La atención usa GQA con 16 cabezas de consulta y 4 de clave/valor, `head_dim` de 128, QK-Norm y RoPE con theta=100k. Sobre el bloque residual se aplican varios mecanismos: SmearGate, Canon-4, Block AttnRes con 4 bloques y Value Residual. Además incorpora Engram-65.536 (dimensión 128), una memoria léxica basada en hash de bigramas con coste O(1) que actúa como componente de memoria superficial.

El preentrenamiento se realizó desde cero sobre 25.010 millones de tokens (95.367 pasos) empleando Elastic MuLoCo y el optimizador NorMuon. El pipeline de post-entrenamiento encadena adaptación a 4K, tres fases de SFT (v11, v12, v13b), SimPO v6 y CISPO RLVR v2b. El tokenizador `VN-BPE-32768-v2`, con vocabulario de 32.768 entradas, logra una densidad de 5,15 bytes/token (194,2 tokens por KB) en vietnamita, un 14,5% más eficiente que Sailor2-1B y SeaLLMs-v3-1.5B (4,50 B/tok), lo que reduce la longitud de secuencia y el coste de inferencia.

## Capacidades

- Generación de texto en vietnamita con énfasis en prosa literaria, ritmo narrativo y matices culturales.
- Producción de diálogo natural multi-turno en vietnamita.
- Comprensión y uso de modismos vietnamitas (evaluado en el conjunto VIVID con N=200).
- Razonamiento de conocimiento histórico en vietnamita (evaluado mediante BPB sobre corpus de historia).
- Decodificación de longitud completa sin topes artificiales de tokens, con filtrado `min_p`, penalización de repetición con ventana deslizante y Smooth Early-EOS Taper.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al vietnamita según los tags y la model card.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Generación de contenido editorial en vietnamita: el modelo puede redactar artículos, crónicas y prosa literaria con cadencia natural, aprovechando su entrenamiento específico en prosa y su densidad de tokenizador que reduce coste por carácter generado.
- Chatbot de atención al cliente en vietnamita: adecuado para conversaciones multi-turno de hasta 4.096 tokens de contexto, con decodificación de longitud completa que evita respuestas truncadas.
- Asistente de escritura creativa: útil para autores que necesiten variaciones estilísticas, modismos y diálogo natural, dado su rendimiento en la métrica VN Literary Soul (83,3%).
- Generación de material didáctico sobre historia y cultura vietnamitas: su buen BPB en corpus histórico (0,426) sugiere utilidad para resúmenes y explicaciones de contenido histórico.
- Prototipado e investigación en PLN de bajo recurso: al ser un modelo from-scratch de ~1B con licencia Apache 2.0 y checkpoint BF16 de 2,12 GB, es viable para experimentación académica en una sola GPU.
- Despliegue en entornos con presupuesto limitado: su tamaño (991M) y su tokenizador eficiente permiten servir inferencia en GPUs de gama media-alta con cuantización, reduciendo coste por petición frente a modelos mayores.
- Fine-tuning específico de dominio en vietnamita: al partir de una base puramente vietnamita, sirve como punto de partida para adaptaciones a sectores como legal, sanitario o medios.

## Benchmarks y rendimiento

Evaluación en BF16 sobre 1× RTX PRO 6000 Blackwell (96 GB), con corpus held-out y graders deterministas. BPB = bits por byte (menor es mejor).

| Modelo | Params / origen | Prosa BPB | Noticias BPB | Global BPB | Historia BPB | Densidad B/tok | VN Literary Soul | VIVID modismos (N=200) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Meiiie Ngo 1.2 | 0,99B · 25B from scratch | 0,704 | 0,702 | 0,718 | 0,426 | 5,15 | 83,3% (5/6) | 33,0% ± 3,3% |
| Meiiie-350M v3 | 0,35B · 5,5B from scratch | 0,931 | 0,744 | 0,758 | 0,460 | 5,15 | 50,0% (3/6) | 27,5% ± 3,2% |
| PhoGPT-4B-Chat | 3,69B · 100B+ from scratch | 0,782 | 0,569 | 0,592 | 0,481 | 5,15 | 83,3% (5/6) | 32,5% ± 3,3% |
| Sailor2-1B-Chat | 0,99B · 500B+ CPT | 0,976 | 0,670 | 0,706 | 0,524 | 4,50 | 50,0% (3/6) | 31,0% ± 3,3% |
| SeaLLMs-v3-1.5B | 1,54B · CPT multilingüe | 1,205 | 0,784 | 0,803 | 0,667 | 4,50 | — | — |

Resultados adicionales citados en la model card:

| Benchmark | Meiiie Ngo 1.2 | Comparación |
|---|---:|---|
| VMLU (MCQA académico) | 23,9% | — |
| Global-MMLU-vi | 23,7% | — |
| Noticias vietnamitas no vistas (BPB) | 0,702 | Qwen3.5-4B: 0,729 |
| Wiki + noticias combinado (BPB) | 0,718 | Qwen3.5-4B: 0,717 |
| VN Literary Soul | 83,3% | Qwen3.5-4B: 50,0% |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2 GB para pesos más caché KV para 4.096 tokens; el checkpoint publicado ocupa 2,12 GB.
- VRAM estimada en FP16: similar al BF16 (en torno a 2 GB de pesos).
- Con cuantización a 8 bits: aproximadamente 1 GB de pesos; a 4 bits: en torno a 0,5-0,7 GB (estimación teórica, no se publican variantes cuantizadas).
- GPU recomendadas: A100 80 GB (configuración de despliegue en vivo documentada), RTX PRO 6000 Blackwell (usada para evaluación), H100, L40S.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB, dado el reducido tamaño de pesos.
- Opciones de despliegue: el checkpoint es PyTorch (`.pt`), por lo que requiere un wrapper de carga personalizado; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la model card menciona despliegue en vivo con caché KV de 4.096 tokens, `min_p` y penalización de repetición, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Origen de entrenamiento | Licencia | Enfoque |
|---|---:|---:|---|---|---|
| Meiiie Ngo 1.2 | 991M | 4.096 | 25B tokens from scratch (vi) | Apache 2.0 | Vietnamita puro |
| Sailor2-1B-Chat | ~1B | No disponible | 500B+ tokens CPT | No disponible | Multilingüe SEA |
| SeaLLMs-v3-1.5B | 1,54B | No disponible | CPT multilingüe | No disponible | Multilingüe SEA |
| PhoGPT-4B-Chat | 3,69B | No disponible | 100B+ tokens from scratch (vi) | No disponible | Vietnamita |

Meiiie Ngo 1.2 supera a Sailor2-1B-Chat y SeaLLMs-v3-1.5B en BPB de prosa, noticias y global, con menor o igual número de parámetros. Frente a PhoGPT-4B-Chat (3,7× mayor), obtiene mejor BPB en prosa e historia, pero peor en noticias (0,702 vs 0,569) y global (0,718 vs 0,592). En benchmarks académicos (VMLU 23,9%, Global-MMLU-vi 23,7%) sus resultados son bajos en términos absolutos.

## Limitaciones y advertencias

- Rendimiento bajo en benchmarks académicos de opción múltiple (VMLU 23,9%, Global-MMLU-vi 23,7%), lo que indica debilidad en conocimiento factual y razonamiento tipo examen.
- Sesgos de prior en tareas zero-shot de sentimiento e inferencia de lenguaje natural (UIT-VSFC, XNLI-vi) reconocidos por los autores.
- Modos de fallo documentados en el binding de roles deícticos en vietnamita, que motivan la próxima generación (Neko-TriGauge + Zero-Init ISE).
- Riesgo de alucinación: no se documentan mitigaciones específicas más allá del pipeline SFT/SimPO/CISPO.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Modelo monolingüe en vietnamita; no apto para producción en castellano u otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni auditorías de seguridad.
- Formato de pesos no estándar (`.pt` de PyTorch) sin integraciones publicadas con servidores de inferencia populares, lo que complica el despliegue en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; proyecto de un autor individual, sin validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hacamy123456/Meiiie-Ngo-1.2
- Repositorio GitHub: https://github.com/meiiie/Meiiie-LLM
- Demo en vivo: https://meiiie.holilihu.online
- Informe técnico (PDF): `meiiie_ngo_1_2_technical_report_vi.pdf` (referenciado en la model card)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
