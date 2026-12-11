# AntoniusJeffri/indonesian-multimodal-hoax-detection

## Resumen

El repositorio `AntoniusJeffri/indonesian-multimodal-hoax-detection` contiene un conjunto de cabeceras de clasificación (no un modelo completo) para detectar desinformación política en indonesio a partir de pares imagen-texto. Lo desarrolla Antonius Jeffri y se apoya en codificadores públicos congelados: IndoBERT (`indobenchmark/indobert-base-p1`), ResNet-18 y EfficientNet-B0 de torchvision, y una característica de similitud imagen-texto basada en CLIP. La tarea es clasificación binaria: `hoax=0`, `real=1`, con umbral 0,5.

La relevancia del artefacto es metodológica más que de escala: demuestra que una fusión multimodal ligera (cabeceras de 0,3 a 7 MB sobre encoders congelados) alcanza un macro-F1 de 0,974 en test agrupado y 0,962 en un conjunto de despliegue auditado de 241 pares. El conjunto de test son 421 pares con partición agrupada, evitando que duplicados cercanos, eventos compartidos, imágenes o afirmaciones crucen entre splits.

Conviene subrayar que no es un modelo autónomo: requiere descargar los pesos de los encoders por separado y cargar las clases de arquitectura (`Fusion`, `Unimodal`, `Bilstm`) desde el repositorio de GitHub del autor. Está pensado como ayuda de triaje para verificadores humanos, nunca como veredicto automático de veracidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusión multimodal: encoder de texto IndoBERT + encoder visual CNN (ResNet-18 o EfficientNet-B0) + característica CLIP de similitud imagen-texto, con cabecera de clasificación |
| Parametros totales | No disponible (las cabeceras pesan entre 0,3 y 7 MB; los encoders son externos y congelados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limitada por IndoBERT base, no especificada en la información) |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | Indonesio (`id`) |
| Licencia | No disponible |
| Formato de pesos | `.pt` (PyTorch, cargables con `torch.load(..., weights_only=True)`); incluye `contract.json`, `test_predictions.csv`, `vocabulary.json` y `train_only_statistics.json` |

## Arquitectura y entrenamiento

El sistema es un ensamblaje de tres variantes de fusión. La variante final (DL-B2) combina IndoBERT para título, cuerpo y texto OCR con ResNet-18 para la imagen y una característica de similitud coseno CLIP; la variante DL-B3 sustituye ResNet-18 por EfficientNet-B0; DL-B1 usa una BiLSTM en lugar de IndoBERT. Existen además variantes unimodales de solo texto (BiLSTM e IndoBERT) y de solo imagen (ResNet-18 y EfficientNet-B0), lo que permite ablaciones controladas. Los encoders están congelados y fijados por revisión (IndoBERT en `c2cd0b5`), con hashes SHA-256 registrados en cada `contract.json`.

El entrenamiento se realiza únicamente sobre las cabeceras. Las estadísticas de normalización de la característica CLIP y los pesos de clase se calculan solo sobre el split de entrenamiento (`train_only_statistics.json`), lo que evita fuga de información. La selección de modelo se hizo exclusivamente con macro-F1 de validación. El conjunto de test (421 pares) usa partición agrupada para impedir que duplicados cercanos, eventos, imágenes o afirmaciones compartidas crucen entre splits; el conjunto de despliegue (241 pares) se recogió y auditó de forma independiente. No se documenta en la información disponible el volumen de datos de entrenamiento, la composición del corpus ni si hubo ajuste por RLHF o DPO (no aplica en un clasificador de este tipo).

## Capacidades

- Clasificación binaria de desinformación (hoax frente a real) en pares imagen-texto de contenido político indonesio.
- Procesamiento conjunto de título, cuerpo, texto extraído por OCR e imagen.
- Variantes unimodales de texto (BiLSTM, IndoBERT) y de imagen (ResNet-18, EfficientNet-B0) para diagnóstico y ablación.
- Extracción de características de similitud imagen-texto mediante CLIP como señal auxiliar de fusión.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un clasificador, no un modelo generativo).
- Capacidades multilingües: no; solo indonesio.
- Capacidades especiales: umbral de decisión fijo en 0,5 y mapeo de etiquetas explícito (`hoax=0`, `real=1`); no dispone de modo de razonamiento ni de visión generativa.

## Casos de uso

- Triaje previo en redacciones de verificación: el clasificador puntúa pares titular-cuerpo-imagen y prioriza los candidatos con mayor probabilidad de hoax para revisión humana, reduciendo el volumen inicial de la cola de trabajo.
- Monitorización de campañas políticas en redes: integrado en un pipeline que recoja publicaciones con imagen y texto OCR, permite filtrar automáticamente contenido sospechoso durante periodos electorales en Indonesia.
- Investigación académica sobre desinformación multimodal: las variantes unimodales y de fusión permiten medir la contribución relativa de texto e imagen, útil para estudiar si el sesgo de fuente domina la señal.
- Auditoría de bases de datos de fact-checking: el modelo puede reetiquetar o señalar discrepancias en corpus existentes, siempre con revisión posterior por el bajo rendimiento en eventos no vistos (macro-F1 en torno a 0,82).
- Filtro de segunda etapa en plataformas de moderación: dado su tamaño reducido (cabeceras de pocos MB sobre encoders congelados), se puede desplegar en CPU junto a los encoders en un servicio ligero de preclasificación.
- Docencia y reproducción de experimentos: los contratos con revisiones y hashes fijados permiten reproducir exactamente los resultados publicados en el repositorio de GitHub.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (macro-F1):

| Ruta | Modelo | Entrada de texto | Macro-F1 test agrupado | Macro-F1 despliegue |
|---|---|---|---|---|
| `R2_title_body_OCR/DL-B2` | IndoBERT + ResNet-18 + CLIP (final) | título + cuerpo + OCR | 0,974 | 0,962 |
| `R2_title_body_OCR/DL-B3` | IndoBERT + EfficientNet-B0 + CLIP | título + cuerpo + OCR | 0,971 | 0,970 |
| `R2_title_body_OCR/DL-B1` | BiLSTM + ResNet-18 + CLIP | título + cuerpo + OCR | 0,936 | 0,911 |
| `R2_title_OCR/DL-B1/B2/B3` | mismos tres diseños | título + OCR | 0,916 / 0,928 / 0,947 | 0,849 / 0,920 / 0,936 |
| `unimodal/U-T1` | BiLSTM, solo texto | título + cuerpo + OCR | 0,926 | 0,895 |
| `unimodal/U-T2` | IndoBERT, solo texto | título + cuerpo + OCR | 0,959 | 0,958 |
| `unimodal/U-I1` | ResNet-18, solo imagen | ninguna | 0,856 | 0,922 |
| `unimodal/U-I2` | EfficientNet-B0, solo imagen | ninguna | 0,863 | 0,886 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no tratarse de un modelo generativo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; las cabeceras son de 0,3 a 7 MB, pero hay que sumar IndoBERT base, ResNet-18 o EfficientNet-B0 y el extractor CLIP, que dominan el consumo.
- GPU recomendadas: cualquier GPU con suficiente memoria para los encoders congelados (por ejemplo, RTX 3090, RTX 4090, A100, H100); también es viable en CPU para inferencia por lotes pequeños dado el tamaño de los encoders.
- Cabe en GPU de consumo: sí, con los encoders en precisión completa o media; no se documentan requisitos exactos.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` con `weights_only=True`) y el código de inferencia de `app/app.py`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de clasificador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DL-B2) | Cabeceras de 0,3-7 MB + encoders congelados | No disponible | Macro-F1 0,974 test / 0,962 despliegue | No disponible | Hugging Face + GitHub |
| IndoBERT solo texto (U-T2, misma familia) | Base IndoBERT | No disponible | Macro-F1 0,959 test / 0,958 despliegue | Según IndoBERT | Hugging Face |
| ResNet-18 solo imagen (U-I1, misma familia) | ResNet-18 | No aplica | Macro-F1 0,856 test / 0,922 despliegue | Según torchvision | Hugging Face |

No se dispone de información sobre modelos externos comparables de detección de hoax multimodal en indonesio; indicar "no disponible" para esa comparación.

## Limitaciones y advertencias

- El rendimiento cae en eventos no vistos: macro-F1 en torno a 0,82 y recall de hoax en torno a 0,79 en una retención con eventos novedosos.
- Las etiquetas siguen la fuente de recolección y no se eliminaron los sellos de verificación dentro de las imágenes, por lo que el modelo puede aprender señales de la fuente en lugar del contenido.
- El modelo se apoya mayoritariamente en el texto: IndoBERT solo texto no es significativamente peor que la fusión multimodal, lo que cuestiona el valor añadido de la imagen.
- Cobertura limitada a contenido político indonesio de un único periodo temporal.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Riesgo de alucinación y de veredictos erróneos: debe usarse como ayuda de triaje para verificadores humanos, nunca como veredicto automático de veracidad ni como decisión de moderación.
- El repositorio de Hugging Face no incluye los pesos de los encoders; hay que descargarlos por separado y respetar sus revisiones y hashes para reproducir resultados.

## Enlaces

- Hugging Face: https://huggingface.co/AntoniusJeffri/indonesian-multimodal-hoax-detection
- GitHub (código, notebooks y write-up): https://github.com/AntoniusJeffri/indonesian-multimodal-hoax-detection
- Código de inferencia: https://github.com/AntoniusJeffri/indonesian-multimodal-hoax-detection/blob/main/app/app.py
- Modelo base IndoBERT: https://huggingface.co/indobenchmark/indobert-base-p1
