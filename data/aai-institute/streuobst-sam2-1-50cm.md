# aai-institute/streuobst-sam2.1-50cm

## Resumen

`streuobst-sam2.1-50cm` es un modelo de segmentacion de imagenes aereas desarrollado por el appliedAI Institute for Europe (aai-institute) como parte del proyecto qgis-segment, un plugin de QGIS para detectar Streuobstwiesen (prados de arboles frutales tradicionales) en ortofotografias. Se trata de un fine-tuning de `facebook/sam2.1-hiera-base-plus` (SAM 2.1 de Meta, variante Hiera Base Plus) sobre teselas de 1024 px a 0,5 m/px, lo que cubre 512 m x 512 m de terreno por tesela.

El modelo resuelve la tarea de segmentacion binaria de cubierta arbolada tipo huerto tradicional en imagenes aereas de vuelos de 2017 y 2025. Su principal ventaja es la eficiencia: al operar a 0,5 m/px necesita una cuarta parte de las teselas que su modelo gemelo `streuobst-sam2.1-25cm` y procesa unas cuatro veces mas rapido (0,37 s/km² frente a 1,52 s/km² en una V100). La version 2.1 incorpora un fine-tuning adicional sobre teselas con nitidez variable, lo que corrige la perdida de huertos en imagenes desenfocadas.

Con 80,9 M de parametros en float32 (324 MB), licencia Apache 2.0 y un IoU agrupado de 0,593 en la region de calibracion y 0,584 en la region de test retenida, es una opcion ligera y desplegable para teledeteccion a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 con backbone Hiera Base Plus (segmentacion promptable) |
| Parametros totales | 80,9 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); tesela de entrada de 1024 px a 0,5 m/px = 512 m x 512 m |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch state dict (`.pt`, float32, 324 MB) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/sam2.1-hiera-base-plus`, el segmentador promptable de SAM 2.1 con backbone Hiera Base Plus, y se ha fine-tuneado para segmentacion binaria de huertos (salida con polaridad "orchard positive" y umbral de decision definido en `metadata.json`). Las imagenes provienen de vuelos de 2017 y 2025 con resolucion original de 0,20 m, remuestreadas bilinealmente a 0,5 m/px. El conjunto de entrenamiento comprende 6.545 teselas por vuelo (2.530 con huerto). La version 2.0 se entreno durante 27.968 pasos de optimizador (4,5 h con validacion periodica, semilla 456). La version 2.1 anade un fine-tuning de 14.000 pasos (unas 2,2 h, semilla 789) sobre teselas de nitidez variable, con dos aumentaciones de datos; el recetario se valido primero en este modelo y luego se replico en el gemelo de 0,25 m/px. La ablation muestra que las aumentaciones reducen los huertos perdidos bajo desenfoque de 30,3 a 2,7, con una perdida minima de IoU (-0,003 en la copia de 2025).

## Capacidades

- Segmentacion binaria de cubierta de huerto tradicional (Streuobst) en imagenes aereas a 0,5 m/px.
- Segmentacion promptable heredada de SAM 2.1 (el modelo base es promptable; el fine-tuning especializa la cabeza para la tarea de huerto).
- Procesamiento por teselas de 1024 px (512 m x 512 m) con postprocesado en metros y umbral de decision propio.
- Salida con polaridad definida (orchard positive) y metadatos de procedencia en `metadata.json`.
- Integracion con el plugin de QGIS qgis-segment, el servicio de inferencia y la linea de comandos del proyecto (`streuobst-tilegen --resolution 0.5`).
- No dispone de capacidades de texto, codigo, tool calling, agentes ni multilingues: es exclusivamente un modelo de vision.

## Casos de uso

- Inventario forestal y agrario a escala regional: el modelo procesa 0,37 s/km² en V100, lo que permite cartografiar comarcas completas de cientos de km² en minutos con un unico modelo ligero.
- Deteccion de Streuobstwiesen para politicas de conservacion: la alta recuperacion en parcelas grandes (100% en huertos > 2 ha, 96,1% entre 0,5 y 2 ha) lo hace adecuado para censos de superficies extensas donde el objetivo son masas consolidadas.
- Integracion en flujos SIG con QGIS: el plugin qgis-segment tesela a la resolucion del modelo y postprocesa en metros, de modo que un analista puede lanzar la deteccion sobre una ortofoto sin escribir codigo.
- Seguimiento multitemporal de cubierta: entrenado con vuelos de 2017 y 2025, permite comparar la evolucion de huertos entre campanas con un IoU de 0,649 en 2017 y 0,609 en 2022 (puntuacion de investigacion).
- Procesado masivo en servidor con GPU modesta: con 80,9 M de parametros y 324 MB de pesos, cabe en GPUs de gama media y permite pipelines batch sobre grandes volumenes de ortofotos.
- Filtrado previo en estudios de biodiversidad o paisaje: como primera pasada rapida para localizar candidatos a huerto antes de un analisis fino con el modelo de 0,25 m/px en las zonas de interes.
- Linea base para fine-tuning en otras regiones: al ser un fine-tuning Apache 2.0 de SAM 2.1, sirve como punto de partida para adaptar la segmentacion de huertos a otras zonas geograficas o resoluciones.

## Benchmarks y rendimiento

Resultados en la region de calibracion (113 km², nunca usada en entrenamiento), ruta de produccion, copia de 2025:

| Modelo | IoU | Precision | Recall | Parcelas < 0,5 ha | 0,5-2 ha | > 2 ha |
|---|---|---|---|---|---|---|
| Este modelo (2.1) | 0,593 | 0,699 | 0,796 | 69,7% (531/762) | 96,1% (98/102) | 100% (31/31) |
| Version 2.0 | 0,595 | 0,703 | 0,795 | 68,8% (524/762) | 94,1% (96/102) | 100% (31/31) |
| Version 1.0 | 0,555 | 0,794 | 0,649 | 55,1% (420/762) | 85,3% (87/102) | 93,5% (29/31) |
| `sam2.1-25cm` 2.1 | 0,608 | 0,705 | 0,816 | 75,3% (574/762) | 98,0% (100/102) | 100% (31/31) |

Region de test retenida (113 km²), puntuacion de investigacion:

| Modelo | 2025 | Servicio de mapa | 2022 | 2017 |
|---|---|---|---|---|
| Este modelo (2.1) | 0,580 | 0,580 | 0,584 | 0,614 |
| Version 2.0 | 0,580 | 0,582 | 0,588 | 0,617 |
| Version 1.0 | 0,522 | 0,519 | 0,575 | 0,613 |
| `sam2.1-25cm` 2.1 | 0,584 | 0,585 | 0,586 | 0,615 |

Rendimiento computacional: 0,37 s/km² en V100 frente a 1,52 s/km² del modelo de 0,25 m/px (unas cuatro veces mas rapido). A traves del servicio de mapa en vivo, IoU de 0,588 frente a 0,589 de la version 2.0. En la region de test retenida por ruta de produccion: 0,584 en la copia de 2025 y 0,585 por el servicio de mapa (version 2.0: 0,581 y 0,584).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 80,9 M de parametros en float32 (324 MB de pesos) y teselas de 1024 px, la huella es reducida y cabe con holgura en GPUs de 8-16 GB.
- GPU recomendadas: V100 (medicion de referencia del autor: 0,37 s/km²); cualquier GPU moderna con >= 8 GB de VRAM es suficiente.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060/4060 y superiores; no se publican mediciones especificas para GPUs de consumo.
- Opciones de despliegue: libreria `sam2` (carga via `streuobst.inference.model_specs.load_model("sam2.1-50cm")`), plugin de QGIS qgis-segment, servicio de inferencia del proyecto y linea de comandos (`streuobst-tilegen --resolution 0.5`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput: 0,37 s/km² en V100 (unos 2,7 km²/s); el modelo de 0,25 m/px tarda 1,52 s/km².

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion de entrada | IoU (calibracion, 2025) | Recall parcelas < 0,5 ha | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `streuobst-sam2.1-50cm` 2.1 | 80,9 M | 0,5 m/px (512 m x 512 m) | 0,593 | 69,7% | Apache 2.0 | Hugging Face (aai-institute) |
| `streuobst-sam2.1-25cm` 2.1 | no disponible (mismo backbone Hiera Base Plus) | 0,25 m/px (256 m x 256 m) | 0,608 | 75,3% | Apache 2.0 | Hugging Face (aai-institute) |
| `streuobst-sam2.1-50cm` 2.0 | 80,9 M | 0,5 m/px | 0,595 | 68,8% | Apache 2.0 | Hugging Face (tag `v2.0`) |
| `facebook/sam2.1-hiera-base-plus` (base) | no disponible | promptable, sin especializar | no disponible para la tarea de huerto | no disponible | Apache 2.0 | Hugging Face (Meta) |

El gemelo de 0,25 m/px es mas preciso en parcelas pequenas (75,3% frente a 69,7%) pero requiere cuatro veces mas teselas y es unas cuatro veces mas lento; el modelo de 0,5 m/px es la opcion rapida para areas grandes y huertos consolidados.

## Limitaciones y advertencias

- Menor recall en parcelas pequenas: detecta el 69,7% de los huertos de menos de 0,5 ha, frente al 75,3% del modelo de 0,25 m/px; para parcelas pequenas se recomienda usar `sam2.1-25cm`.
- Dependencia de la nitidez de la imagen: aunque la version 2.1 corrige la perdida de huertos bajo desenfoque (2,7 huertos perdidos frente a 30,3 sin aumentaciones), la calidad de la ortofoto sigue afectando al resultado.
- Ligera perdida en vuelos antiguos: el IoU en 2017 baja de 0,657 (version 2.0) a 0,649 (version 2.1); la mayor parte de esa perdida proviene del entrenamiento adicional, no de las aumentaciones.
- Dominio restringido: entrenado solo con vuelos de 2017 y 2025 de la region del proyecto; no hay garantia de generalizacion a otras zonas geograficas, sensores o condiciones sin fine-tuning.
- Modelo exclusivamente de vision: no procesa texto ni idiomas; no dispone de tool calling ni capacidades de agente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio exige conservar `LICENSE` y `NOTICE` con cada copia de los pesos; el codigo del proyecto qgis-segment aun no es publico (se enlazara cuando lo sea).
- Riesgo de falsos positivos y negativos: precision 0,699 y recall 0,796 en calibracion; conviene revisar manualmente los resultados en aplicaciones con consecuencias regulatorias o economicas.
- No se han publicado datos de sesgos ni evaluaciones fuera del ambito de huertos tradicionales.

## Enlaces

- Hugging Face: https://huggingface.co/aai-institute/streuobst-sam2.1-50cm
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-base-plus
- Modelo gemelo de 0,25 m/px: https://huggingface.co/aai-institute/streuobst-sam2.1-25cm (referenciado en la model card; no se proporciona URL directa)
- Repositorio del proyecto qgis-segment: no disponible (la model card indica que se enlazara cuando sea publico)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
