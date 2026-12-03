# grexai/celltouch-competitors

## Resumen

CellTouch competitor models es un repositorio de pesos de referencia publicado por grexai que reúne cuatro métodos de segmentación de núcleos celulares en 3D (Cellpose-SAM, Omnipose, StarDist y NucVerse3D) reentrenados sobre los mismos particionados de datos que el modelo CellTouch. El objetivo es permitir una comparación justa: cada método se ha entrenado con el mismo presupuesto, las mismas particiones y el mismo protocolo de validación, de modo que las puntuaciones reportadas en el paper de CellTouch sean reproducibles y auditables.

El repositorio contiene 24 modelos (4 métodos × 2 conjuntos de entrenamiento × 3 folds) y ocupa 10,7 GB. No es un modelo generativo ni un LLM: son pesos de segmentación de instancias para microscopía de light-sheet, orientados a la detección y delineado de núcleos en volúmenes 3D anisótropos. Es relevante para investigadores en biología computacional que necesiten reproducir benchmarks de segmentación nuclear o reutilizar estos pesos como línea base en sus propias comparativas.

La licencia es MIT y el repositorio incluye registros de entrenamiento (`model.json`), sumas de verificación (`checksums.json`) y un CSV de puntuaciones de referencia (`reference_scores.csv`) que permite verificar que los pesos descargados reproducen los resultados del paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuatro métodos distintos: Cellpose-SAM (fine-tuned desde cpsam_v2, slices 2D en YX/ZY/ZX), Omnipose 3D (desde cero, dim=3, nclasses=2, nchan=1), StarDist3D (96 rayos), NucVerse3D (U-Net 3D de los autores) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Cellpose: `cellpose_finetuned`; Omnipose: `omnipose3d` + `omnipose3d_mask_threshold.json`; StarDist: `stardist3d/` (`config.json`, `weights_best.h5`, `thresholds.json`); NucVerse3D: `best_model.weights.h5` |

## Arquitectura y entrenamiento

El repositorio agrupa cuatro arquitecturas heterogéneas. Cellpose-SAM parte de `cpsam_v2` y se afina con slices 2D extraídos de los planos YX, ZY y ZX (cellpose 4.2.1.1, torch 2.14.1, 1,2 GB por fold). Omnipose se entrena desde cero en 3D con `dim=3, nclasses=2, nchan=1` (omnipose 1.1.4, torch 2.14.1, 72 MB por fold). StarDist emplea StarDist3D con 96 rayos y umbrales optimizados en validación (stardist 0.9.2, csbdeep 0.8.2, tensorflow 2.15.1, 5 MB por fold). NucVerse3D usa la U-Net 3D de los autores (tensorflow 2.16.2, keras 3.12.4, 460 MB por fold).

Los conjuntos de entrenamiento son dos. `inhouse` contiene volúmenes de esferoides en light-sheet (cocultivos HeLa/MRC-5, monocultivos T-47D y 5-8F, esferoides pequeños y mini) sobre su rejilla anisótropa nativa, con 6 volúmenes de entrenamiento y 2 de validación por fold (split por dominio, los folds rotan los volúmenes). `general` añade datos públicos (C. elegans, NucMM ratón y pez cebra, BlastoSPIM 1 y 2) remuestreados a una rejilla común en la que un núcleo ocupa unos 24 vóxeles, con 150 volúmenes de entrenamiento y 37 de validación por fold. Todos los métodos recibieron el mismo presupuesto de 70 épocas × 500 pasos, semilla 0, y sus propios ajustes de normalización y post-procesado se registran en `model.json`. Los umbrales que cada método ajusta (probabilidad y NMS en StarDist, umbral de máscara en Omnipose) se eligieron solo sobre validación; los volúmenes de test nunca se usaron para entrenamiento ni ajuste.

## Capacidades

- Segmentación de instancias de núcleos celulares en volúmenes 3D de microscopía light-sheet.
- Detección y delineado de núcleos individuales con salida por instancia (no solo semántica).
- Cellpose-SAM aporta dos modos de inferencia sobre los mismos pesos: `-3axis` (slices en tres ejes) y `-2.5d`.
- Omnipose 3D ofrece segmentación volumétrica directa con umbral de máscara ajustable.
- StarDist3D modela núcleos como estrellas de 96 rayos, adecuado para formas convexas.
- NucVerse3D implementa una U-Net 3D para segmentación volumétrica.
- Soporte de tool calling / function calling: no aplica.
- Soporte de agentes y multi-step reasoning: no aplica.
- Capacidades multilingües: no aplica.
- Capacidades especiales: registro de entrenamiento reproducible (`model.json`), sumas de verificación sha256 y CSV de puntuaciones de referencia para validar la reproducción del paper.

## Casos de uso

- Reproducción de benchmarks del paper de CellTouch: descargar los pesos de un fold concreto y ejecutar la inferencia para comprobar que las métricas coinciden con `reference_scores.csv`, garantizando la trazabilidad de la comparativa.
- Línea base en nuevos papers de segmentación nuclear: usar estos 24 modelos como competidores ya entrenados y ajustados bajo un protocolo común, evitando reentrenar desde cero.
- Segmentación de esferoides en light-sheet: emplear los modelos del conjunto `inhouse` para volúmenes anisótropos de cocultivos HeLa/MRC-5 o monocultivos T-47D y 5-8F sobre su rejilla nativa.
- Segmentación con datos públicos: usar los modelos del conjunto `general` (C. elegans, NucMM, BlastoSPIM) para volúmenes remuestreados a una rejilla común de núcleos de unos 24 vóxeles.
- Selección de método por coste computacional: StarDist (5 MB) y Omnipose (72 MB) permiten iterar rápido en GPU de consumo, mientras que Cellpose-SAM (1,2 GB) y NucVerse3D (460 MB) se reservan para comparativas de mayor capacidad.
- Validación cruzada de pipelines: los tres folds por método y conjunto permiten estimar la varianza de las métricas de segmentación entre particiones y detectar sobreajuste al split.
- Auditoría de resultados publicados: los `checksums.json` y los registros de hiperparámetros permiten verificar la integridad de los pesos y la configuración exacta de cada experimento.

## Benchmarks y rendimiento

El repositorio incluye `reference_scores.csv` con una fila por configuración de modelo y volumen de test, con número de núcleos anotados y predichos, y métricas mean AP, AJI, PQ, SQ, RQ y F1 a IoU 0,5, 0,75 y 0,9. Sin embargo, los valores numéricos concretos no se incluyen en la información proporcionada; solo se describe la estructura del CSV. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; depende del tamaño de los volúmenes de entrada y del método. StarDist (5 MB de pesos) y Omnipose (72 MB) son los más ligeros; Cellpose-SAM (1,2 GB) y NucVerse3D (460 MB) requieren más memoria.
- GPU recomendadas: no disponible. Los ejemplos de carga usan `gpu=True` en Cellpose y Omnipose, y TensorFlow/Keras para StarDist y NucVerse3D.
- ¿Cabe en GPU de consumo? StarDist y Omnipose son candidatos claros por tamaño de pesos; Cellpose-SAM y NucVerse3D probablemente también, pero no se especifica VRAM mínima.
- Opciones de despliegue: cellpose 4.2.1.1, omnipose 1.1.4, stardist 0.9.2 con csbdeep 0.8.2, tensorflow 2.15.1/2.16.2 y keras 3.12.4, según el método. Descarga vía `huggingface_hub.snapshot_download` con `allow_patterns`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamaño por fold | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cellpose-SAM (este repo) | Fine-tuned desde cpsam_v2, slices 2D en 3 ejes | 1,2 GB | MIT | Hugging Face |
| Omnipose (este repo) | 3D desde cero, dim=3 | 72 MB | MIT | Hugging Face |
| StarDist3D (este repo) | StarDist3D, 96 rayos | 5 MB | MIT | Hugging Face |
| NucVerse3D (este repo) | U-Net 3D de los autores | 460 MB | MIT | Hugging Face |

No se dispone de datos de rendimiento numérico para comparar entre sí en la información proporcionada; la comparativa cuantitativa está en `reference_scores.csv`, que no se incluye con valores en esta ficha.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso; cualquier uso fuera de segmentación de imágenes es inadecuado.
- Los pesos están entrenados específicamente para núcleos en light-sheet; su generalización a otras modalidades (confocal, expansion microscopy) o a otros tipos celulares no está garantizada.
- El conjunto `inhouse` es limitado (6 volúmenes de entrenamiento por fold), lo que puede provocar sobreajuste al dominio y alta varianza entre folds.
- El conjunto `general` remuestrea datos públicos a una rejilla común de ~24 vóxeles por núcleo; el rendimiento sobre resoluciones nativas distintas puede degradarse.
- Los umbrales de post-procesado se ajustaron solo en validación; en producción conviene recalibrarlos sobre datos propios.
- Riesgo de falsos positivos/negativos en núcleos solapados o con formas no convexas (especialmente StarDist, que asume formas estrelladas).
- Aunque la licencia es MIT, se recomienda citar el paper de CellTouch y los papers originales de Cellpose-SAM, Omnipose, StarDist y NucVerse3D.
- El repositorio ocupa 10,7 GB; la descarga selectiva por `allow_patterns` es necesaria para no bajar los 24 modelos completos.

## Enlaces

- Hugging Face: https://huggingface.co/grexai/celltouch-competitors
- Modelo CellTouch: https://huggingface.co/grexai/Celltouch
- Cellpose: https://github.com/MouseLand/cellpose
- Omnipose: https://github.com/kevinjohncutler/omnipose
- StarDist: https://github.com/stardist/stardist
- NucVerse3D: no disponible en la información proporcionada
- Paper de CellTouch: no disponible en la información proporcionada
