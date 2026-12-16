# crawlshark/sculpture-mini

## Resumen

Sculpture Mini es un conjunto de modelos pequenos (del orden de decenas de miles de parametros) desarrollado por Nuhman PK y publicado por Crawlshark bajo licencia CC BY-SA 4.0. Su proposito no es la generacion de texto ni de imagenes, sino la generacion procedural de geometria 3D a partir de instrucciones en ingles controlado: muebles parametricos (armarios, sillas, mesas, camas, estanterias y sofas), planos de colocacion para mundos 3D y distribucion de aldeas junto a un rio. El pipeline de Hugging Face asociado es `text-to-3d` y el modelo se distribuye en formato ONNX y PyTorch.

El sistema combina un parser basado en reglas con redes neuronales muy ligeras: `parts.onnx` (16.599 bytes) predice posiciones y tamanos de cajas para 19 layouts; un decodificador recurrente de 28.266 parametros emite operaciones parametricas de cajas para armarios; una red de 26.198 parametros aprende etiquetas de assets y posiciones de brujula para mundos; y un scorer de 225 parametros elige lotes de casas en aldeas. Todo el conjunto esta disenado para ejecutarse en CPU o en el navegador, sin GPU.

Su relevancia actual es acotada pero clara: demuestra que tareas de generacion 3D estructurada y controlada pueden resolverse con modelos de menos de 30.000 parametros, ejecutables en local, con verificacion geometrica estricta y exportacion a GLB o JSON. No compite con modelos generativos de gran escala, sino con generadores procedurales y DSLs de modelado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales ligeras (decodificador recurrente y redes de regresion/clasificacion) combinadas con parser basado en reglas; no es un transformer de lenguaje |
| Parametros totales | No disponible como cifra unica; por componente: `parts.onnx` 16.599 bytes, decodificador de armarios 28.266 parametros, red de mundos 26.198 parametros, scorer de aldeas 225 parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; entrada estructurada o frases en ingles controlado) |
| Tipos de cuantizacion | No disponible; el modelo se distribuye ya en ONNX de tamano muy reducido |
| Idiomas soportados | Ingles (`en`), en formato de ingles controlado |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (`parts.onnx`, `village.onnx`) y pesos PyTorch para los componentes de entrenamiento/inferencia en Python |

## Arquitectura y entrenamiento

El componente de muebles (`parts.onnx`) recibe un indice entero int64 de estilo que indexa `parts.json` y una fila float32 con ancho, profundidad, altura y 1. Cada grupo de seis valores de salida describe el centro y el tamano de una pieza en milimetros con eje Z hacia arriba; el renderer de navegador anade frentes de cajon y tiradores, coloca las piezas y convierte a metros con eje Y hacia arriba. Se entreno con 5.046 ejemplos de cajas aditivas del split de color de entrenamiento, ajustando un mapa afin por layout.

El decodificador de armarios es recurrente (28.266 parametros) y emite operaciones parametricas de cajas una a una. El entrenamiento ajusta operandos afines sobre 2.400 programas de ensamblaje y comprime la supervision en secuencias de frases de seccion y operaciones; el parseo, las alturas de seccion y el manejo de dimensiones son explicitos. La red de mundos (26.198 parametros) aprende etiquetas de asset y brujula a partir de indicadores de palabras, agregando 418.316 colocaciones de 64.000 grafos de layout aumentados con nombres y posiciones de atlas. El scorer de aldeas (225 parametros) elige un lote de casa cada vez a partir de una matriz de 12 filas y cinco caracteristicas por fila (acceso a puente, preferencia con semilla, distancia a la casa mas cercana, ocupacion de la orilla y flag de agrupamiento).

## Capacidades

- Generacion de muebles parametricos en ingles controlado: armarios, sillas, mesas, camas, estanterias y sofas, con seleccion de layout, colores y relaciones entre objetos.
- Armarios con secciones de almacenamiento configurables (de una a cinco), anchos de 600 a 2000 mm y profundidades de 280 a 800 mm, con acabados en roble, pino o contrachapado.
- Exportacion a Sculta, JSON, vista previa y GLB verificado; en navegador se exportan mallas de cajas separadas y en Python se realiza verificacion estricta de solidos.
- Generacion de planes de colocacion para mundos 3D: hasta nueve nombres y posiciones de brujula unicas; las posiciones no especificadas usan un orden determinista.
- Generacion de aldeas riberenas procedurales con casas, puentes y arboles, con variacion estacional de colores y formas de arbol, y remix por semilla.
- Ejecucion local en CPU o en navegador mediante ONNX Runtime Web; no requiere GPU.
- No dispone de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Configuracion de mobiliario a medida en una tienda o configurador web: el modelo traduce una frase como "un armario de roble de 1120 mm de ancho y 460 mm de fondo con cuatro patas, un cajon, tres huecos, doble puerta y un borde elevado" en operaciones de cajas y un GLB verificado, lo que permite previsualizar el mueble en el navegador sin servidor GPU.
- Generacion de prototipos de escenas 3D para videojuegos o visualizacion arquitectonica: el plan de colocacion de mundos asigna nombres de assets a posiciones de brujula (por ejemplo, "cruce de huerto en el centro, aldea alpina al norte, puerto del faro al este") y se ensambla en 3D en la pestana Worlds con descarga de GLB.
- Generacion procedural de aldeas para demos o fondos: frases como "aldea riberena de otono con 5 casas, 2 puentes y 14 arboles" producen una aldea a partir de primitivas, con cambios de estacion y remix por semilla, adecuada para prototipado rapido y no para geometria final de produccion.
- Educacion y ensenanza de modelado procedural: el codigo de entrenamiento y evaluacion (`parts_train.py`, `train.py`, `world_train.py`, `benchmark.py`) permite reproducir el pipeline completo con Python 3.11 y Node 20 o superior, lo que lo convierte en un ejemplo didactico de supervision estructurada y verificacion geometrica.
- Integracion en pipelines de diseno asistido: la salida JSON y Sculta puede alimentar herramientas de CAD o de renderizado propias, y la verificacion de tamanos positivos, limites y conectividad en Python actua como control de calidad antes de exportar.
- Generacion de catalogos de mobiliario con variantes controladas: el parser basado en reglas y los modelos ligeros permiten barrer combinaciones de dimensiones, acabados y secciones de almacenamiento de forma determinista, util para generar variantes de catalogo o pruebas de regresion geometrica.

## Benchmarks y rendimiento

| Prueba | Resultado | Referencia |
|---|---|---|
| `parts.onnx`, error absoluto medio en posiciones y tamanos (518 ejemplos de test) | 9,003 mm | 11,031 mm de un diseno medio escalado a las mismas dimensiones |
| `parts.onnx`, familias mejoradas | 6 de 6 | n/a |
| Decodificador de armarios, coincidencia de hash GLB (300 armarios de test) | 300 de 300 | referencia |
| Decodificador de armarios, variantes de redaccion (900 variantes) | 900 de 900 coinciden con la IR de referencia | referencia |
| Red de mundos, nombres y posiciones tras parseo determinista (8.000 layouts y 24 pares de atlas retenidos) | todas coinciden en ambas redacciones | referencia |

Los benchmarks miden geometria dada una entrada estructurada o ingles controlado; no miden comprension libre del lenguaje, layouts no vistos, calidad de superficie, aptitud para fabricacion ni latencia completa del navegador. El decodificador excluye programas curvos y sustractivos, y los bancos de trabajo usan geometria procedural que no entra en entrenamiento ni evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; los componentes ONNX ocupan desde 225 parametros hasta 16.599 bytes y se ejecutan en CPU.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente.
- Cabe en GPU de consumo: si, aunque no es necesario; el diseno apunta a CPU y navegador.
- Opciones de despliegue: ONNX Runtime Web (`onnxruntime-web@1.23.2`) en navegador con Three.js (`three@0.180.0`), y Python 3.11 en Linux o macOS con las dependencias de `requirements.txt` y `src/setup_engine.sh`; Sculta se descarga por separado en la revision `74e1f9d`.
- Latencia y throughput: los resultados por familia en `parts-results.json` incluyen tiempos de CPU local para la llamada ONNX aislada; no se publican cifras de latencia completa del navegador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sculpture Mini (crawlshark) | 225 a 28.266 por componente | Ingles controlado o entrada estructurada | Generacion procedural de muebles, mundos y aldeas en ONNX/PyTorch | CC BY-SA 4.0 | Hugging Face y Space Sculpture Studio |
| Modelos text-to-3D generativos de gran escala (por ejemplo, basados en difusion o NeRF) | Del orden de millones a miles de millones | Texto libre | Mallas o campos volumetricos generativos | Variable | Variable |
| Generadores procedurales clasicos (reglas y DSL de modelado) | 0 (sin aprendizaje) | Reglas y parametros | Geometria parametrica determinista | Variable | Herramientas de modelado |

No se dispone de comparativas publicadas con modelos de la misma categoria en la informacion proporcionada; la comparacion con generadores generativos de gran escala es cualitativa y no se han medido metricas comunes.

## Limitaciones y advertencias

- Los benchmarks solo cubren palabras familiares y combinaciones sinteticas; no evaluan lenguaje libre, calidad estetica, geometria de distritos novedosos ni transitabilidad.
- El decodificador de armarios excluye programas curvos y sustractivos; los bancos de trabajo usan geometria procedural y no entran en entrenamiento ni evaluacion.
- El modelo de muebles (`parts.onnx`) no mide comprension del lenguaje, layouts no vistos, calidad de superficie ni aptitud para fabricacion.
- El soporte linguistico se limita al ingles controlado; no hay capacidades multilingues.
- La licencia CC BY-SA 4.0 exige atribucion y compartir bajo la misma licencia las obras derivadas; conviene revisar el cumplimiento antes de uso comercial.
- La salida depende de un parser basado en reglas y de un renderer externo (Sculta y el renderer de navegador) para anadir frentes de cajon, tiradores y conversion de unidades; la calidad final no es responsabilidad exclusiva de la red.
- El repositorio tiene un tamano de 0,0 GB y cero descargas en el momento de la consulta, lo que indica un proyecto muy reciente y con poca validacion externa.
- Riesgo de alucinacion en el sentido habitual de modelos de lenguaje: no aplica, pero si existe riesgo de layouts o dimensiones fuera de rango si la frase no respeta el ingles controlado esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crawlshark/sculpture-mini
- Space Sculpture Studio: https://huggingface.co/spaces/crawlshark/sculpture-studio
- Dataset de entrenamiento: https://huggingface.co/datasets/crawlshark/text-to-3d
