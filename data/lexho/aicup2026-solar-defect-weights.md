# LexHo/aicup2026-solar-defect-weights

## Resumen

El repositorio `LexHo/aicup2026-solar-defect-weights` no es un modelo fundacional de lenguaje, sino una coleccion de pesos de modelos de vision por computador orientados a la deteccion y clasificacion de defectos en paneles solares a partir de imagenes termicas (IR) y de espectro visible (EO). Lo publica el usuario LexHo como artefacto asociado a una solucion de competicion (AICUP 2026) cuyo codigo vive en el repositorio `Jadiouo/aicup2026-solar-defect` en GitHub.

El paquete agrupa 130 ficheros `.pt` (aproximadamente 8,4 GB, con un repositorio de 9,0 GB) organizados en cuatro carpetas: `detection/` con detectores Ultralytics YOLO (modulos EO/IR, detector de grietas y modelo geometrico EO), `hotspot/` con clasificadores de puntos calientes y redes CNN, `hotspot_branch/` con clasificadores ConvNeXt-T y un detector YOLOv8s, y `ranking/` con modelos de ranking basados en nnPU y RECT sobre senales FUSE.

Es relevante para desarrolladores e investigadores que trabajen en inspeccion automatica de infraestructura fotovoltaica con imagenes termicas, y como referencia de un pipeline completo de vision (deteccion, clasificacion, ranking) entrenado para una competicion. No se trata de un modelo generativo ni de un LLM: no hay arquitectura transformer de lenguaje, ni contexto, ni capacidades de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de detectores Ultralytics YOLO (YOLOv8s y otros), clasificadores ConvNeXt-T (timm) y CNNs propias; modelos de ranking nnPU y RECT sobre senales FUSE |
| Parametros totales | No disponible (130 ficheros `.pt`; el tamano agregado es de unos 8,4 GB, no se detalla el numero de parametros por fichero) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; los ficheros de reentrenamiento y `hotspot_branch/` almacenan pesos en fp16 dentro de un diccionario `{"state_dict": fp16, "meta": {...}}` |
| Idiomas soportados | No aplica (modelo de vision); la documentacion esta en chino tradicional (`zh`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` de PyTorch (`state_dict` puro en `orig_*.pt`; diccionario con `state_dict` y `meta` en `retrain_*.pt` y `hotspot_branch/`); los detectores Ultralytics se cargan con `YOLO(path)` |

## Arquitectura y entrenamiento

El repositorio no contiene un unico modelo, sino un conjunto de componentes de un pipeline de vision para inspeccion de paneles solares. La carpeta `detection/` incluye 10 ficheros (0,39 GB) con detectores Ultralytics YOLO para modulos EO/IR, un detector de grietas y un modelo geometrico EO. La carpeta `hotspot/` reune 103 ficheros (7,0 GB) con siete clasificadores de puntos calientes reentrenados, una CNN propia reentrenada (`cnn_em`), un modelo F2A reentrenado y los pesos iniciales T4 mas una CNN de contexto en su version original. La carpeta `hotspot_branch/` contiene 13 ficheros (0,66 GB) con dos clasificadores ConvNeXt-T reentrenados (6 ficheros cada uno) y un detector YOLOv8s de modulos en version original. La carpeta `ranking/` incluye 4 ficheros (0,43 GB) con modelos nnPU y RECT sobre senales FUSE.

No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo tecnicas de ajuste como RLHF o DPO, algo que no aplica a modelos de vision. La model card remite a `WEIGHTS.md` y `THIRD_PARTY.md` del repositorio de GitHub para conocer que ficheros son originales, cuales son reentrenamientos posteriores a la competicion y cuanto difieren sus puntuaciones. Se indica explicitamente que parte de los datos de entrenamiento de algunos clasificadores de `hotspot/` proviene de conjuntos externos marcados como no comerciales o de licencia incierta, por lo que conviene revisar la seccion 4 de `THIRD_PARTY.md` antes de usar esos pesos.

## Capacidades

- Deteccion de modulos y defectos en imagenes de paneles solares en espectro visible (EO) e infrarrojo (IR) mediante detectores YOLO.
- Deteccion de grietas (crack detector) en imagenes de paneles.
- Clasificacion de puntos calientes (hotspots) con multiples clasificadores, incluidos ConvNeXt-T y CNNs propias.
- Modelado geometrico EO para localizacion y encuadre de modulos.
- Ranking de candidatos mediante nnPU (positive-unlabeled) y RECT sobre senales FUSE.
- Carga de pesos verificable mediante sumas SHA-256 incluidas en el repositorio (`SHA256SUMS` en `weights/`, `hotspot/` y `hotspot_branch/`).
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, tool calling, capacidades de agente ni soporte multilingue: es un conjunto de modelos de vision.

## Casos de uso

- Inspeccion termica de plantas fotovoltaicas: los clasificadores de `hotspot/` permiten identificar puntos calientes en imagenes IR, un indicador habitual de celdas defectuosas o conexiones degradadas, y priorizar revisiones de mantenimiento.
- Deteccion automatica de grietas en modulos: el detector de grietas de `detection/` se puede integrar en un pipeline de control de calidad para marcar modulos con microfisuras tras transporte o instalacion.
- Localizacion geometrica de modulos en imagenes EO: el modelo geometrico EO sirve para alinear y encuadrar cada modulo antes de aplicar clasificadores o detectores, reduciendo falsos positivos por desalineacion.
- Ranking de candidatos sospechosos: los modelos nnPU y RECT de `ranking/` permiten ordenar detecciones por probabilidad de defecto cuando el etiquetado positivo es escaso, un escenario frecuente en mantenimiento predictivo.
- Reproduccion de resultados de competicion: el repositorio incluye pesos originales y reentrenados con verificacion SHA-256, lo que facilita reproducir las puntuaciones de AICUP 2026 y comparar variantes.
- Base para transferencia a otros dominios de inspeccion: los clasificadores ConvNeXt-T y las CNNs propias se pueden reentrenar sobre imagenes termicas de otros activos (subestaciones, cableado) partiendo de estos pesos.
- Evaluacion de pipelines de deteccion + clasificacion: sirve como referencia para medir el impacto de cambiar el detector (YOLOv8s u otros) o el clasificador (ConvNeXt-T frente a CNN propia) en un flujo real de inspeccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que `WEIGHTS.md` recoge las diferencias de puntuacion entre pesos originales y reentrenados, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma agregada; los detectores YOLO de `detection/` (0,39 GB en disco) son ligeros y caben en GPU consumer, mientras que el conjunto completo de clasificadores de `hotspot/` (7,0 GB) requiere cargar solo los modelos necesarios en cada momento.
- GPU recomendadas: no disponible; por el tipo de modelos (YOLO y ConvNeXt-T), una GPU consumer como RTX 3060 o superior es suficiente para inferencia de un subconjunto, y una A100 o H100 solo tendria sentido para reentrenamiento o procesado masivo.
- Cabe en GPU consumer: si, cargando unicamente los ficheros necesarios (detectores YOLO y clasificadores individuales); el repositorio completo de 8,4 GB no esta pensado para cargarse entero en memoria.
- Opciones de despliegue: Ultralytics (`YOLO(path)`) para los detectores; `torch.load(path, weights_only=True)` para los ficheros con diccionario `state_dict`/`meta`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de deteccion o clasificacion de defectos en paneles solares con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el codigo derivado y puede resultar incompatible con productos propietarios; revisar antes de uso comercial.
- Parte de los datos de entrenamiento de algunos clasificadores de `hotspot/` procede de conjuntos externos marcados como no comerciales o de licencia incierta, segun `THIRD_PARTY.md`; el uso de esos pesos concretos puede estar restringido.
- El modelo esta especializado en imagenes termicas y visibles de paneles solares; su rendimiento fuera de ese dominio no esta documentado.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento multi-paso, por lo que no debe presentarse como tal.
- La documentacion esta en chino tradicional y las instrucciones de carga y verificacion dependen de ficheros externos (`WEIGHTS.md`, `THIRD_PARTY.md`, `SHA256SUMS`) alojados en GitHub.
- No se han publicado metricas de rendimiento en la informacion disponible, por lo que no es posible estimar precision, recall ni latencia sin ejecutar los modelos.
- El repositorio ocupa unos 9,0 GB, lo que exige planificar el almacenamiento y descargar solo las carpetas necesarias (`--include` en `hf download`).

## Enlaces

- Hugging Face: https://huggingface.co/LexHo/aicup2026-solar-defect-weights
- Codigo y documentacion completa: https://github.com/Jadiouo/aicup2026-solar-defect
- Detalle de pesos (originales frente a reentrenados): https://github.com/Jadiouo/aicup2026-solar-defect/blob/main/WEIGHTS.md
- Datos de entrenamiento y licencias de terceros: https://github.com/Jadiouo/aicup2026-solar-defect/blob/main/THIRD_PARTY.md
