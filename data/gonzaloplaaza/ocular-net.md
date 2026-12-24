# GonzaloPlaaza/OCULAR-Net

## Resumen

OCULAR-Net es un modelo de segmentación de imágenes médicas desarrollado por Gonzalo Plaza y colaboradores (con la participación de Óscar Cámara y Adrian Galdrán, entre otros) para la segmentación semántica de arterias, venas y cruces arteriovenosos en fotografías de fondo de ojo en color. Es el modelo de referencia del proyecto OCULAR (Open-source Collection of Unified Large-scale Artery-vein Retinae), una colección armonizada de conjuntos de datos públicos de retina.

El modelo resuelve un problema clínico concreto: preservar las estructuras vasculares críticas donde se calculan biomarcadores (bifurcaciones, cruces y arcadas vasculares principales), yendo más allá de métricas basadas únicamente en solapamiento o en la línea central. Emplea una arquitectura U-Net con encoder RepVGG-B3 y 104,9 millones de parámetros, con entrada de 1024×1024 píxeles RGB y salida de 4 clases (fondo, arteria, vena y cruce).

Su relevancia actual radica en que es una alternativa open source (licencia MIT) para análisis vascular retiniano, entrenada de forma unificada sobre 14 conjuntos de datos públicos (1.097 imágenes) y evaluada tanto en distribución como fuera de distribución. Se publica junto a un artículo en los talleres de MICCAI 2026 (OMIA) y a una variante ligera, OCULAR-Net-nano, de 7,3 millones de parámetros por modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con decoder y encoder RepVGG-B3 (`base_unet_repvgg_b3`) |
| Parametros totales | 104,9 millones |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen de 1024×1024) |
| Tipos de cuantizacion | No disponible (pesos en precisión completa, `state_dict` de PyTorch de 420 MB; el entrenamiento usó fp16) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`OCULAR-Net.pth`, 420 MB) |
| Entrada | Imagen RGB de fondo de ojo recortada al campo de visión, redimensionada a 1024×1024, escalada a [0,1] y normalizada con media/desviación estándar de ImageNet |
| Salida | 4 clases de logits: fondo, arteria, vena y cruce |
| Libreria | PyTorch |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

OCULAR-Net es una red de segmentación semántica tipo U-Net cuyo encoder es una RepVGG-B3. La imagen de entrada es una fotografía de fondo de ojo en color, recortada al campo de visión de la retina, redimensionada a 1024×1024 píxeles y normalizada con la media y desviación estándar de ImageNet. La salida son logits de 4 clases: fondo, arteria, vena y cruce arteriovenoso.

El entrenamiento se realizó sobre los 14 conjuntos de datos in-distribution de OCULAR, con un total de 1.097 imágenes: AVRDB, DRIVE, ENRICH, FIVES-AV, Fundus-AVSeg, GAVE, GRAPE, HRF, INSPIRE, LES-AV, Leuven-Haifa, MAGREBHIA, MESSIDOR-AV y PAPILA. El modelo es uno solo, entrenado sobre todos ellos de forma unificada. No se usaron durante el entrenamiento los conjuntos de test in-distribution (DualModal, UNAF) ni los de test fuera de distribución (AV-WIDE, IOSTAR-AV, MBRSET, RAVIR, TREND-AV).

La función de pérdida combina entropía cruzada + Dice, más una pérdida CF consciente de la conectividad y pérdidas auxiliares sobre regiones de unión (bifurcaciones y cruces, con peso 1,0) y sobre las arcadas vasculares principales (peso 1,25). La optimización usó NAdam con tasa de aprendizaje inicial de 1e-4, reinicios cosenos cada 5 épocas, tamaño de lote de 4, 30 épocas y precisión mixta (fp16).

## Capacidades

- Segmentación semántica de vasos retinianos en 4 clases: fondo, arteria, vena y cruce arteriovenoso.
- Segmentación de arterias y venas por separado, no solo de la máscara vascular binaria.
- Segmentación explícita de cruces arteriovenosos como clase propia, diseñada para preservar estructuras críticas donde se calculan biomarcadores.
- Preservación de la geometría vascular en bifurcaciones, cruces y arcadas vasculares principales.
- Generación de mapas de probabilidad por clase (opcional con `--save_probs` en el script de inferencia).
- Inferencia con test-time augmentation (promedio sobre 4 copias volcadas de la imagen).
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades multi-modales de texto o audio: es un modelo puramente de visión por computador.

## Casos de uso

- Análisis de biomarcadores vasculares: calcular calibre, tortuosidad y geometría de bifurcaciones a partir de las máscaras de arterias y venas segmentadas. El modelo es adecuado porque segmenta arterias y venas por separado y preserva las arcadas y bifurcaciones donde se miden estos parámetros.
- Investigación retiniana a gran escala: procesar lotes de fotografías de fondo de ojo de 30–50° para estudios poblacionales. El modelo fue entrenado sobre 14 conjuntos públicos armonizados, lo que reduce la variabilidad entre cámaras y protocolos.
- Estudio de cruces arteriovenosos: cuantificar cruces como marcador de patología vascular. El modelo dispone de una clase específica de cruce, aunque con métricas notablemente inferiores a las de arterias y venas.
- Evaluación comparativa de modelos: usar OCULAR-Net como referencia (baseline) frente a nuevas propuestas de segmentación AV, dado que procede de una colección armonizada y tiene artículo asociado.
- Detección de anomalías vasculares asistida en investigación: generar segmentaciones que sirvan de entrada a sistemas de cribado de retinopatía. Adecuado como componente previo, no como dispositivo médico.
- Integración en pipelines de código abierto: al ser PyTorch con licencia MIT, permite integrarse en scripts de análisis propios mediante `get_model` y `hf_hub_download`.
- Generación de conjuntos de datos etiquetados: usar las salidas del modelo para preanotar imágenes y acelerar la revisión manual en nuevos conjuntos de retina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona una cifra concreta. Con el modelo en fp32, los parámetros equivalen a unos 420 MB de pesos; a 1024×1024 con lote pequeño, las activaciones del decoder U-Net con encoder RepVGG-B3 añaden demanda de memoria adicional adicional, sin cifra publicada.
- GPU recomendadas: no disponible. El script de inferencia admite `--device cuda`, por lo que se espera uso en GPU.
- Compatibilidad con GPU de consumo: no disponible como cifra explícita. El tamaño de la entrada (1024×1024) y los 104,9M parámetros no descartan GPU de gama alta de consumo, pero no hay mediciones publicadas.
- Opciones de despliegue: el flujo documentado es PyTorch con `inference.py` del repositorio OCULAR, con test-time augmentation sobre 4 copias volcadas. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: no disponible.
- Dispositivo: el código de ejemplo carga en CPU con `map_location="cpu"` y recomienda CUDA para la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OCULAR-Net | 104,9M | Imagen 1024×1024, 4 clases | MIT | Hugging Face + GitHub | Modelo de referencia del proyecto OCULAR |
| OCULAR-Net-nano | 7,3M por modelo (ensemble de 5 folds) | No disponible | No disponible en la informacion | Hugging Face | Alternativa mas ligera citada por el autor |
| Otros modelos de segmentacion AV | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos |

La única comparación directa disponible en la información proporcionada es con OCULAR-Net-nano, una alternativa más pequeña del mismo autor. No se dispone de resultados numéricos de comparación con otros modelos.

## Limitaciones y advertencias

- Uso previsto para investigación en análisis vascular retiniano. No es un dispositivo médico ni está validado para diagnóstico clínico.
- Las imágenes deben recortarse al campo de visión de la retina antes de la inferencia; el modelo se desarrolló con fotografías de fondo de ojo en color de 30–50°.
- El rendimiento cae en imágenes distintas a las de entrenamiento, como imágenes de campo ultraamplio u otros tipos de cámara (resultados fuera de distribución en el artículo).
- Los cruces son una clase pequeña y difícil, y su Dice es notablemente inferior al de arterias y venas.
- Riesgo de alucinación o segmentaciones incorrectas: no se documenta una evaluación de sesgos, pero como todo modelo de segmentación puede producir máscaras erróneas en imágenes de baja calidad o fuera de dominio.
- Licencia MIT: permite uso comercial con atribución, pero la advertencia de "no dispositivo médico" prevalece en aplicaciones clínicas.
- Entrada fija a 1024×1024 con normalización ImageNet; cualquier redimensionado o preprocesado distinto debe respetarse para no degradar el rendimiento.
- No se dispone de información sobre cuantización, lo que limita el despliegue en entornos con poca memoria.

## Enlaces

- Hugging Face: https://huggingface.co/GonzaloPlaaza/OCULAR-Net
- Repositorio de codigo OCULAR: https://github.com/GonzaloPlaaza/OCULAR
- Articulo (MICCAI 2026 Workshops, OMIA): https://papers.miccai.org/miccai-2026-sat/paper/OMIA_030.pdf
- Variante ligera OCULAR-Net-nano: https://huggingface.co/GonzaloPlaaza/OCULAR-Net-nano
