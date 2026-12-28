# alinalabaz/microduck-tug-rating-v112

## Resumen

`microduck-tug-rating-v112` es una política neuronal de fusión de modelos (*model merge*) publicada por el usuario alinalabaz para el modo Tug of War de la Microduck Arena, un entorno de simulación de robótica alojado en Hugging Face Spaces por Pollen Robotics. El modelo no es un modelo de lenguaje: es una política de control entrenada por refuerzo que genera comandos de movimiento para un robot simulado en un juego de tirar de la cuerda, exportada en formato ONNX e integrada con la librería `microduck`.

Se trata de una actualización diaria de una familia de políticas de baja dimensión (cuatro capas, modificaciones de pesos inferiores a 0,09 respecto a la base), obtenida fusionando decenas de políticas publicadas por otros usuarios de la arena (jrubiosainz, DenRakEiw, rumezhak) y refinada mediante búsqueda local. En la fecha de publicación (2026-12-28) alcanza una puntuación de 169,194144 cm en las pruebas de rating, ligeramente por encima de la versión anterior `tug-rating-v111` (169,190369 cm) y de la política líder previa `tug-r671 search remix` (169,193116 cm).

Su relevancia es acotada pero ilustrativa: muestra un flujo de trabajo de competición continua basado en merges y refinamiento por RL sobre redes diminutas, con trazabilidad completa de las fuentes de cada episodio de puntuación. No es un controlador utilizable en un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política de 4 capas (tipo no especificado; no es un transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card indica que la red subyacente es la misma que la de `tug-rating-v111`, respuesta por respuesta, por lo que en un episodio de copa se comporta de forma idéntica. La política tiene cuatro capas: el autor señala que su ajuste fino movió las cuatro capas «un poco» (ningún peso más de 0,09) y que el normalizador de observaciones permanece intacto.

El entrenamiento se realizó en siete ejecuciones consecutivas de ajuste fino por aprendizaje por refuerzo contra el campo de políticas de la copa, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada. Las cinco pruebas de rating de esta versión parten de las publicadas por jrubiosainz y han sido mejoradas por búsqueda local del autor y de DenRakEiw, con ganancias declaradas de entre 0,00000 y 0,0048 cm. No se especifican número de episodios, hiperparámetros ni datos de entrenamiento.

## Capacidades

- Generación de comandos de control para un robot simulado en el juego Tug of War de Microduck Arena.
- Ejecución de una política determinista exportada a ONNX, invocable mediante la librería `microduck`.
- Participación en episodios de rating y de copa frente a otras políticas de la arena.
- Rendimiento medido de 169,194144 cm en rating, con ganancia marginal de hasta 0,0048 cm sobre las bases fusionadas.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, soporte de agentes ni capacidades multilingües.

## Casos de uso

- Evaluación comparativa de políticas en simulación: el modelo puede registrarse en la Microduck Arena para medir su puntuación de rating frente a otras políticas publicadas, con la ventaja de que el autor documenta la fuente de cada episodio.
- Investigación en fusión de modelos (*model merging*): sirve como ejemplo reproducible de acumulación de decenas de políticas base y de seguimiento de la ganancia por búsqueda local en problemas de control de baja dimensión.
- Experimentos de RL iterativo en entornos pequeños: al partir de una política de 4 capas con todos los pesos modificados menos de 0,09, es un caso limpio para estudiar ajustes finos sucesivos sin colapso de la política.
- Simulación de torneos automatizados: el formato ONNX facilita la ejecución por lotes en pipelines de competición que enfrentan políticas en miles de episodios.
- Docencia en robótica y RL: el entorno de la arena permite observar de forma compacta cómo evoluciona una política a lo largo de versiones numeradas (`v111`, `v112`).
- Trazabilidad de linaje de modelos: el campo `base_model` con más de cien referencias documenta un grafo de merges verificable, útil como ejemplo de auditoría de procedencia en model hubs.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Rating (Tug of War) | 169,194144 cm |
| `tug-rating-v111` (versión anterior) | 169,190369 cm |
| `jrubiosainz/microduck-tug-r671 search remix` (líder previo) | 169,193116 cm |
| Ganancia de búsqueda local sobre bases | 0,00000 a 0,0048 cm |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 0,0 GB; el modelo es de dimensión mínima (red de 4 capas), aunque no se declara el número de parámetros.
- VRAM estimada: no disponible; por el tamaño del repositorio es viable incluso en CPU.
- GPU recomendadas: no disponible; el formato ONNX permite ejecución en CPU y en GPU genéricas.
- Cabe en GPU de consumo: sí, presumiblemente en cualquier GPU o incluso sin GPU, aunque no hay mediciones publicadas.
- Opciones de despliegue: inferencia ONNX mediante la librería `microduck` en la Microduck Arena (Space de Pollen Robotics); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (rating) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v112` | no disponible | no aplica | 169,194144 cm | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v111` | no disponible | no aplica | 169,190369 cm | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r671` (search remix) | no disponible | no aplica | 169,193116 cm | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17*` | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | no aplica | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El propio autor advierte: «Simulation only». No es un controlador para un robot real y no debe usarse en hardware físico.
- La licencia no está disponible, por lo que las condiciones de uso comercial son indeterminadas y deben consultarse con el autor.
- No hay información sobre sesgos, idiomas ni datos de entrenamiento; estos conceptos apenas aplican a una política de control, pero la ausencia de documentación impide evaluar riesgos de generalización.
- La mejora sobre la versión anterior es mínima (0,00378 cm) y sobre el líder previo de 0,00103 cm; el rendimiento puede variar según los episodios y la semilla.
- La red es idéntica a la de `tug-rating-v111`, por lo que en episodios de copa no aporta diferencias de comportamiento; las ganancias solo se observan en los episodios de rating.
- El modelo es el resultado de un merge masivo con más de cien referencias en `base_model`; la reproducibilidad exacta del proceso de fusión no está documentada.
- No existen datos de benchmarks externos ni comparaciones independientes; la única métrica es la del autor.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v112
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal (cup7-tug14-search-own): https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base songkran-duck-tug14: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base tug-cup7-rocm: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
