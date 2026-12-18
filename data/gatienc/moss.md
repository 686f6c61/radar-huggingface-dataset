# gatienc/MOSS

## Resumen

MOSS (Generative Super-Resolved Semantic Segmentation from Satellite Image Time Series) es un conjunto de checkpoints de segmentación semántica de imágenes de satélite Sentinel-2 L2A con superresolución, desarrollado por Gatien Chenu y colaboradores (Perron, Fayad, Ciais y Landrieu) y publicado en arXiv en 2026. El modelo resuelve un problema concreto de teledetección: obtener mapas de ocupación del suelo a resolución sub-métrica (entre 0,2 m y 1,0 m de GSD) a partir de series temporales de imágenes Sentinel-2 de 10 m de resolución, es decir, una mejora de entre 10x y 50x en resolución espacial.

El repositorio `gatienc/MOSS` distribuye 14 checkpoints en formato PyTorch Lightning (`.ckpt`) que cubren seis benchmarks distintos: PASTIS-1m, FLAIR-HUB, ChesapeakeRSC, VermontLC, RoadDetection y USBuildings. Para cada benchmark se ofrecen dos variantes: MOSS-Lite (modelo supervisado de segmentación) y MOSS-Flow (modelo de flow matching discreto para generación condicional). La propuesta técnica combina segmentación semántica y superresolución en un único marco generativo, algo poco habitual en teledetección.

El modelo es relevante ahora porque aborda la brecha entre la resolución temporal de Sentinel-2 (alta, con revisita frecuente) y la resolución espacial de sensores comerciales (mucho más caros y con menor cadencia). La licencia DBE v1.0 (basada en la OlmoEarth Artifact License de Ai2) restringe usos militares, de vigilancia y de industrias extractivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos MOSS-Lite y MOSS-Flow sobre PyTorch Lightning; MOSS-Flow usa flow matching discreto) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible (checkpoints `.ckpt` en precisión de entrenamiento, sin versiones cuantizadas publicadas) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | DBE-1.0 (Don't Be Evil License v1.0, basada en OlmoEarth Artifact License) |
| Formato de pesos | PyTorch Lightning `.ckpt` (tamaño total del repo: 0,7 GB; los 14 checkpoints suman ~373 MB) |

## Arquitectura y entrenamiento

El repositorio no detalla la arquitectura interna de las redes, pero sí describe dos variantes diferenciadas. MOSS-Lite es un modelo supervisado de segmentación semántica que produce directamente la máscara de clases a resolución objetivo. MOSS-Flow es un modelo de flow matching discreto entrenado con el esquema MOSS-Joint (`JointLiteTraining`), que almacena conjuntamente el modelo de flow y una cabeza de clasificación MOSS-Lite entrenada de forma conjunta. En inferencia, MOSS-Flow emplea samplers estocásticos configurables (por ejemplo, 16 pasos de corrector con `strength=10` para PASTIS-1m, 10 pasos para FLAIR-HUB, o 3 pasos Euler para ChesapeakeRSC, VermontLC, RoadDetection y USBuildings) con `argmax_last=True`.

Los modelos se entrenan por benchmark, con entradas y salidas específicas para cada uno: PASTIS-1m parte de parches de 128×128 a 10 m y genera 1280×1280 a 1,0 m (19 clases más void); FLAIR-HUB parte de 10×10 a 10,24 m y genera 512×512 a 0,2 m (15 clases, ignorando 15–18); ChesapeakeRSC parte de 51×51 a ~10,04 m y genera 512×512 a 1,0 m (12 clases); VermontLC parte de 60×60 a 10 m y genera 1200×1200 a 0,5 m (9 clases); RoadDetection y USBuildings parten de 60×60 a 10 m y generan 1000×1000 a 0,6 m (2 clases binarias). Para FLAIR-HUB existen además checkpoints con pesos EMA. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta de los datasets ni si se empleó RLHF/DPO (no aplica a un modelo de visión).

## Capacidades

- Segmentación semántica de imágenes de satélite Sentinel-2 L2A con superresolución espacial (de 10 m a 0,2–1,0 m según benchmark).
- Generación condicional de máscaras de segmentación mediante flow matching discreto (MOSS-Flow), con muestreo estocástico configurable (pasos Euler o pasos de corrector).
- Clasificación de ocupación del suelo en 19 clases (PASTIS-1m), 15 clases (FLAIR-HUB), 12 clases (ChesapeakeRSC) y 9 clases (VermontLC).
- Detección binaria de carreteras (RoadDetection) y de edificios (USBuildings) a resolución sub-métrica.
- Evaluación reproducible mediante el repositorio oficial (`uv run eval experiment=... ckpt_path=...`), con soporte para promediar métricas sobre múltiples muestreos estocásticos (`samplings=16`).
- Carga directa en Python mediante `MOSSLiteLitModule.load_from_checkpoint` y `MOSSFlowLitModule.load_from_checkpoint`.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Cartografía de ocupación del suelo a alta resolución: usar MOSS-Lite o MOSS-Flow sobre series temporales Sentinel-2 para generar mapas de clases (cultivos, bosque, urbano, agua) a 0,5–1,0 m sin depender de imágenes comerciales de muy alta resolución.
- Monitorización agrícola de parcelas: con PASTIS-1m se obtienen mapas de 19 clases a 1,0 m a partir de parches de 128×128 a 10 m, útil para seguimiento de cultivos y rotaciones con revisita frecuente de Sentinel-2.
- Detección de edificios a escala nacional: con USBuildings se generan máscaras binarias de edificios a 0,6 m desde parches de 60×60 a 10 m, aplicable a actualización de catastros y análisis de expansión urbana.
- Extracción de red viaria: con RoadDetection se obtienen máscaras binarias de carreteras a 0,6 m, útil para planificación de transporte y análisis de conectividad.
- Cobertura del suelo en Europa: con FLAIR-HUB se clasifican 15 clases a 0,2 m (la resolución más fina del conjunto), adecuado para estudios de biodiversidad y planificación territorial a escala de parcela.
- Evaluación de incertidumbre en segmentación: MOSS-Flow permite muestrear múltiples veces (`samplings=16`) y promediar métricas, lo que da una estimación de la variabilidad del modelo útil en aplicaciones donde la incertidumbre importa.
- Investigación en superresolución generativa: los checkpoints MOSS-Flow sirven como referencia reproducible para comparar flow matching discreto frente a segmentación supervisada en teledetección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño total de los 14 checkpoints es de ~373 MB, lo que sugiere modelos pequeños (del orden de decenas de millones de parámetros), pero no se confirma.
- GPU recomendadas: no disponible. Por el tamaño de los checkpoints, es plausible que quepan en GPUs consumer (RTX 3060, RTX 4090), pero no hay dato oficial.
- Cabe en consumer GPU: no confirmado en la información disponible.
- Opciones de despliegue: PyTorch Lightning (carga directa con `load_from_checkpoint`); evaluación mediante el repositorio oficial con `uv run eval`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de segmentación superresuelta de Sentinel-2 con los que establecer una comparativa cuantitativa. Como referencia cualitativa, MOSS se diferencia de enfoques clásicos de superresolución de imágenes de satélite (por ejemplo, redes CNN o transformers dedicadas solo a superresolución) en que integra segmentación semántica y generación en un mismo marco, y de modelos de segmentación estándar (como U-Net o SegFormer aplicados a Sentinel-2) en que produce mapas a resolución sub-métrica en lugar de a 10 m. No se dispone de datos de parámetros, contexto ni rendimiento de esos alternativas en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse por benchmark, cada checkpoint está especializado en un dominio geográfico y de clases concreto (PASTIS en Francia, ChesapeakeRSC y USBuildings en EE. UU., VermontLC en Vermont, FLAIR-HUB en Europa), por lo que la generalización fuera de esos dominios no está garantizada.
- Riesgo de alucinación: en MOSS-Flow, al ser un modelo generativo con muestreo estocástico, las máscaras pueden variar entre ejecuciones; el autor recomienda promediar sobre múltiples muestreos (`samplings=16`) para métricas estables.
- Limitaciones de contexto o idioma: no aplica (modelo de visión); la limitación relevante es la resolución de entrada fija por benchmark (por ejemplo, 128×128 para PASTIS-1m, 60×60 para VermontLC, RoadDetection y USBuildings), lo que obliga a trocear imágenes grandes en parches.
- Restricciones de licencia: la licencia DBE-1.0 prohíbe usos militares, de defensa, de vigilancia y de industrias extractivas; cualquier uso comercial debe revisarse contra esos términos antes de desplegar en producción.
- Caveats para producción: los checkpoints son `.ckpt` de PyTorch Lightning y requieren `weights_only=False` al cargar; no hay versiones cuantizadas ni formatos alternativos (GGUF, ONNX) publicados; el repositorio tiene 0 descargas y 10 likes en el momento de la consulta, lo que indica un modelo muy reciente y con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/gatienc/MOSS
- Paper (arXiv): https://arxiv.org/abs/2612.24898
- Código: https://github.com/gatienc/MOSS
- Web e visor interactivo: https://gatien.chenu.me/moss/
- Colección (datasets y checkpoints): https://huggingface.co/collections/gatienc/moss
- Licencia DBE-1.0: archivo `LICENSE` en el repositorio de Hugging Face
