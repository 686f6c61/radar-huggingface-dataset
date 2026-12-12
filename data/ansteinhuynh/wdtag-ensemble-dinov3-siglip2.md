# ansteinhuynh/wdtag-ensemble-dinov3-siglip2

## Resumen

wdtag-ensemble-dinov3-siglip2 es un modelo de etiquetado automático de imágenes (image tagging) orientado al dominio de ilustración anime, entrenado sobre el espacio de etiquetas de WD-tagger v4 (12.476 etiquetas de Danbooru). Lo desarrolla el usuario ansteinhuynh y su interés principal no reside en el rendimiento absoluto, sino en la eficiencia de parámetros: emplea un backbone DINOv3-B/16 con adaptadores OFTv2 en los 12 bloques del transformer más un bloque descongelado, y lo combina con una torre SigLIP2-B/16 congelada cuyas características se concatenan antes de una única cabeza lineal.

El modelo entrena solo 31,1 millones de parámetros, un 4,5 % del recuento del tagger convnextv2_huge de referencia, y alcanza el 74,6 % de su macro F1 sobre un instrumento de validación de 50.000 imágenes (0,4162 frente a 0,5579 con umbral 0,40). Es, por tanto, una alternativa de bajo coste computacional para pipelines de etiquetado a gran escala donde el presupuesto de GPU es limitado.

La relevancia actual es doble: por un lado, demuestra que las técnicas de ajuste parameter-efficient (OFTv2) trasladadas desde la generación de imágenes al etiquetado visual funcionan razonablemente; por otro, la arquitectura de ensemble con una torre congelada permite reutilizar representaciones de un modelo ya entrenado sin coste de entrenamiento adicional. El repositorio ocupa 0,7 GB e incluye los checkpoints de ambas torres y un script de inferencia autocontenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de dos torres: DINOv3-B/16 con adaptadores OFTv2 (12 bloques + 1 bloque descongelado) y SigLIP2-B/16 congelada; concatenación de características y cabeza Linear(1536, 12476) |
| Parametros totales | 31,1 M entrenables (4,5 % del tagger convnextv2_huge de referencia) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | No disponible (checkpoints en fp32; no se documentan variantes GGUF, ONNX ni int8) |
| Idiomas soportados | No disponible (etiquetas en el vocabulario de Danbooru, predominantemente inglés y japonés romanizado) |
| Licencia | AGPL-3.0 para código y model card; los pesos incorporan además DINOv3 (Meta DINOv3 License) y SigLIP2 (Apache-2.0) |
| Formato de pesos | PyTorch `.pt` (ensemble-ckpt-13859.pt, siglip2-tower-ckpt-27718.pt) |

## Arquitectura y entrenamiento

El modelo es un ensemble de dos torres de visión. La primera es DINOv3-B/16, sobre la que se insertan adaptadores OFTv2 (Orthogonal Fine-Tuning v2) en los 12 bloques del transformer y se descongela además un bloque completo; esta es la única parte con parámetros entrenables. La segunda es SigLIP2-B/16, congelada por completo, que actúa como extractor de características de referencia. Las características de ambas torres se concatenan (1536 dimensiones en total) y se proyectan mediante una única capa lineal a las 12.476 etiquetas del vocabulario WD-tagger v4.

El entrenamiento consistió en una única época contra las características fp32 de la clase (cls) cacheadas de la torre SigLIP2 congelada, es decir, un régimen de destilación de características sobre un objetivo precalculado. El resultado son 31,1 M de parámetros entrenados, lo que sitúa el coste de ajuste muy por debajo del de un fine-tuning completo. La innovación técnica destacable es la combinación de OFTv2 (originalmente pensado para difusión) con un esquema de ensemble de torre congelada, que permite aprovechar representaciones ya aprendidas sin recalcularlas en cada paso.

No se documentan en la información disponible el número de tokens de imagen, la composición exacta del dataset de entrenamiento, ni si hubo etapas de RLHF o DPO (no aplicables en un modelo de etiquetado).

## Capacidades

- Etiquetado automático de imágenes de ilustración anime sobre el vocabulario de 12.476 etiquetas de Danbooru (WD-tagger v4).
- Predicción multi-etiqueta con ranking de etiquetas por puntuación, tal como devuelve el script de inferencia.
- Extracción de características visuales mediante DINOv3-B/16 y SigLIP2-B/16 (uso como encoder en pipelines propios).
- No soporta tool calling ni function calling: es un modelo puramente discriminativo de visión, sin interfaz de texto.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el vocabulario de etiquetas está en inglés/japonés romanizado.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la entrada de imagen.

## Casos de uso

- Etiquetado masivo de datasets de ilustración: el modelo puede procesar lotes de imágenes y asignar etiquetas Danbooru para construir índices de búsqueda o metadatos; su bajo recuento de parámetros entrenables reduce el coste de despliegue frente a taggers convnextv2_huge.
- Moderación y filtrado de contenido en plataformas de arte: las etiquetas predichas permiten clasificar y filtrar imágenes por categorías (personajes, escenas, contenido sensible) antes de la revisión humana.
- Enriquecimiento de bases de datos de galerías: ejecutar el tagger en un pipeline batch nocturno sobre GPUs de gama media para poblar campos de etiquetas y habilitar búsqueda facetada.
- Preetiquetado para anotación humana: generar etiquetas candidatas con umbral 0,40 y presentarlas a anotadores para corrección, reduciendo el tiempo de etiquetado manual en flujos de curación de datasets.
- Investigación en parameter-efficient tuning: servir como referencia reproducible para comparar OFTv2 frente a LoRA u otras técnicas en tareas de clasificación multi-etiqueta visual, dado que el autor publica protocolo y registro de experimentos.
- Extracción de embeddings visuales: reutilizar las torres DINOv3 o SigLIP2 del repositorio como encoder para tareas de recuperación de imágenes o clustering, sin necesidad de reentrenar.
- Filtrado de datos de entrenamiento para modelos generativos: identificar imágenes con ciertas etiquetas para excluirlas o priorizarlas en la curación de datasets de difusión.

## Benchmarks y rendimiento

| Metrica | wdtag-ensemble-dinov3-siglip2 | convnextv2_huge tagger (referencia) |
|---|---|---|
| Macro F1 (validación 50.000 imágenes, umbral 0,40) | 0,4162 | 0,5579 |
| Porcentaje del macro F1 de referencia | 74,6 % | 100 % |
| Parámetros entrenados | 31,1 M (4,5 % del de referencia) | ~691 M (referencia) |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar, por no ser aplicables a un modelo de etiquetado visual. El resultado de test held-out se anuncia en el repositorio de GitHub del autor, pero no se reproduce en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con dos torres B/16 y checkpoints fp32, una estimación conservadora sitúa el uso en torno a 2-4 GB en fp32 y por debajo de 2 GB en fp16, aunque el autor no publica cifras.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el tamaño reducido del modelo permite usar RTX 3060, RTX 4060, RTX 4090 o GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: sí, previsiblemente en todas las GPU consumer modernas con 4 GB o más, dado el tamaño del repositorio (0,7 GB) y las dos torres B/16.
- Opciones de despliegue: el autor solo proporciona un script de inferencia PyTorch autocontenido (infer_example.py) con torch, transformers, pillow y numpy. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro F1 (val. 50k, umbral 0,40) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wdtag-ensemble-dinov3-siglip2 | 31,1 M entrenables | No aplica | 0,4162 | AGPL-3.0 (+ DINOv3 License, Apache-2.0) | Hugging Face, 0 descargas |
| convnextv2_huge tagger (referencia) | ~691 M | No aplica | 0,5579 | No disponible en la información | Referencia citada por el autor |
| WD-tagger v4 (espacio de etiquetas base) | No disponible | No aplica | No disponible | No disponible | Requerido como BASELINE_DIR para el vocabulario |

No se dispone de datos de otros taggers comparables (por ejemplo, variantes Swin o ViT de WD-tagger) en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento absoluto inferior al tagger de referencia: 0,4162 frente a 0,5579 de macro F1, es decir, aproximadamente tres cuartas partes del rendimiento con una fracción mínima de parámetros; no es adecuado si se exige la máxima precisión.
- Dependencia obligatoria de artefactos externos: la inferencia requiere un directorio de WD-tagger v4 (config.json y selected_tags.csv) para el espacio de etiquetas, además del checkpoint de la torre SigLIP2 congelada.
- Licencia AGPL-3.0: el uso comercial en servicios de red puede obligar a liberar el código modificado; además, los pesos están sujetos a la DINOv3 License de Meta, cuyos términos deben revisarse antes de cualquier despliegue comercial.
- Sesgos del vocabulario Danbooru: las etiquetas reflejan la distribución y convenciones de esa comunidad, con posible infrarrepresentación de estilos, culturas o contenidos ajenos al anime.
- Riesgo de alucinación de etiquetas: al ser un clasificador multi-etiqueta, puede asignar etiquetas plausibles pero incorrectas en imágenes fuera de distribución o ambiguas; se recomienda umbral y revisión humana.
- Sin datos de robustez: no se documentan evaluaciones fuera del instrumento de validación de 50.000 imágenes ni del test held-out del repositorio.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación independiente por la comunidad.
- Idiomas: el vocabulario de etiquetas no está adaptado a castellano; cualquier interfaz en español requerirá un mapeo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ansteinhuynh/wdtag-ensemble-dinov3-siglip2
- Repositorio de entrenamiento y protocolo: https://github.com/AnsteinHuynh/wd-tagger-trainer
- DINOv3 (Meta, licencia aplicable a los pesos): no disponible enlace directo en la información proporcionada
- SigLIP2 (Apache-2.0): no disponible enlace directo en la información proporcionada
- OneTrainer (origen de los adaptadores OFTv2, AGPL-3.0): no disponible enlace directo en la información proporcionada
