# gcol33/resolve-models

## Resumen

RESOLVE model suites for the browser es una coleccion de modelos ONNX publicada por el desarrollador gcol33 dentro del proyecto RESOLVE, una iniciativa de ecologia cuantitativa orientada al analisis de vegetacion. A partir de la lista de especies de una parcela de vegetacion europea, los modelos predicen su habitat EUNIS de nivel 1, la altitud, la pendiente, el area de la parcela, el ano de muestreo y la ubicacion. No se trata de un modelo de lenguaje, sino de un conjunto de redes neuronales tabulares especializadas en inferencia ecologica.

El repositorio se organiza en dos suites: `V_species_context`, que lee las especies con su cobertura junto con las coordenadas de la parcela y el ano y mes del muestreo, y `V_minimal`, que solo utiliza las especies y su cobertura. Cada objetivo dispone de cinco miembros `seed_<k>.onnx` entrenados con semillas distintas, cuya combinacion se define en el fichero `target.json` de cada directorio.

La relevancia actual del proyecto reside en su enfoque de despliegue: los grafos estan pensados para ejecutarse en el navegador mediante la libreria `resolve-web`, lo que permite clasificar parcelas de vegetacion sin infraestructura de servidor. El modelo se distribuye bajo licencia CC BY 4.0 y ocupa 17,2 GB en el repositorio. No se dispone de informacion sobre arquitectura interna, numero de parametros ni contexto, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (redes neuronales exportadas como grafos ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en formato ONNX) |
| Idiomas soportados | no disponible (dominio ecologico, no linguistico) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (cinco miembros `seed_<k>.onnx` por objetivo) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de las redes. Cada grafo ONNX toma como entradas los identificadores de especie ensamblados, los identificadores de genero y familia, los pesos de pool, una bandera de cobertura y un bloque continuo crudo con valores NaN donde faltan datos. La salida es el objetivo en sus unidades originales. Cada objetivo cuenta con cinco miembros entrenados con semillas diferentes, y la regla de combinacion entre ellos se especifica en el `target.json` correspondiente.

Las especies se identifican mediante nombres de World Flora Online, emparejados con el European Vegetation Archive. No se indica el numero de tokens, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO, algo esperable en un modelo de regresion y clasificacion tabular. La validacion reportada es notablemente estricta: sobre 2.000 parcelas del UK National Plant Monitoring Scheme, todas las etiquetas EUNIS coinciden con el motor de referencia `SuitePredictor`, las probabilidades difieren menos de 1e-6 y las regresiones menos de 5e-4 de su valor.

## Capacidades

- Prediccion del habitat EUNIS de nivel 1 a partir de la composicion floristica de una parcela.
- Regresion de altitud, pendiente, area de la parcela y ano de muestreo.
- Prediccion de la ubicacion geografica de la parcela (en la suite `V_species_context`).
- Manejo de valores faltantes mediante NaN en el bloque continuo de entrada.
- Incorporacion de jerarquia taxonomica (genero y familia) ademas de la especie.
- Dos modos de inferencia: con contexto geografico y temporal (`V_species_context`) o solo con especies y cobertura (`V_minimal`).
- Ejecucion en navegador mediante ONNX Runtime Web a traves de `resolve-web`.
- No dispone de generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Clasificacion de habitats en inventarios de campo: un botanico introduce la lista de especies y sus coberturas en la aplicacion web y obtiene el habitat EUNIS de nivel 1 de forma inmediata, sin conexion a un servidor.
- Validacion de bases de datos de vegetacion: procesar lotes de parcelas del European Vegetation Archive para detectar etiquetas de habitat incoherentes o ausentes antes de su publicacion.
- Cartografia ecologica asistida: combinando la prediccion de altitud, pendiente y ubicacion con la clasificacion de habitat para enriquecer capas de vegetacion con datos derivados.
- Educacion y divulgacion botanica: herramientas interactivas en navegador que muestran como la composicion floristica determina el tipo de habitat, utiles en cursos de ecologia.
- Control de calidad de muestreos: comparar la ubicacion y el ano predichos con los declarados en la ficha de campo para detectar errores de transcripcion.
- Investigacion en macroecologia: generar variables derivadas de habitat y topografia a gran escala sobre conjuntos de parcelas ya digitalizados.
- Prototipado de aplicaciones de ciencia ciudadana: integrar el predictor en plataformas donde voluntarios registran vegetacion y necesitan retroalimentacion instantanea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es la equivalencia con el motor de referencia `SuitePredictor` sobre 2.000 parcelas del UK National Plant Monitoring Scheme:

| Metrica | Resultado reportado |
|---|---|
| Coincidencia de etiquetas EUNIS | 100 % de las parcelas evaluadas |
| Diferencia maxima en probabilidades | < 1e-6 |
| Diferencia maxima en regresiones | < 5e-4 del valor |

## Requisitos de hardware

- VRAM estimada: no disponible; al ser grafos ONNX de inferencia tabular, el consumo depende del objetivo y del miembro cargado, no del tamano total del repositorio.
- GPU recomendadas: no disponible; el diseno apunta a ejecucion en navegador, por lo que la CPU es el entorno principal.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el enfoque web, aunque no se confirma en la documentacion.
- Opciones de despliegue: ONNX Runtime (incluida la variante web) mediante `resolve-web`; otras opciones no documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de prediccion de habitats EUNIS a partir de listas floristicas con distribucion en ONNX para navegador.

## Limitaciones y advertencias

- Ambito geografico restringido a vegetacion europea; su aplicacion fuera de ese contexto no esta validada.
- La calidad depende de que los nombres de especie coincidan con World Flora Online y el European Vegetation Archive; los taxones no emparejados pueden degradar la prediccion.
- La clasificacion se limita a EUNIS de nivel 1, sin granularidad de niveles superiores.
- No se documentan sesgos del dataset de entrenamiento ni la distribucion de habitats representados.
- Riesgo de extrapolacion en parcelas con composiciones floristicas atipicas o con muchos valores faltantes.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero exige citar adecuadamente al autor y el proyecto.
- No se especifican requisitos de cita, versionado de los grafos ni garantias de mantenimiento.
- El repositorio de 17,2 GB incluye multiples miembros por objetivo; conviene descargar solo los ficheros necesarios para el despliegue previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gcol33/resolve-models
- Repositorio del proyecto RESOLVE: https://github.com/gcol33/resolve
- Aplicacion web RESOLVE plot predictor: https://github.com/gcol33/resolve-web
