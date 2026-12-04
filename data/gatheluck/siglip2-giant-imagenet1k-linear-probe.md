# gatheluck/siglip2-giant-imagenet1k-linear-probe

## Resumen

SigLIP 2 Giant ImageNet-1K linear probes es un conjunto de tres cabezas de clasificación lineal entrenadas sobre el codificador de visión congelado de google/siglip2-giant-opt-patch16-384. Lo desarrolla el equipo de gatheluck como parte del experimento de linear probing sobre ImageNet-1K recogido en la figura 3 del trabajo "Revisiting Vision Model Baselines in the Deep Learning Era". No es un modelo generativo ni un clasificador entrenado de extremo a extremo: es un artefacto de evaluación que permite reproducir un baseline de clasificación de imágenes con el backbone oficial de Google.

Cada fichero contiene únicamente la capa lineal de 1.000 clases y su sesgo, entrenada durante 100 épocas (500.400 pasos) con una semilla distinta (0, 1 y 2). El codificador de visión permanece congelado en todo momento, de modo que el repo no redistribuye los pesos del modelo base, sino solo las cabezas entrenadas. El resultado agregado de las tres semillas es un top-1 de 84,61 ± 0,01 % sobre las 50.000 imágenes de validación de ILSVRC 2012.

Su relevancia es metodológica: proporciona un punto de referencia reproducible y con varianza entre semillas para comparar backbones de visión en el régimen de linear probing, con verificación byte a byte de los tensores exportados y comprobación de que los logits coinciden con el checkpoint nativo sobre imágenes de validación. La licencia MIT de las cabezas facilita su reutilización en experimentos académicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza lineal (Linear 1536 → 1000) sobre codificador de visión SigLIP 2 Giant congelado (ViT, patch 16, entrada 384) |
| Parametros totales | 1.537.000 en la cabeza (1536 × 1000 + 1000 sesgos); el backbone no se incluye en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224 × 224 en evaluación, backbone nativo a 384) |
| Tipos de cuantizacion | no disponible (pesos exportados en float32) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT (cabezas); el backbone Google se distribuye por separado |
| Formato de pesos | safetensors (tres ficheros, uno por semilla) |

## Arquitectura y entrenamiento

La arquitectura es un clasificador lineal puro: una capa `torch.nn.Linear(1536, 1000)` aplicada sobre la característica visual agrupada (MAP-pooled) del codificador SigLIP 2 Giant, normalizada con L2 antes de la proyección. El backbone es un ViT de Google con patch de 16 píxeles y resolución nativa de 384, cuyos pesos permanecen congelados; el repositorio solo publica las cabezas. El protocolo de evaluación fija el redimensionado del lado corto a 256 con interpolación bicúbica, recorte central de 224 × 224 y normalización con media y desviación típica de 0,5 por canal, con interpolación de los embeddings de posición a la rejilla de entrada.

El entrenamiento consistió en 100 épocas (500.400 pasos) de linear probing sobre ImageNet-1K, con tres semillas independientes. La validación se realizó sobre las 50.000 imágenes de ILSVRC 2012, obteniendo top-1 de 84,606 %, 84,616 % y 84,618 % para las semillas 0, 1 y 2 respectivamente (media 84,61 ± 0,01 %). La exportación se verificó comparando los dos tensores float32 con los bytes de origen tras recargar y comprobando que los 1.000 logits de tres imágenes de validación coincidían exactamente con el checkpoint nativo, con un total de nueve pares imagen-semilla. No se emplearon RLHF, DPO ni datos adicionales más allá de ImageNet-1K para las cabezas.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1K mediante una cabeza lineal sobre características congeladas.
- Extracción de características visuales a través del backbone SigLIP 2 Giant (no incluido en el repo, debe descargarse aparte).
- Evaluación reproducible de baselines de visión en régimen de linear probing, con tres semillas para estimar varianza.
- Verificación de integridad de pesos mediante hashes SHA-256 publicados por semilla.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni procesamiento de texto.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Reproducción de baselines académicos: permite replicar el resultado de la figura 3 del paper con el backbone oficial fijado a una revisión concreta, usando las tres semillas para reportar media y desviación típica.
- Comparación de codificadores de visión: sirve como referencia fija de linear probing para medir si un nuevo backbone mejora el top-1 de 84,61 % sobre ImageNet-1K en las mismas condiciones de preprocesado.
- Validación de pipelines de evaluación: los hashes SHA-256 y la comprobación de logits permiten auditar que la integración del backbone y la cabeza produce resultados idénticos al checkpoint nativo.
- Docencia y experimentación con linear probing: el repositorio aísla la cabeza del backbone, lo que facilita explicar y experimentar con el régimen de evaluación congelado sin reentrenar el codificador.
- Clasificación de imágenes en producción de bajo coste: al ser una capa lineal de 1,5 M de parámetros, el coste de inferencia adicional sobre el backbone es despreciable, útil para prototipos de etiquetado de 1.000 clases.
- Auditoría de robustez entre semillas: la variación de 0,01 % entre semillas permite cuantificar la sensibilidad del baseline a la inicialización en estudios de reproducibilidad.

## Benchmarks y rendimiento

| Semilla | Top-1 validación ImageNet-1K (%) |
|---|---:|
| 0 | 84,606 |
| 1 | 84,616 |
| 2 | 84,618 |
| Media ± desviación | 84,61 ± 0,01 |

Evaluación sobre las 50.000 imágenes de validación de ILSVRC 2012 con el backbone oficial fijado a la revisión indicada. No se han publicado en la información disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- La cabeza lineal ocupa unos pocos megabytes (1,5 M de parámetros en float32); el coste real de VRAM lo determina el backbone SigLIP 2 Giant, que debe cargarse por separado.
- El backbone Giant con entrada 224 × 224 requiere una GPU con memoria suficiente para un ViT de gran tamaño; no se dispone de cifras exactas de VRAM en la información proporcionada.
- GPU recomendadas para el backbone: A100 o H100 para lotes grandes; una RTX 4090 puede alojar el modelo en precisión reducida, aunque no se confirman cifras concretas.
- Despliegue: el ejemplo oficial usa PyTorch y safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/siglip2-giant-imagenet1k-linear-probe | 1,5 M (cabeza) + backbone Giant | 224 × 224 en evaluación | 84,61 ± 0,01 % top-1 | MIT (cabezas) | Hugging Face |
| google/siglip2-giant-opt-patch16-384 | Backbone Giant | 384 nativo | no disponible en esta ficha | según Google | Hugging Face |
| Otras cabezas de linear probing sobre ImageNet-1K | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Solo clasifica 1.000 clases de ImageNet-1K; no es un modelo de propósito general ni generativo.
- Requiere el backbone google/siglip2-giant-opt-patch16-384 en la revisión fijada; usar otra revisión puede invalidar la reproducibilidad de los logits.
- El preprocesado es estricto (redimensionado a 256, recorte central 224 × 224, normalización 0,5); desviarse de él altera los resultados.
- Los índices de clase siguen el orden de ImageFolder del entrenamiento, no necesariamente el orden estándar de ImageNet.
- Riesgo de sesgos heredados del backbone y del dataset ImageNet-1K; no se documentan análisis de sesgo específicos.
- No apto para uso comercial directo sin revisar la licencia del backbone de Google, que se distribuye por separado y no está cubierta por la MIT de las cabezas.
- El repositorio no incluye los pesos del codificador de visión; el tamaño del repo es de 0,0 GB.
- No hay información sobre cuantización, latencia ni throughput en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/siglip2-giant-imagenet1k-linear-probe
- Backbone base: https://huggingface.co/google/siglip2-giant-opt-patch16-384/tree/1c8015dd461630ba471a9e1a382c80dbb8d3a0a0
- Protocolo de linear probing: https://github.com/gatheluck/VisionModelBaselines/blob/7329a77fa924ad5ad48f38d20e016256da8f87d1/docs/current_protocols/BASIC5_LINEAR_v1.md
- Repositorio del proyecto: https://github.com/gatheluck/VisionModelBaselines
