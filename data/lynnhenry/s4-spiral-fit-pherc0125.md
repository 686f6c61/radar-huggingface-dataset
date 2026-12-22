# LynnHenry/s4-spiral-fit-PHerc0125

## Resumen

Repositorio de scripts y configuraciones para el ajuste espiral (*spiral fit*) del papiro PHerc0125 del Vesuvius Challenge, a partir del escaneo 20250821151825 con resolución de 9,362 µm y sobre la banda z 9600–13440 en sentido horario. El repositorio compara dos variantes del ajuste: una denominada S4, que incorpora cruces de espiras (*winding crossings*) generados con el modelo de superficie de enrollado WSM-v3 a lo largo de rayos, y una referencia (Ref) que usa solo el ajuste base (`team_fit`).

No es un modelo de lenguaje ni una red neuronal publicada como pesos: el tamaño del repositorio es de 0,0 GB y contiene recetas, scripts y figuras. Su relevancia radica en que documenta de forma explícita un error conocido (los ajustes se ejecutaron sin las normales de *lasagna*, pese a que la configuración indicaba `input_use_normals: true`) y en que el control negativo falla para la variante Ref, por lo que los autores no consideran fiable la ventaja observada de S4.

La licencia es MIT y el código está comentado en inglés, con identificadores y mensajes de registro parcialmente en alemán.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal publicado; receta de ajuste espiral sobre WSM-v3 y villa `spiral-fitting`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio no contiene pesos; tamaño 0,0 GB) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de red propia. Describe un flujo de procesamiento en seis pasos sobre datos del Vesuvius Challenge: generación de rayos sobre una rejilla 3D (15 vóxeles de ajuste, solo dentro de la máscara del escaneo y a 59 vóxeles o más del ombligo, con dirección igual a la normal de *lasagna* hacia fuera, 384 muestras y paso de 1 vóxel L0); inferencia de WSM-v3 a lo largo de los rayos en cubos de 192³ para obtener banda y fase por muestra; extracción de cruces como máximos locales de banda con umbral ≥ 0,7, dividiendo el rayo cuando la fase entre dos cruces no es monótona o se desvía más de 0,15 de la lineal, y redondeando la diferencia de fase como paso de espira; fusión de las partes en un almacén `winding_inference` en el marco L0; construcción de la cáscara exterior desde la máscara del escaneo; y ajuste con `fit_spiral.py` en dos fases (10 000 pasos con `overrides_S4_Va.json` y 25 000 pasos adicionales con `overrides_S4_Vb.json`, reanudando desde el punto de control de la primera fase).

El detalle técnico más relevante es el error conocido: todos los ajustes (S4 y Ref) se ejecutaron sin las normales de *lasagna* porque la reserva en caché junto al zarr procedía de una prueba anterior y solo cubría z 4992–9088, de modo que la banda de ajuste z 9600–13440 no tenía ninguna (registro: "resident pool 1/34,722 bricks", `dense_normals = 0.0` en cada paso registrado). Ambos brazos comparten el error, por lo que la comparación es homogénea, pero solo válida para un ajuste sin normales. No se sabe si S4 seguiría aportando ventaja con normales; está prevista una repetición de ambos brazos.

## Capacidades

- Ajuste espiral de volúmenes de tomografía computarizada de papiros carbonizados del Vesuvius Challenge.
- Inferencia de superficies de enrollado mediante WSM-v3 (`scrollprize/winding_surface_model_v3`) a lo largo de rayos.
- Extracción y filtrado de cruces de espiras con criterios de banda y monotonicidad de fase.
- Fusión de resultados parciales en un almacén `winding_inference` en el marco L0.
- Evaluación mediante métricas de área de parches ATLAS satisfecha, saltos de enrollado por cada 1000 pares vecinos, espaciado incorrecto entre parches vecinos y puntos de fibra AFV.
- Control negativo por desplazamiento de medio pliego de los parches ATLAS.
- No dispone de generación de texto, razonamiento, código, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Reconstrucción geométrica de papiros del Vesuvius Challenge: el flujo permite obtener una superficie de enrollado para PHerc0125 en la banda z 9600–13440 y comparar variantes de ajuste con métricas objetivas.
- Investigación reproducible sobre cruces de espiras: los scripts y las configuraciones fusionadas en `recipe/` permiten repetir el experimento S4 frente a Ref con semillas de optimizador 1 y 2 y contrastar los resultados publicados.
- Auditoría de calidad de ajustes espirales: las métricas de saltos de enrollado (0,0006/0,0005 en S4 frente a 0,023/0,022 en Ref por cada 1000 pares vecinos) sirven para detectar empaquetamientos incorrectos de hojas.
- Validación de modelos de superficie: el repositorio documenta cómo ejecutar WSM-v3 sin cambios sobre rayos generados con normales de *lasagna*, útil para equipos que integren ese modelo en sus propios flujos.
- Diagnóstico de errores de configuración en pipelines de datos: el caso de las normales ausentes (`dense_normals = 0.0`) sirve como ejemplo de comprobación obligatoria antes de lanzar ajustes, incluida la eliminación de `lasagna_inputs/*.respool_*` tras descargar todas las normales.
- Repetición controlada del experimento con normales: el repositorio deja preparada la receta para relanzar ambos brazos y determinar si S4 aporta ventaja cuando las normales están activas.
- Análisis de secciones de TC: las figuras en `figures/` (dos axiales y dos radiales por el eje del rollo) permiten inspeccionar visualmente los cambios de enrollado dentro de un parche ATLAS.

## Benchmarks y rendimiento

| Metrica | S4 (team_fit + rays_pair36) | Ref (team_fit only) |
|---|---|---|
| Area de parches ATLAS satisfecha (estricto) | 67,6 % / 65,8 % | 56,2 % / 51,9 % |
| Saltos de enrollado ATLAS por 1000 pares vecinos | 0,0006 / 0,0005 | 0,023 / 0,022 |
| Parches ATLAS vecinos con espaciado de enrollado incorrecto | 41 % / 31 % | 59 % / 57 % |
| Puntos de fibra AFV en una espira distinta a la de su fibra | 10,3 % / 10,2 % | 9,9 % / 9,9 % |

Los valores corresponden a las semillas de optimizador 1 y 2, sin normales de *lasagna*. Una tercera semilla de S4 da 64,5 % de área satisfecha, pero no tiene ejecución Ref con la misma semilla y queda fuera de la tabla.

Control negativo: desplazar los parches ATLAS medio pliego debería reducir el área satisfecha al menos 20 puntos. S4 lo cumple (cae 23,7 y 24,4 puntos, hasta 43,9 % y 41,4 %); Ref no lo cumple (cae solo 17,0 y 12,0 puntos, hasta 39,1 % y 39,9 %). Por ello los autores no tratan la ventaja de S4 en esta medida como un resultado fiable.

En la semilla 1, sobre los 259 parches (22,8 millones de pares vecinos), el cambio de enrollado dentro de un parche ATLAS (regla |dk| > 0,5) ocurre 527 veces en Ref (en 14 parches) y 14 veces en S4 (en 3 parches).

## Requisitos de hardware

- No se especifican requisitos de VRAM en la información disponible.
- La inferencia de WSM-v3 a lo largo de los rayos (`v3_0125.py plan` / `v3_0125.py lauf`) requiere GPU según la model card.
- No se indican GPU concretas recomendadas (A100, H100, RTX 4090 u otras).
- No se indica si el flujo cabe en GPU de consumo.
- Opciones de despliegue: ejecución directa de los scripts del repositorio con dependencias externas (villa `spiral-fitting` en el commit 5a4388f, villa `atlas_surface`, pesos WSM-v3 cargados con `torch.load(weights_only=True)` y configuraciones de windcon). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- No se proporcionan datos de latencia ni de throughput.

## Comparativa con modelos similares

| Aspecto | S4 (este repositorio) | Ref (team_fit only) | WSM-v3 |
|---|---|---|---|
| Tipo | Receta de ajuste espiral con cruces de enrollado | Receta de ajuste espiral base | Modelo de superficie de enrollado |
| Parametros | no disponible | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Area ATLAS satisfecha (semillas 1/2) | 67,6 % / 65,8 % | 56,2 % / 51,9 % | no aplica (entrada del flujo) |
| Licencia | MIT | MIT (villa `spiral-fitting`) | no disponible en la información |
| Disponibilidad | Repositorio en Hugging Face, 0 descargas, 0 likes | Código en villa, commit 5a4388f | Pesos `scrollprize/winding_surface_model_v3` en Hugging Face |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Todos los ajustes publicados se ejecutaron sin las normales de *lasagna*, pese a que la configuración indicaba `input_use_normals: true`; la comparación solo es válida para un ajuste sin normales.
- Se desconoce si S4 seguiría aportando ventaja con normales activas; S4 podría simplemente haber sustituido a las normales.
- El control negativo falla en Ref (caída de 17,0 y 12,0 puntos frente al mínimo exigido de 20), por lo que la ventaja de S4 en área satisfecha no se considera fiable.
- Los parches ATLAS-15k y las fibras AFV no fueron entradas del ajuste, pero se generaron automáticamente y no se revisaron a mano; además, los datos de entrenamiento de WSM-v3 no están documentados, por lo que no se puede descartar que haya visto algunas de esas superficies.
- La fila de espaciado de enrollado se basa en unos 100 pares de parches; las fibras cubren solo z 9600–11986 y favorecen ligeramente a Ref.
- Las medidas son locales y no determinan el sentido de enrollado (horario según el equipo).
- La tinta (`ink_9um`) sobre la superficie S4 de la semilla 1 no muestra letras hasta ahora: el resultado es solo geométrico.
- S4 también presenta errores locales de espaciado: en la sección axial z 11616 agrupa hojas en una banda estrecha.
- El repositorio no incluye los componentes necesarios para ejecutar la receta (villa `spiral-fitting`, villa `atlas_surface`, pesos WSM-v3, configuraciones de windcon y datos públicos), que deben obtenerse por separado.
- Licencia MIT para el código; no se indica licencia para los pesos de WSM-v3 ni para los datos del Vesuvius Challenge.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LynnHenry/s4-spiral-fit-PHerc0125
- Pesos de WSM-v3: https://huggingface.co/scrollprize/winding_surface_model_v3
- Configuraciones de windcon: https://github.com/praysimanjuntak/windcon (`experiments/annotation_free/configs`)
- Datos de TC y normales de *lasagna*: bucket `vesuvius-challenge-open-data` (PHerc0125 masked volume; `representations/predictions/lasagna`)
- Tracks y superficies: https://dl.ash2txt.org (spiral_datasets, ATLAS-15k)
- villa `spiral-fitting`: commit 5a4388f (código no enlazado en la información disponible)
