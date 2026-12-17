# crawlshark/sculptre

## Resumen

Sculpture (identificador `crawlshark/sculptre` en el Hub) es un sistema de generacion de escenas 3D procedurales a partir de texto en ingles, desarrollado por el usuario crawlshark. No es un modelo generativo de malla en el sentido habitual: se trata de una red neuronal muy pequena (41.501 parametros) que predice los nombres de tres props y sus direcciones de colocacion a partir de tres clausulas cortas en ingles, y un pipeline en Python que interpreta esas predicciones, las valida contra el prompt y llama al motor geometrico Sculta para construir y verificar la escena, exportandola en GLB con color.

La relevancia del proyecto es metodologica mas que de escala: demuestra que una red de 41.501 parametros entrenada desde cero sobre datos sinteticos (9.600 filas de entrenamiento y 1.200 de validacion del dataset `crawlshark/text-to-3d`) puede resolver con exactitud del 100% una tarea de planificacion espacial estructurada, con inferencia en CPU en menos de 1 ms para el planificador y del orden de 190-600 ms para el pipeline completo de prompt a GLB en un portatil con CPU Apple M3.

El modelo esta publicado en formato ONNX (166.854 bytes) y safetensors/PyTorch (166.484 bytes), con licencia CC-BY-SA-4.0, y forma parte de un ecosistema que incluye una demo en Space, un benchmark de latencia en CPU y un repositorio de evaluacion reproducible. El alcance linguistico es exclusivamente ingles y el dominio esta restringido a cuatro familias de props predefinidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feed-forward con codificador compartido de clausulas (posiciones de palabra y presencia agregada de palabras), capa oculta de 128 unidades y clasificadores separados de objeto y direccion |
| Parametros totales | 41.501 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; el modelo procesa tres clausulas cortas en ingles con un esquema fijo de posiciones de palabra |
| Tipos de cuantizacion | No disponible; se publican pesos FP32 (ONNX y PyTorch) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX (`model.onnx`, 166.854 bytes) y PyTorch/safetensors (166.484 bytes) |

## Arquitectura y entrenamiento

La arquitectura es un codificador de clausulas compartido que combina posiciones de palabra y presencia agregada de palabras, seguido de una capa oculta de 128 unidades y dos cabezas de clasificacion independientes: una para el nombre del objeto y otra para la direccion de colocacion. El modelo se entrena desde cero sobre 9.600 filas sinteticas de planificacion espacial del dataset `crawlshark/text-to-3d` (coleccion `spatial`), con 1.200 filas de validacion, ocho epocas y optimizador AdamW. Existen dos variantes: una entrenada solo con los prompts originales y otra aumentada con dos reformulaciones generadas por fila de entrenamiento.

La evaluacion es especialmente rigurosa en cuanto a fuga de datos: los layouts de test reservan las combinaciones derecha-con-detras y izquierda-con-delante, y ambas ordenaciones de esos pares se excluyen del entrenamiento; los dos patrones de reescritura tambien se excluyen de la aumentacion. La variante aumentada alcanza el 100% de acierto exacto en nombres de los tres props y ambas direcciones tanto en prompts originales como en las reescrituras 4 y 5, frente al 100%, 35,83% y 87,50% de la variante sin aumentar. Todos los 1.200 prompts de test originales pasaron ademas comprobaciones de plan y dimensiones, ejecucion geometrica estricta, comprobaciones de colocacion y verificacion de cabecera y materiales del GLB, con hasta 12 intentos procedurales por escena. La puerta de publicacion exige al menos 95% en cada test de planificacion y en escenas completas, una puntuacion sumada de planificacion superior al baseline y como maximo un 2% de fallos de construccion o prediccion.

## Capacidades

- Prediccion de tres nombres de props y dos direcciones de colocacion relativa a partir de tres clausulas en ingles separadas por puntos o puntos y coma.
- Direcciones soportadas: izquierda, derecha, delante (Y negativa) y detras.
- Interpretacion de distancias de separacion en milimetros (valores enteros entre 160 y 910 mm, con 400 mm por defecto).
- Longitud opcional por prop mediante tres frases adicionales en orden de prop, con valores entre 600 y 1.550 mm.
- Generacion de escenas 3D procedurales con color y exportacion a GLB mediante el motor Sculta.
- Validacion del plan contra el prompt y comprobaciones geometricas y de materiales antes de exportar.
- Reproducibilidad mediante semilla (`--seed`) para variar proporciones de los props.
- Ejecucion en CPU sin GPU, con inferencia ONNX de una sola llamada sobre caracteristicas codificadas.
- No dispone de tool calling, modo de razonamiento, vision, audio ni capacidades de agente multi-paso.

## Casos de uso

- Generacion rapida de dioramas para prototipado de videojuegos: el pipeline convierte tres frases en una escena GLB con props colocados y validados en menos de un segundo en CPU, lo que permite iterar sobre composiciones de escena sin abrir un editor 3D.
- Poblado de escenas de referencia para pruebas de motores de render: al fijar una semilla y variar los prompts se obtienen conjuntos reproducibles de escenas con geometria verificada, utiles como fixtures de test en pipelines graficos.
- Educacion y demostracion de planificacion espacial neurosimbolica: el modelo ilustra como una red de 41.501 parametros puede predecir un plan estructurado y delegar la geometria a un motor determinista, con metricas de exactitud y paridad ONNX/PyTorch publicadas.
- Generacion de assets para visualizacion arquitectonica o de interiores: la familia Interior (chair, table, stool, bookshelf, sideboard, lounge chair) permite montar composiciones de mobiliario con longitudes controladas entre 600 y 1.550 mm.
- Creacion de escenas de mercado o almacen: la familia Marketplace (crate, barrel, chest, pallet, signpost, oil drum) sirve para generar utileria y decorados con separaciones configurables entre 160 y 910 mm.
- Integracion en herramientas de autoria asistida por texto: el modelo ONNX de 166.854 bytes puede embeberse en una aplicacion de escritorio o en el navegador (la demo usa ONNX y ensambla mallas fijas del dataset localmente) para ofrecer generacion de escenas sin servidor GPU.
- Evaluacion de robustez de pipelines de generacion 3D: el script `stress.py` prueba 120 combinaciones aleatorias y cuatro prompts invalidos, lo que permite usar el sistema como banco de pruebas de validacion de entradas.

## Benchmarks y rendimiento

Exactitud de planificacion (acuerdo exacto en los tres nombres de props y ambas direcciones sobre los mismos 1.200 layouts de test):

| Entrenamiento | Prompts originales | Reescritura 4 | Reescritura 5 |
|---|---:|---:|---:|
| Solo originales | 100% | 35,83% | 87,50% |
| Aumentado | 100% | 100% | 100% |

Latencia en un portatil con CPU Apple M3, mediana / percentil 95 en milisegundos, batch size 1, 100 prompts de test tras cinco calentamientos y worker persistente de Sculta:

| Condiciones de test | Solo ONNX (ms) | Planificador PyTorch (ms) | Prompt a GLB (ms) |
|---|---:|---:|---:|
| Tras trabajos de batch y navegador | 0,135 / 0,406 | 0,731 / 3,199 | 191,325 / 963,827 |
| Con tests de navegador | 0,202 / 0,903 | 1,048 / 9,862 | 399,815 / 2.100,875 |
| Durante renderizado y auditoria | 0,283 / 6,807 | 1,251 / 26,006 | 612,090 / 3.139,454 |

Paridad ONNX/PyTorch: el modelo ONNX FP32 coincide con todas las predicciones de objeto y relacion en 3.600 entradas de test, con una diferencia absoluta maxima de logits inferior a 0,000008. La tabla de cifras de referencia publicadas en la model card aparece truncada en la informacion disponible, por lo que no se incluyen sus valores.

## Requisitos de hardware

- Inferencia en CPU: el modelo ONNX ocupa 166.854 bytes y el planificador PyTorch 166.484 bytes; ambos excluyen librerias de runtime, assets y Sculta.
- VRAM estimada: no aplica en la practica; el modelo cabe en memoria de cualquier CPU moderna y no requiere GPU.
- GPU recomendadas: no se especifican; el proyecto esta disenado para ejecucion en CPU (mediciones sobre Apple M3).
- Compatibilidad con GPU consumer: irrelevante por tamano; cualquier GPU podria ejecutarlo, pero no aporta ventaja frente a CPU.
- Opciones de despliegue: inferencia ONNX directa (usada en la demo de navegador), planificador PyTorch en Python 3.11 con el motor Sculta (revision `74e1f9d`, GPL-3.0-or-later), y el pipeline `build.py` con `--out` y `--seed`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 0,135 a 0,283 ms para una llamada ONNX al clasificador; 0,731 a 1,251 ms para el planificador PyTorch; 191 a 612 ms de prompt a GLB en memoria, excluyendo arranque, renderizado de preview y escritura a disco.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros sistemas de text-to-3D. El propio proyecto solo reporta una comparacion interna entre la variante entrenada con prompts originales y la variante aumentada, ademas de una tabla de "cifras de referencia publicadas" que aparece truncada. Por tanto, la comparativa con alternativas externas se considera no disponible.

| Sistema | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sculpture (crawlshark) | 41.501 | No disponible (tres clausulas) | 100% de exactitud de planificacion en test; 191-612 ms prompt a GLB en CPU M3 | CC-BY-SA-4.0 | ONNX y PyTorch en Hugging Face; demo en Space |
| Alternativas de text-to-3D | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Dominio cerrado: solo reconoce los 24 nombres de props de las cuatro familias documentadas (Living space, Village, Woodland, Marketplace); cualquier otro objeto queda fuera del alcance.
- Idioma: unicamente ingles, con un esquema de prompt muy estricto (tres clausulas, direcciones y separaciones en rangos concretos); las entradas fuera de formato se consideran invalidas.
- Riesgo de alucinacion estructural: el modelo puede predecir un plan sintacticamente valido pero geometricamente inviable; el pipeline lo mitiga con comprobaciones de plan, dimensiones, colocacion y materiales, y hasta 12 intentos procedurales.
- Dependencia de Sculta: la geometria no la genera la red neuronal, sino un motor externo con licencia GPL-3.0-or-later, lo que condiciona la distribucion de cualquier producto derivado.
- Licencia CC-BY-SA-4.0 para los pesos: obliga a atribucion y a compartir bajo la misma licencia las obras derivadas, con las implicaciones que ello tiene en uso comercial.
- Tamano de muestra y evaluacion: los resultados del 100% provienen de 1.200 layouts sinteticos; no hay evidencia publicada de generalizacion a prompts reales de usuarios fuera del esquema documentado.
- Sin cuantizaciones publicadas ni soporte multilingue; el rendimiento en idiomas distintos del ingles no esta caracterizado.
- La model card indica que el modelo ONNX cubre solo el clasificador, no el pipeline completo de generacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crawlshark/sculptre
- Demo en Space: https://huggingface.co/spaces/crawlshark/sculpture-studio
- ONNX: https://huggingface.co/crawlshark/sculpture/resolve/main/model.onnx
- Dataset: https://huggingface.co/datasets/crawlshark/text-to-3d
- Motor Sculta: https://github.com/wrong-nebula/sculta
- Benchmark de latencia: https://huggingface.co/crawlshark/sculpture/blob/main/latency.json (referenciado como `latency.json` en la model card)
