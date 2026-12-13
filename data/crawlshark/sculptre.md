# crawlshark/sculptre

## Resumen

Sculptre es un modelo neuronal muy compacto (41.501 parametros) desarrollado por crawlshark que convierte tres clausulas breves en ingles en un diorama 3D coloreado en formato GLB. No genera geometria directamente: su funcion es predecir los nombres de tres props y sus direcciones de colocacion relativas a un prop central, y luego un motor Python externo llamado Sculta lee las medidas, valida el plan contra el prompt y construye y verifica la geometria resultante.

El modelo resuelve un problema acotado de planificacion espacial: dado un prompt como "Center the orchard tree. Place the crystal cluster 300 mm to the right. Place the mushroom 400 mm behind.", el clasificador identifica los objetos de un catalogo cerrado (24 nombres repartidos en cuatro familias: living space, village, woodland y marketplace) y las relaciones direccionales (left, right, front, behind) con separaciones enteras entre 160 y 910 mm. Es relevante como ejemplo de pipeline hibrido entre red neuronal minima y generacion procedural verificable, con metricas de exito publicadas y latencias en CPU.

La arquitectura es un codificador de clausulas compartido con posiciones de palabra y presencia agrupada de palabras, una capa oculta de 128 unidades y clasificadores separados de objeto y direccion. Se distribuye en safetensors y ONNX, con licencia CC-BY-SA-4.0, y esta pensado para ejecutarse en CPU sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de clausulas con capa oculta de 128 unidades y clasificadores separados de objeto y direccion |
| Parametros totales | 41.501 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de tres clausulas cortas en ingles) |
| Tipos de cuantizacion | no disponible (pesos PyTorch y grafo ONNX en FP32) |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors, ONNX (model.onnx, 166.854 bytes), PyTorch (166.484 bytes) |

## Arquitectura y entrenamiento

El modelo es una red neuronal minima de 41.501 parametros que actua como planificador. Un codificador de clausulas compartido combina posiciones de palabra y presencia agrupada de palabras, pasa por una capa oculta de 128 unidades y alimenta dos cabezas de clasificacion: una para el nombre del objeto y otra para la direccion relativa. El modelo no genera malla 3D; la geometria la produce Sculta, un motor procedural externo (GPL-3.0-or-later, revision 74e1f9d) que el pipeline invoca tras validar el plan.

El entrenamiento parte de cero sobre 9.600 filas espaciales sinteticas del dataset crawlshark/text-to-3d (coleccion spatial), con 1.200 filas de validacion. Se ejecutaron dos variantes: una solo con los prompts originales y otra aumentada que anade dos reformulaciones generadas por fila de entrenamiento. Ambas usan ocho epocas y el optimizador AdamW. Los layouts de test reservan right con behind y left con front, y ambas ordenaciones de esos pares se excluyen del entrenamiento; los dos patrones de reescritura tambien se excluyen del aumento. El conjunto de test son los mismos 1.200 layouts en las tres condiciones.

## Capacidades

- Prediccion de nombres de props de un catalogo cerrado de 24 objetos en cuatro familias (living space, village, woodland, marketplace).
- Prediccion de direcciones relativas (left, right, front, behind) respecto al prop central.
- Manejo de separaciones enteras entre 160 y 910 mm (400 mm por defecto) y longitudes de eje mayor entre 600 y 1.550 mm.
- Generacion de planes JSON editables y escenas GLB coloreadas mediante el motor Sculta.
- Verificacion de plan, dimensiones, colocacion, cabecera GLB y materiales, con hasta 12 intentos procedurales por prompt.
- Ejecucion en CPU con latencias de milisegundos en el clasificador.
- No soporta tool calling, agentes, vision, audio ni razonamiento multi-paso general.

## Casos de uso

- Generacion de dioramas 3D para prototipado rapido: el modelo convierte tres clausulas en un plan de props y Sculta produce un GLB coloreado listo para previsualizar en un visor.
- Poblar escenas de videojuegos o entornos virtuales con props de catalogo: la salida JSON permite ajustar posiciones y longitudes antes de exportar la geometria.
- Creacion de assets para demostraciones y material docente: la latencia de prompt a GLB (mediana de 191 ms en un portatil Apple M3) permite iterar en tiempo real sobre variaciones de seed.
- Validacion automatica de pipelines procedurales: el modelo sirve como caso de prueba de un flujo que verifica plan, geometria y materiales con criterios de aceptacion medibles.
- Integracion en herramientas de autoría 3D: el plan JSON y el codigo fuente Sculta editable se pueden incorporar a un editor para que el usuario refine manualmente el resultado.
- Pruebas de regresion de modelos pequenos: los benchmarks de planificacion y las comprobaciones estrictas de geometria permiten usar Sculptre como referencia en CI para detectar degradaciones en pipelines de generacion 3D.

## Benchmarks y rendimiento

Resultados de planificacion sobre los mismos 1.200 layouts de test (acuerdo exacto para los tres nombres de prop y ambas direcciones):

| Entrenamiento | Prompts originales | Rewrite 4 | Rewrite 5 |
|---|---:|---:|---:|
| Solo originales | 100% | 35,83% | 87,50% |
| Aumentado | 100% | 100% | 100% |

Todos los 1.200 prompts originales de test pasaron las comprobaciones de plan y dimensiones, la ejecucion estricta de geometria, las comprobaciones de colocacion y las de cabecera y materiales GLB, con hasta 12 intentos procedurales cada uno. El umbral de publicacion exige al menos 95% en cada test de planificacion y en escenas completas, una puntuacion sumada de planificacion superior a la linea base y como maximo un 2% de fallos de construccion o prediccion.

Latencias medianas / percentil 95 en milisegundos sobre un portatil Apple M3 (CPU), batch de uno y worker Sculta persistente:

| Condiciones | Solo ONNX (ms) | Planificador PyTorch (ms) | Prompt a GLB (ms) |
|---|---:|---:|---:|
| Tras trabajos de batch y navegador | 0,135 / 0,406 | 0,731 / 3,199 | 191,325 / 963,827 |
| Con tests de navegador | 0,202 / 0,903 | 1,048 / 9,862 | 399,815 / 2.100,875 |
| Durante renderizado y auditoria | 0,283 / 6,807 | 1,251 / 26,006 | 612,090 / 3.139,454 |

La paridad FP32 entre PyTorch y ONNX se comprobo sobre 3.600 entradas de test: todas las predicciones de objeto y relacion coincidieron, con una diferencia absoluta maxima de logits inferior a 0,000008.

## Requisitos de hardware

- Inferencia en CPU; no requiere GPU. Los pesos PyTorch ocupan 166.484 bytes y el grafo ONNX 166.854 bytes, sin contar librerias de runtime, assets ni Sculta.
- Entorno recomendado: Python 3.11, Git, Node.js 20 o superior y la CLI de Hugging Face, en macOS o Linux.
- Cabe en cualquier maquina consumer; las latencias publicadas se midieron en un portatil Apple M3.
- Opciones de despliegue: script local en Python con PyTorch u ONNX Runtime, y demo en navegador con ONNX y WebAssembly/WebGL.
- Throughput y latencia: mediana de 0,135 ms por llamada al clasificador ONNX y de 191 ms de prompt a GLB en condiciones normales; en carga alta la mediana sube a 612 ms.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Sculptre no es un generador text-to-3D generativo al uso, sino un planificador de 41.501 parametros acoplado a un motor procedural externo, por lo que la comparacion directa con modelos text-to-3D de mayor escala requeriria datos que no estan disponibles.

## Limitaciones y advertencias

- Solo acepta ingles y un catalogo cerrado de 24 props y cuatro direcciones; no generaliza a objetos o relaciones fuera de ese vocabulario.
- El modelo no genera geometria: depende de Sculta (GPL-3.0-or-later) para construir las escenas, lo que anade una dependencia externa y obligaciones de licencia propias.
- Los prompts deben seguir el formato de tres clausulas con separaciones enteras entre 160 y 910 mm y longitudes entre 600 y 1.550 mm; las entradas fuera de rango se rechazan.
- La variante sin aumento cae al 35,83% en el patron Rewrite 4, lo que muestra sensibilidad a reformulaciones no vistas durante el entrenamiento.
- La licencia CC-BY-SA-4.0 impone atribucion y compartir igual para usos derivados, lo que puede condicionar el uso comercial.
- No hay datos publicados sobre sesgos, tasas de alucinacion en el sentido generativo ni comportamiento fuera del dominio espacial; el riesgo principal es la prediccion incorrecta de props o direcciones, mitigada por las comprobaciones del pipeline.
- El modelo es experimental (0 descargas y 0 likes en el momento de la consulta) y no debe tratarse como componente de produccion sin validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crawlshark/sculptre
- Demo en vivo: https://huggingface.co/spaces/crawlshark/sculptre-studio
- Descarga ONNX: https://huggingface.co/crawlshark/sculptre/resolve/main/model.onnx
- Dataset de entrenamiento: https://huggingface.co/datasets/crawlshark/text-to-3d
- Motor Sculta: https://github.com/wrong-nebula/sculta
- Benchmark de latencia CPU: latency.json (en el repositorio del modelo)
- Metricas: metrics.json (en el repositorio del modelo)
- Resultados de paridad PyTorch/ONNX: parity.json (en el repositorio del modelo)
