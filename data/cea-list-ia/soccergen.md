# cea-list-ia/SoccerGen

## Resumen

SoccerGen es un modelo de generacion de imagenes especializado en escenas de futbol, desarrollado por CEA-LIST y presentado en el workshop CVSports 2025. Su proposito es el control espacial de grano fino en la generacion de imagenes de partidos de futbol, es decir, permitir al usuario especificar la posicion y disposicion de jugadores y elementos de la escena en lugar de limitarse a una descripcion textual global. El repositorio de Hugging Face contiene unicamente los pesos del modelo (18,6 GB), mientras que el codigo fuente se distribuye por separado en GitHub.

La informacion publicada en la model card es muy escasa: no se detallan arquitectura, numero de parametros, longitud de contexto ni composicion del dataset de entrenamiento. El modelo se distribuye bajo licencia CeCILL (licencia libre francesa compatible con GPL) y las etiquetas del repositorio no declaran idiomas soportados ni pipeline de uso. Por tanto, esta ficha se limita a lo verificable en la informacion disponible y marca explicitamente como "no disponible" todo aquello que el autor no ha publicado.

Se trata de un modelo de nicho orientado a investigacion en generacion condicionada espacialmente, no a un asistente conversacional ni a un modelo de lenguaje. Su relevancia radica en el uso de control espacial explicito sobre escenas deportivas, un caso especialmente dificil por la densidad de personas, oclusiones y geometria del campo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de generacion de imagenes; detalles no publicados) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica / no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CeCILL (etiquetada como "other" en Hugging Face, con license_name cecill) |
| Formato de pesos | no disponible (repo de 18,6 GB; no se especifica safetensors ni otro formato) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la model card ni en los metadatos del repositorio. El titulo del paper ("Towards fine-grained spatial control for soccer game image generation") indica que se trata de un modelo generativo de imagenes con condicionamiento espacial de grano fino, pero no se especifica si emplea difusion, un transformer de difusion, un adaptador sobre un modelo base preentrenado ni que tipo de senal de control espacial utiliza (mapas de posicion, bounding boxes, keypoints o similar).

Tampoco se detallan el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si hubo etapas de ajuste fino supervisado o preferencias. Toda esta seccion queda como no disponible a la espera de la documentacion del paper o del repositorio de codigo.

## Capacidades

- Generacion de imagenes de escenas de futbol con control espacial de grano fino (posicionamiento de jugadores y elementos de la escena).
- Condicionamiento espacial explicito, segun el titulo del paper aceptado en CVSports 2025.
- No se documentan capacidades de generacion de texto, razonamiento, codigo ni matematicas.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No se documentan modos especiales (thinking, vision, audio) mas alla de la propia generacion de imagenes.

## Casos de uso

- Investigacion en generacion condicionada espacialmente: usar SoccerGen como base para experimentar con senales de control de posicion en escenas densas, comparando con modelos genericos de difusion.
- Aumento de datos para vision por computador deportiva: generar imagenes sinteticas de partidos con disposiciones de jugadores controladas para ampliar datasets de deteccion o seguimiento de jugadores.
- Prototipado de narrativas visuales deportivas: crear ilustraciones de jugadas concretas especificando la colocacion de los jugadores en el campo.
- Evaluacion de modelos de layout: emplear el modelo como generador de referencia para medir la fidelidad al layout solicitado en tareas de image-to-image o text-to-image condicionado.
- Demos academicas y docencia: ilustrar en cursos de vision generativa como se aplica control espacial a un dominio concreto como el futbol.
- Reproduccion de experimentos del paper: el repositorio de pesos junto con el codigo de GitHub permite replicar los resultados de CVSports 2025 en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio de pesos ocupa 18,6 GB, lo que sugiere que la inferencia en precision completa requerira al menos esa cantidad de memoria, pero el autor no publica cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; un peso de 18,6 GB no cabe en GPUs de 8-12 GB sin cuantizacion, y no se documentan cuantizaciones oficiales.
- Opciones de despliegue: no disponible (no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI, que ademas no son herramientas orientadas a generacion de imagenes).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa con alternativas de generacion de imagenes condicionada espacialmente.

## Limitaciones y advertencias

- Documentacion muy escasa: la model card no detalla arquitectura, entrenamiento, datos ni evaluacion, lo que dificulta valorar su calidad y reproducibilidad.
- Dominio restringido a escenas de futbol; no es un modelo de proposito general.
- Sesgos conocidos: no documentados, pero al ser un modelo especializado en un dominio concreto puede heredar sesgos de representacion del dataset de entrenamiento (no publicado).
- Riesgo de alucinacion visual: no evaluado en la informacion disponible.
- Limitaciones de contexto o idioma: no aplicables o no documentadas.
- Licencia CeCILL: es una licencia libre francesa compatible con GPL; conviene revisar el archivo LICENSE del repositorio antes de un uso comercial, ya que las obligaciones de copyleft pueden afectar a productos derivados.
- El repositorio contiene solo pesos; el codigo necesario para la inferencia esta en GitHub y debe revisarse su compatibilidad y estado de mantenimiento.
- No se declara pipeline en Hugging Face ni se proporcionan ejemplos de uso, por lo que la integracion en produccion requiere trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cea-list-ia/SoccerGen
- Repositorio de codigo fuente: https://github.com/CEA-LIST/SoccerGen
- Paper: aceptado en CVSports 2025 (enlace directo no disponible en la informacion proporcionada)
