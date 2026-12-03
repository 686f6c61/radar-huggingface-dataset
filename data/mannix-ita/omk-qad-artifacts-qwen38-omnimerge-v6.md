# ManniX-ITA/omk-qad-artifacts-qwen38-omnimerge-v6

## Resumen

omk-qad-artifacts-qwen38-omnimerge-v6 es un repositorio de artefactos intermedios, no un modelo listo para inferencia. Lo publica ManniX-ITA como material auxiliar del modelo base ManniX-ITA/Qwen3.8-27B-Omnimerge-v6, un merge de 27.000 millones de parámetros (64 capas, con capas de atención lineal y de atención completa) que el autor distribuye en formato GGUF a través de una escalera de cuantizaciones construida con K-FAC. Este repositorio contiene los factores K-FAC y la caché QAD que permiten reproducir, auditar o ampliar esa escalera sin repetir las aproximadamente 6 horas de trabajo en GPU que costó generarlos.

El contenido se organiza en tres bloques: una caché QAD de 5,23 GB con 768 ventanas de 16.384 tokens del corpus de entrenamiento junto a los top-64 logits del profesor en bf16, un conjunto de evaluación reservado y una imatrix; los factores K-FAC del MLP denso de las 64 capas (123,08 GB); y los factores K-FAC de las proyecciones de atención (42,21 GB). En total, el repositorio ocupa 170,5 GB, lo que explica que no sea un artefacto de despliegue sino un paquete de trabajo para el flujo de cuantización consciente de la destilación.

La relevancia es de nicho pero concreta: quien quiera auditar cómo se generó cada nivel de la escalera GGUF, redondear un nuevo nivel con la misma metodología o arrancar un proceso de QAD (quantization-aware distillation) dispone aquí de los tensores de segundo orden (matrices A de entrada y G de gradiente de salida en aproximación de Fisher) y de las ventanas exactas sobre las que se calcularon. La licencia es Apache-2.0, igual que la del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible como modelo autónomo; artefactos K-FAC y caché QAD del modelo base Qwen3.8-27B-Omnimerge-v6 (transformer de 64 capas con atención lineal y atención completa) |
| Parámetros totales | 2.473.273 (según safetensors del repo; el modelo base es de 27B) |
| Parámetros activos | No aplica (el modelo base no es MoE según la información disponible) |
| Longitud de contexto | Ventanas de 16.384 tokens en la caché; contexto del modelo base no disponible |
| Tipos de cuantización | Escalera GGUF K-FAC publicada aparte en Qwen3.8-27B-Omnimerge-v6-MTP-GGUF; tipos concretos no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors/GGUF para el modelo base; artefactos en `.pt` (fp16 con escalas fp32) e imatrix en formato llama.cpp y torch |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo: produce los ingredientes de una cuantización informada por curvatura. Los factores K-FAC aproximan la matriz Hessiana de cada capa lineal como H ≈ G ⊗ A, donde A = E[x xᵀ] es el segundo momento de la entrada y G = E[g gᵀ] el gradiente de salida en aproximación de Fisher verdadera. Se recolectaron con `omk_qad.kfac` sobre 512 ventanas de 2.048 tokens, semilla 1, con `--down-g diag` y un corte por norma de gradiente `--drop-grow 1.475` que excluye posiciones cuyo gradiente de salida de gate/up supera ese umbral. El conjunto del MLP denso (gate, up, down) tardó 3,0 h en una RTX PRO 6000 (0,96 s/ventana, 3 capas por pasada); el de atención tardó 84 min (0,94 s/ventana, 7 capas por pasada) y se recolectó con `--groups attn --match-factors` para garantizar coherencia con el conjunto del MLP.

La caché QAD se construyó con el checkpoint bf16 como profesor en 82 minutos sobre la misma GPU. Contiene 12 shards de 64 ventanas cada uno, con ids de tokens, máscara de rol por token y los top-64 logits del profesor en las posiciones puntuadas. El corpus se renderizó con la plantilla de chat del propio modelo y mezcla, en pesos relativos de muestreo, opencode 22,90, agentic 14,87, ifchat_v1 5,73, hermes 3,29, ifchat_v2 2,84, kimi31b 2,64, swe 1,03, multilingual 0,62, math 0,29, science 0,26 y cp 0,19. El conjunto de evaluación reservado tiene 44 filas (4 por familia de corpus), solo posiciones de asistente, con 252.634 posiciones puntuadas, y es la referencia sobre la que se calculan todas las métricas KL y top-1 de la escalera. Los factores de atención se almacenan en orden de filas de Hugging Face; el conversor de llama.cpp reordena las cabezas de valor de la atención lineal y `omk_qad.kfac_round` las mapea al orden GGUF por coincidencia exacta de filas.

## Capacidades

- No es un modelo generativo: no produce texto, código ni razonamiento por sí mismo.
- Reproducción de la escalera de cuantizaciones GGUF del modelo base mediante `omk_qad.kfac_round`.
- Auditoría de cualquier nivel de la escalera: los factores y la caché permiten verificar cómo se obtuvo cada cuantización.
- Redondeo de nuevos niveles con la misma metodología K-FAC, partiendo de una referencia `llama-quantize` del mismo layout.
- Arranque de ejecuciones QAD (quantization-aware distillation) usando la caché con logits del profesor.
- Verificación de identidad: los ficheros `cache.json`, `identity.json` y `state.json` registran configuración del profesor, sha256 del índice de safetensors, ficheros del corpus con su sha, longitud de secuencia, top-k y semilla, y cada etapa posterior los comprueba antes de usar la caché.
- Evaluación de la degradación de cuantización sobre un conjunto reservado fijo de 252.634 posiciones puntuadas.

## Casos de uso

- Reproducir un nivel concreto de la escalera GGUF: con `omk_qad.kfac_round`, los factores del MLP, la base BF16 y la imatrix combinada, se regenera el GGUF de ese nivel y se compara con el publicado para validar la metodología.
- Auditar la calidad de una cuantización publicada: el conjunto `eval.pt` permite recalcular las métricas KL y top-1 contra el profesor y contrastarlas con las que declara el autor de la escalera.
- Añadir un nuevo nivel a la escalera: se redondea un qtype no cubierto usando los mismos factores e imatrix, sin repetir las 6 h de recolección en GPU.
- Investigación en cuantización consciente de la destilación: la caché con top-64 logits del profesor sobre 768 ventanas sirve como conjunto de destilación reproducible para experimentos de QAD.
- Validación de herramientas de cuantización: los factores y la imatrix permiten comparar el comportamiento de `llama-quantize` frente al redondeo K-FAC sobre el mismo layout y la misma referencia.
- Docencia y formación técnica: el paquete ilustra de forma completa un flujo K-FAC con artefactos verificables, útil para explicar quantización informada por curvatura con datos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye un conjunto de evaluación reservado (44 filas, 252.634 posiciones puntuadas) sobre el que se calculan las métricas KL y top-1 de la escalera, pero los valores numéricos no aparecen en la información proporcionada.

## Requisitos de hardware

- Almacenamiento: 170,5 GB para el repositorio completo (123,08 GB de factores MLP, 42,21 GB de factores de atención, 5,23 GB de caché).
- Los factores se almacenan en fp16 con escalas fp32 por tensor, lo que duplica el espacio si se convierten a fp32 en memoria.
- GPU recomendadas para las etapas de recolección y redondeo: RTX PRO 6000 (usada por el autor), o alternativas de capacidad similar como A100 80 GB o H100.
- No cabe en GPU de consumo para el flujo completo: los 170 GB de artefactos exceden la VRAM de cualquier tarjeta consumer; el proceso requiere carga por capas o por grupos.
- Despliegue: no aplica inferencia directa; las herramientas son `omk-model-optimizer` (`omk_qad.kfac`, `omk_qad.kfac_round`) y un árbol de llama.cpp b12386 para la conversión y la referencia de cuantización.
- Latencia conocida: 0,96 s/ventana para el MLP (3 capas por pasada) y 0,94 s/ventana para atención (7 capas por pasada); 82 min para construir la caché.

## Comparativa con modelos similares

| Repositorio | Contenido | Tamaño | Licencia | Uso |
|---|---|---|---|---|
| ManniX-ITA/omk-qad-artifacts-qwen38-omnimerge-v6 | Factores K-FAC y caché QAD del modelo base | 170,5 GB | Apache-2.0 | Reproducción y auditoría de la escalera GGUF |
| ManniX-ITA/Qwen3.8-27B-Omnimerge-v6 | Modelo base en bf16 | No disponible | Apache-2.0 | Inferencia y cuantización |
| ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF | Escalera de cuantizaciones GGUF K-FAC | No disponible | Apache-2.0 | Despliegue en llama.cpp |
| Otros repositorios de artefactos de cuantización | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre repositorios comparables de artefactos K-FAC para otros modelos.

## Limitaciones y advertencias

- No es un modelo utilizable para inferencia: no genera texto ni responde a prompts.
- Un conjunto de factores solo es válido para el modelo exacto sobre el que se recolectó; el redondeador comprueba el recuento de posiciones puntuadas y el layout de capas, y rechaza cualquier otro modelo.
- Los factores de atención están en orden de filas de Hugging Face; usar directamente el orden GGUF sin el mapeo de `kfac_round` produce resultados incorrectos en las cabezas de valor de la atención lineal.
- La caché contiene ids de tokens del corpus de entrenamiento renderizado y los logits del profesor: implica consideraciones de procedencia y posible contaminación si se reutiliza para evaluar el modelo base.
- El corpus mezcla datos de origen no especificado (opencode, agentic, swe, kimi31b, entre otros); la licencia Apache-2.0 del repositorio no garantiza la licencia de esos datos subyacentes.
- La imatrix publicada combina la del caché con la de AtomicChat (`imatrix-kfac-combined`); usar solo la del caché cambia el resultado del redondeo.
- El tamaño del repositorio (170,5 GB) impone requisitos de almacenamiento y ancho de banda considerables para cualquier flujo de trabajo.
- No hay información sobre sesgos, alucinación ni rendimiento multilingüe porque el artefacto no es un modelo desplegable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ManniX-ITA/omk-qad-artifacts-qwen38-omnimerge-v6
- Modelo base: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6
- Escalera GGUF: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF
- Herramienta omk-model-optimizer: https://github.com/mann1x/omk-model-optimizer
- Documentación de redondeo K-FAC: https://github.com/mann1x/omk-model-optimizer/blob/omk-main/omk/docs/kfac-rounding.md
