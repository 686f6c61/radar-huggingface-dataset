# DrSecant/gliner-small-v2.5-int8

## Resumen

DrSecant/gliner-small-v2.5-int8 es un modelo de reconocimiento de entidades con etiquetas abiertas (zero-shot NER) basado en GLiNER small v2.5, afinado por DrSecant para extraer ingredientes, cantidades y unidades de lineas de recetas, y convertido a ONNX con cuantizacion de 8 bits para su despliegue en dispositivos moviles. El repositorio incluye dos artefactos ONNX: el modelo afinado para recetas (`gliner-small-v2.5-recipes-v2-int8.onnx`) y el modelo original solo convertido y cuantizado (`gliner-small-v2.5-int8.onnx`), ambos con el mismo tokenizador.

El modelo resuelve la extraccion estructurada de lineas de ingredientes en ingles, un problema habitual en aplicaciones de cocina y gestion de despensa. El afinado se realizo durante 10.000 pasos sobre lineas etiquetadas, con una perdida auxiliar de destilacion para conservar las puntuaciones del modelo original en otras etiquetas. El resultado se evalua con precisiones del 99,8 % y 98,1 % en deteccion de cantidad y unidad sobre conjuntos de prueba de Nueva York Times y de otros sitios de recetas, respectivamente.

Su relevancia actual radica en que ofrece un pipeline de extraccion de entidades ligero (repo de 0,6 GB, pesos int8) ejecutable en telefono, con licencia CC BY-SA 4.0 para el modelo afinado y Apache 2.0 para los artefactos derivados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER (encoder transformer con cabeza de clasificacion de spans para NER zero-shot); modelo base microsoft/deberta-v3-small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX quantized, via `export_to_onnx(quantize=True)` de la libreria GLiNER) |
| Idiomas soportados | ingles (`language: en`) |
| Licencia | CC BY-SA 4.0 (modelo afinado); Apache 2.0 (modelo original convertido y tokenizador); base DeBERTa-v3-small bajo MIT |
| Formato de pesos | ONNX (`gliner-small-v2.5-recipes-v2-int8.onnx`, `gliner-small-v2.5-int8.onnx`) y tokenizador JSON |

## Arquitectura y entrenamiento

El modelo parte de GLiNER small v2.5, que a su vez se construye sobre microsoft/deberta-v3-small (encoder transformer). GLiNER permite clasificacion de spans con etiquetas arbitrarias proporcionadas en tiempo de inferencia, lo que habilita NER zero-shot sin reentrenamiento por etiqueta. DrSecant realizo un afinado adicional de 10.000 pasos sobre lineas de ingredientes etiquetadas con seis clases: `food ingredient`, `amount`, `unit`, `size`, `preparation` y `description`. En cada paso, el modelo debia ademas igualar las puntuaciones del modelo original sobre textos con otras etiquetas, una forma de destilacion que mitiga el olvido catastrofico.

Los datos de entrenamiento proceden de las frases de ingredientes del New York Times (17.115 lineas originales mas unas 38.000 generadas por aumento de datos con otras cantidades, unidades, alimentos, descripciones y errores de lectura), las etiquetas corregidas de ingredient-parser de Tom Strange, el Wikibooks Cookbook (para alinear puntuaciones con el modelo original y decidir que palabras describen un alimento), Open Food Facts (nombres de alimentos) y una lista corta de articulos del hogar y palabras de recibos. Tras el afinado, el modelo se convirtio a ONNX y se cuantizo a 8 bits con la utilidad de la libreria GLiNER.

## Capacidades

- Extraccion de entidades con etiquetas abiertas (zero-shot NER) en ingles, con etiquetas personalizables en tiempo de inferencia.
- Extraccion especifica de lineas de ingredientes: `food ingredient`, `amount`, `unit`, `size`, `preparation` y `description`.
- Clasificacion de spans token a token (pipeline `token-classification`).
- Ejecucion en dispositivos moviles gracias a la cuantizacion int8 en formato ONNX.
- Conservacion de las puntuaciones del modelo original en etiquetas distintas de las de recetas, gracias al entrenamiento con perdida auxiliar de destilacion.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni modo de pensamiento; es un modelo exclusivamente extractivo.

## Casos de uso

- Aplicaciones de despensa y recetas en movil (caso original, Pantry Pal): el modelo procesa lineas de ingredientes en local con pesos int8 ONNX, sin necesidad de servidor, extrayendo cantidad, unidad y alimento para construir listas de la compra o sugerir sustituciones.
- Importacion de recetas desde la web: parseo de listas de ingredientes en ingles para normalizar cantidades y unidades antes de escalar recetas o calcular macros.
- Conversion de unidades y escalado de porciones: al separar `amount` y `unit` con alta precision (99,8 % en el conjunto NYT), el sistema puede convertir gramos a tazas o multiplicar porciones de forma fiable.
- Clasificacion de pasos de preparacion: aunque el modelo se evalua sobre ingredientes, su entrenamiento con el Wikibooks Cookbook mantiene capacidad para etiquetar pasos, herramientas y raciones, util en asistentes de cocina.
- Procesamiento de recibos y tickets de compra: la lista de palabras de recibos usada en el entrenamiento permite extraer nombres de productos en lineas de ticket, aunque con falsos positivos ocasionales (articulos del hogar).
- Etiquetado de catalogos de productos alimentarios: extraccion de nombres de alimentos desde descripciones de Open Food Facts o bases de datos similares para enriquecer fichas de producto.
- Filtrado previo en pipelines de datos: uso como componente ligero de NER para preetiquetar corpus de recetas antes de un revisor humano o de un modelo mayor.

## Benchmarks y rendimiento

Resultados publicados por el autor con el archivo int8, pidiendo las etiquetas `amount`, `unit` y `food ingredient` sobre lineas no vistas en entrenamiento:

| Conjunto de prueba | Cantidad y unidad | Nombre del primer alimento, exacto |
|---|---|---|
| 1.096 lineas del New York Times | 99,8 % | 89,8 % |
| 2.904 lineas de otros sitios de recetas (no usados en entrenamiento) | 98,1 % | 86,3 % |

Las respuestas se comparan con las etiquetas de ingredient-parser, con las palabras descriptivas eliminadas del nombre mediante una lista anterior y mas larga que la usada en entrenamiento. Algunos nombres contados como incorrectos solo difieren en que palabras se consideran descriptivas del alimento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 0,6 GB y los pesos ONNX int8 son sustancialmente menores que el modelo base en precision completa, por lo que la huella en memoria es baja (orden de cientos de MB).
- GPU recomendadas: no se especifican; al ser un modelo DeBERTa-v3-small cuantizado a int8, es adecuado para CPU y para GPUs de consumo como RTX 3060 o superiores, aunque no hay datos publicados de latencia por GPU.
- Cabe en GPU de consumo: si, y tambien en telefonos, que es el objetivo declarado del autor.
- Opciones de despliegue: ONNX Runtime (formato nativo del artefacto), libreria GLiNER con `export_to_onnx(quantize=True)`, y despliegue en movil via ONNX Runtime Mobile. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DrSecant/gliner-small-v2.5-int8 | no disponible (base DeBERTa-v3-small) | no disponible | NER zero-shot afinado para recetas, ONNX int8 | CC BY-SA 4.0 (afinado) / Apache 2.0 (base convertida) | Hugging Face, 0 descargas, 0 likes |
| gliner-community/gliner_small-v2.5 | no disponible | no disponible | NER zero-shot generico en ingles | Apache 2.0 | Hugging Face |
| microsoft/deberta-v3-small | no disponible | no disponible | Encoder transformer base | MIT | Hugging Face |

El modelo afinado es una especializacion del primero: mejora la extraccion de ingredientes a costa de una licencia mas restrictiva (CC BY-SA 4.0 frente a Apache 2.0) y de una distribucion limitada (0 descargas en el momento de la consulta). No se dispone de comparativas con otros parsers de ingredientes (por ejemplo, ingredient-parser o CRF de NYT) en terminos de parametros o contexto.

## Limitaciones y advertencias

- Entrenado solo en ingles y mayoritariamente con recetas estadounidenses; el rendimiento en otros idiomas o formatos de receta no esta garantizado.
- A veces conserva una palabra descriptiva o un tamano dentro de `food ingredient` (por ejemplo, "hot chicken stock" o "medium zucchini").
- Puede perder parte de un nombre compuesto: "powdered sugar" puede quedar como "sugar".
- Puede tomar la primera de varias descripciones de un alimento, como en "boneless, skinless chicken thighs".
- Confunde algunos articulos del hogar con alimentos, como platos de papel.
- Requiere texto en minusculas y con espacio entre numero y unidad ("500 g", no "500g"); el incumplimiento degrada la extraccion.
- Pedir las seis etiquetas simultaneamente reduce de forma mas fiable la inclusion de tamanos en el alimento que pedir solo las tres primeras.
- Licencia CC BY-SA 4.0 para el modelo afinado: impone atribucion y compartir igual, lo que puede condicionar el uso comercial de productos derivados; los artefactos del modelo original convertido siguen bajo Apache 2.0.
- Riesgo de alucinacion de spans: al ser un modelo extractivo, los errores se manifiestan como etiquetas mal delimitadas o falsos positivos, no como texto inventado.
- No se han publicado datos de latencia ni de consumo de memoria en movil, por lo que las cifras de despliegue deben medirse en el dispositivo objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DrSecant/gliner-small-v2.5-int8
- Modelo base: https://huggingface.co/gliner-community/gliner_small-v2.5
- Libreria GLiNER: https://github.com/urchade/GLiNER
- New York Times ingredient-phrase-tagger: https://github.com/nytimes/ingredient-phrase-tagger
- ingredient-parser de Tom Strange: https://github.com/strangetom/ingredient-parser
- Wikibooks Cookbook: https://en.wikibooks.org/wiki/Cookbook:Table_of_Contents
- Copia del dataset Wikibooks Cookbook: https://huggingface.co/datasets/gossminn/wikibooks-cookbook
- Open Food Facts: https://world.openfoodfacts.org
- Modelo base DeBERTa-v3-small: https://huggingface.co/microsoft/deberta-v3-small
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia ODbL 1.0: https://opendatacommons.org/licenses/odbl/1-0/
