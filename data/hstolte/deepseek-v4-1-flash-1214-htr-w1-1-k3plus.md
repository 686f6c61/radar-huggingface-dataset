# hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1-K3Plus

## Resumen

DeepSeek-V4.1-Flash-1214-HTR-W1.1-K3Plus es una cuantización de precisión mixta del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario hstolte bajo el formato HTR-W1.1 (generador `rdna24`, cuantización en trellis con Hessiano bilateral `H_out` y `scale_refit` sobre los expertos enrutados del MoE). El objetivo declarado es conservar una calidad casi sin pérdida respecto al profesor oficial en FP8/FP4 manteniendo un peso medio de 3,125 bits por parámetro (bpw) en la parte MoE, lo que permite servir el modelo en configuraciones de memoria unificada y streaming híbrido (por ejemplo, AMD Strix Halo o SGLang multi-GPU).

El modelo es un transformer de mezcla de expertos (MoE) con 40 capas y 384 expertos por capa en la parte enrutada, más un tronco denso, expertos compartidos, cabezal `lm_head`, un cabezal de borrador DSpark para decodificación especulativa y tablas de memoria Engram en las capas L01 y L14. El repositorio ocupa 376,6 GB e incluye esos componentes en distintos formatos y anchos de bit.

Su relevancia radica en que demuestra que una cuantización agresiva y asimétrica (K3/K4 guiada por Fisher) puede reducir el error de divergencia KL frente al profesor en más de un 60 % respecto a las variantes de 1,55 y 1,65 bpw de la misma familia, con una evaluación reproducible sobre 196.608 tokens en seis dominios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 384 expertos enrutados por capa, expertos compartidos, tronco denso, cabezal DSpark draft y tablas Engram) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HTR-W1.1 con bloques K3.00 (`k4=12`) y K4.00 (`k4=16`), K5.00 en tronco denso/cabezal, `lm4` en tablas Engram; normas, routers y escalas en BF16/FP32 |
| Idiomas soportados | no disponibles (la evaluación incluye un dominio multilingüe, sin listado de idiomas) |
| Licencia | MIT |
| Formato de pesos | HTR (`library_name: htr`), con subdirectorios `draft/`, `engram_ssd/` y `unquantized/` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas y 384 expertos enrutados por capa. Esta release no entrena el modelo: cuantiza el checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1214` mediante el formato HTR-W1.1 con generador `rdna24` y cuantización en trellis. La asignación de bits es asimétrica: las proyecciones `w13` (gate y up) de los expertos enrutados usan K3.00 (`k4=12`) de forma uniforme en las 40 capas; las proyecciones `w2` (down_proj) usan K4.00 (`k4=16`) en 15 capas seleccionadas por criterio Fisher (L00, L01, L23, L27 y L29–L39) y K3.00 en las 25 restantes, lo que da un promedio efectivo de 3,1250 bpw en el MoE enrutado. El tronco denso, los expertos compartidos y `lm_head` se cuantizan a K4.00/K5.00 con `H_out` bilateral (`head`, `shared_experts`, `wq_a`, `wkv`, `wo_b` y `engram.wkv` a K5; `wq_b` y `wo_a` a K4).

Se incluye un cabezal de borrador DSpark bajo `draft/` para decodificación especulativa, y las tablas de memoria Engram de las capas L01 y L14 se almacenan en formato `lm4` bajo `engram_ssd/`, pensadas para streaming desde SSD o CPU con unos 95 GiB en disco y cero VRAM. Las normas, routers y escalas se conservan sin cuantizar en BF16/FP32 bajo `unquantized/`. No se documentan en la información disponible los datos de entrenamiento del modelo base, el número de tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en seis dominios evaluados: agéntico, código, factual, razonamiento, documentos largos y multilingüe.
- Razonamiento multi-paso y resolución de problemas, con un dominio de razonamiento evaluado a 2k tokens.
- Generación y comprensión de código, con un dominio de código evaluado a 4k tokens.
- Procesamiento de documentos largos (dominio long-doc evaluado a 8k tokens).
- Capacidades agénticas (dominio agentic evaluado a 4k tokens), compatible con flujos de varios pasos.
- Decodificación especulativa mediante el cabezal DSpark incluido en `draft/`.
- Memoria externa Engram en las capas L01 y L14 con streaming desde SSD/CPU.
- Capacidades multilingües (dominio multilingüe evaluado a 2k tokens; no se detalla la lista de idiomas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Servicio de inferencia de alto rendimiento en AMD Strix Halo o configuraciones de memoria unificada: la cuantización de 3,125 bpw en el MoE y el streaming de las tablas Engram desde SSD permiten cargar el modelo en equipos con memoria unificada limitada sin perder calidad apreciable respecto al profesor.
- Despliegue multi-GPU con SGLang: el formato HTR y el cabezal DSpark están pensados para servir en streaming híbrido y decodificación especulativa, lo que reduce la latencia por token en entornos de producción con varias GPU.
- Asistentes de código en pipelines de CI/CD: el dominio de código obtiene un KL medio de 0,0232 y un Top-1 del 97,47 % frente al profesor, por lo que es adecuado para generación de código y revisión automática con fidelidad casi idéntica al modelo original.
- Procesamiento de documentos largos: el dominio long-doc (evaluado a 8k tokens) mantiene un KL medio de 0,0310 y un Top-1 del 93,37 %, lo que lo hace apto para resumen y extracción sobre documentos extensos.
- Flujos agénticos multi-paso: el dominio agentic obtiene un Top-1 del 85,39 % y un Top-5 del 96,50 %, suficiente para tareas de planificación y ejecución de herramientas donde el margen de error es mayor que en código o razonamiento.
- Evaluación y reproducción de cuantizaciones: el repositorio incluye `kld4_report.json` y el conjunto de evaluación de seis dominios, lo que permite reproducir la comparación entre las variantes de 1,55, 1,65 y 3,125 bpw con el mismo arnés.
- Razonamiento matemático y factual: los dominios de razonamiento y factual alcanzan Top-1 del 97,20 % y 92,06 % respectivamente, adecuados para tareas de respuesta a preguntas y cálculo.

## Benchmarks y rendimiento

Evaluación teacher-forced con divergencia KL en `float64` sobre el vocabulario completo (129.280 tokens) frente al profesor FP8/FP4, sobre 196.608 tokens en seis dominios. Vista estándar (todos los tokens puntuados, 196.540 tokens):

| Dominio | Tokens | KL medio | KL p95 | Top-1 % | Top-5 % | PPL profesor → estudiante |
|---|---:|---:|---:|---:|---:|---:|
| Agentic 4k | 32.760 | 0,2634 | 1,3158 | 85,39 | 96,50 | 8,101 → 7,703 |
| Code 4k | 32.760 | 0,0232 | 0,1011 | 97,47 | 99,89 | 1,359 → 1,369 |
| Factual 2k | 32.752 | 0,0555 | 0,2403 | 92,06 | 99,62 | 3,716 → 3,817 |
| Reasoning 2k | 32.752 | 0,0113 | 0,0357 | 97,20 | 99,93 | 2,133 → 2,133 |
| Long-doc 8k | 32.764 | 0,0310 | 0,1285 | 93,37 | 99,72 | 3,022 → 3,061 |
| Multilingual 2k | 32.752 | 0,0582 | 0,2141 | 89,33 | 99,57 | 10,103 → 10,250 |
| 5 dominios estándar | 163.780 | 0,0358 | 0,1513 | 93,89 | 99,75 | 3,187 → 3,226 |
| 6 dominios global | 196.540 | 0,0738 | 0,2672 | 92,47 | 99,20 | 3,723 → 3,730 |

Vista sin solapamiento (182.043 tokens, excluyendo posiciones cuyo token objetivo cae en un tramo de ≥32 tokens compartido con el paquete de calibración):

| Dominio | Tokens | KL medio | KL p95 | Top-1 % | Top-5 % | PPL profesor → estudiante |
|---|---:|---:|---:|---:|---:|---:|
| Agentic 4k | 22.537 | 0,3070 | 1,5825 | 84,70 | 96,16 | 8,970 → 8,288 |
| Code 4k | 30.117 | 0,0235 | 0,1069 | 97,33 | 99,90 | 1,379 → 1,390 |
| Factual 2k | 32.145 | 0,0557 | 0,2411 | 92,07 | 99,61 | 3,697 → 3,799 |
| Reasoning 2k | 32.651 | 0,0106 | 0,0346 | 97,24 | 99,94 | 2,094 → 2,093 |
| Long-doc 8k | 32.078 | 0,0313 | 0,1307 | 93,31 | 99,72 | 3,030 → 3,068 |
| Multilingual 2k | 32.515 | 0,0581 | 0,2128 | 89,31 | 99,57 | 10,218 → 10,365 |
| 5 dominios estándar | 159.506 | 0,0360 | 0,1523 | 93,81 | 99,75 | 3,229 → 3,269 |
| 6 dominios global | 182.043 | 0,0695 | 0,2348 | 92,68 | 99,30 | 3,664 → 3,668 |

Comparativa dentro de la familia de releases (mismo conjunto de evaluación, profesor y arnés):

| Variante | bpw MoE enrutado | KL 6 dominios (estándar / sin solapamiento) | Top-1 % | Top-5 % |
|---|---:|---:|---:|---:|
| 1,55 bpw (base) | 1,55 | 0,2036 / 0,2055 | 86,02 | 97,33 |
| 1,65 bpw | 1,6450 | 0,1823 / 0,1829 | 86,74 | 97,62 |
| K3Plus 3,125 bpw (este repo) | 3,1250 | 0,0738 / 0,0695 | 92,47 | 99,20 |

## Requisitos de hardware

- Tamaño del repositorio: 376,6 GB en disco, repartidos entre pesos HTR, cabezal `draft/`, tablas `engram_ssd/` (~95 GiB) y componentes sin cuantizar.
- VRAM estimada para inferencia: no disponible de forma explícita; las tablas Engram están diseñadas para residir en SSD/CPU con cero VRAM, y la variante de 1,55 bpw de la familia cabe en 128 GB de memoria unificada, por lo que esta de 3,125 bpw requiere más memoria que ese umbral.
- GPU recomendadas: no disponible; el autor menciona AMD Strix Halo (memoria unificada) y despliegue multi-GPU con SGLang.
- Cabe en GPU de consumo: no disponible; el tamaño del repositorio (376,6 GB) supera la VRAM de cualquier GPU de consumo individual.
- Opciones de despliegue: SGLang (streaming híbrido multi-GPU); el formato HTR con `library_name: htr` no indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles; se menciona decodificación especulativa mediante el cabezal DSpark.

## Comparativa con modelos similares

| Modelo | bpw MoE enrutado | KL 6 dominios (estándar) | Top-1 % | Top-5 % | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| DeepSeek-V4.1-Flash-1214-HTR-1.55BPW | 1,55 | 0,2036 | 86,02 | 97,33 | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214-HTR-1.65BPW | 1,6450 | 0,1823 | 86,74 | 97,62 | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214-HTR-3.125BPW (este repo) | 3,1250 | 0,0738 | 92,47 | 99,20 | MIT | Hugging Face |

No se dispone de datos de comparación con cuantizaciones de otros autores ni con el modelo base sin cuantizar en la información proporcionada.

## Limitaciones y advertencias

- El dominio agentic presenta el peor rendimiento relativo: KL medio de 0,2634 (estándar) y 0,3070 (sin solapamiento), con Top-1 del 85,39 % y 84,70 %, muy por debajo del resto de dominios; es el punto más débil de la cuantización.
- El dominio multilingüe muestra un Top-1 del 89,33 % y una perplejidad del profesor de 10,103, lo que indica mayor incertidumbre y posible degradación en idiomas distintos del inglés; no se detalla la lista de idiomas soportados.
- La evaluación es teacher-forced sobre tokens fijos y no mide generación libre, latencia ni comportamiento en conversaciones multi-turno; los resultados de KL no garantizan equivalencia en tareas generativas abiertas.
- El formato HTR (`library_name: htr`) es específico del autor y no hay evidencia en la información disponible de soporte en ecosistemas estándar como vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- El repositorio ocupa 376,6 GB, por lo que el almacenamiento y el ancho de banda de disco son un requisito real para el streaming de las tablas Engram (~95 GiB).
- La licencia MIT del repositorio de cuantización no exime de verificar la licencia y las condiciones de uso del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`.
- No se documentan sesgos conocidos, riesgo de alucinación ni restricciones de uso comercial más allá de la licencia MIT.
- El modelo se publica con 64 descargas y 1 like en el momento de la consulta, por lo que la validación comunitaria es muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1-K3Plus
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante 1.55 bpw: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-1.55BPW
- Variante 1.65 bpw: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-1.65BPW
- Informe de evaluación KL: `kld4_report.json` (incluido en el repositorio)
- Conjunto de evaluación: `eval_6domain_disjoint.npz` (sha256 `c4dabf0c…`, incluido en el repositorio)
