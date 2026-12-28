# alinalabaz/microduck-tug-rating-v167

## Resumen

`alinalabaz/microduck-tug-rating-v167` es una política de control para robótica publicada en Hugging Face dentro del ecosistema Microduck, un entorno de simulación orientado a competiciones entre agentes (Microduck Arena). El modelo no es un modelo de lenguaje: es un archivo de pesos en formato ONNX asociado a la librería `microduck` y a la pipeline tag `robotics`, pensado para ejecutarse exclusivamente en simulación. Su tarea concreta es el "Tug of War", una prueba en la que dos políticas compiten por arrastrar a la otra.

Lo desarrolla el usuario `alinalabaz` como parte de un proceso de búsqueda y refinamiento iterativo: es un merge de pesos cuya red subyacente proviene de un fine-tuning por aprendizaje por refuerzo realizado en siete ejecuciones sucesivas sobre el campo de competición "cup", partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`. Los pesos provienen además de una cadena muy larga de remezclas entre distintas políticas de `jrubiosainz`, `DenRakEiw` y `rumezhak`.

La relevancia es acotada: se trata de un artefacto de competición, con una métrica de rendimiento propia (el "rating" de enfrentamientos, medido en centímetros, 169,722966 cm en esta versión) y sin uso fuera del entorno de simulación. La ficha del modelo advierte explícitamente de que no es un controlador para un robot real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política de control entrenada por RL; red neuronal de capas densas según las referencias a "last layer re-tuned" y "seven runs" del autor) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Librería | `microduck` |
| Pipeline | `robotics` |
| Tamaño del repositorio | 0,0 GB |
| Relación con modelos base | merge (más de 100 repositorios base declarados) |
| Métrica declarada | rating 169,722966 cm (Tug of War) |

## Arquitectura y entrenamiento

El autor describe la red como resultado de un fine-tuning mediante aprendizaje por refuerzo sobre el campo de competición "cup", en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14` con su última capa reajustada. La red subyacente de esta versión es, según el autor, idéntica a la de `tug-rating-v166`, por lo que en un enfrentamiento de tipo "cup" se comporta exactamente igual.

El componente diferencial de esta versión es el proceso de búsqueda sobre los "baseline bouts" del rating (semilla 4), que parten de `jrubiosainz/microduck-tug-r1083 search remix`. El autor indica que su búsqueda local aporta una ganancia de entre 0,00000 y 0,0004 cm en cada enfrentamiento, y que los datos se encadenan con las grabaciones publicadas por otros participantes. No se dispone de información sobre el número de tokens de entrenamiento (no aplica), composición del dataset, ni técnicas como RLHF o DPO, que no son pertinentes para este tipo de política.

## Capacidades

- Generación de trayectorias de control para la tarea Tug of War en simulación Microduck.
- Participación en enfrentamientos ("bouts") con puntuación de rating, evaluada a 169,722966 cm en la fecha de publicación.
- Comportamiento equivalente a `tug-rating-v166` en enfrentamientos del tipo "cup", al compartir la misma red.
- Encadenamiento y refinamiento incremental: cada versión publicada parte de los pesos y grabaciones de versiones anteriores propias y ajenas.
- No dispone de generación de texto, razón matemática, visión, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigación en aprendizaje por refuerzo para control: la política sirve como referencia o línea base en experimentos de RL sobre el entorno Microduck, permitiendo comparar ganancias de búsqueda del orden de 0,0001 cm entre variantes.
- Competición en Microduck Arena: se puede enviar el modelo como participante en el espacio de Arena para enfrentarse a otras políticas en el Tug of War y obtener su rating actualizado.
- Reproducción de resultados de la cadena de remezclas: el repositorio permite a otros participantes partir de esta política para continuar el proceso de búsqueda iterativa, como hace la propia cadena de `jrubiosainz` con más de 100 revisiones.
- Análisis de merges de políticas: la ficha documenta explícitamente la procedencia de cada enfrentamiento, lo que permite estudiar cómo influye el merges de pesos en el rendimiento competitivo.
- Evaluación de robustez de pipelines ONNX en entornos de simulación ligeros: al ser un ONNX de tamaño 0 GB, el modelo es útil para probar flujos de carga e inferencia en entornos sin GPU.
- Educación y demostración: sirve como ejemplo didáctico de un artefacto de RL con licencia e información públicas, aunque con metadatos incompletos, para ilustrar cómo se documenta una política de control en el Hub.
- Pruebas de integración de la librería `microduck`: adecuado para validar la API de la librería en entornos de desarrollo antes de integrar políticas más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica declarada es el rating de los enfrentamientos del autor: 169,722966 cm para esta versión, frente a 169,722797 cm de `tug-rating-v166` y 169,722953 cm de `jrubiosainz/tug-r1083 search remix`, que era el líder cuando se construyó este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y el formato es ONNX, por lo que la inferencia se realiza presumiblemente en CPU.
- GPU recomendadas: no disponible. No se especifica ningún requisito de GPU para `microduck`.
- Compatibilidad con GPU de consumo: no disponible, aunque el tamaño de 0 GB sugiere que cabe en cualquier equipo.
- Opciones de despliegue: librería `microduck` con pesos ONNX; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Métrica (rating) | Licencia | Formato |
|---|---|---|---|---|
| alinalabaz/microduck-tug-rating-v167 | Política RL de control | 169,722966 cm | no disponible | ONNX |
| alinalabaz/microduck-tug-rating-v166 | Política RL de control | 169,722797 cm | no disponible | ONNX |
| jrubiosainz/microduck-tug-r1083 | Política RL de control | 169,722953 cm | no disponible | no disponible |
| rumezhak/microduck-tug-cup7-tug14-search-own | Política RL de control (base de esta versión) | no disponible | no disponible | no disponible |

No hay información suficiente para comparar con modelos fuera del ecosistema Microduck, dado que la tarea y la métrica son específicas del entorno de simulación.

## Limitaciones y advertencias

- Solo para simulación: la ficha advierte explícitamente de que este modelo no es un controlador para un robot real.
- Licencia no disponible: no se puede determinar si su uso comercial está permitido; en la práctica su aplicación fuera del entorno Microduck es nula.
- Idiomas no disponibles: el modelo no procesa lenguaje natural.
- Es un modelo de competición: cualquier uso fuera de los enfrentamientos de Microduck Arena carece de sentido técnico.
- Ganancia marginal: la mejora de esta versión sobre la anterior (`tug-rating-v166`) es del orden de 1,7 × 10⁻⁴ cm, por lo que su aporte práctico frente a sus predecesoras es anecdótico.
- Procedencia compleja: los más de 100 repositorios base declarados y la cadena de remezclas entre varios autores complican la trazabilidad de los datos de entrenamiento y de los derechos de uso.
- Riesgo de alucinación: no aplica (no es un modelo generativo de lenguaje).
- Sesgos conocidos: no disponible.

## Enlaces

- Repositorio del modelo: https://huggingface.co/alinalabaz/microduck-tug-rating-v167
- Espacio de la Arena Microduck: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal citado: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de la cadena (DenRakEiw): https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Revisión líder citada (jrubiosainz, r1083): https://huggingface.co/jrubiosainz/microduck-tug-r1083-8e95a0f4
