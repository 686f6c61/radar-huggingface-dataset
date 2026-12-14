# crawlshark/sculptre-mini

## Resumen

Sculptre Mini es un conjunto de tres redes neuronales de muy pequeno tamano publicadas por Crawlshark (autor: Nuhman PK) para generacion de contenido 3D procedural a partir de instrucciones en ingles controlado. No es un modelo de lenguaje generativo al uso: se compone de un decodificador recurrente de 28.266 parametros que emite operaciones parametricas de cajas para construir muebles (armarios, estanterias), una red de 26.198 parametros que aprende etiquetas de assets y posiciones cardinales para planes de colocacion de mundos, y un scorer de 225 parametros que selecciona lotes de casas en un generador de aldeas fluviales. Los tres modelos suman menos de 55.000 parametros en total.

El modelo resuelve un problema muy acotado: convertir frases en ingles con estructura controlada (dimensiones en milimetros, secciones de almacenamiento, nombres de assets y puntos cardinales) en representaciones intermedias verificables (IR, JSON, GLB) que un motor de renderizado o un pipeline de fabricacion puede consumir. La relevancia practica esta en que toda la inferencia corre en CPU o en el navegador, sin GPU, y en que el autor publica verificaciones estrictas de solidez y comparaciones de hashes GLB contra referencias.

La arquitectura no es un transformer: son redes recurrentes y lineales de juguete entrenadas sobre datos sinteticos (2.400 programas de ensamblaje, 64.000 grafos de layout, 4.000 planes de aldea). El contexto no se mide en tokens sino en la longitud de la frase controlada y en el numero de operaciones de la secuencia. La licencia es CC BY-SA 4.0, lo que impone obligaciones de atribucion y compartir-al-igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red recurrente (decoder de muebles, 28.266 parametros), red de etiquetado (mundo, 26.198 parametros), scorer lineal (aldea, 225 parametros); no es transformer |
| Parametros totales | 54.689 (suma de las tres redes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (frases de ingles controlado; sin ventana de tokens definida) |
| Tipos de cuantizacion | no disponible (pesos ONNX float32 y checkpoints PyTorch; sin cuantizaciones publicadas) |
| Idiomas soportados | en (ingles controlado) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | ONNX (village.onnx), PyTorch (checkpoints), GLB como salida; repositorio de 0.0 GB |

## Arquitectura y entrenamiento

El decodificador de muebles es una red recurrente de 28.266 parametros que emite operaciones parametricas de cajas una a una. El entrenamiento ajusta operandos afines sobre 2.400 programas de ensamblaje y comprime la supervision en secuencias de frases de seccion y de operaciones. El parsing, las alturas de seccion y el manejo de dimensiones son explicitos (no aprendidos). El caso del cajon inmediatamente debajo de tres cubbies queda retenido como prueba de generalizacion. La red de mundo (26.198 parametros) aprende etiquetas de asset y de punto cardinal a partir de indicadores de palabras, agregando 418.316 colocaciones de 64.000 grafos de layout, aumentados con nombres y posiciones de atlas. El scorer de aldea (225 parametros) elige un lote de casa a la vez a partir de un tensor `lots` de 12 filas y cinco caracteristicas por fila (acceso a puente, preferencia sembrada, distancia a la casa mas cercana, ocupacion de la orilla y flag de agrupamiento).

No hay RLHF ni DPO. La innovacion tecnica es la verificacion estricta: el autor compara hashes GLB contra referencias (300 de 300 armarios de test coinciden) y variantes de redaccion contra la IR de referencia (900 de 900), y en el mundo 8.000 layouts retenidos y 24 pares de atlas retenidos coinciden en nombres y posiciones. El scorer ONNX coincide en 3.984 de 4.019 decisiones de referencia. Estas cifras miden acuerdo con una politica sintetica, no calidad estetica.

## Capacidades

- Generacion de muebles parametricos (armarios, estanterias) a partir de frases en ingles controlado con dimensiones en milimetros (ancho 600-2000 mm, fondo 280-800 mm) y de una a cinco secciones de almacenamiento.
- Seleccion de material entre roble, pino o contrachapado.
- Exportacion a Sculta, JSON, preview y GLB verificado; el navegador exporta mallas de cajas separadas.
- Verificacion estricta de solidez en Python.
- Generacion de planes de colocacion de mundos: hasta nueve nombres de asset y posiciones de brujula unicas; las posiciones no especificadas usan un orden determinista.
- Generacion de aldeas fluviales con casas, puentes y arboles, con estaciones que cambian colores y formas de arbol, y remix por semilla.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles controlado.
- Capacidades especiales: inferencia en CPU y en navegador (onnxruntime-web), sin GPU.

## Casos de uso

- Diseno de mobiliario parametrico: un carpintero o disenador describe un armario en una frase con medidas y secciones, y obtiene un GLB verificado en solidez listo para revisar o fabricar. Es adecuado porque la red emite operaciones de cajas con dimensiones explicitas y el pipeline valida el solido.
- Previsualizacion en navegador: la exportacion de mallas de cajas separadas permite renderizar el mueble en el cliente sin backend, util para configuradores de producto en e-commerce.
- Generacion de planes de nivel para videojuegos: la red de mundo produce planes de colocacion con nombres y puntos cardinales, que se ensamblan en 3D en la pestana Worlds de Sculptre Studio; encaja en prototipado rapido de mapas con distritos preconstruidos.
- Poblamiento procedural de escenas: el generador de aldeas coloca casas, puentes y arboles con conteos exactos controlados por el renderizador, util para escenas de fondo en animacion o demos tecnicas.
- Docencia de IA de bajo coste: con menos de 55.000 parametros y entrenamiento reproducible en CPU, sirve para explicar parsing explicito, verificacion de salidas y evaluacion contra referencias.
- Pruebas de regresion de pipelines 3D: los hashes GLB y los JSON de referencia permiten montar tests automatizados de exportacion en CI sin GPU.
- Generacion de variantes estacionales: el cambio de estacion y el remix por semilla permiten producir variantes de una misma aldea para catalogos o moodboards.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| Armarios de test (hash GLB) | 300 / 300 coinciden | Verificacion estricta de solidez |
| Variantes de redaccion (IR) | 900 / 900 coinciden | Tres redacciones por caso |
| Mundo, layouts retenidos | 8.000 / 8.000 nombres y posiciones | Dos redacciones |
| Mundo, pares de atlas retenidos | 24 / 24 | — |
| Scorer de aldea (ONNX vs referencia) | 3.984 / 4.019 decisiones | Acuerdo con politica sintetica |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, y no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: 0 GB; los tres modelos caben en memoria RAM (menos de 55.000 parametros, pesos float32 de unos pocos cientos de KB).
- GPU recomendadas: ninguna; inferencia en CPU o en navegador con onnxruntime-web.
- Cabe en cualquier GPU consumer y en cualquier CPU moderna; no requiere acelerador.
- Opciones de despliegue: Python 3.11 con el script `mini.py` y `world.py`, ONNX Runtime (nativo y web), Node 20+ para el renderizador de aldeas, y Sculptre Studio en Hugging Face Spaces.
- Latencia y throughput: no disponibles de forma numerica; el autor indica que ambos modelos corren localmente en CPU o en el navegador, lo que sugiere latencias de milisegundos por frase, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sculptre Mini | 54.689 (tres redes) | no disponible | Texto a 3D procedural (muebles, mundos, aldeas) | CC BY-SA 4.0 | Hugging Face, Spaces, ONNX |
| Modelos text-to-3D generativos (p. ej. Shap-E, Point-E) | millones | no disponible | Texto a malla/punto 3D | licencias variadas | Hugging Face, repos |
| Generadores procedurales clasicos (reglas) | 0 (no neuronal) | no disponible | Layout y geometria por reglas | variable | librerias |

La comparacion directa no es posible con los datos disponibles: Sculptre Mini no es un modelo de lenguaje ni un generador de malla densa, sino un conjunto de redes de juguete para dominios cerrados. Frente a Shap-E o Point-E, la diferencia es de escala (tres ordenes de magnitud menos parametros) y de alcance (solo muebles y layouts con vocabulario controlado). Frente a generadores por reglas, la diferencia es que aqui hay aprendizaje de operandos y etiquetas, pero con verificacion determinista.

## Limitaciones y advertencias

- Solo acepta ingles controlado; no evalua lenguaje libre ni combinaciones no sinteticas.
- El benchmark no evalua calidad estetica, geometria de distrito novedosa ni transitabilidad (walkability).
- El scorer de aldea mide acuerdo con una politica sintetica, no preferencia humana.
- Riesgo de alucinacion estructural: fuera del vocabulario controlado el parsing explicito puede rechazar o malinterpretar la frase; no hay garantia de salida valida.
- El caso del cajon bajo tres cubbies esta retenido, pero el resto de combinaciones no cubre todos los ordenes posibles.
- Licencia CC BY-SA 4.0: obliga a atribucion y a compartir-al-igual las obras derivadas; revisar compatibilidad para uso comercial propietario.
- El repositorio es de 0.0 GB y el modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Dependencias de version concreta (Python 3.11, Node 20/24, three@0.180.0, onnxruntime-web@1.23.2, revision 74e1f9d de Sculta) que pueden romper la reproducibilidad si cambian.
- No hay soporte de tool calling, agentes ni multilingue; no es un sustituto de un LLM para tareas generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crawlshark/sculptre-mini
- Sculptre Studio (Space): https://huggingface.co/spaces/crawlshark/sculptre-studio
- Dataset text-to-3d: https://huggingface.co/datasets/crawlshark/text-to-3d
- Resultados de armarios: cabinet-results.json (en el repositorio del modelo)
- Resultados de mundo: world-results.json (en el repositorio del modelo)
- Resultados de aldea: village-results.json (en el repositorio del modelo)
- Plan de mundo de ejemplo: example/world-plan.json
- Renderizador de aldea: village.js
- Tests de layout: village.test.mjs
