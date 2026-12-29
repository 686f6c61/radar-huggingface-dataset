# Kullervo/I3PE

## Resumen
I3PE es un repositorio de detectores de cambios (change detection) para imagenes de teledeteccion, publicado por Kullervo en Hugging Face, que implementa la metodologia del articulo "Exchange means change: An unsupervised single-temporal change detection framework based on intra- and inter-image patch exchange" (ISPRS Journal of Photogrammetry and Remote Sensing, 2023), obra de Hongruixuan Chen, Jian Song, Chen Wu, Bo Du y Naoto Yokoya. El modelo resuelve un problema clasico de teledeteccion: detectar que pixeles han cambiado entre dos imagenes co-registradas de la misma zona sin necesidad de etiquetas manuales de cambio.

La innovacion central es un esquema de entrenamiento no supervisado que genera pares de imagenes con etiquetas de cambio sinteticas intercambiando parches dentro de una misma imagen y entre imagenes. El repositorio incluye tres detectores preentrenados (`general`, `sysu`, `second`) con encoders EfficientNet-B3 o ResNet-50, orientados a imagenes RGB de 8 bits por banda y resolucion aproximada de 0,5 a 3 m.

Es relevante porque los modelos de change detection suelen requerir anotaciones costosas por pixel entre dos fechas; I3PE elimina esa dependencia y ofrece pesos listos para usar bajo licencia Apache 2.0, con un pipeline simple de inferencia via CLI o Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de segmentacion tipo encoder-decoder para change detection bitemporal; encoder EfficientNet-B3 (`general`) o ResNet-50 (`sysu`, `second`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; las imagenes de entrada deben tener el mismo tamano y estar co-registradas) |
| Tipos de cuantizacion | no disponible (pesos `.pt` de PyTorch; sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo de vision sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`); tamano del repositorio 0,2 GB |
| Tarea (pipeline) | image-segmentation / change detection |
| Entrada | dos imagenes RGB co-registradas, mismo tamano, 8 bits por banda, resolucion ~0,5-3 m |
| Salida | mapa de cambios binario (H, W) |

## Arquitectura y entrenamiento
I3PE es un framework de change detection bitemporal no supervisado. En lugar de entrenar con imagenes bitemporales etiquetadas, genera pares de imagenes con etiquetas de cambio mediante el intercambio de parches intra-imagen (dentro de una misma imagen) e inter-imagen (entre imagenes). Este intercambio produce pares donde se conoce de forma sintetica que regiones han "cambiado", permitiendo entrenar detectores de segmentacion sin anotacion manual por pixel.

Los tres detectores publicados difieren en datos de entrenamiento y encoder: `general` (EfficientNet-B3, entrenado conjuntamente en SYSU-CD y SECOND) es el recomendado para imagenes propias; `sysu` (ResNet-50, entrenado en SYSU-CD) y `second` (ResNet-50, entrenado en SECOND) son especializados por dataset. No se detallan en la informacion disponible el numero de tokens/imagenes de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas adicionales como RLHF/DPO (no aplicables a este tipo de modelo), ni innovaciones como decodificacion especulativa o attention lineal.

## Capacidades
- Deteccion de cambios binaria entre dos imagenes co-registradas de la misma zona geografica (mapa de cambios donde True indica pixel cambiado).
- Segmentacion por pixel orientada a teledeteccion y observacion de la Tierra.
- Entrenamiento no supervisado: no requiere etiquetas manuales de cambio durante el entrenamiento.
- Inferencia via CLI (`python -m i3pe run general before.png after.png`) y API de Python (`i3pe.load_detector`, `i3pe.read_image`, `i3pe.change_map`).
- Reentrenamiento posible sobre imagenes propias (documentado en el repositorio de GitHub).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues, vision general, audio ni modos de pensamiento.

## Casos de uso
- Monitorizacion de deforestacion: comparar dos imagenes RGB co-registradas de la misma zona a 0,5-3 m para obtener el mapa de cambios y cuantificar la superficie afectada, sin necesidad de etiquetas manuales.
- Deteccion de crecimiento urbano: procesar pares de imagenes de una ciudad en dos fechas para identificar nuevas edificaciones o infraestructura y actualizar cartografia.
- Evaluacion de danos por desastres: usar el detector `general` sobre pares antes/despues de un evento (inundacion, incendio, terremoto) para generar mapas de zonas afectadas como primera aproximacion operativa.
- Analisis de cambios en cultivos: comparar imagenes multitemporales de parcelas agricolas a resolucion submétrica para detectar cambios en la cobertura del suelo entre campanas.
- Control de cambios en obras e infraestructura: verificar avances o modificaciones en corredores de carreteras, presas o minas comparando imagenes bitemporales del mismo encuadre.
- Investigacion y benchmarking en teledeteccion: emplear los detectores `sysu` y `second` como linea base reproducible (con OA y F1 publicados) para comparar nuevos metodos de change detection.
- Generacion de datos sinteticos de cambio: aprovechar el esquema de intercambio de parches del framework para construir pares de entrenamiento etiquetados de forma automatica en nuevos dominios.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (OA = overall accuracy en %, F1 en escala 0-1):

| Detector | Encoder | Entrenado en | SYSU-CD OA | SYSU-CD F1 | SECOND OA | SECOND F1 |
|---|---|---|---|---|---|---|
| `general` | EfficientNet-B3 | SYSU-CD + SECOND | 84,44 | 0,661 | 78,84 | 0,566 |
| `sysu` | ResNet-50 | SYSU-CD | 82,14 | 0,644 | no disponible | no disponible |
| `second` | ResNet-50 | SECOND | no disponible | no disponible | 78,60 | 0,544 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparativas numericas con modelos de terceros.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con tamano de repositorio de 0,2 GB y encoders EfficientNet-B3/ResNet-50, el modelo es ligero y cabe holgadamente en GPU consumer, aunque no se especifican requisitos exactos.
- GPU recomendadas: no disponibles; por el tamano de los encoders, cualquier GPU con suficiente memoria para las imagenes de entrada (p. ej. RTX 3060/4090) deberia ser suficiente, pero es una estimacion no confirmada por el autor.
- Cabe en consumer GPU: previsiblemente si, al tratarse de encoders de tamano moderado y un repositorio de 0,2 GB; sin datos oficiales de VRAM.
- Opciones de despliegue: paquete Python `i3pe` instalable con `pip install -e .` desde el repositorio de GitHub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| I3PE (`general`) | Change detection no supervisado, RGB | no disponible | no aplica | SYSU-CD OA 84,44 / F1 0,661; SECOND OA 78,84 / F1 0,566 | Apache 2.0 | Hugging Face + GitHub |
| Modelos de change detection supervisados (p. ej. basados en Siamese networks) | Change detection supervisado | no disponible | no aplica | no disponible | variable | no disponible |
| Modelos fundacionales de teledeteccion | Vision generalista | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de datos comparativos verificados con modelos alternativos en la informacion proporcionada; la comparativa se limita a la categoria y a los resultados publicados por I3PE.

## Limitaciones y advertencias
- Requiere que las dos imagenes de entrada esten co-registradas, tengan el mismo tamano, sean RGB de 8 bits por banda y una resolucion aproximada de 0,5 a 3 m; fuera de ese rango el rendimiento no esta garantizado.
- El modelo se entreno en los datasets SYSU-CD y SECOND (imagenes aereas RGB); su generalizacion a otras fuentes (satelite multiespectral, SAR, resoluciones muy distintas) no esta documentada.
- Riesgo de falsos positivos/negativos en zonas con cambios estacionales, iluminacion o diferencias de sensores, ya que el detector opera sobre imagenes RGB y no modela explicitamente esas variaciones.
- Al ser un metodo no supervisado, las etiquetas de entrenamiento son sinteticas; los mapas de cambio pueden contener artefactos derivados del esquema de intercambio de parches.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datasets de entrenamiento subyacentes (SYSU-CD, SECOND).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de mantenimiento activo.
- No se proporcionan pesos en formato GGUF ni versiones cuantizadas; el despliegue depende del paquete `i3pe` y de PyTorch.
- No se documentan sesgos conocidos ni evaluaciones fuera de los dos datasets citados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Kullervo/I3PE
- Codigo en GitHub: https://github.com/ChenHongruixuan/I3PE
- Articulo (DOI): https://doi.org/10.1016/j.isprsjprs.2023.11.004
- arXiv: https://arxiv.org/abs/2310.00689
- Web de Hongruixuan Chen: https://chrx97.com/
- Web de Naoto Yokoya: https://naotoyokoya.com/
