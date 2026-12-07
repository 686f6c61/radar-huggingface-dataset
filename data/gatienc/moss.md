# gatienc/MOSS

## Resumen

MOSS (Generative Super-Resolved Semantic Segmentation from Satellite Image Time Series) es una familia de modelos de visión por computador orientada a teledetección y observación de la Tierra, desarrollada por Gatien Chenu, Yohann Perron, Ibrahim Fayad, Philippe Ciais y Loic Landrieu. El repositorio `gatienc/MOSS` publica los checkpoints entrenados de dos variantes complementarias: MOSS-Lite, un modelo supervisado de segmentación semántica, y MOSS-Flow, un modelo generativo basado en flow matching discreto. El problema que resuelve es la segmentación semántica de imágenes Sentinel-2 L2A con superresolución simultánea, es decir, producir mapas de alta resolución espacial (hasta 0,2 m de GSD) a partir de entradas de baja resolución (10 m).

El repositorio contiene 12 checkpoints (un MOSS-Lite y un MOSS-Flow por cada uno de los seis benchmarks) en formato PyTorch Lightning `.ckpt`, con un tamaño total de aproximadamente 326 MB. Cada checkpoint está especializado en un dataset y una tarea concretos: cobertura del suelo, detección de carreteras, edificios o cultivos, con entre 2 y 19 clases según el caso. La arquitectura concreta, el número de parámetros y la longitud de contexto no se detallan en la model card.

La relevancia actual del modelo reside en su enfoque híbrido: combina un cabezal de clasificación supervisado con un proceso generativo de flow matching que permite muestreo estocástico y múltiples pasos de corrección, lo que facilita la estimación de incertidumbre en la predicción de mapas de alta resolución. El código está disponible en GitHub y se anuncia un paper en arXiv.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de segmentación semántica con superresolución; variante generativa con flow matching discreto) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de imagen, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning `.ckpt` |

## Arquitectura y entrenamiento

La información disponible indica que MOSS se compone de dos variantes. MOSS-Lite es un modelo supervisado de segmentación semántica que opera sobre imágenes Sentinel-2 L2A y produce mapas de alta resolución. MOSS-Flow es un modelo generativo basado en flow matching discreto, entrenado conjuntamente con MOSS-Lite mediante el esquema `JointLiteTraining` (MOSS-Joint): cada checkpoint de MOSS-Flow almacena tanto el modelo de flujo como el cabezal de clasificación MOSS-Lite entrenado de forma conjunta.

Los checkpoints cubren seis benchmarks con configuraciones de entrada y salida específicas: PASTIS-1m (128×128 a 10 m → 1280×1280 a 1,0 m, 19 clases más void), FLAIR-HUB (10×10 a 10,24 m → 512×512 a 0,2 m, 15 clases con las clases 15–18 ignoradas), ChesapeakeRSC (51×51 a ~10,04 m → 512×512 a 1,0 m, 12 clases), VermontLC (60×60 a 10 m → 1200×1200 a 0,5 m, 9 clases), RoadDetection (60×60 a 10 m → 1000×1000 a 0,6 m, binario) y USBuildings (60×60 a 10 m → 1000×1000 a 0,6 m, binario). No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en este dominio). La innovación técnica destacable es el uso de flow matching discreto con correctores y muestreo estocástico para la generación de mapas de segmentación superresueltos.

## Capacidades

- Segmentación semántica de imágenes satelitales Sentinel-2 L2A con superresolución simultánea.
- Generación de mapas de cobertura del suelo y clasificación de píxeles en hasta 19 clases (PASTIS-1m).
- Detección binaria de carreteras y edificios a partir de imágenes de 10 m de resolución.
- Segmentación de cultivos y cobertura terrestre en los benchmarks VermontLC y FLAIR-HUB.
- Muestreo generativo estocástico mediante flow matching discreto, con posibilidad de promediar métricas sobre múltiples muestreos (`samplings=16`).
- Control del proceso de muestreo mediante pasos de corrector (`corrector_strength`) y pasos de Euler configurables.
- Evaluación reproducible mediante el comando `uv run eval` del repositorio oficial, con recetas de experimento predefinidas.
- Carga directa en Python mediante `MOSSLiteLitModule` y `MOSSFlowLitModule`.
- No se documentan capacidades de tool calling, agentes, multilingüismo, visión general, audio ni modo thinking.

## Casos de uso

- Monitorización de cobertura del suelo a escala regional: usar `MOSS-Lite_FLAIR-HUB.ckpt` para clasificar imágenes Sentinel-2 de 10,24 m en 15 clases de cobertura terrestre y generar mapas a 0,2 m, adecuado para inventarios ambientales y seguimiento de cambios.
- Detección de edificios para planificación urbana: emplear `MOSS-Flow_USBuildings.ckpt` para producir mapas binarios de edificios a 0,6 m a partir de entradas de 10 m, útil en actualizaciones catastrales y análisis de expansión urbana.
- Inventario de carreteras en zonas rurales: aplicar `MOSS-Lite_RoadDetection.ckpt` para extraer la red viaria a 0,6 m desde imágenes de 10 m, con aplicación en logística, acceso a servicios y planificación de infraestructuras.
- Seguimiento de cultivos y agricultura de precisión: utilizar `MOSS-Lite_PASTIS-1m.ckpt` para clasificar 19 clases de cultivo a 1,0 m, lo que permite estimar superficies sembradas y apoyar la gestión agraria.
- Análisis de cobertura terrestre en EE. UU.: emplear `MOSS-Lite_VermontLC.ckpt` para mapas de 9 clases a 0,5 m, orientado a estudios ecológicos y de uso del suelo.
- Evaluación de incertidumbre en predicciones: usar `MOSS-Flow_*.ckpt` con múltiples muestreos (`samplings=16`) para obtener distribuciones de predicción y cuantificar la variabilidad del mapa generado, útil en estudios científicos que requieren intervalos de confianza.
- Investigación reproducible en teledetección: integrar los checkpoints en pipelines de PyTorch Lightning con el repositorio oficial para comparar variantes supervisadas y generativas sobre los mismos benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el tamaño total de los 12 checkpoints es de aproximadamente 326 MB, lo que sugiere que cada checkpoint individual es ligero y probablemente quepa en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; por el tamaño de los pesos (decenas de MB por checkpoint) es plausible, pero no se aporta dato oficial.
- Opciones de despliegue: PyTorch Lightning mediante carga directa con `MOSSLiteLitModule` y `MOSSFlowLitModule`; evaluación con `uv run eval` del repositorio oficial. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los benchmarks cubiertos (PASTIS-1m, FLAIR-HUB, ChesapeakeRSC, VermontLC, RoadDetection, USBuildings) son específicos del dominio de teledetección y superresolución semántica, y la model card no incluye comparaciones con alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Lite / MOSS-Flow | no disponible | no aplica | no disponible | MIT | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cada checkpoint está especializado en un único dataset y tarea; no es un modelo generalista y no debe esperarse transferencia directa entre benchmarks sin reentrenamiento.
- La arquitectura, el número de parámetros y los detalles de entrenamiento no se documentan en la model card, lo que dificulta la reproducibilidad completa.
- El paper asociado está anunciado como "Soon" (arXiv preprint), por lo que no hay revisión por pares disponible en el momento de la consulta.
- Los checkpoints MOSS-Flow requieren configuración específica de muestreo (pasos de corrector, pasos de Euler, `argmax_last=True`) según el benchmark; usar los valores por defecto de otra receta puede degradar los resultados.
- Al ser modelos de segmentación de imágenes satelitales, los sesgos potenciales estarían ligados a la distribución geográfica y temporal de los datasets de entrenamiento (por ejemplo, PASTIS y VermontLC cubren regiones concretas), lo que puede limitar la generalización a otras zonas.
- Riesgo de alucinación en el sentido generativo: MOSS-Flow produce mapas mediante muestreo estocástico, por lo que distintas semillas pueden dar predicciones diferentes; se recomienda promediar sobre múltiples muestreos.
- La licencia MIT permite uso comercial, pero no se especifican restricciones adicionales sobre los datasets subyacentes, que pueden tener sus propias licencias.
- No hay información sobre cuantizaciones ni formatos de despliegue ligeros más allá del `.ckpt` de PyTorch Lightning.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatienc/MOSS
- Colección de datasets y checkpoints: https://huggingface.co/collections/gatienc/moss
- Código en GitHub: https://github.com/gatienc/MOSS
- Paper: anunciado como "Soon" (arXiv preprint), sin enlace disponible
- Licencia MIT: https://opensource.org/licenses/MIT
