# aidevgen/Citron-Qwen4-35B-A3B-GGUF

## Resumen

Citron es una variante intermedia de investigación del modelo Qwen4-35B-A3B, publicada por aidevgen como archivo GGUF cuantizado para llama.cpp. Se trata de un experimento de cuantización que aplica la receta de tensores densos del variante Pomelo y, además, rebaja todos los tensores de expertos enrutados a Q3_K en las 40 capas MoE activas. El resultado es un archivo de aproximadamente 28 GB (16,49 GB + 11,52 GB en dos partes) que, según el propio autor, no supera su control de calidad y no está recomendado para producción.

El modelo base, Qwen/Qwen4-35B-A3B, es un transformer con mezcla de expertos (MoE) de 56.376.690.560 parámetros totales según los metadatos del Hub, con arquitectura `qwen4exp` y bloque MTP (next-token prediction) en la capa 40. Citron existe únicamente como evidencia de investigación: documenta que llevar los expertos enrutados a Q3_K, sobre cualquiera de las dos recetas de tensores densos probadas por aidevgen, supera el presupuesto de calidad aprobado.

Su relevancia es metodológica más que práctica: sirve para desarrolladores e investigadores interesados en cuantización de modelos MoE y en los umbrales de pérdida aceptables al comprimir tensores de expertos. No se ha medido precisión ni velocidad para este archivo; solo se ejecutó el test de divergencia KL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4exp`), con bloque MTP en la capa 40 |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `-c 8192`) |
| Tipos de cuantizacion | GGUF con mezcla: Q3_K (expertos enrutados), Q4_K (tensores densos y cabeza de salida), Q5_K (`token_embd.weight` y bloque MTP), Q6_K (atención q/k/v/output), Q8_0 (FFN de expertos compartidos) |
| Idiomas soportados | inglés (`en`) |
| Licencia | aidevgen-community-license-1.0 (etiqueta `other`) |
| Formato de pesos | GGUF (dos partes: 16,49 GB + 11,52 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos que incluye un bloque MTP (multi-token prediction) en la capa 40, utilizado para decodificación especulativa en el ejemplo de ejecución. La cuantización de Citron combina la receta de tensores densos de Pomelo con una rebaja adicional de los tensores de expertos enrutados (`ffn_gate_exps`, `ffn_up_exps`, `ffn_down_exps`) a Q3_K en las 40 capas MoE activas. Los tensores de hiperconexión (`hc_attn_up`, `hc_ffn_up`, `hc_attn_down_inject`, `hc_ffn_down_inject`) y `ssm_beta_alpha` quedan en Q4_K, la atención en Q6_K y los expertos compartidos (`ffn_*_shexp`) en Q8_0.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). El proceso de cuantización de Citron se evaluó con un test de divergencia KL sobre 10 fragmentos con `n_ctx=512` frente al archivo original `Qwen4-35B-A3B-UD-Q4_K_M`, y el autor indica que no se realizaron pruebas de precisión ni de velocidad porque el archivo falló en la fase de control de calidad KL.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y respuesta multi-turno, sujeto a la degradación introducida por la cuantización agresiva de expertos.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y con llama.cpp b12969 o superior, ik_llama.cpp y el motor de aidevgen.
- Decodificación especulativa mediante MTP (`--spec-type draft-mtp`) en el ejemplo de ejecución proporcionado.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: solo inglés según la model card.

## Casos de uso

- Investigación en cuantización de MoE: Citron sirve como punto de referencia para medir cuánto degrada llevar los expertos enrutados a Q3_K, comparando su KLD medio (0,136695) con el de Lime (0,1516) y con el umbral estricto (KL ≤ 0,024).
- Validación de pipelines de control de calidad: el archivo permite reproducir el protocolo de test KL de aidevgen (10 fragmentos, `n_ctx=512`) y verificar que las herramientas de evaluación detectan correctamente un archivo que no cumple.
- Estudio de recetas de cuantización híbridas: combina Q3_K en expertos con Q4_K/Q6_K/Q8_0 en tensores densos, atención y expertos compartidos, útil para analizar el impacto por tipo de tensor.
- Pruebas de decodificación especulativa con MTP: el bloque MTP en Q5_K y el vocabulario de borrador (`draft_vocab_65536.txt`) permiten experimentar con `--spec-type draft-mtp` en llama.cpp.
- Evaluación de despliegue en CPU: el ejemplo de ejecución usa `-ngl 0` y `-dev none`, por lo que es un caso práctico para medir latencia y consumo de memoria en CPU con un MoE de 56.000 millones de parámetros totales.
- Referencia negativa en documentación técnica: útil para ilustrar por qué un archivo con etiqueta `failed-quality-gate` no debe desplegarse en producción pese a su tamaño reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de evaluación es el test de divergencia KL:

| Metrica | Valor |
|---|---|
| KLD medio | 0,136695 ± 0,005832 |
| Mismo token top | 85,922% ± 0,689% |
| PPL(Q)/PPL(base) | 1,020078 ± 0,014029 |
| KLD mediana | 0,048 |
| KLD percentil 95 | 0,520 |
| KLD maximo | 5,14 |
| Umbral estricto (KL ≤ 0,024, same-top ≥ 93%) | No superado (≈5,7x por encima) |
| Umbral laxo (KL ≤ 0,10) | No superado (0,137) |
| Comparación con Lime | Ligeramente mejor (Lime: KL 0,1516, same-top 84,98%) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el archivo completo ocupa unos 28 GB en disco (16,49 GB + 11,52 GB) y el ejemplo de ejecución usa `-ngl 0`, es decir, descarga completa en CPU.
- GPU recomendadas: no disponibles en la información proporcionada. El autor remite a Cherry (variante GPU) para uso con GPU y a Mango (variante CPU) para uso en CPU.
- Cabe en GPU de consumo: no disponible; el comando documentado es de CPU (`-dev none`, `-ngl 0`).
- Opciones de despliegue: llama.cpp b12969 o superior, ik_llama.cpp, motor de aidevgen (con lanzador para Windows y Linux) y `llama-server` con `--jinja` y `--cors-origins localhost`.
- Latencia y throughput: no disponibles; el autor indica que no se realizaron mediciones de velocidad para este archivo.
- Variables de entorno del ejemplo de ejecución: `AIDEV_RANGEKERN`, `AIDEV_HC_FAST`, `AIDEV_FUSED_GATE`, `AIDEV_GDN_STATE_DIRECT`, `AIDEV_SKIP_EMPTY`, `AIDEV_SMALLFOLDS`, `AIDEV_QSAHOIST`, `AIDEV_MASK_SKIP`, `AIDEV_AUTO_TOPOLOGY`, `AIDEV_SPEC_GATE`; parámetros `-c 8192 -np 1 -t 8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Citron-Qwen4-35B-A3B-GGUF | 56.376.690.560 totales (activos no disponibles) | no disponible | KLD 0,136695; same-top 85,922%; falla el control de calidad | aidevgen-community-license-1.0 | Hugging Face (2.037 descargas) |
| Lime-Qwen4-35B-A3B-GGUF | no disponible | no disponible | KLD 0,1516; same-top 84,98%; falla el control de calidad | no disponible | Hugging Face |
| Pomelo-Qwen4-35B-A3B-GGUF | no disponible | no disponible | no disponible (receta de tensores densos usada por Citron) | no disponible | Hugging Face |
| Mango-Qwen4-35B-A3B-GGUF | no disponible | no disponible | no disponible (recomendado para CPU) | no disponible | Hugging Face |
| Cherry-Qwen4-35B-A3B-GPU-GGUF | no disponible | no disponible | no disponible (recomendado para GPU) | no disponible | Hugging Face |

## Limitaciones y advertencias

- El propio autor indica que este variante falla su control de calidad y no está recomendado para producción; la etiqueta `failed-quality-gate` aparece en los metadatos del Hub.
- La KLD media (0,136695) supera en aproximadamente 5,7 veces el umbral estricto (KL ≤ 0,024) y también el umbral laxo de 0,10; la distribución es de cola pesada (KLD máxima 5,14), con una minoría de tokens que divergen bruscamente.
- No se han realizado pruebas de precisión ni de velocidad; cualquier afirmación sobre rendimiento en tareas reales carece de respaldo empírico.
- Idioma único: inglés; no hay soporte multilingüe documentado.
- Licencia `aidevgen-community-license-1.0` con etiqueta `other`: no se detallan en la información disponible las restricciones para uso comercial; debe consultarse el archivo LICENSE del repositorio.
- La cuantización Q3_K de los expertos enrutados es la causa documentada del fallo de calidad, tanto sobre la receta de Mango como sobre la de Pomelo.
- El bloque MTP (capa 40) está en Q5_K y el autor indica que no se usa en el test de calidad; su comportamiento en decodificación especulativa no está validado en este archivo.
- El lanzador de aidevgen no selecciona Citron automáticamente; requiere el comando avanzado documentado.
- Riesgo de alucinación: no disponible de forma específica, pero la degradación de calidad medida en KLD sugiere mayor probabilidad de divergencia respecto al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/aidevgen/Citron-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pomelo (receta de tensores densos): https://huggingface.co/aidevgen/Pomelo-Qwen4-35B-A3B-GGUF
- Lime (patrón `_e3`): https://huggingface.co/aidevgen/Lime-Qwen4-35B-A3B-GGUF
- Mango (CPU): https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Cherry (GPU): https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Durian (uncensored): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Motor de aidevgen: https://github.com/aiddevgen-dev/aidevgen-engine
- Releases del motor: https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Sitio del autor: https://aidevgen.org
