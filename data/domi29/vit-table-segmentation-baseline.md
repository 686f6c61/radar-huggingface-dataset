# domi29/vit-table-segmentation-baseline

## Resumen

`vit-table-segmentation-baseline` es un modelo de segmentación de regiones de celda en tablas, desarrollado por Dominik Hommer y Stefanie Vogl (Universidad de Ciencias Aplicadas de Coblenza, segun la publicacion asociada) y publicado en el repositorio de Hugging Face del usuario `domi29`. Se trata de un Vision Transformer encoder-decoder (VitED) de 87,6 millones de parametros que recibe una imagen en escala de grises de 1120 x 1120 pixeles y devuelve una mascara binaria con las regiones de celda de la tabla, junto con las cajas delimitadoras derivadas.

El modelo es el punto de referencia (baseline) del articulo *Geometry-aware losses for structurally consistent table segmentation* (Array 32, 2026). Su interes radica en que sirve como linea base reproducible para experimentar con funciones de perdida en segmentacion de tablas: se entrena desde cero sobre PubTables-1M con la objetivo estandar 0,5 BCE + 0,5 Dice, y su comparacion con la variante geometry-aware del mismo autor muestra donde falla la perdida convencional (huecos, celdas fragmentadas y puentes finos entre celdas vecinas).

Es relevante en el contexto de document AI porque la extraccion de estructura de tablas en articulos cientificos es un cuello de botella en pipelines de conversion de PDF a formatos estructurados (por ejemplo, OTSL o HTML). El modelo no genera texto ni razona: es un componente puramente visual de segmentacion pensado para integrarse en un pipeline mayor de reconocimiento de documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer encoder-decoder (VitED): 12 bloques Transformer de anchura 768 con 12 cabezas, parches de 32 x 32 (1225 tokens), decoder lineal proyectado de vuelta a la rejilla de imagen |
| Parametros totales | 87.571.456 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen fija de 1 x 1120 x 1120 en escala de grises) |
| Tipos de cuantizacion | no disponible (pesos en fp32 segun el entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo visual, sin componente de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer encoder-decoder con entrada de un canal (escala de grises) a resolucion fija de 1120 x 1120 pixeles. La imagen se divide en parches de 32 x 32, lo que produce 1225 tokens que pasan por 12 bloques Transformer de anchura 768 y 12 cabezas de atencion. El decoder es lineal y se pliega de vuelta a la rejilla de la imagen para producir el mapa de probabilidad por pixel. El modelo se entrena desde cero, sin inicializacion preentrenada, y cuenta con 87.571.456 parametros.

El entrenamiento utiliza PubTables-1M en sus particiones oficiales, accedido a traves del dataset `docling-project/PubTables-1M_OTSL`; las cajas delimitadoras de celda se rasterizan en mascaras binarias. La funcion de perdida es 0,5 BCE (con `pos_weight` estimado) + 0,5 soft Dice; los terminos geometricos presentes en `vited/losses.py` se ponderan con cero en esta variante. La optimizacion emplea AdamW con tasa de aprendizaje 3e-4, weight decay 0,05, cosine annealing durante 100 epocas, dropout 0,1 y fp32 con acumulacion de gradiente. El checkpoint publicado corresponde a la epoca 32, la de menor perdida de validacion de la ejecucion.

## Capacidades

- Segmentacion binaria de regiones de celda sobre recortes de tabla en escala de grises a 1120 x 1120.
- Salida de mapa de probabilidad por pixel, mascara binaria (umbral en la media por imagen), cajas delimitadoras de region y factor de escala.
- Deteccion de celdas como regiones conectadas mediante emparejamiento voraz a IoU >= 0,5.
- No soporta generacion de texto, razonamiento, codigo ni matematicas: es un modelo puramente visual.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no hay componente de lenguaje).
- No incluye modo thinking, vision multimodal ni audio.
- No devuelve estructura de filas, columnas ni celdas con spanning; solo regiones de celda.

## Casos de uso

- Conversion de PDF cientifico a OTSL o HTML: el modelo segmenta las regiones de celda de cada tabla recortada y un modulo posterior asigna filas y columnas a partir de las cajas delimitadoras; encaja en pipelines tipo Docling donde la tabla ya viene recortada.
- Linea base reproducible para investigacion en funciones de perdida: al estar entrenado con 0,5 BCE + 0,5 Dice y publicarse el log de entrenamiento y los scripts, permite comparar cualquier perdida nueva contra un punto de referencia fijo.
- Extraccion de tablas de articulos academicos en repositorios documentales: con Region F1@0.5 de 0,83 en test sobre PubTables-1M, es adecuado para tablas de articulos cientificos con maquetacion relativamente limpia.
- Auditoria de calidad de pipelines de document AI: al comparar la mascara predicha con la estructura esperada se detectan huecos, celdas fragmentadas y puentes entre celdas, que son los fallos tipicos de la perdida estandar.
- Etiquetado asistido de tablas: las cajas delimitadoras generadas pueden servir como propuesta inicial para anotadores humanos en la construccion de datasets de estructura de tabla.
- Prototipado de modulos de vision para document understanding: al ser un ViT encoder-decoder pequeno (87,6 M de parametros) y con licencia MIT, se puede integrar en prototipos de extraccion de tablas sin restricciones de licencia comercial.
- Evaluacion comparativa de modelos de segmentacion de tablas: sirve como referencia cuantitativa (Pixel F1 0,98 en test, Region F1@0.5 0,83) frente a modelos propios o de terceros sobre el mismo subconjunto de PubTables-1M.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (procedentes de Hommer & Vogl, Array 32 (2026), Table 6), sobre subconjuntos de 1000 imagenes de PubTables-1M, con binarizacion en la media de probabilidad por imagen y emparejamiento voraz de regiones a IoU >= 0,5. Los valores no estan verificados de forma independiente (`verified: false`).

| Split | Metrica | Baseline (este repo) | Geometry-aware |
|---|---|---:|---:|
| Validacion | Pixel F1 | 0,99 | 0,99 |
| Validacion | Region F1@0.5 (mask) | 0,85 | 0,93 |
| Validacion | Region F1@0.5 (bbox) | 0,85 | 0,93 |
| Test | Pixel F1 | 0,98 | 0,99 |
| Test | Region F1@0.5 (mask) | 0,83 | 0,92 |
| Test | Region F1@0.5 (bbox) | 0,82 | 0,92 |

El autor senala que el Pixel F1 es casi identico entre ambos modelos y que la diferencia aparece a nivel de region: el baseline pierde por huecos, celdas fragmentadas y puentes finos entre celdas vecinas. La relacion mediana entre area del contorno y area de la caja delimitadora en el subconjunto de test es 0,978 para el baseline frente a 0,993 para el modelo geometry-aware.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 87,6 M de parametros en fp32 (unos 350 MB de pesos) y una entrada fija de 1120 x 1120 en un solo canal, la inferencia cabe con holgura en GPUs de consumo, pero no se publican cifras de memoria pico.
- GPU recomendadas: no disponible. Por tamano de modelo, cualquier GPU con al menos 4-8 GB de VRAM deberia poder ejecutar la inferencia; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, por el numero de parametros y la resolucion de entrada, aunque no se aportan mediciones concretas por modelo de GPU.
- Opciones de despliegue: el repositorio usa PyTorch y safetensors, con scripts `scripts/predict.py` y `scripts/evaluate.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentacion de imagen.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Region F1@0.5 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `domi29/vit-table-segmentation-baseline` (este) | 87,6 M | imagen 1120 x 1120 en escala de grises | 0,83 (mask), 0,82 (bbox) | MIT | Hugging Face |
| `domi29/vit-table-segmentation-geometry-aware` | 87,6 M (misma arquitectura) | imagen 1120 x 1120 en escala de grises | 0,92 (mask), 0,92 (bbox) | MIT | Hugging Face |
| Table Transformer (DETR, Microsoft) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos en la informacion proporcionada es frente a la variante geometry-aware del mismo autor, que comparte arquitectura y datos y solo difiere en la funcion de perdida. Para aplicaciones reales, el propio autor recomienda usar el modelo geometry-aware.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente con tablas de articulos cientificos (PubTables-1M); el rendimiento fuera de ese dominio (facturas, formularios, tablas financieras, documentos escaneados con ruido) no esta documentado.
- Entrada fija de 1120 x 1120 en escala de grises; no se documenta soporte para otras resoluciones ni para imagenes en color.
- Salida binaria de regiones de celda sin estructura de filas, columnas ni celdas con spanning; cualquier reconstruccion estructural debe hacerla un modulo posterior.
- Espera un recorte de tabla, no una pagina completa (la model card se corta en ese punto, pero la indicacion es explicita).
- El baseline pierde precision a nivel de region por huecos, celdas fragmentadas y puentes finos entre celdas vecinas; su Region F1@0.5 en test es 0,83 frente a 0,92 del modelo geometry-aware.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y negativos en la segmentacion, especialmente en tablas con lineas tenues o celdas muy pequenas.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no se documentan restricciones adicionales.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`); no se han reproducido de forma independiente en la informacion disponible.
- El checkpoint publicado corresponde a la epoca 32, no necesariamente a la mejor epoca posible; el autor indica que es la de menor perdida de validacion de esa ejecucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/domi29/vit-table-segmentation-baseline
- Modelo geometry-aware recomendado: https://huggingface.co/domi29/vit-table-segmentation-geometry-aware
- Articulo (Array 32, 2026): https://doi.org/10.1016/j.array.2026.101347
- Dataset PubTables-1M (OTSL): https://huggingface.co/datasets/docling-project/PubTables-1M_OTSL
- Dataset PubTables-1M (original): https://huggingface.co/datasets/bsmock/pubtables-1m
