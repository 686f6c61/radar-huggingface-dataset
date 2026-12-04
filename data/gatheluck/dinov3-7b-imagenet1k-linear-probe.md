# gatheluck/dinov3-7b-imagenet1k-linear-probe

## Resumen

DINOv3 ViT-7B/16 ImageNet-1K Linear probes es un conjunto de cabezas lineales de clasificación entrenadas sobre el backbone congelado facebook/dinov3-vit7b16-pretrain-lvd1689m, un Vision Transformer de Meta de aproximadamente 7.000 millones de parámetros con parches de 16×16. El paquete lo publica el usuario gatheluck (repositorio VisionModelBaselines) como material reproducible para el artículo *Revisiting Vision Model Baselines in the Deep Learning Era*, y no constituye un modelo generativo ni un clasificador autónomo: son únicamente los pesos de una capa lineal con sesgo (4.096 dimensiones de entrada, 1.000 clases de salida) que se aplica sobre el embedding CLS final del backbone, previamente normalizado en L2.

El problema que resuelve es acotado pero relevante para la comunidad de visión por computador: ofrecer sondas lineales (linear probes) con resultados verificables y semillas múltiples sobre ImageNet-1K, de modo que otros investigadores puedan reproducir la evaluación de un backbone de referencia sin reentrenar las cabezas. Se publican tres semillas (0, 1 y 2) con una precisión top-1 media en validación de 86,528 %, 86,544 % y 86,534 % respectivamente, calculada en la partición de 50.000 imágenes con evaluación original a ocho rangos.

Es relevante ahora porque los backbones DINOv3 de Meta se han convertido en referencia para transferencia lineal y tareas densas, y disponer de sondas exactas con hashes SHA-256 y protocolo documentado facilita la comparación justa entre backbones. El repositorio, sin embargo, no incluye los pesos del backbone ni los datos: el usuario debe descargar por separado el modelo oficial de Meta y cumplir la licencia DINOv3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-7B/16) con sonda lineal superpuesta; la cabeza es una capa lineal con sesgo |
| Parametros totales | Backbone de aproximadamente 7.000 millones (no confirmado numericamente en la informacion); la cabeza lineal exportada contiene 2 tensores (peso y sesgo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada 224 × 224 tras redimensionado y recorte central) |
| Tipos de cuantizacion | No disponible; el backbone opera en bfloat16 y las sondas serializadas en float32 |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | DINOv3 License (license: other, license_name: dinov3), con restricciones de uso |
| Formato de pesos | safetensors (un fichero por semilla: seed-0, seed-1, seed-2) |

## Arquitectura y entrenamiento

El backbone es un Vision Transformer de Meta (DINOv3 ViT-7B/16, preentrenado en LVD-1689M) que permanece congelado durante todo el proceso. Sobre él se entrena una única capa lineal con sesgo de 4.096 dimensiones de entrada y 1.000 de salida, inicializada a cero en cada rango y actualizada con gradientes promediados entre rangos. El readout utiliza el embedding CLS final del backbone con normalización L2. El pipeline nativo redimensiona el lado corto a 256 píxeles con interpolación bilineal, aplica un recorte central de 224 × 224 y usa la normalización de ImageNet y el orden de clases de ImageFolder del experimento original.

El entrenamiento de cada sonda se realizó durante 100 épocas (500.400 pasos de optimizador) sobre ImageNet-1K, en el marco del experimento de la Figura 3 de *Revisiting Vision Model Baselines in the Deep Learning Era*. La evaluación reportada corresponde al split de validación de 50.000 imágenes con el bucle original a ocho rangos; la comprobación de exportación utilizó tres imágenes reales por semilla y verificó que la sonda final guardada y la recargada producían logits idénticos en las 1.000 clases. No se documentan detalles adicionales de optimizador, tasa de aprendizaje ni composición del dataset más allá de ImageNet-1K, por lo que esos datos deben considerarse no disponibles en la información proporcionada.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1K mediante sonda lineal sobre el embedding CLS del backbone DINOv3 ViT-7B/16.
- Extracción de representaciones visuales de propósito general a través del backbone congelado (transferencia lineal).
- Reproducibilidad de la evaluación: tres semillas independientes con hashes SHA-256 verificables.
- No soporta generación de texto, razonamiento, código, matemáticas ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües ni de audio.
- Sin modo thinking ni decodificación especulativa (no es un modelo autoregresivo).

## Casos de uso

- Evaluación comparativa de backbones: usar la sonda lineal como referencia fija para medir la calidad de representaciones de un backbone candidato en ImageNet-1K sin reentrenar cabezas, aprovechando las tres semillas para estimar varianza.
- Reproducción de resultados académicos: replicar la Tabla de la Figura 3 de *Revisiting Vision Model Baselines in the Deep Learning Era* con los mismos pesos y protocolo documentado, verificando integridad mediante los hashes SHA-256.
- Baseline en pipelines de investigación: servir como punto de partida para experimentos de transferencia lineal donde se sustituye la sonda por una nueva cabeza y se compara contra este resultado de 86,5 % top-1.
- Validación de infraestructura de inferencia: comprobar que un despliegue del backbone DINOv3 en bfloat16 produce embeddings compatibles con la sonda, usando las tres imágenes de verificación descritas en la model card.
- Docencia y formación: ilustrar el concepto de linear probe y de backbone congelado con un caso real, reproducible y con métricas publicadas.
- Auditoría de licencias y trazabilidad: integrar el paquete en un catálogo interno de modelos donde se exige documentación de licencia DINOv3, avisos (NOTICE) y procedencia del backbone.

## Benchmarks y rendimiento

| Semilla | Top-1 medio (%) en validación de 50.000 imágenes (evaluación original a 8 rangos) | Fichero |
|---|---:|---|
| 0 | 86,52800 | seed-0.safetensors |
| 1 | 86,54400 | seed-1.safetensors |
| 2 | 86,53400 | seed-2.safetensors |

No se han publicado en la información disponible resultados de otros benchmarks (por ejemplo, tareas densas, detección o segmentación) ni comparaciones numéricas con otros backbones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el backbone de aproximadamente 7.000 millones de parámetros en bfloat16 requiere del orden de decenas de GB, pero no se confirma cifra en la model card.
- GPU recomendadas: no disponible; el protocolo original usa autocast bfloat16 en GPU, sin especificar modelo.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del backbone hace improbable su ejecución completa en GPU de consumo sin cuantización o paralelismo, pero no se aporta dato.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama ni TGI); la carga de la sonda se realiza con safetensors.torch.load_file.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/dinov3-7b-imagenet1k-linear-probe (este) | Backbone ~7B + cabeza lineal | 224 × 224 | 86,53 % top-1 medio (3 semillas) | DINOv3 License | Hugging Face, pesos de sonda únicamente |
| facebook/dinov3-vit7b16-pretrain-lvd1689m | ~7B | 224 × 224 (nativo) | No disponible en esta información | DINOv3 License | Hugging Face (backbone oficial de Meta) |
| Otras sondas lineales sobre backbones ViT de escala similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría más allá del backbone base.

## Limitaciones y advertencias

- El paquete no incluye el backbone: sin descargar facebook/dinov3-vit7b16-pretrain-lvd1689m por separado, los ficheros safetensors no son utilizables.
- Solo clasifica en las 1.000 clases de ImageNet-1K y en el orden de clases de ImageFolder del experimento original; cualquier otro etiquetado requiere remapeo manual.
- No es un modelo generativo ni conversacional: no admite prompts de texto, tool calling ni razonamiento.
- La evaluación completa no se repitió para este paquete; la verificación de exportación se limitó a tres imágenes por semilla, por lo que puede haber divergencias menores no detectadas.
- Riesgo de sesgo heredado de ImageNet-1K y del backbone DINOv3; no se documentan análisis de sesgo específicos.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas fuera de la distribución de entrenamiento.
- La licencia DINOv3 incluye restricciones de uso; es obligatorio revisar LICENSE y NOTICE antes de cualquier uso comercial.
- El repositorio figura con 0 descargas y 0 likes, y un tamaño de 0,0 GB, lo que sugiere que los pesos pueden no estar materializados o que el paquete es meramente referencial; conviene verificar la disponibilidad real de los ficheros.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-imagenet1k-linear-probe
- Backbone oficial de Meta: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m/tree/b80367753773648a6793235ab9c65cdbb029506f
- Protocolo del experimento: https://github.com/gatheluck/VisionModelBaselines/blob/7329a77fa924ad5ad48f38d20e016256da8f87d1/docs/current_protocols/BASIC5_LINEAR_v1.md
- Licencia DINOv3: ./LICENSE (incluida en el repositorio)
- Avisos y agradecimientos: ./NOTICE (incluido en el repositorio)
- Configuración de tareas: ./task_config.json (incluida en el repositorio)
