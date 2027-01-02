# kammakamma/KammaComet

## Resumen

KammaComet (identificador KAMMA-AST-04) es un clasificador tabular desarrollado por KammaKamma que distingue orbitas de cometas ligados de orbitas de asteroides a partir de los elementos orbitales osculadores. No es un modelo de lenguaje ni una red neuronal profunda: es un conjunto (ensemble) de arboles con gradiente boosting entrenado sobre datos del Minor Planet Center (MPCORB) y del JPL Small-Body Database.

El problema que resuelve es la identificacion temprana de objetos con orbitas compatibles con cometas dentro del enorme catalogo de asteroides, donde los cometas conocidos son una minoria muy pequena (1.454 cometas frente a unos 297.000 asteroides en el conjunto de entrenamiento). El modelo toma tres entradas numericas (`a_au`, `e`, `i_deg`) y devuelve una puntuacion de ordenacion que permite priorizar candidatos para inspeccion posterior.

Es relevante por su enfoque de robustez: se entrena tambien con copias de los datos con entradas ausentes y ruidosas, de modo que la AUC solo baja de 0,989 a 0,980 en ese regimen, frente a 0,949 de la version simple. El repositorio ocupa 0,0 GB, se ejecuta en CPU con numpy y no usa ficheros pickle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de arboles con gradient boosting (varias copias entrenadas con datos ausentes y ruidosos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, 3 caracteristicas de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentacion y etiquetas) |
| Licencia | CC BY 4.0 para pesos y textos; MIT para el codigo |
| Formato de pesos | no disponible (carga mediante `kamma_models.load`; el autor indica que no hay ficheros pickle) |

## Arquitectura y entrenamiento

KammaComet es un promedio de varios ensembles de arboles con gradient boosting entrenados de forma distinta, incluyendo copias del conjunto de datos con entradas ausentes y con ruido anadido. La entrada son los elementos orbitales osculadores `a_au` (semieje mayor en unidades astronomicas, mayor que 0), `e` (excentricidad) e `i_deg` (inclinacion en grados). La salida es una puntuacion continua para clasificacion binaria cometa/asteroide.

El conjunto de entrenamiento contiene 1.454 cometas ligados y aproximadamente 297.000 asteroides, con sobrerrepresentacion de los asteroides mas dificiles. Las cifras publicadas proceden de validacion cruzada con todos los pasos de entrenamiento dentro de los pliegues; el fichero publicado se reentreno despues con todos los objetos. No se documenta el numero de arboles, la profundidad, la tasa de aprendizaje ni el numero de copias ruidosas. El autor indica que el modelo se creo con ayuda de IA (Claude).

## Capacidades

- Clasificacion tabular binaria de objetos del sistema solar a partir de tres elementos orbitales.
- Ordenacion de candidatos por similitud orbital con cometas, util para priorizar revisiones.
- Tolerancia a entradas ausentes o ruidosas gracias al entrenamiento con copias degradadas.
- Inferencia en CPU con numpy y `huggingface_hub`, sin dependencias de GPU ni ficheros pickle.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades de vision, audio ni multilingues.

## Casos de uso

- Priorizacion de candidatos en catalogos de asteroides: aplicar el modelo a los elementos orbitales de MPCORB para ordenar los objetos con mayor puntuacion y revisar manualmente solo la cola superior, reduciendo el esfuerzo de inspeccion sobre cientos de miles de objetos.
- Control de calidad de orbitas recien determinadas: detectar objetos cuya orbita parece cometaria y que, por tanto, merecen una determinacion orbital y un seguimiento mas cuidadosos antes de publicarlos.
- Filtrado previo en pipelines de observacion: usar la puntuacion como criterio de seleccion para asignar tiempo de telescopio a objetos con orbitas compatibles con cometas.
- Analisis de robustez de catalogos: ejecutar el modelo sobre copias con campos ausentes o ruidosos para estimar que candidatos siguen siendo detectables cuando la determinacion orbital es pobre.
- Estudio de poblaciones: comparar la distribucion de puntuaciones entre subconjuntos de asteroides (por familia dinamica o por region del cinturon) para caracterizar cuantos objetos tienen orbitas de tipo cometario.
- Docencia y prototipado: integrar el modelo en cuadernos de practicas de mecanica orbital, ya que la carga es inmediata en CPU y las entradas son solo tres numeros.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| AUC | 0,989 | Validacion cruzada, todos los pasos de entrenamiento dentro de los pliegues |
| Cometas detectados a 1 % de falsas alarmas | 93 % | Misma validacion cruzada |
| AUC con entradas parcialmente ausentes o mas ruidosas | 0,980 | Version publicada; la version simple del mismo modelo obtiene 0,949 |
| Cometas detectados a 0,1 % de falsas alarmas | 95,6 % | Version simple anterior, sobre 162.673 asteroides aleatorios no vistos; la version publicada no se midio en esa muestra |

No hay comparacion con otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el autor indica explicitamente que funciona en CPU, con numpy y `huggingface_hub` como unicas dependencias.
- VRAM: no aplica; no se requiere GPU.
- GPU recomendadas: no aplica. Cualquier GPU serviria solo si se quiere procesar lotes muy grandes, pero no hay datos de rendimiento en GPU.
- Cabe en cualquier equipo, incluido un portatil sin GPU dedicada, dado el tamano de repositorio de 0,0 GB.
- Opciones de despliegue: carga directa con `snapshot_download` y `kamma_models.load`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo tabular de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia interna, el propio autor menciona dos variantes de KammaComet: la version publicada (KAMMA-AST-04) y una version simple anterior, con AUC de 0,980 y 0,949 respectivamente en el regimen de entradas degradadas, y 95,6 % de deteccion a 0,1 % de falsas alarmas para la version simple en una muestra independiente.

## Limitaciones y advertencias

- El modelo solo ve la orbita: una orbita de tipo cometario no implica actividad cometaria observable.
- La salida ordena bien los objetos, pero no es una probabilidad calibrada; el autor recomienda fijar el umbral sobre una muestra propia.
- Las orbitas determinadas con una sola oposicion son inciertas y a menudo parecen inusuales, lo que puede generar falsos positivos.
- El sesgo del conjunto de entrenamiento (1.454 cometas frente a unos 297.000 asteroides, con sobrerrepresentacion de asteroides dificiles) condiciona el rendimiento en poblaciones con otra composicion.
- El modelo se entrenó con datos de MPCORB y JPL; no hay evaluacion publicada sobre objetos fuera de esas fuentes.
- La version publicada no se midio en la muestra independiente de 162.673 asteroides donde se evaluo la version simple, por lo que la cifra de 95,6 % no es extrapolable.
- Licencia CC BY 4.0 para pesos y textos (permite uso comercial con atribucion); el codigo es MIT. El autor pide citar: "Found with the help of KammaComet v1.0 (KAMMA-AST-04) by KammaKamma".
- No se documentan sesgos adicionales, riesgos de alucinacion (no aplica a un modelo tabular) ni limitaciones de idioma distintas de que la documentacion esta en ingles.
- El modelo no esta mantenido por ninguna institucion: el autor es un usuario individual y el repositorio no tiene descargas ni likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/kammakamma/KammaComet
- GitHub del proyecto: https://github.com/KammaKamma/kamma-models
- Minor Planet Center (MPCORB): https://www.minorplanetcenter.net/
- JPL Small-Body Database: https://ssd.jpl.nasa.gov/
