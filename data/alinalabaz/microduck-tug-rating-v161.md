# alinalabaz/microduck-tug-rating-v161

## Resumen

`alinalabaz/microduck-tug-rating-v161` es una política de control de robots simulados publicada en Hugging Face dentro del ecosistema Microduck. Según la model card, se trata de una entrada para la modalidad Tug of War de la [Microduck Arena](https://huggingface.co/spaces/pollen-robotics/microduck-arena), un entorno de competición en simulación, y explícitamente **no es un controlador válido para un robot real**. El autor es alinalabaz y la librería declarada es `microduck`, con pipeline `robotics` y etiquetas que identifican el artefacto como `microduck-policy`, `microduck-arena` y `onnx`.

El modelo es un *remix* generado de forma automática: la card indica que los "rating bouts" de la semilla 4 parten de la entrada de jrubiosainz `tug-r1045 search remix`, mientras que la red subyacente es idéntica a la de `tug-rating-v160` del mismo autor, por lo que en un combate de copa se comporta exactamente igual que esa versión. El dato diferencial es una puntuación de rating de 169.721599 cm frente a 169.721497 cm de `tug-rating-v160` y 169.721572 cm de la entrada líder de jrubiosainz en el momento de la construcción.

La relevancia de este artefacto es puramente experimental y de benchmark: sirve para seguir la traza de linaje de políticas en una competición de robots simulados y para reproducir mejoras marginales (del orden de 0.00000 a 0.0004 cm) obtenidas mediante búsqueda local sobre cintas de combate publicadas por otros participantes. No hay información pública sobre arquitectura, tamaño o contexto en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato de exportacion ONNX) |
| Idiomas soportados | no disponible (modelo de politica robotica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (tag `onnx`; tamano del repo 0.0 GB, sin pesos verificables en la informacion disponible) |
| Libreria | microduck |
| Pipeline | robotics |
| Uso previsto | simulacion, Microduck Arena (Tug of War) |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura en la informacion disponible: la model card no describe capas, atencion, tipo de red ni numero de parametros. Lo unico que se deduce del contenido es que se trata de una politica de control para simulacion, exportada en ONNX, y que la "red subyacente" es la misma que la de `alinalabaz/microduck-tug-rating-v160` "answer for answer", segun el texto de la propia card.

En cuanto al procedimiento de obtencion, la card es explicita: el modelo es un *merge* (`base_model_relation: merge`) con un componente propio. Los cinco "rating bouts" de esta entrada parten de combates publicados de jrubiosainz y han sido mejorados por turnos mediante búsqueda local del autor y de DenRakEiw, cada uno partiendo de las cintas publicadas por el otro. Para la modalidad de copa, la red descrita en la card se obtuvo afinando por aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14` con su ultima capa reajustada por rumezhak.

## Capacidades

- Politica de control para un robot simulado en la modalidad Tug of War de la Microduck Arena.
- Exportacion en formato ONNX, segun los tags del repositorio.
- Participacion en "cup bouts" y "rating bouts" dentro del entorno de simulacion.
- Trazabilidad de linaje: la card documenta el origen de cada bout y la ganancia de la búsqueda local (rango 0.00000 a 0.0004 cm).
- No se describe soporte de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes, capacidades multilingues, modo de razonamiento ni audio.
- No ofrece control de robot real: la card lo advierte explicitamente.

## Casos de uso

- Competicion en la Microduck Arena: el modelo se sube como entrada de la modalidad Tug of War y compite contra el resto de politicas expuestas.
- Reproduccion de experimentos de linaje: al conservar la misma red que `tug-rating-v160` con distinta rama de bouts, permite aislar el efecto de la fuente de los bouts sobre el rating.
- Analisis de ganancia de busqueda local: la card publica la mejora por bout (0.00000 a 0.0004 cm), util para medir el retorno de iteraciones de busqueda local en este dominio.
- Estudio de fusiones (`base_model_relation: merge`): sirve como caso de estudio de merge de politicas derivadas de decenas de repositorios colaborativos.
- Evaluacion de metodos de RL en simulación: la red documentada se entreno con RL en siete ejecuciones contra el campo de la copa, lo que permite estudiar la transferencia entre versiones.
- Benchmarking de formato de entrega: al exportar en ONNX dentro de la libreria microduck, permite validar pipelines de carga e inferencia del runtime del entorno.

## Benchmarks y rendimiento

Datos publicados en la model card para la metrica de rating (cm):

| Entrada | Rating (cm) |
|---|---|
| `alinalabaz/microduck-tug-rating-v161` (esta entrada) | 169.721599 |
| `alinalabaz/microduck-tug-rating-v160` | 169.721497 |
| `jrubiosainz/microduck-tug-r1045 search remix` (lider al construir) | 169.721572 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no son aplicables a una politica de control robotico simulada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es 0.0 GB y no se especifican pesos ni configuraciones de ejecucion.
- GPU recomendadas: no disponible. La libreria de carga es `microduck` y el formato es ONNX, pero la card no indica backend, precision ni aceleradores.
- Ejecucion en GPU de consumo: no disponible; no se puede confirmar ni descartar.
- Opciones de despliegue: no disponible. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el unico entorno referenciado es la Microduck Arena.
- Latencia y throughput: no disponibles. Solo se reporta rating por bout, no tiempos por episodio.

## Comparativa con modelos similares

| Modelo | Tipo | Rating (cm) | Red subyacente | Licencia |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v161` | Politica simulada (remix) | 169.721599 | igual a `tug-rating-v160` | no disponible |
| `alinalabaz/microduck-tug-rating-v160` | Politica simulada | 169.721497 | base de v161 | no disponible |
| `jrubiosainz/microduck-tug-r1045 search remix` | Politica simulada | 169.721572 | fuente de los bouts de v161 | no disponible |
| `jrubiosainz/microduck-tug-cup7-rocm-*` | Politica simulada (entrenamiento en ROCm) | no disponible | ancestro de cup bouts | no disponible |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Politica simulada | no disponible | reajuste de `songkran-duck-tug14` | no disponible |

Las diferencias entre las tres entradas con rating publicado son inferiores a 0.001 cm, por lo que la comparativa practica debe hacerse por linaje y no por puntuacion.

## Limitaciones y advertencias

- La model card declara explicitamente "Simulation only" y "Not a controller for a real robot": cualquier uso fisico es inapropiado.
- La red subyacente es identica a la de `tug-rating-v160`; en un bout de copa el modelo se comporta igual que esa version, por lo que la mejora solo afecta a los bouts de rating.
- No se especifica licencia: no hay autorizacion conocida para uso comercial ni redistribucion.
- No hay datos de entrenamiento, arquitectura, parametros, contexto ni requisitos de hardware publicados.
- El repositorio no contiene pesos verificables en la informacion disponible (tamano 0.0 GB).
- El campo `base_model` esta saturado (el autor indica que el Hub permite 100 entradas) y no lista toda la ascendencia; el linaje completo depende de cards anteriores del autor, lo que dificulta la reproducibilidad.
- Las mejoras reportadas son extremadamente pequenas (hasta 0.0004 cm), por lo que el rating puede estar dominado por ruido de simulacion.
- Sin descargas ni likes registrados en el momento de la consulta: no hay evidencia de uso validado por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v161
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base destacado: https://huggingface.co/jrubiosainz/microduck-tug-r1045-9c74a72e
- Modelo base destacado: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base destacado: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Paper, blog, repositorio de codigo y demo: no disponible en la informacion proporcionada.
