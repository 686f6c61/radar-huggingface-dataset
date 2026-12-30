# ArjunKattaEng/Protml-Sys-OSSV1

## Resumen

ProtML-Sys OSS v1 es un modelo de aprendizaje automatico para proteomica desarrollado por Arjun Katta, presentado como la primera version de su sistema ProtML. Se trata de un modelo multitarea que predice funcion proteica, anotaciones por residuo, interacciones proteina-proteina y relaciones biologicas a partir de la secuencia, sin necesidad de alineamientos multiples ni de estructuras explicitas.

El modelo emplea una arquitectura propia denominada MIN (Multi-scale Interaction Network), que combina paso de mensajes geometrico, enrutamiento adaptativo de patrones y dinamica a nivel de sistema, con un total de 10,9 millones de parametros. Se ha entrenado con proteinas humanas extraidas de UniProt, STRING y AlphaFold, lo que lo orienta a tareas de anotacion funcional y analisis de redes de interaccion en el proteoma humano.

Su relevancia actual es limitada pero clara: ocupa el nicho de los modelos predictivos de proteina ligeros y de codigo abierto bajo licencia MIT, con un tamano de repositorio de 0,4 GB que permite inferencia en hardware modesto. Sin embargo, se trata de una publicacion muy reciente (creada el 8 de diciembre de 2026), con cero descargas y sin articulo cientifico publicado, por lo que debe considerarse experimental y sin validacion externa todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MIN (Multi-scale Interaction Network): paso de mensajes geometrico, enrutamiento adaptativo de patrones y dinamica a nivel de sistema; red neuronal de grafos equivariante |
| Parametros totales | 10,9 millones |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de secuencia proteica, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica; entrada en formato de secuencia de aminoacidos |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (.pt) segun el ejemplo de uso de la model card |
| Framework | PyTorch |
| Tamano del repositorio | 0,4 GB |
| Pipeline | other |
| Datos de entrenamiento | Proteinas humanas: UniProt, STRING y AlphaFold |

## Arquitectura y entrenamiento

La arquitectura MIN (Multi-scale Interaction Network) es de diseno propio y se describe en la model card como una combinacion de tres componentes: paso de mensajes geometrico (geometric message passing), enrutamiento adaptativo de patrones (adaptive pattern routing) y dinamica a nivel de sistema (system-level dynamics). Por las etiquetas del repositorio y la descripcion, se trata de una red neuronal de grafos equivariante orientada a representaciones de proteinas, con un regimen multitarea en el que las cabezas de prediccion cubren funcion proteica, anotaciones por residuo, interacciones proteina-proteina y relaciones biologicas.

No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de las fuentes citadas (UniProt, STRING y AlphaFold, todas ellas de proteinas humanas). Tampoco se indica si hubo ajuste por refuerzo, DPO o alguna fase de alineamiento adicional. El autor anuncia que el articulo cientifico se publicara proximamente, por lo que la mayor parte de los detalles tecnicos de entrenamiento no estan disponibles actualmente.

## Capacidades

- Prediccion de funcion proteica a partir de la secuencia.
- Anotaciones a nivel de residuo (anotaciones por residuo de la cadena).
- Prediccion de interacciones proteina-proteina, en linea con el entrenamiento con la base de datos STRING.
- Modelado de relaciones biologicas a nivel de sistema, segun el componente de dinamica del sistema de la arquitectura MIN.
- Modelo multitarea: varias tareas de prediccion comparten el mismo tronco de red.
- Representacion geometrica mediante grafos equivariantes, lo que sugiere sensibilidad a relaciones espaciales/estructurales.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento. No es un modelo de lenguaje conversacional.

## Casos de uso

- Anotacion funcional de proteinas en estudios de proteomica: dado un conjunto de secuencias humanas sin anotacion, el modelo puede generar predicciones de funcion que sirvan como primera hipotesis para priorizar experimentos de validacion.
- Priorizacion de pares de interaccion proteina-proteina: la prediccion de interacciones permite ordenar pares candidatos de un interactoma antes de ejecutar ensayos como co-inmunoprecipitacion o yeast two-hybrid.
- Analisis de variantes por residuo: las anotaciones por residuo pueden usarse para identificar posiciones potencialmente criticas en una proteina y filtrar variantes missense de importancia incierta.
- Enriquecimiento de redes biologicas: el componente de dinamica a nivel de sistema permite incorporar las predicciones a grafos de relaciones biologicas para estudiar vecindarios funcionales y modularidad.
- Prototipado rapido en entornos academicos con recursos limitados: con 10,9 millones de parametros y pesos en PyTorch, el modelo puede ejecutarse en una GPU de consumo o incluso en CPU para lotes pequenos, lo que lo hace adecuado para docencia y pruebas de concepto.
- Generacion de características proteicas para modelos posteriores: las representaciones internas de la red de grafos pueden servir como embeddings de proteina para tareas descendentes de clasificacion, clustering o regresion.
- Filtrado previo en pipelines de descubrimiento de farmacos: las predicciones de interaccion y funcion pueden actuar como filtro barato antes de simulaciones de docking, reduciendo el espacio de candidatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; con 10,9 millones de parametros en precision de 32 bits el peso del modelo ocupa aproximadamente 44 MB, lo que sugiere que la memoria dominante sera la de las representaciones de grafos y el procesamiento por lotes, no los propios pesos.
- GPU recomendadas: no se especifican; por tamano, el modelo deberia ejecutarse sin problemas en cualquier GPU con al menos unos pocos GB de VRAM (por ejemplo, RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, por el tamano declarado de 10,9 millones de parametros y un repositorio de 0,4 GB.
- Opciones de despliegue: no se documentan; el ejemplo de uso apunta a una libreria propia `protml_sys` con una clase `ProtMLPredictor` que carga un fichero `.pt`. No hay soporte declarado para vLLM, llama.cpp, Ollama, TGI ni similares, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/secuencia | Tarea | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| ProtML-Sys OSS v1 | 10,9 M | No disponible | Multitarea: funcion, residuos, PPI, relaciones biologicas | MIT | Hugging Face (ArjunKattaEng) | Publicado 2026-12; sin paper ni benchmarks |
| No disponible | - | - | - | - | - | No se han identificado modelos comparables en la informacion proporcionada |

No se dispone en la informacion proporcionada de referencias a modelos equivalentes en tamano o tarea que permitan una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo experimental y muy reciente (creado el 8 de diciembre de 2026): sin articulo cientifico publicado, sin benchmarks y con cero descargas, por lo que no existe validacion externa de su calidad.
- Entrenado exclusivamente con proteinas humanas (UniProt, STRING, AlphaFold): los sesgos del dataset afectaran a la prediccion sobre organismos no humanos.
- Posible sobreajuste a las distribuciones de las bases de datos de entrenamiento (UniProt y STRING tienen sesgos conocidos hacia proteinas bien estudiadas y hacia pares de interaccion ya reportados).
- Riesgo de alucinacion o falsos positivos en la prediccion de interacciones: se trata de predicciones probabilisticas y no de evidencia experimental.
- La model card no documenta metricas de calibracion ni intervalos de confianza.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multi-paso ni interaccion conversacional.
- La "longitud de contexto" (longitud maxima de secuencia o tamano de grafo) no esta documentada; habria que verificarla en el codigo antes de usarlo en produccion.
- Licencia MIT: permite uso comercial y modificaciones con atribucion; el autor solicita explicitamente citar el trabajo si se utiliza.
- No se documentan cuantizaciones, despliegues estandar ni latencias, por lo que cualquier uso en produccion requiere validacion propia del rendimiento.
- El autor indica que el articulo se publicara "proximamente"; la ausencia de documentacion tecnica completa limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/ArjunKattaEng/Protml-Sys-OSSV1
- Contacto del autor: thunderedstudios605@gmail.com
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada.
