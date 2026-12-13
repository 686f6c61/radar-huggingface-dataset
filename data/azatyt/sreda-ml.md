# Azatyt/sreda-ml

## Resumen

Sreda ML 0.6.2 es un modelo neuronal sustituto (surrogate) del solver de lattice Boltzmann de Sreda, disenado para predecir el campo de viento promediado en el tiempo alrededor de edificios a partir de sus huellas y alturas. Desarrollado por el autor Azatyt, el modelo genera en una a dos segundos por ventana de 150 × 150 m lo que el solver fisico tarda entre decenas de minutos y varias horas en una GPU de escritorio. Predice la velocidad media y las tres componentes de velocidad media en ocho capas desde el suelo hasta 6 m, y de ahi la velocidad del viento a nivel de peaton (1,75 m).

Tecnicamente es un ensemble de tres U-Nets de 18,2 M de parametros cada una (semillas 0, 1 y 2), exportadas a ONNX opset 17, con un total de 72,8 MB. El modelo se distribuye como vista previa (preview) y, segun el propio autor, la version 0.6.2 no supero su test de aceptacion predefinido, por lo que no debe emplearse para aprobar disenos ni certificar confort de viento. La version 0.6.2.full anade tres redes adicionales que extienden el campo por encima de 6 m hasta el techo del dominio simulado.

La relevancia actual radica en la sustitución de simulaciones CFD costosas por inferencia neuronal rapida en fase de diseno temprano, permitiendo comparar alternativas de urbanismo en segundos sobre CPU de portatil. El modelo opera con atmosfera neutra, terreno plano, una direccion de viento por prediccion y solo valores medios (sin rachas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 3 U-Nets (image-to-image), surrogate de solver lattice Boltzmann D3Q27 |
| Parametros totales | 18,2 M (por red; ensemble de 3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana espacial de 150 × 150 m, entrada de 216 m transversal × 264 m longitudinal |
| Tipos de cuantizacion | no disponible (exportado en float32 ONNX) |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), 72,8 MB |

## Arquitectura y entrenamiento

El modelo es un ensemble de tres U-Nets convolucionales con semillas de inicializacion 0, 1 y 2, que operan como red image-to-image. La entrada se compone de tres tensores: `frames` (mascara de edificios, altura normalizada y distancia firmada a la pared mas cercana, en rejilla de 0,75 m), `ctx` (fraccion construida, altura media y altura maxima en el entorno, en rejilla de 6 m) y una salida `field` de 32 canales que codifica velocidad media y componentes u, v, w en ocho capas. Se aplica un truco de espejo por lotes (frame y su reflejo en filas) y la prediccion final es la media de ambas salidas, revirtiendo el reflejo y el signo de v.

Los datos de entrenamiento son 870 escenas etiquetadas por el solver de Sreda: 312 arrays sinteticos, 110 ciudades japonesas del Project PLATEAU, 344 ciudades de Rusia y Bielorrusia con edificios de OpenStreetMap y 104 ciudades europeas (Berlin, Amsterdam, Rotterdam, Paris). Las etiquetas provienen de simulacion LES con colision cumulante, inflow logaritmico turbulento (z0 = 0,5 m, 5 m/s a 10 m) y promedio temporal. Parte de las etiquetas se calcularon con un port CUDA del mismo solver, calibrado contra el solver WebGPU. Las ciudades y sitios de test nunca se usaron en entrenamiento.

## Capacidades

- Prediccion del mapa de viento a nivel de peaton (K a 1,75 m) en ventanas de 150 × 150 m.
- Prediccion del campo de viento en ocho capas de 0,75 m de grosor, de 0 a 6 m de altura.
- Estimacion de velocidad media y componentes u, v, w promediadas en el tiempo.
- Composicion de sitios mayores que una ventana mediante ventanas en rejilla de 120 m con mezcla ponderada.
- Extension del campo por encima de 6 m mediante las redes adicionales de la version beta 0.6.2.full (N, S, V).
- Inferencia rapida en CPU de portatil con onnxruntime (aproximadamente 1,5 s por ventana).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente regresivo espacial.

## Casos de uso

- Estudios de diseno urbano temprano: comparar rapidamente distintas disposiciones de edificios y orientaciones de viento antes de comprometer recursos en simulacion completa.
- Evaluacion de confort de viento a nivel de peaton: obtener un mapa preliminar de K a 1,75 m para identificar zonas potencialmente problematicas en un barrio.
- Analisis de alternativas de altura y densidad: variar alturas de edificios y observar el impacto en el campo de viento en segundos, gracias a la inferencia de ~1,5 s por ventana.
- Filtrado previo a CFD: descartar opciones de diseno poco prometedoras antes de lanzar el solver completo, reduciendo coste computacional.
- Docencia y visualizacion: generar campos de viento plausibles en entornos urbanos para materiales didacticos o demostraciones interactivas en portatil.
- Planificacion de espacios publicos: estimar zonas de resguardo o exposicion al viento en plazas y calles para orientar el diseno de mobiliario urbano y vegetacion.

## Benchmarks y rendimiento

La informacion proporcionada incluye el inicio de una tabla de evaluacion (coeficiente de correlacion r de K entre modelo y solver para las versiones 0.6.2 y 0.6.1), pero los datos numericos no estan disponibles en el extracto. La model card indica ademas que la version 0.6.2 no supero su test de aceptacion predefinido.

No se han publicado resultados de benchmarks numericos completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo pesa 72,8 MB en float32; cabe holgadamente en cualquier GPU consumer (menos de 1 GB incluyendo activaciones para una ventana).
- GPU recomendadas: cualquier GPU moderna con soporte ONNX Runtime (RTX 3060 en adelante, A100, H100). No requiere GPU para funcionar.
- Cabe en CPU de portatil: si, es el escenario objetivo (~1,5 s por ventana con onnxruntime en CPU).
- Opciones de despliegue: onnxruntime (Python), integrable en pipelines propios; el repositorio incluye `sreda_ml_example.py` para construccion de entradas y ejecucion.
- Latencia: aproximadamente 1,5 s por ventana (frame y espejo) en CPU de portatil; throughput no detallado en la informacion disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de surrogate CFD para viento urbano en la documentacion proporcionada. La comparacion natural es contra el propio solver de Sreda (lattice Boltzmann D3Q27, LES), que tarda de decenas de minutos a horas en GPU de escritorio frente a los ~1,5 s del modelo, a costa de menor fidelidad y de no haber superado el test de aceptacion.

| Modelo | Parametros | Contexto/dominio | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sreda ML 0.6.2 | 18,2 M (×3) | Ventana 150 × 150 m, 0-6 m | Apache 2.0 | Hugging Face (ONNX) |
| Solver Sreda (referencia) | no aplica | Dominio completo, LES | no disponible | Herramienta del autor |
| Otros surrogates CFD urbanos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estado preview: la version 0.6.2 no supero su test de aceptacion; no usar para aprobar disenos ni certificar confort de viento.
- Solo atmosfera neutra, terreno plano y una direccion de viento por prediccion; no modela rachas.
- Solo valores medios promediados en el tiempo; no captura turbulencia instantanea.
- No ve puentes ni volumenes elevados: solo edificios apoyados en el suelo.
- Alturas de edificios en Rusia y Bielorrusia estimadas como niveles de OSM × 3 m.
- Ventanas de 150 × 150 m requieren composicion con mezcla ponderada para sitios mayores, lo que puede introducir artefactos en bordes.
- Riesgo de error en geometrias fuera de la distribucion de entrenamiento (ciudades no representadas, morfologias atipicas).
- Licencia Apache 2.0 permite uso comercial, pero la advertencia de no certificacion debe respetarse en produccion.
- No es un modelo linguistico: no soporta texto, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Azatyt/sreda-ml
- Ejemplo de uso incluido en el repositorio: `sreda_ml_example.py`
- Project PLATEAU (MLIT Japon): https://www.mlit.go.jp/plateau/
- OpenStreetMap (ODbL 1.0): https://www.openstreetmap.org/
- Berlin LoD2 (dl-de/zero-2-0): no disponible enlace directo en la informacion
- 3DBAG (TU Delft / 3DGI, CC BY 4.0): https://3dbag.nl/
- IGN BD TOPO (Licence Ouverte 2.0): https://geoservices.ign.fr/bdtopo
