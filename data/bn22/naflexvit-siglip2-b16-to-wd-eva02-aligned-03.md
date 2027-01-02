# bn22/naflexvit-siglip2-b16-to-wd-eva02-aligned-03

## Resumen

`naflexvit-siglip2-b16-to-wd-eva02-aligned-03` es un checkpoint derivado de `timm/naflexvit_base_patch16_siglip.v2_webli`, un ViT base con patch de 16 píxeles y soporte NaFlex (resolución nativa flexible) entrenado dentro de la familia SigLIP 2. Lo publica el usuario `bn22` en Hugging Face y su función es extraer embeddings de imagen de 768 dimensiones cuya geometría quede alineada con el espacio de embeddings pooled de `SmilingWolf/wd-eva02-large-tagger-v3` (dimensión oculta 1024), de modo que las representaciones de ambos modelos sean comparables directamente mediante similitud coseno o kNN.

La relevancia técnica está en que la alineación se hace sin entrenamiento: el backbone permanece congelado y se aplica una transformación ortogonal ajustada en forma cerrada mediante Procrustes alternante (SVD, sin gradientes), plegada sobre los pesos existentes de `attn_pool.proj`. El state dict conserva exactamente las claves y formas del modelo original, por lo que se carga con la línea estándar de timm. El modelo tiene 92.930.304 parámetros, licencia Apache-2.0 y un repositorio de 0,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT base con NaFlex (patch 16, SigLIP 2), pooling por atención |
| Parametros totales | 92.930.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/bf16 según timm; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compatible con timm) |

## Arquitectura y entrenamiento

El checkpoint parte de `timm/naflexvit_base_patch16_siglip.v2_webli`, que es un ViT base (≈93 M de parámetros) con patch embedding de 16×16 y el mecanismo NaFlex de SigLIP 2, que permite procesar entradas a resolución variable. La salida relevante para la tarea `image-feature-extraction` es un vector pooled de 768 dimensiones producido por el módulo de attention pooling (`attn_pool`), con `num_classes=0`. El backbone no se reentrena: permanece congelado.

La contribución del autor es puramente geométrica y se ejecuta en forma cerrada. Se ajusta conjuntamente, con Procrustes alternante (SVD, cero gradientes), un mapa ortogonal entre el espacio pooled del backbone y el espacio pooled del tagger WD-EVA02-large, y una proyección isométrica 1024→768 del espacio EVA02. El mapa resultante se pliega sobre los pesos existentes de `attn_pool.proj`, y los pesos del MLP residual de pooling se ponen a cero; no se añaden pesos, módulos ni capas nuevas, y las claves y formas del state dict coinciden con las del modelo original. La proyección complementaria para llevar embeddings EVA02 de 1024 a 768 se distribuye aparte en el fichero `wd_eva02_projection.npz` (matriz `Z` de 1024×768 y vector `mu_y` de 768). Como referencia, el autor cita Schönemann (1966), Kabsch (1976), Grave et al. (2019), Moschella et al. (ICLR 2023) y Huh et al. (ICML 2024).

## Capacidades

- Extracción de características de imagen: `model(images)` devuelve un tensor `(B, 768)` de embeddings pooled.
- Alineación cross-model: los embeddings son comparables con los de `SmilingWolf/wd-eva02-large-tagger-v3` previa proyección de este último con `wd_eva02_projection.npz`; similitud coseno y kNN entre ambos pasan a ser interpretables.
- Entradas a resolución flexible mediante NaFlex, con receta de preprocesado específica: composición alfa sobre fondo blanco, relleno a cuadrado en blanco, redimensionado bicúbico a 384², center-crop y normalización mean/std 0,5 en orden de canales RGB.
- Integración directa con timm: carga mediante `timm.create_model("hf-hub:bn22/naflexvit-siglip2-b16-to-wd-eva02-aligned-03", pretrained=True)`.
- No incluye cabeza de clasificación ni de etiquetado (`num_classes=0`): no produce tags ni probabilidades de clase.
- Soporte de tool calling, agentes, generación de texto, visión generativa o multilingüismo: no disponible (es un extractor de features).

## Casos de uso

- Recuperación de imágenes por similitud: indexar un corpus de imágenes con los embeddings de 768 dimensiones y recuperar vecinos mediante kNN o búsqueda ANN; la alineación permite mezclar el índice con embeddings de WD-EVA02 proyectados.
- Búsqueda de imágenes con descriptores derivados de taggers: si se dispone de clasificadores o embeddings entrenados sobre el espacio de WD-EVA02, este modelo permite consultar ese mismo espacio desde una imagen sin reentrenar el backbone.
- Deduplicación y clustering visual: agrupar imágenes cercanas por coseno cushivamente; con el backbone base de aproximadamente 93 M de parámetros es desplegable en CPU o GPU consumer.
- Calibración de pipelines de etiquetado automático: usar los embeddings alineados para verificar coherencia entre el tagger WD-EVA02 y el backbone SigLIP 2 en la misma muestra.
- Evaluación de modelos de visión: servir como encoder congelado en experimentos de transferencia lineal o few-shot, manteniendo la matriz de similitud compatible con modelos basados en EVA02.
- Moderación y filtrado de contenido basado en similitud: comparar imágenes nuevas contra un conjunto de referencia etiquetado, con umbral sobre coseno en el espacio compartido.

## Benchmarks y rendimiento

Evaluación held-out del autor sobre `GATE-engine/mini_imagenet` (n=1024, ajuste sobre 819):

| metodo | cos_mean | cos_std | R@1 | R@5 | R@10 | med_rank | cka | rel_agree |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| EVA02→PCA-768 + Procrustes on NAFLEX | 0,442 | 0,118 | 0,698 | 0,927 | 0,966 | 0 | 0,618 | 0,456 |
| joint alternating Procrustes (ours) | 0,442 | 0,118 | 0,698 | 0,927 | 0,966 | 0 | 0,618 | 0,456 |
| ridge LS linear (baseline) | 0,338 | 0,143 | 0,434 | 0,722 | 0,795 | 1 | 0,43 | 0,531 |
| EVA02→PCA-768, NAFLEX raw (referencia) | 0,002 | 0,035 | 0,005 | 0,02 | 0,059 | 100 | 0,618 | 0,456 |

Sin otros datos de MMLU, HumanEval o GSM8K: no aplicables a un modelo de visión congelado; no se han publicado resultados de clasificación o detección en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-1 GB para pesos en bf16 (93 M de parámetros) más la activación del encoder a 384²; encaja en GPUs consumer de gama media y en CPU.
- GPU recomendadas: RTX 3090, RTX 4090, A100, H100 o inferiores; en principio cualquier GPU con más de 2 GB de VRAM. La ejecución en CPU es viable dada la escala del backbone.
- Despliegue: timm directamente (PyTorch), con posible exportación a TorchScript u ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un encoder de visión).
- Latencia y throughput: no disponibles en la información proporcionada. El tamaño del lote y la resolución (384²) condicionan ambos.

## Comparativa con modelos similares

| modelo | parametros | contexto/entrada | salida | licencia | disponibilidad |
|---|---|---|---|---|---|
| naflexvit-siglip2-b16-to-wd-eva02-aligned-03 | 92,9 M | imagen a resolución flexible (384² en eval) | embedding 768 d alineado con WD-EVA02 | apache-2.0 | timm vía hf-hub, repo de 0,4 GB |
| timm/naflexvit_base_patch16_siglip.v2_webli | 92,9 M (aprox.) | imagen a resolución flexible | embedding 768 d en espacio SigLIP 2 | know-how: no disponible en la ficha; probablemente apache-2.0 | timm vía hf-hub |
| SmilingWolf/wd-eva02-large-tagger-v3 | no disponible en la información | imagen | tags y embedding pooled de 1024 d | no disponible en la información | Hugging Face (WD |

Comparación en funcionalidad: el modelo de `bn22` no produce tags; únicamente extrae un embedding de 768 dimensiones reproducible contra el espacio WD-EVA02. Su base es idéntica al ViT base de SigLIP 2, de modo que las diferencias en calidad de embedding derivan del cambio de geometría y no de un entrenamiento adicional. La principal alternativa rigurosa es usar el backbone SigLIP 2 original y aplicar un ajuste Procrustes propio, o usar el propio tagger WD-EVA02 con su proyección PCA-768, cuyas métricas held-out coinciden con las del modelo publicado.

## Limitaciones y advertencias

- La alineación se ajustó con Procrustes alternante sobre una muestra de 819 imágenes de `GATE-engine/mini_imagenet` (n=1024 en evaluación); su generalización fuera de ese dominio no está cuantificada en la información aportada.
- La métrica `rel_agree` del método (0,456) es inferior a la del baseline ridge (0,531); la alineación privilegia la isometría y la estructura geométrica, no el acuerdo con la proyección lineal de referencia.
- Poner a cero los pesos del MLP residual de pooling cambia los embeddings respecto al checkpoint `timm/naflexvit_base_patch16_siglip.v2_webli` original: no son intercambiables con los embeddings SigLIP 2 sin dicha modificación.
- El preprocesado es crítico: relleno a cuadrado en blanco, orden RGB (no BGR, que solo aplica a los modelos tagger de WD) y normalización 0,5; desviarse reduce linealmente la calidad de la alineación.
- Los embeddings son de 768 dimensiones; la proyección isométrica 1024→768 descarta información del espacio EVA02, por lo que la comparativa con EVA02 es de máxima aproximación, no exacta.
- Ausencia de idiomas y de contexto textual: no aplica para tareas de texto.
- Licencia Apache-2.0 permite uso comercial, pero el autor no declara evaluación en dominios de producción propios ni sesgos; no se dispone de datos de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/bn22/naflexvit-siglip2-b16-to-wd-eva02-aligned-03
- Backbone original: `timm/naflexvit_base_patch16_siglip.v2_webli` (referenciado en la model card; no se ofrece URL explícita en la información disponible)
- Tagger de referencia: https://huggingface.co/SmilingWolf/wd-eva02-large-tagger-v3
- Notebook de alineación sin entrenamiento y fichero `wd_eva02_projection.npz`: citados en la model card, sin enlace directo en la información proporcionada
