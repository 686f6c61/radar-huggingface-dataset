# junikimm717/Qwen4-35B-A3B-Uncensored-AD-IQ2_XS-MTP-GGUF

## Resumen

Este repositorio no contiene un modelo completo, sino un conjunto de cabezales de borrador («draft heads») de predicción multi-token (MTP) en formato GGUF `Q8_0`, diseñados para decodificación especulativa en `llama.cpp` sobre el modelo cuantizado a 2 bits `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF`. El autor, junikimm717, destila estos cabezales (bloque `blk.40`) para alinearlos con la distribución de salida del modelo objetivo de 2 bits, en lugar de con el modelo original en BF16, con el que los cabezales MTP estándar de Unsloth presentan cerca de un 20 % de desajuste en top-1.

La versión recomendada, `mtp-Qwen4-35B-A3B-AD-IQ2_XS-Q8_0-v3-ko.gguf`, se entrenó con destilación tipo EAGLE-3 desenrollada a K=4 sobre rollouts on-policy del propio modelo de 2 bits, con pérdida CE sobre el vocabulario completo y JSD, replicando el muestreo (`top_k=20`, `top_p=0.95`). El foco de la V3 es coreano y traducción multilingüe (EN↔KO, ES↔KO, ES→EN), sin degradar inglés ni código.

La relevancia práctica es acotada pero concreta: permite aplicar decodificación especulativa real a un MoE de 35B totales y 3B activos ya cuantizado a 2 bits, con ganancias medidas de hasta +15,7 puntos porcentuales de aceptación en coreano y +10,2 % de velocidad de decodificación en 18 casos de traducción sobre L40S. El repositorio, de 4,0 GB, incluye también informes de evaluación en JSON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo completo: cabezales de borrador MTP (predicción multi-token) estilo EAGLE-3, bloque `blk.40`, para decodificación especulativa en `llama.cpp`. El modelo objetivo es Qwen4-35B-A3B, un MoE (mixture of experts) con 35B parámetros totales y 3B activos, según el nombre del repositorio |
| Parametros totales | No disponible (el recuento del repositorio corresponde al cabezal MTP, no al modelo objetivo: 2 cabezales de 1,91 GiB cada uno en Q8_0) |
| Parametros activos | No disponible (el modelo objetivo indica 3B activos en su denominación A3B) |
| Longitud de contexto | No disponible en la información proporcionada; los benchmarks usan contextos de hasta 4096 tokens (`-c 4096`) |
| Tipos de cuantizacion | Cabezales MTP en `Q8_0` (GGUF). El modelo objetivo base está cuantizado en 2 bits con el esquema `AD-IQ2_XS` |
| Idiomas soportados | Inglés, coreano, español y multilingüe (etiquetas: `en`, `ko`, `es`, `multilingual`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`q8_0` para los cabezales MTP; compatible con `llama.cpp`) |

## Arquitectura y entrenamiento

Los archivos son cabezales de predicción multi-token que se usan como borradores en decodificación especulativa de tipo EAGLE-3, desenrollados a K=4 pasos. Los cabezales estándar (por ejemplo, `mtp-Qwen4-35B-A3B-Q8_0.gguf` de Unsloth) se entrenaron frente al modelo en BF16 completo, por lo que, al emparejarlos con pesos cuantizados a 2 bits `AD-IQ2_XS`, presentan un desajuste de top-1 cercano al 20 %, mayor aún en coreano y en traducción con razonamiento desactivado. La destilación busca cerrar esa brecha on-policy.

La versión V3-KO parte del punto de control V2 y se entrenó durante 2.600 pasos de optimizador (42,6 millones de token-steps) con DDP sobre 4× NVIDIA L40S, usando una mezcla de 28,0 millones de tokens: 14,0M de rollouts on-policy frescos generados por `AD-IQ2_XS` (coreano con razonamiento activado en código, chat, matemáticas y razonamiento, y con razonamiento desactivado —etiquetas think vacías— en traducción y prosa coreana), 4,6M de tokens ancla off-policy en coreano y paralelos EN↔KO, y 10,0M de tokens de repetición ancla de V2 en inglés, código y razonamiento (en torno al 36 % de la mezcla). La función de pérdida combina entropía cruzada sobre todo el vocabulario e información de Jensen-Shannon, con muestreo casado con `top_k=20` y `top_p=0.95`.

## Capacidades

- Aceleración por decodificación especulativa: los cabezales proponen hasta 4 tokens por paso (`--spec-draft-n-max 4`) que el modelo objetivo verifica, reduciendo la latencia de generación en `llama.cpp`.
- Ajuste específico a pesos de 2 bits: reduce el desajuste de distribución respecto a los cabezales MTP de stock cuando el modelo objetivo es `AD-IQ2_XS`.
- Coreano reforzado: la versión V3-KO mejora la aceptación en generación y traducción coreana respecto a V2 y a los cabezales de referencia.
- Traducción multilingüe en modo sin razonamiento: paradas EN↔KO, EN↔ES y KO↔ES evaluadas en 18 casos.
- Inglés, código y razonamiento: la mezcla de repetición ancla evita regresiones en inglés y código, con mejora marginal en aceptación.
- Compatibilidad con modo razonamiento activado y desactivado (etiquetas think presentes o vacías en los rollouts).
- Integración con el ecosistema `llama.cpp` y modelos GGUF; el repositorio está marcado como compatible con endpoints conversacionales.

## Casos de uso

- Traducción EN↔KO y con español como idioma puente en un servidor `llama.cpp`: usar el cabezal V3-KO con `--reasoning off` reduce el tiempo mediano total de los 18 casos evaluados a 398,9 ms en L40S, frente a 441,8 ms con V2 y 421,3 ms con stock.
- Atención al cliente en coreano con respuestas de baja latencia: la aceptación codiciosa en 40 prompts coreanos y bilingües sube al 80,96 %, lo que da una media de 1,590 tokens aceptados por paso y reduce el número de verificaciones del modelo objetivo.
- Generación de código asistida en inglés: la aceptación en 40 prompts en inglés alcanza el 87,01 % (2,050 tokens aceptados por paso), lo que hace viable la compleción de código interactiva sobre el modelo de 2 bits.
- Despliegue en hardware de consumo: con 24 GB de memoria unificada (Apple M4 Pro), la decodificación en los 18 casos de traducción pasa de 93,1 a 98,3 tok/s con V3-KO.
- Pipelines de traducción documental por lotes en coreano: el caso «Parrafo» sube de 92,8 a 100,5 tok/s en M4 Pro con un tiempo mediano cercano a 710 ms por fragmento.
- Evaluación y ajuste de infraestructura de decodificación especulativa: los informes `eval_report_v3_ko.json` y `eval_report.json` permiten reproducir la comparación entre cabezales stock, V2 y V3-KO con prompts coreanos, ingleses y españoles.
- Servidores de inferencia con endpoints compatibles: el repo está etiquetado como `endpoints_compatible`, de modo que puede emparejarse con el GGUF objetivo para exponer una API conversacional con velocidad de decodificación superior (127,6 tok/s de media en la prueba de servidor en inglés sobre L40S).

## Benchmarks y rendimiento

Validación interna held-out on-policy (selección de 40 prompts, L40S, `n_draft=4`, `p_min=0,6`):

| Conjunto de validación | Metrica | V2 | V3-KO | Variacion |
|---|---|---:|---:|---:|
| Coreano y traduccion (`val_ko`) | Weighted KL | 1,6488 | 1,0437 | -36,7 % |
| Coreano y traduccion (`val_ko`) | Weighted JSD | 0,2405 | 0,1870 | -22,3 % |
| Coreano y traduccion (`val_ko`) | Mean Top-1 (k=1..4) | 56,93 % | 63,89 % | +6,96 pp |
| Coreano y traduccion (`val_ko`) | Aceptacion exacta TVD | 56,11 % | 62,95 % | +6,84 pp |
| Inglés y codigo (`val_en`) | Mean Top-1 (k=1..4) | 71,80 % | 71,88 % | +0,08 pp |
| Inglés y codigo (`val_en`) | Aceptacion exacta TVD | 70,96 % | 71,11 % | +0,15 pp |

Aceptación TVD por paso en `val_ko` (k=1..4): 63,8 / 56,8 / 53,1 / 50,7 % en V2 frente a 69,5 / 63,6 / 60,4 / 58,3 % en V3-KO.

18 casos de traducción sin razonamiento (`temp=0,7`, `top_p=0,8`, L40S):

| Cabezal MTP | Objetivo KO: aceptacion / tok/s | Objetivo EN: aceptacion / tok/s | Objetivo ES: aceptacion / tok/s | Todos los 18 casos: aceptacion / tok/s / mediana total |
|---|---|---|---|---|
| Stock Unsloth | 51,7 % / 103,1 | 74,2 % / 162,0 | 51,1 % / 115,9 | 57,4 % / 120,6 / 421,3 ms |
| V2 destilado | 51,3 % / 101,0 | 82,0 % / 157,3 | 59,9 % / 123,1 | 62,4 % / 121,3 / 441,8 ms |
| V3-KO destilado | 67,0 % / 131,5 | 77,2 % / 153,1 | 58,9 % / 124,2 | 66,5 % / 133,7 / 398,9 ms |

40 prompts on-policy (`n_draft=4`, `p_min=0,6`, L40S):

| Cabezal MTP | KO+bilingue aceptacion codiciosa (media acc/paso) | KO+bilingue aceptacion probabilistica | Inglés aceptacion codiciosa (media acc/paso) | Inglés aceptacion probabilistica (media acc/paso) |
|---|---:|---:|---:|---:|
| Stock Unsloth | 65,35 % (1,368) | 62,08 % | 78,48 % (2,081) | 73,18 % (1,778) |
| V2 destilado | 74,54 % (1,331) | 72,33 % | 86,43 % (1,958) | 81,88 % (1,781) |
| V3-KO destilado | 80,96 % (1,590) | 73,03 % | 87,01 % (2,050) | 81,05 % (1,809) |

Servidor en inglés de extremo a extremo (L40S, modos razonamiento, prosa y escritura, T0 y T1): stock 121,8 tok/s, V2 123,3 tok/s, V3-KO 127,6 tok/s (+4,8 % frente a stock).

Apple M4 Pro 24 GB, `llama.cpp` con `--spec-draft-n-max 4 --spec-draft-p-min 0,5 --spec-draft-sampling probabilistic --temp 0,7 --top-p 0,8`, 2 rondas intercaladas (18 casos EN/KO/ES): en objetivo KO, V2 obtiene 80,6 tok/s (43,5 % de aceptación) y V3-KO 90,0 tok/s (48,9 %); en objetivo EN, 111,9 frente a 120,5 tok/s (65,6 % frente a 71,6 %); en objetivo ES, 95,6 frente a 95,8 tok/s; en total de los 18 casos, 93,1 tok/s (mediana 506,6 ms) frente a 98,3 tok/s (mediana 441 ms según el informe, sección «Parrafo» con 710 ms).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria del repositorio: 4,0 GB, correspondiente a dos cabezales GGUF `Q8_0` de 1,91 GiB cada uno, más los informes JSON. Esta cifra no es el tamaño del modelo objetivo ni permite inferir su VRAM.
- Modelo objetivo: los cabezales acompañan a `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF` en cuantización de 2 bits (`AD-IQ2_XS`); la VRAM total depende de ese modelo, dato no disponible en la información proporcionada.
- GPU de servidor: los benchmarks se realizaron en NVIDIA L40S; el informe menciona DDP sobre 4× L40S durante el entrenamiento.
- GPU de consumo: probado en Apple M4 Pro con 24 GB de memoria unificada, con 90,0 tok/s en coreano y 98,3 tok/s en los 18 casos de traducción.
- Opciones de despliegue: `llama.cpp` con decodificación especulativa (`--spec-draft-n-max`, `--spec-draft-p-min`, `--spec-draft-sampling probabilistic`), contexto probado de 4096 tokens y modo razonamiento desactivable (`--reasoning off`). Se indica compatibilidad con endpoints; no se documentan soportes explícitos de vLLM, Ollama o TGI.
- Latencia y rendimiento medidos: 398,9 ms de mediana total en los 18 casos de traducción (L40S, V3-KO); 127,6 tok/s de media en servidor en inglés (L40S); 98,3 tok/s en M4 Pro 24 GB.

## Comparativa con modelos similares

| Modelo / cabezal | Rol | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `junikimm717/...AD-IQ2_XS-Q8_0-v3-ko` (este repo) | Cabezal MTP destilado para objetivo de 2 bits | Cabezal de 1,91 GiB Q8_0 | Contexto probado 4096 | Aceptación KO+bilingüe 80,96 %; 133,7 tok/s en traducción (L40S) | Apache-2.0 | Hugging Face, GGUF |
| `mtp-Qwen4-35B-A3B-AD-IQ2_XS-Q8_0.gguf` (V2) | Cabezal MTP destilado, foco inglés/código/razonamiento | Cabezal de 1,91 GiB Q8_0 | Contexto probado 4096 | Aceptación KO+bilingüe 74,54 %; 121,3 tok/s en traducción | Apache-2.0 (según etiquetas del repo) | Hugging Face, GGUF |
| `unsloth/Qwen4-35B-A3B-GGUF/MTP/mtp-Qwen4-35B-A3B-Q8_0.gguf` | Cabezal MTP de stock, entrenado contra BF16 | Cabezal Q8_0 | No disponible | Aceptación KO+bilingüe 65,35 %; 120,6 tok/s en traducción | No disponible | Hugging Face, GGUF |
| `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF` | Modelo objetivo cuantizado (2 bits) | 35B totales / 3B activos según denominación; cuantizado a 2 bits | No disponible | No aplica (es el objetivo) | No disponible | Hugging Face, GGUF |

## Limitaciones y advertencias

- Los archivos son solo cabezales de borrador MTP (`blk.40`): no funcionan como modelo independiente y deben emparejarse con la revisión concreta del modelo objetivo (`AD-IQ2_XS`, revisión `49f35b4c`) para la que fueron destilados. Con otro cuantizado o revisión, la ganancia en aceptación no está garantizada.
- El entrenamiento se centró en inglés, coreano y algo de español; no hay datos de evaluación para el resto de idiomas etiquetados como multilingües.
- Las ganancias en coreano son notables, pero en el objetivo español la aceptación de V3-KO (58,9 %) apenas supera a V2 (59,9 %) y queda por encima de stock (51,1 %); no hay mejora consistente registrada en esta dirección.
- En inglés, la aceptación probabilística de V3-KO (81,05 %) es ligeramente inferior a la de V2 (81,88 %), aunque la codiciosa mejora.
- Todos los datos de rendimiento son internos del autor (aceptación especulativa, KL/TVD y tok/s), no benchmarks estándar de capacidad. No hay resultados de MMLU, HumanEval o GSM8K publicados en la información disponible.
- No se detalla el contenido del dataset ni si hubo filtros de seguridad o de contenido dañino; el modelo objetivo se denomina «Uncensored», lo que implica ausencia de alineamiento de rechazo y exige controles propios en producción.
- La licencia Apache-2.0 se aplica a este repositorio; las licencias y restricciones de los modelos base (AtomicChat y Unsloth) no están detalladas en la información proporcionada y conviene verificarlas antes de uso comercial.
- Riesgo de alucinación y sesgos: no hay evaluaciones al respecto en la información disponible.
- El autor es un usuario individual sin verificación institucional; el repositorio tiene 388 descargas y 0 «likes» en el momento de la ficha, lo que limita la evidencia comunitaria de su fiabilidad.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/junikimm717/Qwen4-35B-A3B-Uncensored-AD-IQ2_XS-MTP-GGUF
- Modelo base cuantizado: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Cabezales MTP de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la búsqueda web disponible.
