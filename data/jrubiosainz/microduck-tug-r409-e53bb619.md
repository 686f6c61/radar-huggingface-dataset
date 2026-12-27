# jrubiosainz/microduck-tug-r409-e53bb619

## Resumen

`microduck-tug-r409-e53bb619` es una política de control para robótica publicada por el usuario jrubiosainz en Hugging Face, diseñada específicamente para la competición Tug of War de la Microduck Arena (un space de pollen-robotics). No se trata de un modelo de lenguaje, sino de una red neuronal pequeña exportada en formato ONNX que genera secuencias de acciones (25 valores de acción por episodio) para controlar un robot simulado en MuJoCo que tira de una cuerda.

El modelo es un "remix" construido por fusión (`base_model_relation: merge`) de hasta 20 políticas base publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz), más un ajuste de búsqueda propio que modifica las últimas acciones de cada episodio. El objetivo es maximizar la distancia en centímetros en cada una de las cinco semillas de evaluación (rating bouts) de la Arena.

Es relevante ahora como ejemplo de un ecosistema incipiente de modelos de control robótico de tamaño reducido, comparables en concepto a políticas de RL para tareas concretas, donde el rendimiento se mide empíricamente en simulador (media de 169,025601 cm en las cinco semillas). El autor advierte explícitamente de que es un modelo solo de simulación y no un controlador válido para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (arquitectura interna no disponible), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (episodios de al menos 26 acciones iniciales intactas y 25 valores de acción ajustados) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidad lingüística) |
| Licencia | no disponible (el autor indica que las fuentes no declaran licencia salvo alexhegit, Apache-2.0) |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repo | 0,0 GB |
| SHA-256 de la política | `e53bb6193f3009f44b715833a807610d4bf6d8f59ec3ce9431210f03d4b355cd` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (capas, tipo de red, dimensión de entrada/salida). Solo indica que es una política exportada en ONNX compatible con la librería `microduck` y que se ejecuta con ONNX Runtime 1.24.4, numpy 2.4.1 y MuJoCo 3.10.0 en el runner 5 de la Arena (Linux x86_64).

El entrenamiento no se documenta como tal: el modelo se obtiene mediante fusión de 20 políticas base (`base_model_relation: merge`) y una búsqueda posterior del autor. Esa búsqueda modifica unos pocos valores de acción cerca del final de cada episodio y reejecuta la simulación con el código de la Arena, aceptando el cambio solo si mejora la puntuación. Las primeras 26 acciones de cada episodio no se tocan. Para las cinco semillas de rating, cada episodio parte de la mejor política publicada para esa semilla; el resto de episodios (incluidos los de copa) los ejecuta la red de `microduck-tug-cup8-a66-g66-centre`.

## Capacidades

- Generación de secuencias de acciones de control para el episodio Tug of War de la Microduck Arena, con 25 valores de acción ajustados en un remix.
- Evaluación determinista por semilla en simulador MuJoCo, con resultados replicados entre cinco semillas (169,07289; 169,20295; 168,82407; 169,47005 y 168,55804 cm).
- Reproducibilidad verificada: dos procesos separados en x86_64 con el runner 5 de la Arena han dado los mismos resultados y el mismo trace (`x86-replay-receipt.json`).
- Servir como política jugadora para episodios de copa usando la red de `microduck-tug-cup8-a66-g66-centre`.
- No tiene capacidades de lenguaje, visión, código, matemáticas, tool calling ni agentes.

## Casos de uso

- Competición en la Microduck Arena: el modelo se sube como participante al space de Tug of War para competir en el ranking de las cinco semillas de rating. Su media publicada de 169,025601 cm lo hace adecuado para medirse contra otras políticas publicadas.
- Investigación sobre fusión y búsqueda local de políticas: sirve como punto de partida para estudiar cómo mejoras marginales (0,001454 cm, 0,070447 cm, 0,000226 cm y 0,000697 cm en cuatro de las cinco semillas) se consiguen modificando pocas acciones al final del episodio.
- Reproducción de experimentos en simulador: con ONNX Runtime y MuJoCo se puede replicar exactamente el trace y verificar la puntuación de cada semilla, útil para validar pipelines de evaluación.
- Banco de pruebas de frameworks de simulación robótica: dado su bajo coste computacional y el formato ONNX, puede integrarse en pruebas de regresión de infraestructura de despliegue de políticas.
- Estudio de atribución de créditos en modelos derivados: la model card documenta con precisión las fuentes y las revisiones exactas de cada política base, lo que resulta útil para analizar procedencia en cadenas de fusiones.
- Formación sobre buenas prácticas de licencias: el repositorio ilustra un caso real de fusión de modelos sin licencia explícita y las decisiones del autor sobre no relicenciar el trabajo ajeno.

## Benchmarks y rendimiento

Resultados publicados de la Arena por semilla (distancia en centímetros):

| Episodio | Puntuacion (cm) | Origen de partida | Ganancia de la busqueda |
|---|---|---|---|
| Semilla 1 | 169,07289 | DenRakEiw `git-pull-force-v17zs-169009` (169,07144) | +0,001454 |
| Semilla 2 | 169,20295 | alinalabaz `tug-rating-v66` (169,13251) | +0,070447 |
| Semilla 3 | 168,82407 | alinalabaz `tug-rating-v69` (168,82384) | +0,000226 |
| Semilla 4 | 169,47005 | DenRakEiw `git-pull-force-v17zm-169009` (169,46935) | +0,000697 |
| Semilla 5 | 168,55804 | DenRakEiw `git-pull-force-v17zt-169011` (168,55804) | 0 (25 acciones ajustadas) |
| Media | 169,025601 | — | — |

No hay benchmarks de tipo MMLU, HumanEval o GSM8K por no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; el tamaño del repositorio es de 0,0 GB, lo que sugiere pesos muy pequeños.
- GPU recomendadas: no disponibles; la model card documenta ejecución en runner 5 sobre Linux x86_64 con ONNX Runtime 1.24.4.
- GPU de consumo: no disponible, pero por el tamaño del modelo es previsible que quepa en cualquier GPU de gama media; no se confirma.
- Despliegue: ONNX Runtime 1.24.4, numpy 2.4.1 y MuJoCo 3.10.0 (entorno del runner 5 de la Arena). Otros backends no se mencionan.
- Latencia y throughput: no disponibles.
- Nota importante: el modelo es solo de simulación y no debe usarse como controlador de un robot real.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Rendimiento (cm, semilla) | Licencia |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r409-e53bb619` | no disponible | ONNX | no disponible | 169,025601 (media 5 semillas) | no disponible |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | no disponible | no disponible | no disponible | no disponible en esta ficha | no disponible |
| `alinalabaz/microduck-tug-rating-v66` | no disponible | no disponible | no disponible | 169,13251 (semilla 2) | no disponible |
| `alinalabaz/microduck-tug-rating-v69` | no disponible | no disponible | no disponible | 168,82384 (semilla 3) | no disponible |

Los modelos comparables provienen del mismo ecosistema Microduck Arena; para el resto de políticas no se dispone de ficha de especificaciones detallada en la información proporcionada.

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo es "simulation only" y "not a controller for a real robot"; no debe desplegarse en hardware físico.
- Las mejoras sobre las políticas base son muy pequeñas (del orden de milésimas de centímetro en tres de las cinco semillas); la semilla 5 no mejora la puntuación original.
- Las fuentes base (salvo alexhegit, Apache-2.0) no declaran licencia y no se han relicenciado; el uso comercial de la fusión es incierto y debe consultarse con los autores originales.
- No hay documentación de sesgos de comportamiento ni de robustez frente a condiciones fuera de la Arena (variaciones del entorno, ruido de sensores, otras semillas no evaluadas).
- No se proporcionan especificaciones internas de la arquitectura, número de parámetros, tipo de cuantización ni idiomas, por lo que no es posible predecir su comportamiento en escenarios fuera de la tarea Tug of War.
- El registro base está fusionado desde 20 políticas, lo que puede dificultar la trazabilidad de comportamientos anómalos.
- Las evaluaciones se han realizado en un solo tipo de entorno (runner 5, x86_64); el comportamiento en ROCm u otras plataformas no está documentado para esta entrada en concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r409-e53bb619
- Microduck Arena (space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Fuentes citadas en la model card (modelos base, entre otros):
  - https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v66
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v69
  - https://huggingface.co/alexhegit/microduck-tug-rocm
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
