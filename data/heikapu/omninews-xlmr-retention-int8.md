# Heikapu/omninews-xlmr-retention-int8

## Resumen
omninews-xlmr-retention-int8 es un clasificador de texto derivado de FacebookAI/xlm-roberta-base, ajustado de forma supervisada para asignar niveles de retención a noticias en un sistema bilingüe (vietnamita e inglés) llamado OmniNews AI. Clasifica cada noticia en tres categorías (`standard`, `important` y `high_value`) que determinan ventanas de retención de 7, 14 y 30 días, respectivamente, usando umbrales calibrados.

El modelo no es un generador de texto, sino un componente de decisión dentro de un pipeline de gestión de ciclo de vida de contenido informativo. Su salida se interpreta con reglas de calibración (`P(important) + P(high_value) >= 0.36` y `P(high_value) >= 0.55`) y se exporta como grafo ONNX con cuantización dinámica QInt8 outlier-aware, con un tamaño de artefacto de 346,7 MB.

Su relevancia radica en ofrecer una alternativa sin LLM para la clasificación de retención, con latencia de CPU de cientos de milisegundos y un cabeceado de calibración (ECE) de 0,0301 en validación cruzada. Se ha validado con un esquema de cero fugas entre grupos (`StratifiedGroupKFold`) y una prueba sellada de 100 ejemplos no vistos. Está publicado con licencia MIT.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) exportado a ONNX Runtime |
| Parámetros totales | No disponible (el modelo base XLM-RoBERTa base tiene ~278M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | QInt8 dinámico outlier-aware (ONNX Runtime) |
| Idiomas soportados | Vietnamita (vi) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model_int8.onnx`) |

## Arquitectura y entrenamiento
El modelo parte de `FacebookAI/xlm-roberta-base`, un encoder transformer multilingüe preentrenado. Sobre esa base se realizó un ajuste supervisado para clasificación de texto con tres etiquetas de retención. La card indica que el modelo está escalado por temperatura con `T* = 1.26`, un paso de calibración aplicado sobre los logits antes de exportar a ONNX.

La exportación usa cuantización dinámica QInt8 outlier-aware en ONNX Runtime. La secuencia introducida tiene un formato estructurado descrito como `[LANG] [CLUSTER] Title/Lead/Body`, con un máximo de 512 tokens. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO; la card se centra en la validación y el despliegue. La evaluación se hizo con `StratifiedGroupKFold` de 5 particiones sobre `N = 469` con cero fugas entre clusters, además de un conjunto sellado `Unseen-100` con 50 instancias en vietnamita y 50 en inglés.

## Capacidades
- Clasificación de texto en tres clases (`standard`, `important`, `high_value`) orientada a retención de noticias.
- Clasificación bilingüe vietnamita-inglés con un único artefacto.
- Inferencia en CPU mediante ONNX Runtime con latencia de cientos de milisegundos.
- Salida probabilística calibrada apta para umbrales definidos por el usuario.
- Funciona como componente de decisión sin LLM, integrándose en reglas de retención y borrado.
- No soporta generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso
- Gestión automática del ciclo de vida de noticias: clasificar artículos entrantes en `standard`, `important` o `high_value` para aplicar ventanas de 7, 14 o 30 días en un archivo informativo, usando los umbrales calibrados de la card.
- Filtrado previo a borrado: en un pipeline con `NEWS_RETENTION_DELETE_ENABLED=false` y estado `pending_review`, el modelo actúa como guardia fail-closed que evita eliminar noticias de alto valor antes de una revisión humana.
- Moderación y duplicados en flujos informativos bilingües: detectar retenciones erróneas y marcar duplicados para revisión, con la métrica de duplicados falsos retenidos como referencia (37,5% en el conjunto sellado).
- Sistema de recomendación editorial: priorizar contenidos con alta probabilidad de `high_value` para portada o boletines, dado que el umbral `P(high_value) >= 0.55` está calibrado.
- Integración en servicios de bajo coste: despliegue en servidores sin GPU con ONNX Runtime, con latencia p50 de ~298 ms y p95 de ~336 ms en el conjunto sellado, adecuado para volúmenes moderados.
- Auditoría y trazabilidad de retención: generar registros de decisión por noticia en sistemas con requisitos de gobernanza, aprovechando las probabilidades calibradas y el ECE de 0,0301 en validación.

## Benchmarks y rendimiento
Resultados de validación cruzada (`5-Fold StratifiedGroupKFold`, `N = 469`):

| Candidato | INT8 ΔF1 | OOF Acc | OOF Macro-F1 | ECE | Tamaño | CPU p95 |
|---|---:|---:|---:|---:|---:|---:|
| xlmr_retention_int8 | 0,00% | 66,3% | 0,6166 | 0,0301 | 346,7 MB | 396,0 ms |
| bge_m3_hybrid_head | 0,00% | 56,9% | 0,5505 | 0,1314 | 1,5 MB | 0,2 ms |
| mdeberta_v3_retention_int8 | 11,73% | 64,4% | 0,5792 | 0,0558 | 403,5 MB | 678,3 ms |

Resultados en `Unseen-100` (50 VI + 50 EN, sellado y sin fugas):

| Métrica | Valor |
|---|---:|
| Exactitud 3 vías | 63,0% |
| Recall `>7d` | 97,9% (VI 93,8% / EN 100,0%) |
| Precisión `>7d` | 60,3% |
| Recall `30d` | 16,7% |
| Falsos positivos de duplicado retenido | 37,5% |
| Pérdida catastrófica `30d → 7d` | 0 |
| Promoción falsa `7d → 30d` | 0 |
| ECE de 10 bins | 0,0778 |
| Latencia CPU (p50 / p95) | 297,7 ms / 335,7 ms |

## Requisitos de hardware
- VRAM: no aplica en modo CPU; para GPU, el modelo en QInt8 ocupa aproximadamente 347 MB de memoria más los buffers de inferencia.
- GPU recomendadas: cualquier GPU con más de 1 GB de memoria disponible; no se publican recomendaciones específicas.
- Consumer GPU: cabe en cualquier GPU consumer moderna (por ejemplo, GTX 1650 o superiores) y en CPU.
- Despliegue: ONNX Runtime es el runtime de referencia; no se documentan artefactos para vLLM, llama.cpp, Ollama o TGI, dado que es un modelo de clasificación y no de generación.
- Latencia: en CPU, p50 297,7 ms y p95 335,7 ms en el conjunto sellado; p95 de 396,0 ms en validación cruzada. No se publica throughput en GPU.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Rendimiento OOF | Tamaño | Disponibilidad |
|---|---|---|---|---|---|---|
| omninews-xlmr-retention-int8 | ~278M (base XLM-R) | 512 tokens | MIT | Macro-F1 0,6166 | 346,7 MB | Hugging Face (ONNX) |
| omninews-bge_m3_hybrid_head | No disponible | No disponible | No disponible | Macro-F1 0,5505 | 1,5 MB | Citado en la card |
| omninews-mdeberta_v3_retention_int8 | No disponible | No disponible | No disponible | Macro-F1 0,5792 | 403,5 MB | Citado en la card |
| FacebookAI/xlm-roberta-base | ~278M | 512 tokens | MIT | Modelo base generalista | No disponible | Hugging Face |

## Limitaciones y advertencias
- El recall para la clase `30d` es muy bajo (16,7% en `Unseen-100`), lo que implica pérdida frecuente de noticias de alto valor.
- La tasa de duplicados falsos retenidos es del 37,5% en el conjunto sellado.
- El rendimiento global en `Unseen-100` es modesto: exactitud del 63,0% y Macro-F1 de 0,6166 en validación.
- Está sesgado por la definición de los tres niveles y por el idioma del dataset de entrenamiento; no se documenta cobertura fuera de vietnamita e inglés.
- Longitud máxima de entrada de 512 tokens, insuficiente para noticias largas sin truncado.
- El uso está pensado para operar en modo sombra con borrado deshabilitado; cualquier automatización de borrado requiere revisión humana.
- No se publican detalles de sesgos, origen de los datos ni evaluación de robustez adversaria.
- La licencia MIT permite uso comercial, pero el autor impone guardias operacionales (`pending_review`, `NEWS_RETENTION_DELETE_ENABLED=false`) en el despliegue descrito.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Heikapu/omninews-xlmr-retention-int8
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
