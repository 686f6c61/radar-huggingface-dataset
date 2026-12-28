# alinalabaz/microduck-tug-rating-v132

## Resumen
`alinalabaz/microduck-tug-rating-v132` es una política de control para robótica experimental dentro del ecosistema Microduck, publicada por el usuario alinalabaz el 28 de diciembre de 2026. Se trata de un modelo de tipo "policy" en formato ONNX, orientado a la simulación de una prueba de "Tug of War" del Microduck Arena, no a la generación de texto ni a control real de hardware.

La model card es explícita al respecto: "Simulation only. An entry for the Microduck Arena Tug of War. Not a controller for a real robot." El modelo es un remix construido a partir de decenas de repositorios previos del mismo linaje (principalmente de los autores jrubiosainz, DenRakEiw y rumezhak), y su ficha destaca que la red subyacente es idéntica, respuesta a respuesta, a la de `tug-rating-v131`, con una actualización de las calificaciones de los enfrentamientos.

Su relevancia reside en que documenta una competición abierta de políticas robóticas evaluadas mediante enfrentamientos simulados, con una métrica denominada rating expresada en centímetros de distancia (169.475420 cm en esta versión). El tamaño del repositorio es de 0,0 GB, lo que sugiere pesos muy compactos o ausencia de ficheros pesados en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de política para simulación robótica, formato ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | no disponibles (pipeline: robotics) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repo | 0,0 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento
La información disponible indica que el modelo es una "microduck-policy" entrenada para el Microduck Arena, en particular para la prueba de Tug of War. La model card describe un proceso de ajuste mediante aprendizaje por refuerzo: la red incluida en esta versión procede de `tug-rating-v131` ("The network underneath is `tug-rating-v131`'s, answer for answer"), y esa red, a su vez, fue obtenida afinando por RL "against the cup field in seven runs, one after the other, starting from rumezhak's `tug-cup7-tug14-search-own`", que a su vez es una versión de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada.

La versión v132 es un "remix": sus cinco enfrentamientos de evaluación ("rating bouts") parten de los combates publicados por jrubiosainz y han sido mejorados sucesivamente por búsqueda local del autor y de DenRakEiw, con ganancias declaradas de entre 0,00000 y 0,0003 cm sobre la base. El autor indica que la lista de `base_model` del Hub está limitada a 100 entradas, por lo que solo recoge el linaje de la red y los pasos recientes de la cadena. No se dispone de información sobre arquitectura interna, número de parámetros ni composición del dataset de entrenamiento.

## Capacidades
- Control de política para simulación robótica: genera acciones de un agente en el entorno de Tug of War del Microduck Arena.
- Evaluación mediante enfrentamientos ("bouts") con métrica de rating en centímetros.
- Inferencia en formato ONNX, compatible con runtimes de inferencia ONNX.
- Integración en el ecosistema Microduck y en el espacio Microduck Arena de Hugging Face.
- Capacidad de remix/merge a partir de políticas previas del mismo linaje.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión ni tool calling.
- No se documenta soporte multilingüe ni de agentes.

## Casos de uso
- Experimentación en el Microduck Arena: el modelo sirve como entrada para participar en la prueba Tug of War del espacio de Hugging Face, donde se compara su rating (169.475420 cm) con el de otras políticas.
- Investigación en aprendizaje por refuerzo aplicado a robótica simulada: permite reproducir el linaje de RL descrito en la model card (siete ejecuciones sucesivas partiendo de `tug-cup7-tug14-search-own`) y estudiar cómo evolucionan las políticas.
- Benchmarking de políticas de control: el rating en centímetros y la comparación con `tug-rating-v131` (169.475038 cm) y `tug-r844 search remix` (169.475402 cm) permiten evaluar mejoras marginales de la búsqueda local.
- Docencia en robótica simulada: un entorno controlado y no físico para explicar conceptos de política, RL y evaluación por enfrentamientos.
- Análisis de metodologías de remix y merge de modelos: el repo documenta explícitamente cómo se encadenan fuentes (`base_model_relation: merge`) y cómo se propagan los límites del Hub.
- Reproducción de pipelines ONNX en entornos de simulación: al estar en ONNX y ocupar 0,0 GB, puede cargarse en herramientas estándar sin requisitos de GPU relevantes.
- Auditoría de linaje de modelos abiertos: el listado de más de 100 `base_model` permite trazar la genealogía de la política y comparar con las fichas anteriores del mismo autor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento que aparecen en la model card son los ratings de la competición:

| Modelo | Rating (cm) |
|---|---|
| alinalabaz/microduck-tug-rating-v132 | 169.475420 |
| alinalabaz/microduck-tug-rating-v131 | 169.475038 |
| jrubiosainz/microduck-tug-r844 search remix | 169.475402 |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB, lo que sugiere un modelo muy ligero o sin ficheros de pesos en el Hub.
- GPU recomendadas: no disponible; no se especifican requisitos.
- Compatibilidad con GPU de consumo: no documentada; al no haber datos de parámetros ni de memoria, no puede afirmarse ni descartarse.
- Opciones de despliegue: inferencia ONNX mediante runtimes compatibles con ONNX; también la librería `microduck`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Advertencia explícita: no es un controlador para un robot real, solo simulación.

## Comparativa con modelos similares

| Modelo | Rating (cm) | Formato | Licencia | Notas |
|---|---|---|---|---|
| alinalabaz/microduck-tug-rating-v132 | 169.475420 | ONNX | no disponible | Red idéntica a v131, remix de bouts |
| alinalabaz/microduck-tug-rating-v131 | 169.475038 | no disponible | no disponible | Versión anterior del mismo autor |
| jrubiosainz/microduck-tug-r844 search remix | 169.475402 | no disponible | no disponible | Líder en el momento de construir v132 |
| rumezhak/microduck-tug-cup7-tug14-search-own | no disponible | no disponible | no disponible | Base del RL declarado en la card |

No hay información suficiente para comparar parámetros, contexto ni disponibilidad de estas alternativas.

## Limitaciones y advertencias
- El propio autor advierte: "Simulation only" y "Not a controller for a real robot"; no debe usarse para control físico.
- Licencia no disponible: no puede asumirse uso comercial sin verificar con el autor.
- Idiomas no disponibles: no es un modelo lingüístico.
- No se documentan sesgos, pero al no haber datos de entrenamiento no es posible evaluarlos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe incertidumbre sobre el comportamiento fuera del entorno de simulación del Arena.
- La red subyacente es idéntica a la de v131; las mejoras de esta versión se limitan a los puntos de partida de los enfrentamientos de rating.
- La lista de `base_model` está truncada a 100 entradas por el límite del Hub, por lo que el linaje completo no aparece en la cabecera de la card.
- Descargas y likes igual a cero en el momento de la ficha: no hay evidencia de adopción externa.
- Tamaño del repositorio 0,0 GB: conviene verificar que los ficheros ONNX estén realmente presentes antes de intentar la inferencia.

## Enlaces
- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v132
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base citado en la card (uno de los principales): https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base citado en la card: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo comparable citado: https://huggingface.co/jrubiosainz/microduck-tug-r844-523053ba
