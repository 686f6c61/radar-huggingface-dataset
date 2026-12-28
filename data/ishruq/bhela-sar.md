# ishruq/bhela-sar

## Resumen

Bhela SAR es un modelo de segmentación de imágenes orientado a la detección de agua de inundación en imágenes de radar de apertura sintética (SAR) de Sentinel-1. Lo desarrolla el autor ishruq como parte de Bhela, una aplicación de rescate, ayuda humanitaria y vigilancia de ríos para Bangladés. El modelo genera una máscara de probabilidad de agua a partir de los canales VV y VH en decibelios, y está pensado para ejecutarse una vez por pasada de satélite en infraestructura de servidor, no en dispositivos móviles.

Técnicamente es una red UNet++ con encoder EfficientNet-b4 implementada con `segmentation-models-pytorch`, entrenada sobre Sen1Floods11 (4.384 recortes con etiquetado débil y 252 etiquetados a mano procedentes de once inundaciones). La entrada son parches de 512x512 píxeles con VV y VH normalizados con media (-11.5, -18.5) y desviación (4.5, 5), y la salida es una probabilidad de agua que se umbraliza con el valor `threshold` de `bhela.json` tras promediar cuatro semillas.

Su relevancia radica en que el radar atraviesa nubes y funciona de noche, algo crítico durante inundaciones, donde las imágenes ópticas quedan bloqueadas. El autor es explícito sobre el alcance: el modelo ayuda a una persona a decidir y no debe cerrar, rechazar ni enviar nada por sí solo, y no ha sido probado en un rescate real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet++ con encoder EfficientNet-b4 (`segmentation-models-pytorch`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de 512x512 px con 2 canales) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | no disponible (repo de 0.5 GB; la model card cita `bhela.json` y GeoTIFF en `maps/`) |

## Arquitectura y entrenamiento

El modelo es una UNet++ con backbone EfficientNet-b4, una arquitectura de segmentación semántica con conexiones densas entre niveles del decoder que refina progresivamente los mapas de características. La entrada son dos canales de Sentinel-1 (VV y VH) expresados en decibelios y normalizados con media `(-11.5, -18.5)` y desviación `(4.5, 5)` sobre recortes de 512x512 píxeles. La inferencia final promedia las salidas de cuatro semillas de entrenamiento y aplica un umbral de decisión tomado de `bhela.json`.

El entrenamiento parte de Sen1Floods11: 4.384 recortes de radar con etiquetado aproximado y 252 etiquetados manualmente, procedentes de once eventos de inundación. El autor reporta ablaciones sin los recortes de etiquetado débil, lo que indica que se exploró la contribución de esa parte del conjunto. No se detallan en la información disponible el número de tokens o píxeles vistos, la composición exacta del dataset, ni si se empleó un esquema de ajuste fino adicional, RLHF o DPO (no aplicable a un modelo de segmentación). Tampoco se especifican innovaciones como decodificación especulativa o atención lineal, que no aplican a esta arquitectura.

## Capacidades

- Segmentación binaria de agua en imágenes SAR de Sentinel-1, con entrada VV y VH en decibelios.
- Funcionamiento diurno y nocturno y a través de nubes, al basarse solo en radar.
- Generación de mapas de probabilidad de agua mediante promedio de cuatro semillas y umbralización.
- Salida georreferenciada en GeoTIFF a 10 m en el directorio `maps/` (valor dividido por 200; 255 indica sin datos), con mapas de Feni antes, durante y después de la inundación de agosto de 2024, y de Sylhet durante la inundación de junio de 2022.
- Procesamiento por pasada de satélite en servidor, no orientado a ejecución en móvil.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multietapa, visión óptica, audio ni modo de thinking.

## Casos de uso

- Detección de agua de inundación en servicios de alerta temprana: el modelo procesa cada pasada de Sentinel-1 y produce una máscara de probabilidad que un analista umbraliza con `bhela.json` para alimentar avisos de inundación en zonas sin cobertura óptica.
- Apoyo a operaciones de rescate y ayuda humanitaria: los mapas de Feni y Sylhet incluidos en `maps/` sirven como capa de referencia para priorizar zonas de intervención, siempre con revisión humana.
- Vigilancia de ríos y llanuras aluviales en Bangladés: con salidas GeoTIFF a 10 m, el modelo permite seguir cambios en la extensión de agua entre pasadas sucesivas.
- Planificación logística de respuesta: la máscara de inundación se superpone con redes de carreteras y asentamientos para estimar accesos cortados, teniendo en cuenta que árboles y edificios ocultan agua.
- Investigación en teledetección SAR: el modelo y sus cuatro semillas pueden servir como línea base reproducible para comparar métodos de segmentación de agua en radar.
- Validación cruzada con fuentes externas como UNOSAT: los datos del autor sobre Sylhet 2022 (recuperación del 56 al 79 % del agua marcada por UNOSAT y 13 a 17 % de falsos positivos propios) sirven para calibrar expectativas antes de desplegar el modelo en una nueva cuenca.

## Benchmarks y rendimiento

**Agua en imágenes de radar, diez eventos de inundación. IoU para agua, %.**

| Modelo | Puntuación |
|---|---|
| Bhela radar model, cuatro semillas juntas | 66.3 (57.1 a 75.2) |
| Una semilla, en promedio | 65.2 |
| Sin los recortes de etiquetado débil | 66.9 |
| Umbral de Otsu sobre VH | 43.6 |
| Prithvi-EO-2.0 600M, publicado, trabaja con imágenes ópticas | 82.5 |

Evaluación sobre 90 recortes de test de Sen1Floods11 etiquetados a mano; los intervalos son intervalos bootstrap del 95 % al redibujar inundaciones completas, no recortes individuales. El autor señala que Prithvi lee imágenes ópticas bloqueadas por nubes durante una inundación y que la comparación es orientativa.

**Agua en Bolivia, excluida del entrenamiento con etiquetado manual. IoU para agua, %.**

| Modelo | Puntuación |
|---|---|
| Bhela radar model, cuatro semillas juntas | 61.9 (46.9 a 69.5) |
| Una semilla, en promedio | 56.5 |
| Sin los recortes de etiquetado débil | 56.1 |
| Umbral de Otsu sobre VH | 61.4 |

Evaluación sobre 15 recortes etiquetados a mano de una sola inundación. 224 de los recortes con etiquetado aproximado muestran la misma inundación, por lo que solo la fila sin ellos nunca vio Bolivia; según el autor, un umbral simple supera a esa fila. El repositorio no publica MMLU, HumanEval, GSM8K ni otros benchmarks de texto, que no son aplicables a un modelo de segmentación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por la arquitectura (UNet++ con encoder EfficientNet-b4 y entrada de 512x512 con 2 canales) el tamaño del repositorio es de 0.5 GB, lo que sugiere un modelo manejable en GPU de gama media, pero no hay cifras confirmadas.
- GPU recomendadas: no disponible. El autor no indica hardware de referencia; el uso declarado es en servidor, una ejecución por pasada de satélite.
- Encaje en GPU de consumo: no disponible explícitamente; el tamaño del repo (0.5 GB) y la arquitectura son compatibles con GPU de consumo con al menos unos pocos GB de VRAM, sin cifra publicada.
- Opciones de despliegue: `segmentation-models-pytorch` (PyTorch) con inferencia en lote; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura / modalidad | Parámetros | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Bhela SAR | UNet++ + EfficientNet-b4, solo radar (VV/VH) | no disponible | 512x512 px, 2 canales | IoU 66.3 en 10 eventos; 61.9 en Bolivia | CC BY 4.0 | Hugging Face (`ishruq/bhela-sar`) |
| Prithvi-EO-2.0 600M | Modelo de teledetección óptica | 600M | Entrada óptica (multibanda) | IoU 82.5 en el mismo test (dato del autor) | no disponible en la información | Hugging Face / IBM |
| Umbral de Otsu sobre VH | Método no aprendido | no aplica | Canal VH | IoU 43.6 en 10 eventos; 61.4 en Bolivia | no aplica | Implementación estándar |

No se dispone de datos de otros modelos de segmentación de agua en SAR en la información proporcionada.

## Limitaciones y advertencias

- Omite agua: la vegetación y los edificios ocultan la señal de radar. En Sylhet 2022 recuperó entre el 56 y el 79 % del agua marcada por UNOSAT y entre el 13 y el 17 % de su propia detección no aparecía en el mapa de UNOSAT.
- Riesgo de alucinación: al ser un modelo de segmentación, el riesgo se traduce en falsos positivos y falsos negativos; el propio autor advierte que no ha sido probado en un rescate real.
- Alcance de uso: debe servir para que una persona decida; no debe cerrar, rechazar ni enviar nada de forma autónoma.
- Limitación de generalización geográfica: en Bolivia, con 15 recortes etiquetados a mano y sin los recortes de etiquetado débil, el modelo (56.1 IoU) queda por debajo de un umbral simple de Otsu (61.4).
- Dependencia del umbral: el punto de corte se toma de `bhela.json`; cambiarlo modifica directamente la tasa de falsos positivos y negativos.
- Licencia y datos: el modelo es CC BY 4.0, pero el repositorio de Sen1Floods11 no declara licencia para sus datos, por lo que el autor recomienda consultar a sus autores antes de entrenar con ellos.
- Sin información sobre sesgos demográficos ni sobre comportamiento en otras regiones fuera de los eventos de Sen1Floods11.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ishruq/bhela-sar
- Aplicación Bhela: https://bhela-two.vercel.app
- Sen1Floods11 (dataset de entrenamiento): no se proporciona enlace directo en la información disponible
- Prithvi-EO-2.0 (referencia comparativa): no se proporciona enlace directo en la información disponible
