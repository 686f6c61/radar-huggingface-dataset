# asterisk-labs/betaearth-dinov3-vits16

## Resumen

betaearth-dinov3-vits16 es un modelo de extracción de características geoespaciales desarrollado por asterisk-labs dentro del proyecto BetaEarth. Su objetivo es emular los embeddings de AlphaEarth Foundations (AEF) de Google DeepMind a partir de imágenes públicas de Sentinel-2, Sentinel-1 y COP-DEM, ofreciendo una alternativa abierta y reproducible a un modelo cerrado.

El modelo emplea un backbone DINOv3 ViT-S/16 congelado (24M de parámetros totales) y una cabeza entrenable de 1,8M de parámetros (cabeza DPT, FiLM, fusión y decodificador). Produce embeddings por píxel de 64 dimensiones, normalizados L2, a partir de seis primitivas de tres bandas más el día del año (DOY) de la adquisición.

Es relevante porque demuestra que es posible aproximar embeddings de un modelo cerrado de observación de la Tierra con una fracción mínima de parámetros entrenables, alcanzando una similitud coseno media de 0,868 frente a AEF y una precisión de 0,832 en una sonda lineal de cobertura del suelo (LULC).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-S/16 congelado + cabeza DPT, FiLM, fusión y decodificador |
| Parametros totales | 24M (1,8M entrenables) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo geoespacial, sin capacidades lingüísticas) |
| Licencia | CC-BY 4.0 |
| Formato de pesos | no disponible (repo de 0.0 GB; pesos cargados vía librería `betaearth` y backbone vía `torch.hub`) |

## Arquitectura y entrenamiento

El modelo combina un backbone DINOv3 ViT-S/16 congelado, cargado en tiempo de ejecución mediante `torch.hub` (`facebookresearch/dinov3`, entrada `dinov3_vits16`) o desde un checkpoint local, con una cabeza entrenable de 1,8M de parámetros que incluye una cabeza DPT, capas FiLM, módulo de fusión y decodificador. La salida es un tensor `(H, W, 64)` en float32, normalizado L2 por píxel.

Las entradas son seis primitivas de tres bandas: Sentinel-2 L1C (9 bandas en orden B02, B03, B04, B08, B05, B06, B07, B11, B12), Sentinel-2 L2A (mismo orden), Sentinel-1 (2 bandas, VV y VH, en potencia lineal), COP-DEM (1 banda en metros) y el día del año (DOY) de la adquisición de S2. El entrenamiento se realizó sobre los datasets Major-TOM Core-S2L1C, Core-S2L2A, Core-S1RTC y Core-AlphaEarth-Embeddings. No se especifica en la información disponible el número de tokens ni si hubo RLHF o DPO (no aplica a un modelo de visión).

## Capacidades

- Extracción de embeddings geoespaciales por píxel a partir de imágenes multiespectrales de Sentinel-2, radar de Sentinel-1 y modelos digitales de elevación COP-DEM.
- Fusión multimodal de seis primitivas de entrada más información temporal (DOY).
- Generación de representaciones de 64 dimensiones normalizadas L2, aptas para sondas lineales y tareas aguas abajo.
- Emulación de embeddings de AlphaEarth Foundations con similitud coseno media de 0,868.
- Soporte de tareas de cobertura y uso del suelo (LULC) mediante sonda lineal (precisión 0,832) y X-probe (0,771).
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Clasificación de cobertura y uso del suelo: usar los embeddings de 64 dimensiones como entrada a una sonda lineal entrenada sobre IO-LULC, aprovechando la precisión de 0,832 documentada y la normalización L2 por píxel para pipelines de clasificación rápida.
- Monitorización de cambios en superficies: comparar embeddings entre dos fechas de adquisición usando similitud coseno por píxel, gracias a la inclusión del DOY como variable temporal.
- Detección de deforestación y cambios de vegetación: emplear la combinación de Sentinel-2 (óptico) y Sentinel-1 (radar) para obtener representaciones robustas a nubosidad y condiciones atmosféricas.
- Análisis de zonas con poca cobertura óptica: aprovechar la contribución de Sentinel-1, que por sí sola alcanza una similitud coseno de 0,615 frente a AEF, para regiones con nubosidad persistente.
- Búsqueda de similitud geoespacial a escala: indexar embeddings de 64 dimensiones normalizados L2 para recuperar píxeles o regiones con características similares en grandes volúmenes de teselas.
- Modelado de elevación y terreno: incorporar COP-DEM junto con datos ópticos y radar para tareas que dependan de la topografía, aunque la contribución aislada del DEM es limitada (0,481 de similitud coseno).
- Prototipado en entornos con recursos limitados: el tamaño total de 24M de parámetros y 1,8M entrenables permite desplegar el modelo en hardware modesto para experimentación con datos de observación de la Tierra.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Similitud coseno media a AEF | 0,868 (desviación estándar 0,087) |
| Precisión LULC (sonda lineal) | 0,832 |
| Precisión X-probe | 0,771 |
| Parámetros entrenables / totales | 1,8M / 24M |

Similitud coseno por subconjunto de entrada (recorte central de 224×224, n = 6.197 teselas):

| Todas | Solo S2 | Solo S1 | Solo DEM | Sin tiempo (DOY=0) |
|---|---|---|---|---|
| 0,862 | 0,821 | 0,615 | 0,481 | 0,699 |

El conjunto de test comprende 6.250 celdas de Major TOM, con teselas completas predichas con solapamiento de 112 píxeles y vectores objetivo AEF todo-cero (1,2% de los píxeles de test) excluidos. La sonda LULC se ajustó sobre embeddings predichos con división 70/30 por tesela completa y media de 5 semillas. La X-probe se ajustó sobre embeddings AEF reales y se aplicó a los predichos; las mismas sondas sobre embeddings AEF reales alcanzan 0,849.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo tiene 24M de parámetros totales (1,8M entrenables), lo que sugiere requisitos muy bajos, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible. Por el tamaño del modelo (24M de parámetros), es razonable esperar que funcione en GPU de consumo, aunque no se especifica.
- Cabe en GPU de consumo: no disponible de forma explícita; el tamaño reducido del modelo lo hace plausible.
- Opciones de despliegue: la librería `betaearth` (`pip install betaearth`) con carga del backbone vía `torch.hub` (`facebookresearch/dinov3`, entrada `dinov3_vits16`) o desde un checkpoint local mediante `dinov3_weights=`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Comparativa con otras variantes del proyecto BetaEarth (misma tarea de emulación de embeddings AEF):

| Modelo | Variante | Similitud coseno | LULC | Entrenables / totales |
|---|---|---|---|---|
| betaearth-segformer-film-robust | SF curriculum (flagship) | 0,886 | 0,831 | 104,8M / 104,8M |
| betaearth-segformer-film | SF frozen+FiLM (reinit) | 0,897 | 0,833 | ~0,3M / 104,8M |
| betaearth-segformer-film-hilr | SF frozen+FiLM (hilr) | 0,896 | 0,835 | ~0,3M / 104,8M |
| betaearth-segformer-film-scratch | SF from-scratch+FiLM | 0,896 | 0,834 | 104,8M / 104,8M |
| betaearth-segformer | SF no FiLM (baseline) | 0,889 | 0,836 | 104,8M / 104,8M |
| betaearth-dinov3-vitl16 | DINOv3 ViT-L/16 | 0,879 | 0,837 | 2,1M / 304M |
| betaearth-dinov3-vits16 | DINOv3 ViT-S/16 | 0,868 | 0,832 | 1,8M / 24M |
| betaearth-rgb-only | SF RGB-only+FiLM | 0,847 | 0,821 | 26,3M / 26,3M |

Frente a AlphaEarth Foundations (modelo cerrado de Google DeepMind), betaearth-dinov3-vits16 ofrece una similitud coseno media de 0,868 con solo 1,8M de parámetros entrenables, lo que lo sitúa como una alternativa abierta y ligera. No se dispone de datos comparativos con otros modelos de embeddings geoespaciales ajenos al proyecto.

## Limitaciones y advertencias

- La similitud coseno media de 0,868 implica una brecha de aproximadamente 0,132 respecto a AEF; la desviación estándar de 0,087 indica variabilidad entre teselas.
- La contribución de entradas individuales es desigual: solo DEM alcanza 0,481 y solo S1 alcanza 0,615 de similitud coseno, frente a 0,821 de solo S2. El rendimiento depende fuertemente de la disponibilidad de datos ópticos.
- La exclusión de información temporal (DOY=0) reduce la similitud a 0,699, por lo que el modelo depende del día del año para alcanzar su rendimiento nominal.
- La precisión LULC de 0,832 se obtuvo con una sonda lineal ajustada sobre embeddings predichos; las mismas sondas sobre AEF reales alcanzan 0,849, lo que marca el techo de referencia.
- El repositorio contiene solo los pesos entrenados (1,8M); el backbone DINOv3 debe cargarse en tiempo de ejecución vía `torch.hub` o desde un checkpoint local, lo que añade una dependencia externa.
- Licencia CC-BY 4.0: permite uso comercial con atribución. Es obligatorio atribuir el dataset de embeddings de AlphaEarth Foundations a Google y Google DeepMind, y citar también el paper de AlphaEarth Foundations (arXiv:2507.22291) si se usan los embeddings.
- No se documentan sesgos específicos ni riesgos de alucinación (no es un modelo generativo de texto), pero la calidad de los embeddings depende de la cobertura y calidad de las fuentes Sentinel-2, Sentinel-1 y COP-DEM.
- No se especifican requisitos de hardware, latencia ni throughput, lo que dificulta estimar costes de despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/asterisk-labs/betaearth-dinov3-vits16
- Repositorio GitHub del proyecto: https://github.com/asterisk-labs/beta-earth
- Preprint (PDF): https://github.com/asterisk-labs/beta-earth/blob/main/docs/beta_earth_preprint.pdf
- Formatos de entrada y orden de bandas: https://github.com/asterisk-labs/beta-earth#input-formats
- Paper de AlphaEarth Foundations: https://arxiv.org/abs/2507.22291
- Variante ViT-L/16: https://huggingface.co/asterisk-labs/betaearth-dinov3-vitl16
- Variante flagship: https://huggingface.co/asterisk-labs/betaearth-segformer-film-robust
- Variante RGB-only: https://huggingface.co/asterisk-labs/betaearth-rgb-only
