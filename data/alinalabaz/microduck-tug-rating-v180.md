# alinalabaz/microduck-tug-rating-v180

## Resumen

`alinalabaz/microduck-tug-rating-v180` es una política de control para el modo Tug of War de la Microduck Arena, un entorno de simulación asociado al ecosistema Microduck (pipeline `robotics`). Lo publica el usuario de Hugging Face alinalabaz como entrada para dicha arena y se distribuye en formato ONNX dentro de la librería `microduck`. El propio autor advierte en la model card que se trata de un modelo de simulación y que **no es un controlador para un robot real**.

Se trata de un remix construido por fusión (`base_model_relation: merge`) de más de un centenar de políticas previas, principalmente de jrubiosainz (cadena `microduck-tug-r389` hasta `r1181`) y de DenRakEiw, rumezhak y sus respectivos remixes. La versión v180 se describe como una actualización de rating del 28 de diciembre de 2026 cuyos combates de rating parten del remix `tug-r1181 search remix` de jrubiosainz, con una red idéntica, respuesta por respuesta, a la de `tug-rating-v179`.

Los datos publicados son escasos: no se indican parámetros, arquitectura, longitud de contexto ni licencia. La métrica principal disponible es una puntuación de rating por distancia de 169,724544 cm, marginalmente superior a la de las versiones previas (169,724495 cm para v179).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en ONNX; no se documentan variantes) |
| Idiomas soportados | no disponible (pipeline de robótica, no de texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repositorio | 0.0 GB |
| Fecha de creacion | 2026-12-28 |

## Arquitectura y entrenamiento

No se documenta la arquitectura de la red subyacente: la información disponible solo indica que es un modelo de política (`microduck-policy`) distribuido en ONNX y orientado a la tarea Tug of War de la Microduck Arena. No hay datos sobre número de capas, dimensión de las representaciones, tokens de entrenamiento ni función de pérdida.

El procedimiento de construcción sí está parcialmente descrito. El modelo es un *merge* de políticas: la red principal procede de `tug-rating-v179` (sin cambios) y los cinco combates de rating parten de los combates publicados por jrubiosainz, en particular de `tug-r1181 search remix`. Según la model card, en los combates de copa la política se comporta como una red ajustada por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `tug-cup7-tug14-search-own` de rumezhak (a su vez derivado de `songkran-duck-tug14` de DenRakEiw con la última capa reajustada). El autor atribuye a su búsqueda local una ganancia de entre 0,00000 y 0,0005 cm sobre las cintas publicadas.

## Capacidades

- Control de política para el modo Tug of War en la Microduck Arena (entorno simulado).
- Participación en combates de rating y en combates de copa de la arena.
- Ejecución a partir de pesos ONNX a través de la librería `microduck`.
- Fusión de políticas (`merge`) como mecanismo para integrar experiencia de varios autores.
- No se declaran capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes multilingües ni modos de pensamiento.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: usar la política como participante en combates de rating para medir la distancia alcanzada frente a otros contendientes publicados.
- Torneos automatizados de Tug of War: integrar el ONNX en un bucle de simulación que enfrente la política contra las entradas del *leaderboard* de la arena.
- Reproducción de resultados de fusión: los combates registrados y las fuentes declaradas permiten replicar la cadena de *merges* y verificar la puntuación de 169,724544 cm.
- Punto de partida para ajuste por refuerzo: al ser un remix documentado con su linaje completo, sirve como inicialización para nuevas rondas de búsqueda local contra el campo de la copa.
- Investigación sobre fusión de políticas en entornos continuos: la cadena de versiones `r389` a `r1181` ofrece un registro histórico de *merges* sucesivos para estudiar cómo evoluciona una métrica escalar.
- Pruebas de compatibilidad de la librería `microduck`: validar la carga y ejecución de ONNX de políticas generadas por terceros dentro del entorno de la arena.

## Benchmarks y rendimiento

La model card solo publica una métrica de rating, sin tablas de benchmarks al uso:

| Metrica | Valor |
|---|---|
| Rating por distancia (esta version, v180) | 169,724544 cm |
| Rating de `tug-rating-v179` | 169,724495 cm |
| Rating de `tug-r1181 search remix` (jrubiosainz) | 169,724543 cm |
| Ganancia declarada de la busqueda local | 0,00000 a 0,0005 cm |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- No se especifican requisitos de VRAM ni de memoria. El tamaño del repositorio figura como 0.0 GB, lo que indica que no contiene pesos sustanciales o que no se han subido; el formato declarado es ONNX.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: ejecución mediante la librería `microduck` dentro de la Microduck Arena; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Autor | Metrica de rating | Licencia | Disponibilidad |
|---|---|---|---|---|
| microduck-tug-rating-v180 | alinalabaz | 169,724544 cm | no disponible | Hugging Face (0 descargas, 0 likes) |
| microduck-tug-r1181 (search remix) | jrubiosainz | 169,724543 cm | no disponible | Hugging Face |
| microduck-tug-rating-v179 | alinalabaz | 169,724495 cm | no disponible | Hugging Face |
| microduck-tug-cup7-tug14-search-own | rumezhak | no disponible | no disponible | Hugging Face |

Las diferencias de rating entre las tres primeras entradas son de la centésima o millonésima de centímetro, por lo que la ventaja de v180 sobre v179 y sobre el remix de jrubiosainz es marginal.

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo es solo para simulación y que no sirve como controlador de un robot real.
- No se declara licencia, por lo que el uso comercial queda sin autorización expresa verificable.
- La red es idéntica a la de `tug-rating-v179`: en un combate de copa se comporta exactamente igual que esa versión, y la única diferencia reside en el arranque de los combates de rating.
- No hay información sobre sesgos, estabilidad fuera del entorno de la arena ni comportamiento ante perturbaciones.
- Las ganancias reportadas (entre 0,00000 y 0,0005 cm) están en el orden de la precisión de la propia métrica.
- El modelo acumula más de cien entradas `base_model`; la card advierte que el límite de 100 entradas de Hugging Face obliga a mantener el linaje antiguo en las cards de versiones anteriores.
- No se declara idioma ni capacidad textual alguna.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v180
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Politica base principal: https://huggingface.co/jrubiosainz/microduck-tug-r1181-5fd81097
- Remix de referencia: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Base de la cadena de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base original: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Version anterior: https://huggingface.co/alinalabaz/microduck-tug-rating-v179 (referenciada en la model card)
- Paper, blog o demo adicionales: no disponible
