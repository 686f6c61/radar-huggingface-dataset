# alinalabaz/microduck-tug-rating-v145

## Resumen

microduck-tug-rating-v145 es una política neuronal para el simulador Microduck Arena, concretamente para la prueba de Tug of War, publicada por el usuario alinalabaz el 28 de diciembre de 2026. Se distribuye como modelo ONNX para la librería `microduck`, con etiqueta de pipeline `robotics`, y no es un modelo de lenguaje: no genera texto ni razona, sino que produce acciones de control dentro de la simulación.

El modelo es un remix de una cadena muy larga de políticas publicadas por otros usuarios (jrubiosainz, DenRakEiw, rumezhak), sobre las que el autor aplica búsqueda local y, en la variante de copa, un ajuste por aprendizaje por refuerzo en siete ejecuciones consecutivas. La valoración declarada es de 169,642022 cm, ligeramente por encima de la de su versión anterior (169,641801 cm) y de la referencia líder de jrubiosainz (169,642003 cm), lo que supone una mejora marginal de en torno a 0,0002 cm.

Su relevancia es acotada: sirve para participar en el ranking público del espacio Microduck Arena y como ejemplo de entrenamiento evolutivo y RL distribuido por la comunidad. La red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v144`, por lo que en un combate de copa este archivo se comporta exactamente igual que aquel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal para control robótico simulado; red subyacente heredada de tug-rating-v144) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de política, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna (número de capas, dimensión de las representaciones, tipo de red ni observaciones de entrada). La información publicada indica que la red es la misma que la de `tug-rating-v144`, "respuesta por respuesta", y que la política procede de una cadena de remixes: el autor partió de los combates de valoración publicados por jrubiosainz y aplicó búsqueda local sobre ellos, ganando entre 0,00000 y 0,0004 cm por combate según la tabla del autor.

En la variante de copa, el autor realizó un ajuste fino mediante aprendizaje por refuerzo contra el conjunto de rivales de la copa en siete ejecuciones sucesivas, partiendo de `tug-cup7-tug14-search-own` de rumezhak, que a su vez es una reafinación de la última capa de `songkran-duck-tug14` de DenRakEiw. El modelo se declara explícitamente como "simulation only" y "not a controller for a real robot". No hay información sobre tokens de entrenamiento, composición del dataset, RLHF ni DPO, que no aplican a este tipo de política.

## Capacidades

- Control de política dentro del simulador Microduck Arena, prueba Tug of War.
- Valoración en combates de rating con semilla 4, iniciando cada combate desde el remix de búsqueda de jrubiosainz `tug-r937 search remix`.
- Participación en combates de copa reproduciendo la red de `tug-rating-v144`.
- Inferencia mediante ONNX con la librería `microduck`.
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión.
- No dispone de tool calling ni de funcionamiento como agente conversacional.
- No dispone de capacidades multilingües.

## Casos de uso

- Participación en el ranking de Microduck Arena: el modelo se sube al espacio de la competición y compite en la prueba de Tug of War, con valoración declarada de 169,642022 cm que lo sitúa justo por encima de la referencia líder de jrubiosainz.
- Combates de copa: al ser idéntico a `tug-rating-v144` en la red subyacente, sirve como sustituto directo en torneos de copa sin cambiar el comportamiento esperado.
- Referencia de línea base para experimentos de búsqueda local: otros participantes pueden partir de esta política y aplicar sus propios métodos de búsqueda o RL para medir mejoras en centímetros sobre la valoración actual.
- Reproducción de la cadena de remixes: el modelo documenta el linaje de 100 repositorios base y permite estudiar cómo se propaga la mejora entre autores (alinalabaz, jrubiosainz, DenRakEiw, rumezhak).
- Integración en pipelines ONNX: al exportarse en ONNX y cargarse con la librería `microduck`, puede insertarse en un bucle de simulación en Python sin depender de PyTorch.
- Evaluación de robustez de políticas: los combates de rating con semilla 4 permiten comparar de forma reproducible variantes de la misma familia de políticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo de política. El autor sí proporciona métricas específicas de la arena:

| Metrica | Valor |
|---|---|
| Valoracion declarada (cm) | 169,642022 |
| Valoracion de tug-rating-v144 (cm) | 169,641801 |
| Valoracion de jrubiosainz tug-r937 search remix (cm) | 169,642003 |
| Ganancia por busqueda local (cm) | 0,00000 a 0,0004 |
| Semilla de combates de rating | 4 |

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y la red se distribuye en ONNX, por lo que el requisito de memoria debería ser mínimo, pero no hay datos publicados.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del artefacto es razonable esperar que quepa en cualquier GPU de consumo, aunque el autor no lo confirma.
- Opciones de despliegue: librería `microduck` con pesos ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Valoracion (cm) | Licencia | Notas |
|---|---|---|---|---|
| microduck-tug-rating-v145 | Politica ONNX | 169,642022 | no disponible | Version anterior: tug-rating-v144, 169,641801 |
| jrubiosainz/microduck-tug-r937 | Politica ONNX | 169,642003 | no disponible | Remix de busqueda tomado como punto de partida |
| rumezhak/microduck-tug-cup7-tug14-search-own | Politica ONNX | no disponible | no disponible | Base del ajuste RL en copa |
| DenRakEiw/microduck-songkran-duck-tug14 | Politica ONNX | no disponible | no disponible | Base de la cadena de reafinacion |

## Limitaciones y advertencias

- Es un modelo de simulación: el propio autor advierte que no es un controlador válido para un robot real.
- Mejora marginal: la ganancia sobre `tug-rating-v144` es de 0,000221 cm, dentro del ruido típico de estas competiciones.
- Red idéntica a `tug-rating-v144`: en combates de copa se comporta exactamente igual, por lo que no aporta novedad funcional en esa modalidad.
- Licencia no especificada: no se puede asumir uso comercial sin confirmación del autor.
- No hay datos de arquitectura, parámetros ni requisitos de hardware, lo que dificulta la evaluación técnica independiente.
- El linaje incluye 100 repositorios base y numerosos remixes de terceros; la trazabilidad de pesos y datos es incompleta.
- No soporta texto, visión, audio ni capacidades de razonamiento general.
- Creado el 28 de diciembre de 2026 con 0 descargas y 0 me gusta: no hay evidencia externa de validación más allá de la declaración del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v145
- Microduck Arena (Hugging Face Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base de búsqueda mencionada: https://huggingface.co/jrubiosainz/microduck-tug-r937-4fc0f6cf
- Base de copa mencionada: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base songkran mencionada: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Versión anterior citada: https://huggingface.co/alinalabaz/microduck-tug-rating-v144
