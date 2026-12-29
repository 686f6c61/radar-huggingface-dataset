# alinalabaz/microduck-tug-rating-v189

## Resumen

`alinalabaz/microduck-tug-rating-v189` es un modelo de politica para robots simulado, publicado en el Hub con la libreria `microduck` y el pipeline `robotics`. No es un modelo de lenguaje: se trata de una entrada de competicion para la prueba de "Tug of War" de la Microduck Arena, un entorno de simulacion de robots Microduck. El autor es el usuario `alinalabaz` y el modelo forma parte de una cadena larga de refinamientos iterativos (hasta la version v189) sobre redes base publicadas por otros usuarios de la comunidad.

El modelo es un remix: la red subyacente es identica, respuesta por respuesta, a la de `tug-rating-v188`, pero las rondas de rating (semilla 4) arrancan ahora desde el remix `tug-r1241 search remix` de `jrubiosainz`. La valoracion declarada es de 169,726565 cm, frente a 169,726415 cm de la v188 y 169,726548 cm del lider previo. Las mejoras de la busqueda local del autor son del orden de 0,00000 a 0,0005 cm, es decir, marginales.

Su relevancia es acotada y especifica: sirve como referencia y como entrada reproducible en un ranking comunitario de politicas para una tarea concreta de simulacion. No contiene pesos usables fuera del marco `microduck` y el propio autor advierte explicitamente que es solo simulacion y no un controlador para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de politica para `microduck`, inferencia con ONNX segun las etiquetas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de robotica, sin capacidades linguisticas declaradas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (segun el tag `onnx`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red: solo indica que la inferencia se expone en formato ONNX y que la politica se ha refinado mediante aprendizaje por refuerzo. Concretamente, la version para los enfrentamientos de la copa se obtiene ajustando por RL una red contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con la capa final revisada por `rumezhak`.

El linaje es extenso y de tipo *merge*: la cabecera del repositorio encadena decenas de repositorios base, fundamentalmente la serie `jrubiosainz/microduck-tug-rN`, mas `DenRakEiw/microduck-songkran-duck-tug14` y `rumezhak/microduck-tug-cup7-tug14-search-own`. Las rondas de rating se heredan de los enfrentamientos publicados por `jrubiosainz` y se mejoran alternativamente por busqueda local del propio autor y de `DenRakEiw`. No se indica numero de tokens, composicion del dataset ni uso de RLHF o DPO, datos que no aplican a esta tarea.

## Capacidades

- Control de politica para la prueba de Tug of War de la Microduck Arena en entorno simulado.
- Inferencia mediante pesos ONNX bajo la libreria `microduck`.
- Participacion en enfrentamientos de "copa" contra el campo de politicas de la arena.
- Cadena de razonamiento multi-agente en sentido amplio: el modelo integra el trabajo previo de varios autores mediante merges y busqueda iterativa.
- No se declaran capacidades de generacion de texto, codigo, matematicas, vision, tool calling ni agentes.
- No se declaran capacidades multilingues.

## Casos de uso

- Evaluacion comparativa de politicas en simulacion: usar el modelo como referencia de rating en la Microduck Arena para medir el rendimiento relativo de nuevas politicas frente a una base conocida (169,726565 cm).
- Reproduccion de experimentos de la arena: al ser un remix trazable con todos los repositorios base listados, permite reproducir el linaje exacto de una entrada del ranking.
- Punto de partida para busqueda local: partir de esta red y aplicar busqueda comunitaria adicional, como han hecho los autores de la cadena, para intentar mejoras marginales en el rating.
- Validacion de pipelines ONNX de robotica: el modelo sirve para probar la carga y ejecucion de politicas ONNX dentro de la libreria `microduck`.
- Estudio de linajes de merges: util como caso de estudio de merges iterativos y RL de bajo presupuesto sobre politicas pequenas.
- Docencia y experimentacion en simulacion de robotica: adecuado para ilustrar competiciones de politicas en entornos simulados sin riesgo fisico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es la valoracion en la prueba de rating:

| Metrica | Valor |
|---|---|
| Rating Tug of War (semilla 4) | 169,726565 cm |
| Rating de la version anterior (`tug-rating-v188`) | 169,726415 cm |
| Rating del lider previo (`jrubiosainz/tug-r1241 search remix`) | 169,726548 cm |
| Mejora de la busqueda local | 0,00000 a 0,0005 cm |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0,0 GB en la metadata de Hugging Face, por lo que los pesos no estan alojados en el repo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ejecucion via la libreria `microduck` con pesos ONNX; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a esta tarea).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v189` | Politica ONNX, remix RL | 169,726565 | no disponible | Hub, 0 descargas, 0 likes |
| `alinalabaz/microduck-tug-r188` | Politica ONNX | 169,726415 | no disponible | Hub |
| `jrubiosainz/microduck-tug-r1241 search remix` | Politica ONNX, remix | 169,726548 | no disponible | Hub |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Politica base ajustada | no disponible | no disponible | Hub |
| `DenRakEiw/microduck-songkran-duck-tug14` | Politica base | no disponible | no disponible | Hub |

## Limitaciones y advertencias

- Solo simulacion: el autor advierte explicitamente que no es un controlador para un robot real.
- Red subyacente identica a `tug-rating-v188`: la unica diferencia esta en el origen de las rondas de rating, por lo que la ganancia practica es marginal (hasta 0,0005 cm).
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Tamano del repositorio de 0,0 GB: los pesos no parecen estar incluidos en el Hub, lo que puede impedir la ejecucion directa.
- Sin informacion sobre sesgos, alucinacion, contexto o idiomas; no aplican al ser una politica de robotica.
- 0 descargas y 0 likes: no hay evidencia de uso por terceros que valide su comportamiento fuera del entorno de la arena.
- Dependencia fuerte de la libreria y el entorno `microduck` y de la Microduck Arena para cualquier evaluacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v189
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal citado: https://huggingface.co/jrubiosainz/microduck-tug-r1241-1b6ca98a
- Modelo base de la red para la copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de la cadena inicial: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
