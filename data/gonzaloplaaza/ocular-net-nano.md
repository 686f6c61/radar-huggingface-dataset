# GonzaloPlaaza/OCULAR-Net-nano

## Resumen

OCULAR-Net-nano es un modelo de segmentación de imágenes retinales desarrollado por GonzaloPlaaza, orientado a la extracción de arterias, venas y cruces arteriovenosos en fotografías de fondo de ojo en color. Se trata de una versión ligera del modelo OCULAR-Net (104,9 M de parámetros), pensada para escenarios donde el modelo completo resulta demasiado pesado, como inferencia en CPU, GPUs modestas o procesamiento de grandes colecciones de imágenes.

Técnicamente es un ensemble de cinco modelos U-Net con encoder RepVGG-A0, de 7,3 M de parámetros cada uno (36,5 M en total), entrenados mediante validación cruzada de 5 folds sobre 14 conjuntos de datos públicos de retina (1.097 imágenes en total). Cada modelo produce logits para cuatro clases: fondo, arteria, vena y cruce. La inferencia final promedia las predicciones de los cinco modelos sobre cuatro versiones volteadas de cada imagen, generando 20 predicciones por imagen.

El modelo es relevante para la comunidad de imagen médica porque ofrece una alternativa de bajo coste computacional para tareas de análisis vascular retinal, con licencia MIT y pesos en formato PyTorch estándar. No obstante, se trata de un modelo de investigación, no validado como dispositivo médico, y con un rendimiento limitado en la clase de cruces arteriovenosos (Dice medio de 54,9 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder RepVGG-A0 (`base_unet_repvgg_a0`), ensemble de 5 modelos |
| Parametros totales | 7,3 M por modelo; 36,5 M para el ensemble completo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada 1024×1024 píxeles) |
| Tipos de cuantizacion | No disponible (pesos en fp32; entrenamiento en fp16 con precisión mixta) |
| Idiomas soportados | No aplica (modelo de segmentación de imágenes) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` plano (`.pth`, 29 MB por modelo) |

## Arquitectura y entrenamiento

La arquitectura es una U-Net con encoder RepVGG-A0, una variante reparametrizable de bajo coste computacional. Cada uno de los cinco modelos del ensemble fue entrenado sobre cuatro folds (aproximadamente 878 imágenes) y validado sobre el fold restante (unas 219 imágenes), usando los 14 conjuntos de datos in-distribution de OCULAR: AVRDB, DRIVE, ENRICH, FIVES-AV, Fundus-AVSeg, GAVE, GRAPE, HRF, INSPIRE, LES-AV, Leuven-Haifa, MAGREBHIA, MESSIDOR-AV y PAPILA. Ninguno de los conjuntos de test in-distribution (DualModal, UNAF) ni out-of-distribution (AV-WIDE, IOSTAR-AV, MBRSET, RAVIR, TREND-AV) se utilizó para entrenamiento.

La función de pérdida combina entropía cruzada y Dice, más una pérdida de conectividad (CF loss) y pérdidas auxiliares sobre regiones de bifurcación y cruce (peso 1,0) y sobre las arcadas vasculares principales (peso 1,25). La optimización empleó NAdam con tasa de aprendizaje 1e-4, reinicios coseno cada 5 épocas, batch size 4, 30 épocas y precisión mixta fp16. Para cada fold se conservó el checkpoint con mejor Dice de validación, que resultó ser la época final en los cinco casos.

La entrada consiste en una imagen RGB de fondo de ojo recortada al campo de visión, redimensionada a 1024×1024, escalada a [0, 1] y normalizada con media y desviación estándar de ImageNet. La salida son logits de 4 clases: fondo, arteria, vena y cruce.

## Capacidades

- Segmentación semántica de vasos retinales en cuatro clases: fondo, arteria, vena y cruce arteriovenoso.
- Ensemble de 5 modelos con test-time augmentation (4 copias volteadas por imagen, 20 predicciones por imagen), promediando logits.
- Generación de mapas de probabilidad por clase (opción `--save_probs` en el script de inferencia).
- Salida en PNG RGB con codificación de colores: rojo = arteria, azul = vena, verde = cruce, negro = fondo.
- Procesamiento por lotes de directorios completos de imágenes mediante el script `inference.py`.
- Uso programático desde Python con `huggingface_hub` y la función `get_model` del repositorio OCULAR.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.

## Casos de uso

- Análisis de biomarcadores vasculares retinales: el modelo permite calcular calibre arterial y venoso, tortuosidad y geometría de bifurcaciones a partir de las segmentaciones, útil en estudios de investigación sobre retinopatías.
- Cribado poblacional a gran escala: al ser un ensemble ligero (36,5 M de parámetros en total), puede procesar grandes colecciones de fotografías de fondo de ojo en CPU o GPUs modestas, facilitando estudios epidemiológicos con miles de imágenes.
- Investigación en enfermedades cardiovasculares y diabetes: la extracción de arterias y venas permite analizar cambios en la microvasculatura retinal asociados a hipertensión o retinopatía diabética.
- Preprocesamiento para pipelines de visión artificial: las máscaras de arteria/vena/cruce pueden alimentar modelos posteriores de clasificación o detección de lesiones.
- Docencia y validación de algoritmos: al ser un modelo pequeño con licencia MIT, sirve como referencia reproducible para comparar nuevas arquitecturas de segmentación vascular.
- Despliegue en entornos con recursos limitados: aplicaciones de investigación en clínicas con hardware modesto o en dispositivos edge donde OCULAR-Net completo no cabe.
- Generación de datasets anotados de forma asistida: las segmentaciones del ensemble pueden usarse como preanotaciones para revisión humana en la creación de nuevos conjuntos de datos.

## Benchmarks y rendimiento

Dice (%) en validación cruzada de cada modelo sobre su fold de validación, sin test-time augmentation. El ensemble no fue evaluado en la información disponible.

| Modelo | Macro | Arteria | Vena | Cruce |
|---|---|---|---|---|
| `nano_f1` | 70,7 | 76,6 | 80,3 | 55,2 |
| `nano_f2` | 70,6 | 76,3 | 80,5 | 55,0 |
| `nano_f3` | 70,5 | 76,2 | 80,3 | 55,1 |
| `nano_f4` | 70,6 | 76,3 | 80,8 | 54,8 |
| `nano_f5` | 70,4 | 75,9 | 80,6 | 54,6 |
| **Media** | **70,6** | **76,3** | **80,5** | **54,9** |

No se han publicado resultados de benchmarks del ensemble completo sobre los conjuntos de test in-distribution (DualModal, UNAF) ni out-of-distribution (AV-WIDE, IOSTAR-AV, MBRSET, RAVIR, TREND-AV) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: cada modelo de 7,3 M de parámetros ocupa aproximadamente 29 MB en fp32; el ensemble completo requiere alrededor de 150 MB de pesos, más memoria para activaciones a 1024×1024 (estimación no disponible en la información proporcionada).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente para el ensemble; no se especifican modelos concretos en la información disponible.
- Cabe en GPUs de consumo: sí, previsiblemente en cualquier GPU consumer moderna (RTX 3060 o superior) e incluso en CPU, según indica el autor.
- Opciones de despliegue: PyTorch nativo mediante el script `inference.py` del repositorio OCULAR o carga directa con `torch.load` y `get_model`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCULAR-Net-nano | 7,3 M por modelo; 36,5 M ensemble | 1024×1024 | Dice macro 70,6 % (validación cruzada) | MIT | Hugging Face |
| OCULAR-Net | 104,9 M | No disponible | No disponible en la información | MIT (según repo) | Hugging Face |
| Otros modelos de segmentación vascular retinal | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa disponible en la información es con OCULAR-Net completo, del mismo autor: el nano sacrifica precisión por velocidad y menor huella de parámetros (7,3 M frente a 104,9 M por modelo). No se dispone de datos de benchmarks de OCULAR-Net completo en la información proporcionada para cuantificar la diferencia.

## Limitaciones y advertencias

- Modelo exclusivamente de investigación: no es un dispositivo médico y no ha sido validado para diagnóstico clínico.
- Las imágenes deben recortarse al campo de visión retinal antes de la inferencia; el rendimiento cae en imágenes distintas a las de desarrollo, como fotografías ultra-widefield u otras cámaras.
- La clase de cruces arteriovenosos es pequeña y difícil: su Dice (54,9 % de media) es notablemente inferior al de arterias (76,3 %) y venas (80,5 %).
- El encoder más pequeño sacrifica precisión frente a OCULAR-Net completo; para máxima precisión debe usarse el modelo grande.
- Los resultados publicados corresponden solo a validación cruzada por modelo individual, no al ensemble ni a conjuntos de test externos; el rendimiento real del ensemble en producción no está documentado.
- Riesgo de sesgo por la composición del dataset de entrenamiento (14 conjuntos públicos con características demográficas y de cámara específicas), no cuantificado en la información disponible.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos/negativos en la segmentación, especialmente en vasos finos y cruces.
- Licencia MIT: permite uso comercial, pero el autor restringe explícitamente el uso previsto a investigación; conviene revisar implicaciones regulatorias si se usa en contextos clínicos.
- No se proporcionan datos de sesgo demográfico, robustez ante distintas cámaras ni validación externa del ensemble.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GonzaloPlaaza/OCULAR-Net-nano
- Modelo completo OCULAR-Net: https://huggingface.co/GonzaloPlaaza/OCULAR-Net
- Repositorio de código: https://github.com/GonzaloPlaaza/OCULAR
- Paper: pendiente de publicación (TODO en la model card)
