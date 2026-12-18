# EvoPhys-AI/LotusTea

## Resumen

LotusTea no es un modelo de lenguaje, sino un conjunto de datos de evaluacion (benchmark) denominado LotusTea-Bench v1, publicado por EvoPhys-AI bajo la etiqueta `world-models`. El repositorio de Hugging Face asociado funciona como punto de entrada a la documentacion del benchmark y redirige al dataset real, al articulo en arXiv y al codigo de evaluacion.

El benchmark consta de 1.947 instancias distribuidas en 53 categorias de tareas, orientadas a evaluar modelos del mundo (world models). La relevancia actual radica en que propone una taxonomia amplia de tareas para un campo, el de los world models, que carece de protocolos de evaluacion estandarizados y comparables.

El repositorio no contiene pesos, tokenizador ni configuracion de inferencia: es un paquete de evaluacion. Cualquier uso practico pasa por descargar el dataset desde el enlace indicado y ejecutar el codigo de evaluacion del repositorio de GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; es un benchmark) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (el repositorio contiene documentacion, no pesos) |

Datos adicionales del repositorio: 0 descargas, 0 likes, creado y actualizado el 2026-12-18, region `us`, pipeline no disponible.

## Arquitectura y entrenamiento

No aplica: LotusTea-Bench es un conjunto de datos de evaluacion, no un modelo entrenado. No hay arquitectura de red, datos de preentrenamiento, proceso de RLHF/DPO ni innovaciones de inferencia que describir.

La estructura del benchmark, segun la model card, es de 1.947 instancias repartidas en 53 categorias de tareas, con etiqueta tematica `world-models`. La composicion detallada de las categorias, los dominios cubiertos y los protocolos de puntuacion no estan disponibles en la informacion proporcionada y deben consultarse en el articulo arXiv:2612.28941 o en el codigo de evaluacion.

## Capacidades

- Evaluacion de modelos del mundo (world models) mediante 1.947 instancias y 53 categorias de tarea.
- Cobertura de una taxonomia amplia de tareas, lo que permite comparar sistemas entre dominios.
- Explorador web de resultados en evophys.com/lotustea/explorer.
- Codigo de evaluacion abierto en github.com/EvoPhys-AI/LotusTea.
- No ofrece generacion de texto, codigo, vision, tool calling ni capacidades de agente: no es un modelo generativo.

## Casos de uso

- Comparativa de world models: usar las 1.947 instancias para obtener una puntuacion agregada por categoria y situar un modelo propio frente a los resultados publicados en el explorador.
- Seleccion de modelo para investigacion: filtrar por las 53 categorias para identificar en que tareas concretas un world model rinde mejor antes de integrarlo en un pipeline.
- Reproducibilidad de articulos: ejecutar el codigo de evaluacion del repositorio de GitHub sobre el dataset para replicar las cifras del paper arXiv:2612.28941.
- Analisis de brechas por dominio: agrupar los resultados por categoria para detectar que familias de tareas estan peor cubiertas por el estado del arte.
- Desarrollo de metricas propias: partir del dataset como base de evaluacion y anadir metricas especificas del dominio sin reanotar instancias.
- Docencia y formacion: emplear el benchmark como ejemplo de diseno de evaluacion multi-tarea en cursos de aprendizaje automatico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de resultados; las puntuaciones de los sistemas evaluados deben consultarse en el articulo arXiv:2612.28941 o en el explorador del proyecto.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el repositorio no contiene pesos ni requiere GPU para su descarga.
- GPU recomendadas: no disponible. El coste de computo depende del modelo que se evalue con el benchmark, no del benchmark en si.
- Ejecucion en GPU de consumo: depende exclusivamente del modelo evaluado.
- Opciones de despliegue: no aplica (no hay servidor de inferencia). La evaluacion se ejecuta con el codigo de github.com/EvoPhys-AI/LotusTea.
- Latencia y throughput: no disponible; dependen del modelo evaluado y del hardware empleado.

## Comparativa con modelos similares

| Aspecto | LotusTea-Bench v1 | Alternativas de evaluacion de world models |
|---|---|---|
| Tipo | Benchmark (dataset) | no disponible en la informacion proporcionada |
| Tamano | 1.947 instancias, 53 categorias | no disponible |
| Licencia | CC-BY-4.0 | no disponible |
| Disponibilidad | Dataset en Hugging Face, codigo en GitHub, paper en arXiv | no disponible |

No se dispone de datos sobre benchmarks comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene un modelo: no debe intentarse cargarlo con `transformers`, `vLLM` ni `llama.cpp`.
- El tamano del benchmark (1.947 instancias) es reducido para 53 categorias, lo que implica una media de unas 37 instancias por categoria; la potencia estadistica por tarea puede ser limitada.
- No se especifican en la model card los idiomas, dominios ni la procedencia de las instancias; el sesgo del dataset es desconocido.
- La licencia CC-BY-4.0 permite uso comercial y modificacion con atribucion, pero exige citar la fuente; conviene revisar los terminos exactos antes de redistribuir derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de adopcion ni de validacion independiente.
- El identificador arXiv (2612.28941) y las fechas del repositorio (diciembre de 2026) corresponden a un material muy reciente; la disponibilidad y estabilidad de los enlaces pueden variar.
- No hay informacion sobre el proceso de anotacion, el acuerdo entre anotadores ni controles de calidad del dataset.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EvoPhys-AI/LotusTea
- Dataset: https://huggingface.co/datasets/EvoPhys-AI/LotusTea
- Articulo: https://arxiv.org/abs/2612.28941
- Pagina del proyecto: https://evophys.com/lotustea/
- Explorador del benchmark: https://evophys.com/lotustea/explorer
- Codigo de evaluacion: https://github.com/EvoPhys-AI/LotusTea
