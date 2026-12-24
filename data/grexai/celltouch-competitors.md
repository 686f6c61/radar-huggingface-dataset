# grexai/celltouch-competitors

## Resumen

CellTouch competitors es un repositorio de pesos de referencia publicado por grexai que contiene 24 modelos de segmentacion de nucleos en 3D (4 metodos x 2 conjuntos de entrenamiento x 3 folds). Reune reentrenamientos de Cellpose-SAM, Omnipose, StarDist y NucVerse3D sobre exactamente los mismos splits de datos que CellTouch, de modo que las comparaciones del articulo se hagan en igualdad de condiciones. No es un modelo generativo, sino un benchmark reproducible para microscopia light-sheet de cultivos celulares 3D.

El paquete ocupa 10.7 GB e incluye, por cada configuracion, los pesos, un `model.json` con el registro de entrenamiento (volumenes de train/validacion, hiperparametros, versiones de software y commit de codigo), checksums SHA-256 y, en el caso de StarDist y Omnipose, los umbrales optimizados sobre validacion. Tambien aporta `reference_scores.csv`, con metricas por volumen de test (AP, AJI, PQ, SQ, RQ y F1 a IoU 0.5, 0.75 y 0.9) para verificar la reproduccion del articulo.

Su relevancia actual es metodologica: permite auditar resultados de segmentacion de nucleos en volumenes anisotropicos y reutilizar los modelos como linea base en nuevos desarrollos. La licencia es solo para uso no comercial, con terminos upstream encadenados por metodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuatro familias: Cellpose-SAM (fine-tuning de cpsam_v2 con cortes 2D en ejes YX, ZY y ZX); Omnipose 3D (entrenado desde cero, dim=3, nclasses=2, nchan=1); StarDist3D (96 rayos); NucVerse3D (3D U-Net de los autores) |
| Parametros totales | No disponible de forma individual; peso por fold: Cellpose-SAM 1.2 GB, NucVerse3D 460 MB, Omnipose 72 MB, StarDist 5 MB |
| Parametros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | No aplica (modelos de segmentacion de imagen, no de lenguaje) |
| Tipos de cuantizacion | No se documentan cuantizaciones; se distribuyen pesos en precision de entrenamiento/exportacion de cada framework |
| Idiomas soportados | No aplica (entrada visual, sin procesamiento de lenguaje) |
| Licencia | cc-by-nc-4.0-with-upstream-terms (solo uso no comercial); terminos upstream por carpeta: Omnipose NonCommercial License, CC BY-NC 4.0 con avisos BSD-3-Clause (Cellpose), Apache-2.0 (SAM), BSD-3-Clause (StarDist) y MIT (NucVerse3D) |
| Formato de pesos | `cellpose_finetuned`, `omnipose3d` (+ `omnipose3d_mask_threshold.json`), `stardist3d/` (`config.json`, `weights_best.h5`, `thresholds.json`), `nucverse3d/best_model.weights.h5` |

## Arquitectura y entrenamiento

El repositorio agrupa cuatro enfoques distintos de segmentacion de instancias. Cellpose-SAM se obtiene por fine-tuning de `cpsam_v2` aplicado sobre cortes 2D extraidos de los planos YX, ZY y ZX; los mismos pesos se evaluan en dos modos de inferencia, `-3axis` y `-2.5d`. Omnipose se entrena desde cero en 3D con configuracion `dim=3, nclasses=2, nchan=1`. StarDist3D usa 96 rayos con umbrales de probabilidad y NMS optimizados en validacion. NucVerse3D emplea la 3D U-Net publicada por sus autores.

Hay dos conjuntos de entrenamiento. `inhouse` contiene volumenes light-sheet de esferoides (cocultivos HeLa/MRC-5, monocultivos T-47D y 5-8F, esferoides pequenos y mini) en su rejilla anisotropica nativa, con 6 volumenes de entrenamiento y 2 de validacion por fold. `general` anade datos publicos (C. elegans, NucMM raton y pez cebra, BlastoSPIM 1 y 2) remuestreados a una rejilla comun en la que un nucleo ocupa unos 24 voxeles, con 150 volumenes de entrenamiento y 37 de validacion por fold. Todos los metodos recibieron el mismo presupuesto: 70 epocas x 500 pasos, semilla 0. Los volumenes de test no se usaron ni para entrenamiento ni para ajuste de umbrales. Las versiones de software empleadas son cellpose 4.2.1.1 con torch 2.14.1, omnipose 1.1.4 con torch 2.14.1, stardist 0.9.2 con csbdeep 0.8.2 y tensorflow 2.15.1, y tensorflow 2.16.2 con keras 3.12.4 para NucVerse3D. El articulo no documenta uso de RLHF ni DPO, por tratarse de tareas de segmentacion.

## Capacidades

- Segmentacion de instancias de nucleos en 3D sobre volumenes de microscopia light-sheet, con nucleos en contacto.
- Manejo de rejillas anisotropicas nativas (volumenes `inhouse`) y de rejillas remuestreadas isotropas (conjunto `general`).
- Prediccion por cortes 2D en los tres planos ortogonales (Cellpose-SAM `-3axis`) y en modo `-2.5d`.
- Segmentacion 3D nativa desde cero (Omnipose) y basada en rayos (StarDist3D) con umbrales calibrados en validacion.
- Registro reproducible de entrenamiento por modelo (`model.json`) con volumenes usados, hiperparametros y commit de codigo.
- Verificacion de integridad de pesos mediante checksums SHA-256.
- Evaluacion estandarizada con metricas AP, AJI, PQ, SQ, RQ y F1 a IoU 0.5, 0.75 y 0.9.
- No dispone de generacion de texto, tool calling, razonamiento multimodal ni capacidades de lenguaje.

## Casos de uso

- Reproduccion del articulo CellTouch: descargar una configuracion concreta (por ejemplo `stardist-inhouse-fold0`) mediante `snapshot_download` con `allow_patterns` y comparar las metricas obtenidas con las filas de `reference_scores.csv`.
- Linea base para nuevos segmentadores: usar los cuatro metodos ya alineados en splits y presupuesto para medir la mejora de un modelo propio frente a ellos en los mismos volumenes de test.
- Analisis de esferoides en light-sheet: aplicar Cellpose-SAM en modo `-3axis` o `-2.5d` sobre volumenes anisotropicos in-house para contar nucleos y separar instancias en contacto.
- Estudios de generalizacion: entrenar o evaluar con el conjunto `general` (C. elegans, NucMM, BlastoSPIM) y comprobar el comportamiento sobre volumenes con una rejilla comun de unos 24 voxeles por nucleo.
- Seleccion de metodo por coste computacional: preferir StarDist3D (5 MB por fold) u Omnipose (72 MB) cuando la VRAM o el almacenamiento (10.7 GB de repo) son restrictivos frente a Cellpose-SAM (1.2 GB por fold).
- Auditoria de resultados publicados: revisar `model.json` de cada fold para confirmar volumenes de entrenamiento, validacion, hiperparametros, versiones de software y commit de codigo.
- Integracion en pipelines de analisis de imagen: cargar los pesos con las APIs de cellpose, cellpose_omni, stardist o keras y encadenar la inferencia con las metricas de `reference_scores.csv` para validacion continua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio remite a `reference_scores.csv` para consultar las metricas por configuracion y volumen de test (numero de nucleos anotados y predichos, AP medio, AJI, PQ, SQ, RQ y F1 a IoU 0.5, 0.75 y 0.9), pero los valores numericos no aparecen en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Los tamanos de peso por fold son 1.2 GB (Cellpose-SAM), 460 MB (NucVerse3D), 72 MB (Omnipose) y 5 MB (StarDist); la memoria real depende del tamano del volumen de entrada, del batch y de la precision.
- GPU recomendadas: no documentadas. Los ejemplos de carga usan `models.CellposeModel(gpu=True, ...)` para Cellpose-SAM y Omnipose; StarDist y NucVerse3D se cargan con sus APIs de TensorFlow/Keras.
- Encaje en GPU de consumo: no confirmado en la model card. Por tamano de pesos, StarDist (5 MB) y Omnipose (72 MB) son los candidatos mas ligeros; Cellpose-SAM (1.2 GB de pesos mas activaciones) es el mas exigente.
- Opciones de despliegue: APIs nativas de cada framework (cellpose 4.2.1.1 con torch 2.14.1, omnipose 1.1.4 con torch 2.14.1, stardist 0.9.2 con csbdeep 0.8.2 y tensorflow 2.15.1, tensorflow 2.16.2 con keras 3.12.4) y descarga por `huggingface_hub.snapshot_download` con `revision="v1.0.0"`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

El repositorio es en si mismo una comparativa controlada de cuatro metodos. La siguiente tabla resume lo documentado:

| Metodo | Base / arquitectura | Entrenamiento | Software | Peso por fold | Licencia |
|---|---|---|---|---|---|
| Cellpose-SAM | Fine-tuning de `cpsam_v2`, cortes 2D en YX, ZY y ZX | Preentrenado y ajustado | cellpose 4.2.1.1, torch 2.14.1 | 1.2 GB | CC BY-NC 4.0 + avisos BSD-3-Clause (Cellpose) y Apache-2.0 (SAM) |
| Omnipose | 3D, desde cero (`dim=3, nclasses=2, nchan=1`) | Desde cero | omnipose 1.1.4, torch 2.14.1 | 72 MB | Omnipose NonCommercial License (University of Washington) |
| StarDist | StarDist3D, 96 rayos | Desde cero, umbrales en validacion | stardist 0.9.2, csbdeep 0.8.2, tensorflow 2.15.1 | 5 MB | CC BY-NC 4.0 + aviso BSD-3-Clause (StarDist) |
| NucVerse3D | 3D U-Net de los autores | No especificado | tensorflow 2.16.2, keras 3.12.4 | 460 MB | CC BY-NC 4.0 + aviso MIT (NucVerse3D) |

Todos comparten el mismo presupuesto de entrenamiento (70 epocas x 500 pasos, semilla 0) y los mismos splits (`inhouse` y `general`, 3 folds). Los valores de rendimiento comparado estan en `reference_scores.csv` y no se reproducen en la model card.

## Limitaciones y advertencias

- Licencia solo no comercial: el paquete se distribuye como CC BY-NC 4.0 con terminos upstream; para uso comercial de los pesos entrenados por CellTouch hay que contactar con los autores, y para Omnipose con la University of Washington (license@uw.edu).
- Restricciones por subcarpeta: cada metodo conserva su licencia upstream (Omnipose NonCommercial, BSD-3-Clause de Cellpose y StarDist, Apache-2.0 de SAM, MIT de NucVerse3D), por lo que el uso debe respetar los avisos en `LICENSES/`.
- Dominio acotado a microscopia light-sheet de nucleos y esferoides; no hay evidencia de generalizacion fuera de esos datos ni de otras modalidades de imagen.
- El conjunto `inhouse` es pequeno (6 volumenes de entrenamiento y 2 de validacion por fold), lo que limita la variabilidad cubierta; los folds rotan volumenes, pero no hay mas datos independientes.
- Los umbrales de StarDist (probabilidad y NMS) y de Omnipose (mask threshold) se ajustaron solo en validacion; reutilizarlos en datos con otra distribucion puede degradar la calidad.
- La rejilla comun del conjunto `general` asume unos 24 voxeles por nucleo; volumenes con escalas muy distintas requeriran remuestreo.
- Los volumenes de test no se usaron para entrenamiento ni ajuste, pero no hay resultados de benchmarks publicados en la model card; hay que consultar `reference_scores.csv`.
- No hay soporte documentado de cuantizacion, ni datos de latencia o throughput para planificar despliegues en produccion.
- El repositorio pesa 10.7 GB; descargar el conjunto completo puede ser innecesario si solo se necesita una configuracion (usar `allow_patterns`).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/grexai/celltouch-competitors
- Modelo principal CellTouch: https://huggingface.co/grexai/Celltouch
- Articulo (bioRxiv): https://www.biorxiv.org/content/10.64898/2026.11.27.769674v1
- DOI: https://doi.org/10.64898/2026.11.27.769674
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Avisos de licencia upstream en el repositorio: `LICENSES/` (Omnipose-NonCommercial.txt, Cellpose-BSD-3-Clause.txt, SAM-Apache-2.0.txt, StarDist-BSD-3-Clause.txt, NucVerse3D-MIT.txt)
