# crawlshark/sculpture

## Resumen

Sculpture es un modelo de generacion de 3D procedural desarrollado por crawlshark, publicado en Hugging Face bajo el identificador `crawlshark/sculpture`. Con solo 41.501 parametros, es una red neuronal muy pequena que traduce tres clausulas cortas en ingles a un plan de escena: predice tres nombres de props y sus direcciones de colocacion relativas. Un script en Python lee las medidas, valida el plan contra el prompt y llama a Sculta (motor externo GPL-3.0-or-later) para construir y verificar la geometria, produciendo un diorama 3D en color exportado como GLB.

El modelo no genera mallas directamente: actua como planificador de escenas y depende de Sculta para la geometria. Se distribuye en formato ONNX (solo clasificador) y pesos PyTorch, con inferencia en CPU. Su relevancia radica en ser un ejemplo de pipeline hibrido neuro-procedural para text-to-3D de bajo coste, con benchmarks de latencia y paridad FP32 publicados y un Space de demostracion en vivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de clasificacion de clausulas (encoder compartido con posiciones de palabra y presencia agrupada, capa oculta de 128 unidades, clasificadores separados de objeto y direccion) |
| Parametros totales | 41.501 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa tres clausulas cortas en ingles) |
| Tipos de cuantizacion | no disponible (pesos PyTorch de 166.484 bytes y grafo ONNX de 166.854 bytes en FP32) |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors, ONNX, PyTorch |

## Arquitectura y entrenamiento

El modelo es una red neuronal pequena entrenada desde cero. El encoder de clausulas compartido utiliza posiciones de palabra y presencia agrupada de palabras, con una capa oculta de 128 unidades y clasificadores separados para objeto y direccion. El entrenamiento se realizo sobre 9.600 filas sinteticas de datos espaciales del dataset `crawlshark/text-to-3d` (coleccion spatial), con 1.200 filas de validacion. Existen dos variantes: una entrenada solo con los prompts originales y otra aumentada con dos parafraseos generados por fila de entrenamiento. Ambas usan ocho epocas y AdamW.

La evaluacion mide acuerdo exacto en los tres nombres de props y las dos direcciones sobre los mismos 1.200 layouts. Los layouts de test reservan las combinaciones derecha-con detras e izquierda-con delante, y ambos ordenes de esos pares quedan excluidos del entrenamiento. Los dos patrones de reescritura tambien quedan excluidos del aumento de datos. El pipeline completo combina la prediccion del modelo con validacion de plan, comprobaciones de dimensiones, ejecucion estricta de geometria en Sculta, verificacion de colocacion y comprobacion de cabecera y materiales GLB, con hasta 12 intentos procedurales por escena.

## Capacidades

- Planificacion de escenas 3D: predice tres nombres de props y sus direcciones de colocacion (izquierda, derecha, delante en Y negativa, detras) a partir de tres clausulas en ingles.
- Generacion de dioramas 3D en color exportados a GLB mediante el motor procedural Sculta.
- Validacion de plan contra el prompt y comprobaciones de dimensiones y colocacion.
- Control de longitudes por prop mediante frases del tipo "Make the tower 1250 mm on its longest axis", con rangos de 600 a 1.550 mm.
- Gaps de borde enteros entre 160 y 910 mm, con valor por defecto de 400 mm y eje mas largo por defecto de 1.000 mm por prop.
- Catalogo de props en cuatro familias: Living space (chair, table, stool, bookshelf, sideboard, lounge chair), Village (hut, silo, tower, house, lighthouse, garage), Woodland (stump, mushroom, pine tree, orchard tree, sandstone stack, crystal cluster) y Marketplace (crate, barrel, chest, pallet, signpost, oil drum).
- Inferencia en CPU y exportacion ONNX del clasificador.
- No soporta tool calling, agentes, vision ni audio; el ambito es estrictamente text-to-3D procedural en ingles.

## Casos de uso

- Generacion de dioramas para prototipado de videojuegos: el modelo planifica escenas de tres props en segundos y Sculta exporta GLB listo para importar en motores como Unity o Unreal, util para blockouts rapidos.
- Creacion de escenas de interior para visualizacion arquitectonica: prompts como "Center the table. Place the chair 300 mm to the right. Place the sideboard 400 mm behind" producen composiciones editables con fuente Sculta y JSON de escena.
- Demostraciones interactivas en navegador: el Space sculpture-studio usa el clasificador ONNX y ensambla mallas fijas del dataset localmente, con pestanas Worlds y Architecture para cargar ejemplos existentes.
- Generacion de assets para prototipos de realidad aumentada o VR: los GLB con materiales en color y dimensiones controladas (600-1.550 mm) sirven como placeholders consistentes en escala.
- Investigacion en pipelines neuro-procedurales: el modelo y sus scripts de entrenamiento y benchmark (latency.json, parity.json, metrics.json) permiten reproducir el flujo completo de codificacion de clausulas, planificacion y validacion geometrica.
- Automatizacion de escenas para experiencias educativas o narrativas: la combinacion de familias de props (Village, Woodland, Marketplace) permite generar escenarios tematicos a partir de descripciones breves en ingles.
- Evaluacion de paridad ONNX frente a PyTorch: el grafo ONNX cubre solo el clasificador y se ha verificado paridad FP32 sobre 3.600 entradas de test con diferencia maxima de logits inferior a 0.000008.

## Benchmarks y rendimiento

Resultados de planificacion exacta (tres props y dos direcciones correctos sobre 1.200 layouts):

| Entrenamiento | Prompts originales | Rewrite 4 | Rewrite 5 |
|---|---:|---:|---:|
| Solo original | 100% | 35,83% | 87,50% |
| Aumentado | 100% | 100% | 100% |

Los 1.200 prompts originales de test tambien pasaron comprobaciones de plan y dimensiones, ejecucion estricta de geometria, verificacion de colocacion y comprobacion de cabecera y materiales GLB, con hasta 12 intentos procedurales por escena. La puerta de release exige al menos 95% en cada test de planificacion y en escenas completas, una puntuacion de planificacion sumada superior a la linea base y como maximo un 2% de fallos de construccion o prediccion.

Latencia en un portatil con CPU Apple M3 (mediana / percentil 95 en milisegundos, batch 1, 100 prompts espaciales, cinco calentamientos, worker persistente de Sculta):

| Condiciones | Solo ONNX (ms) | Planificador PyTorch (ms) | Prompt a GLB (ms) |
|---|---:|---:|---:|
| Tras trabajos de batch y navegador | 0,135 / 0,406 | 0,731 / 3,199 | 191,325 / 963,827 |
| Con tests de navegador | 0,202 / 0,903 | 1,048 / 9,862 | 399,815 / 2100,875 |
| Durante trabajos de render y auditoria | 0,283 / 6,807 | 1,251 / 26,006 | 612,090 / 3139,454 |

La columna ONNX mide una llamada al clasificador sobre caracteristicas codificadas; la columna de planificador incluye parseo, prediccion PyTorch y comprobaciones; la columna completa incluye generacion, reintentos, validacion y exportacion GLB a memoria, excluyendo arranque, render de preview y escritura a disco. La tabla de figuras de referencia publicadas aparece truncada en la model card.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse en CPU; los benchmarks se hicieron en un portatil Apple M3.
- VRAM estimada: practicamente nula; los pesos PyTorch ocupan 166.484 bytes y el grafo ONNX 166.854 bytes, ambos excluyendo librerias de runtime, assets y Sculta.
- GPU recomendadas: no aplica; no se requieren GPU para el clasificador.
- Cabe en cualquier GPU consumer y en CPU sin problemas de memoria.
- Opciones de despliegue: Python 3.11 con PyTorch y el motor Sculta (revision 74e1f9d, GPL-3.0-or-later), exportacion ONNX para integracion en navegador mediante WebAssembly y WebGL, y el Space de Hugging Face para demo.
- Latencia y throughput: mediana de 0,135 ms en ONNX y 0,731 ms en planificador PyTorch en condiciones descargadas; el pipeline completo prompt a GLB ronda 191 ms de mediana en condiciones descargadas y hasta 612 ms en carga.
- Requisitos de entorno: Python 3.11, Git, Node.js 20 o superior y la CLI de Hugging Face en macOS o Linux para la ejecucion local.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. El modelo es un planificador de 41.501 parametros acoplado a un motor procedural externo, categoria para la que no se ofrecen alternativas comparables en la model card. Datos disponibles para una comparacion futura: tamano de 41.501 parametros, contexto no disponible, licencia CC-BY-SA-4.0 y dependencia de Sculta bajo GPL-3.0-or-later.

## Limitaciones y advertencias

- Ambito muy restringido: solo acepta prompts en ingles con tres clausulas que nombren props del catalogo soportado; los prompts fuera de esa estructura pueden fallar.
- Dependencia de Sculta: la geometria, validacion y exportacion GLB las realiza un motor externo con licencia GPL-3.0-or-later, lo que condiciona la distribucion y el uso comercial del pipeline completo.
- Licencia CC-BY-SA-4.0 para los pesos: exige atribucion y compartir bajo la misma licencia las obras derivadas, con implicaciones para uso comercial.
- Riesgo de alucinacion de plan: el modelo puede predecir nombres o direcciones no presentes en el prompt; el pipeline lo mitiga con comprobaciones de plan y reintentos, pero no elimina el riesgo.
- Cobertura de test limitada: los layouts de test reservan combinaciones concretas de direcciones y excluyen patrones de reescritura, por lo que el rendimiento en distribuciones fuera de ese diseno no esta garantizado.
- El grafo ONNX cubre solo el clasificador; la generacion 3D completa requiere el pipeline Python con Sculta.
- La variante entrenada solo con prompts originales cae al 35,83% en el patron Rewrite 4, lo que muestra sensibilidad al fraseo; se recomienda usar la variante aumentada.
- La demo en navegador ensambla mallas fijas del dataset, no geometria generada en tiempo real, y sus tiempos dependen de la entrega de assets, WebAssembly y WebGL.
- No hay informacion sobre sesgos, comportamiento multilingue ni robustez ante prompts adversarios mas alla de los 120 casos aleatorios y cuatro prompts invalidos del script stress.py.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crawlshark/sculpture
- Space de demostracion: https://huggingface.co/spaces/crawlshark/sculpture-studio
- Grafo ONNX: https://huggingface.co/crawlshark/sculpture/resolve/main/model.onnx
- Benchmark de CPU: https://huggingface.co/crawlshark/sculpture/blob/main/latency.json
- Motor Sculta: https://github.com/wrong-nebula/sculta
- Dataset de entrenamiento: https://huggingface.co/datasets/crawlshark/text-to-3d
- Coleccion espacial del dataset: https://huggingface.co/datasets/crawlshark/text-to-3d/tree/40a78595a027c817833ef086c4b1394daa6dd8eb/collections/spatial
- Ejemplos de escena: https://huggingface.co/crawlshark/sculpture/tree/main/example, https://huggingface.co/crawlshark/sculpture/tree/main/village, https://huggingface.co/crawlshark/sculpture/tree/main/interior
- Metricas y paridad: https://huggingface.co/crawlshark/sculpture/blob/main/metrics.json, https://huggingface.co/crawlshark/sculpture/blob/main/parity.json
