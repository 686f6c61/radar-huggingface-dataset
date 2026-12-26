# LynnHenry/s4-spiral-fit-PHerc0125

## Resumen

LynnHenry/s4-spiral-fit-PHerc0125 no es un modelo de lenguaje, sino un repositorio de scripts, configuraciones y comprobaciones para el ajuste espiral (*spiral fit*) del papiro PHerc0125 del Vesuvius Challenge, extraído de un escaneo de microtomografía con vóxel de 9,362 µm en el rango z 9600–13440 y sentido horario (CW). El objetivo es reconstruir la geometría de las láminas enrolladas del papiro, un paso previo imprescindible para segmentar y leer la tinta.

El repositorio compara dos variantes: S4 (ajuste `team_fit` más cruces de espira `rays_pair36` generados con el modelo de superficie de enrollado WSM v3) y Ref (`team_fit` sin cruces). Incluye un recetario (`recipe/`), figuras de secciones CT y una documentación inusualmente honesta sobre fallos metodológicos: los ajustes de referencia se ejecutaron sin las normales de "lasagna" (`dense_normals = 0.0`) y los controles de validación no permiten concluir que S4 sea superior a Ref.

El repositorio tiene 0 descargas y 0 likes, ocupa 0.0 GB según Hugging Face (no incluye pesos, datos ni dependencias como villa o `atlas_surface`), y se publica bajo licencia MIT con fecha de actualización del 25 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un modelo de IA; repositorio de scripts y configuraciones para ajuste espiral de papiros |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible (comentarios en inglés; identificadores y logs parcialmente en alemán) |
| Licencia | MIT |
| Formato de pesos | no disponible (no contiene pesos; requiere descargar `scrollprize/winding_surface_model_v3` y cargarlo con `torch.load(weights_only=True)`) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo propio: orquesta el ajuste espiral `spiral-fitting` de villa (commit 5a4388f) y la inferencia del modelo WSM v3 (`scrollprize/winding_surface_model_v3`) desde `atlas_surface`. La variante S4 incorpora cruces de espira a lo largo de rayos mediante las configuraciones `team_fit_Va.json`, `team_fit_Vb.json` y `rays_pair36.json` del proyecto windcon (`github.com/praysimanjuntak/windcon`), fusionadas en `recipe/`.

Los datos de entrada son la tomografía PHerc0125 del bucket `vesuvius-challenge-open-data` (volumen enmascarado, z 9600–13440), las normales de lasagna de `representations/predictions/lasagna` y los *tracks* del papiro. Los ajustes se ejecutaron con semillas de optimizador 1, 2 y una tercera sin referencia pareada. La documentación reconoce que los datos de entrenamiento de WSM v3 no están documentados y que las normales no estuvieron activas en los primeros ajustes pese a figurar `input_use_normals: true` en la receta, por un pool cacheado que solo cubría z 4992–9088 ("resident pool 1/34,722 bricks").

## Capacidades

- Reconstrucción geométrica de la espiral del papiro PHerc0125 en el rango z 9600–13440, sentido CW.
- Comparación controlada entre dos estrategias de ajuste (S4 con cruces de espira y Ref sin cruces).
- Generación de figuras: cuatro secciones CT (dos axiales, dos radiales) con las láminas de ambos ajustes superpuestas y los parches ATLAS en verde.
- Cálculo de métricas de calidad: área de parches ATLAS satisfechos, saltos de enrollado por 1000 pares vecinos, espaciado incorrecto entre parches vecinos y puntos de fibra AFV mal asignados.
- Controles de validación mediante desplazamiento de medio corte de los parches ATLAS y de las fibras.
- Reproducibilidad scripto a scripto con líneas de uso al inicio de cada fichero.
- No dispone de capacidades de generación de texto, razonamiento, código, visión ni tool calling.

## Casos de uso

- Reconstrucción del enrollado de papiros del Vesuvius Challenge: punto de partida para obtener una superficie 3D de las láminas de PHerc0125 sobre la que proyectar y detectar tinta.
- Investigación en segmentación de papiros: la comparación entre láminas ajustadas con S4 y Ref proporciona un banco de pruebas para evaluar la calidad local del espaciado entre capas.
- Generación de figuras para revisión experta: las secciones axiales y radiales permiten inspeccionar visualmente dónde un ajuste empaqueta demasiadas láminas en una banda estrecha (527 cambios de enrollado en Ref frente a 14 en S4 en la semilla 1, sobre 259 parches y 22,8 millones de pares vecinos).
- Validación metodológica: los scripts de control (desplazamiento de medio corte) sirven para detectar ajustes que puntúan bien por razones espurias; el propio autor documenta que el control falla en Ref.
- Reproducción de experimentos de terceros: con `VILLA_SPIRAL`, `VILLA_ATLAS` y `ATLAS_CKPT` configurados se puede ejecutar el pipeline completo sobre datos públicos del bucket de Vesuvius.
- Depuración de pipelines de normalización: el fallo documentado (`dense_normals = 0.0`) y la instrucción de borrar `lasagna_inputs/*.respool_*` sirven como guía sobre cómo comprobar la carga correcta de normales.

## Benchmarks y rendimiento

Los datos de la model card corresponden a métricas del ajuste, no a benchmarks de modelos de IA. Se reproducen a continuación.

| Métrica (semillas 1 / 2, sin normales) | S4 (`team_fit + rays_pair36`) | Ref (`team_fit` solo) |
|---|---|---|
| Área de parches ATLAS satisfechos (estricto) | 67,6 % / 65,8 % | 56,2 % / 51,9 % |
| Saltos de enrollado ATLAS por 1000 pares vecinos | 0,0006 / 0,0005 | 0,023 / 0,022 |
| Parches ATLAS vecinos con espaciado incorrecto | 41 % / 31 % | 59 % / 57 % |
| Puntos de fibra AFV en otra espira que su fibra | 10,3 % / 10,2 % | 9,9 % / 9,9 % |

| Métrica (rerun con normales, 23 dic 2026) | S4 | Ref |
|---|---|---|
| Área de parches ATLAS satisfechos | 67,3 % / 66,2 % | 53,2 % / 53,0 % |
| La misma, con parches desplazados medio corte | 44,5 % / 41,8 % | 43,4 % / 42,7 % |

Una tercera semilla de S4 alcanza 64,5 % de área satisfecha, sin ejecución Ref pareada. La model card concluye que la diferencia observada no puede considerarse una ventaja fiable de S4 porque los controles de validación (descenso mínimo de 20 puntos con el desplazamiento y valor desplazado por debajo de 30,5 %) fallan en Ref y también en el rerun con normales.

## Requisitos de hardware

- No hay pesos ni modelo propios en el repositorio; el hardware necesario lo determinan `spiral-fitting` de villa, `atlas_surface`, WSM v3 y el volumen CT completo de PHerc0125.
- VRAM estimada para inferencia: no disponible. La card menciona un pool residente de 34.722 *bricks* de normales, lo que sugiere requisitos de memoria elevados no cuantificados.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: ejecución directa de los scripts Python con `torch.load(weights_only=True)` para los pesos de WSM v3; no se documentan servidores de inferencia (vLLM, Ollama, TGI, llama.cpp).
- Latencia y throughput: no disponibles. La card indica que los parches y fibras se generan automáticamente y menciona ejecuciones de 500 pasos para ajustes casi sin entrenar, sin tiempos.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo comparable con LLM; dentro del mismo ámbito, la única comparación interna documentada es S4 frente a Ref, cuyas métricas figuran en la sección anterior.

## Limitaciones y advertencias

- Error conocido: los ajustes de la sección de resultados (S4 y Ref) se ejecutaron sin normales de lasagna, aunque la receta declara `input_use_normals: true`; el pool cacheado solo cubría z 4992–9088.
- El rerun con normales (23 de diciembre de 2026) no es fiable: ambos brazos incumplen la regla 2 del control de validación.
- El control falla en Ref (descenso de 17,0 / 12,0 puntos frente a los 20 exigidos), por lo que la ventaja de S4 en esta medida no se considera resultado fiable.
- Los datos de entrenamiento de WSM v3 no están documentados, así que no se puede descartar que haya visto las superficies usados como referencia.
- La fila de espaciado entre parches se apoya en unos 100 pares de parches; las fibras solo cubren z 9600–11986 y favorecen ligeramente a Ref.
- Las métricas son locales y no deciden el sentido de enrollado (CW según el equipo).
- Ref se ejecutó sin la carcasa exterior que villa exige para los cruces de espira; S4 la incluye con peso de pérdida cero y elimina 6.575 de 3,73 millones de *tracks* (0,2 %).
- La tinta (`ink_9um`) sobre la superficie S4 de la semilla 1 no muestra letras hasta el momento: se trata solo de geometría.
- S4 no está libre de errores de espaciado: en la sección axial z 11616 también concentra láminas en una banda estrecha.
- Dependencias no incluidas: el repositorio no contiene villa, `atlas_surface`, los pesos de WSM v3, las configuraciones de windcon ni los datos CT y de normales.
- Licencia MIT para el código del repositorio; el uso de pesos y datos de terceros queda sujeto a sus propias condiciones.

## Enlaces

- Hugging Face: https://huggingface.co/LynnHenry/s4-spiral-fit-PHerc0125
- Pesos del modelo de superficie de enrollado: `scrollprize/winding_surface_model_v3` en Hugging Face
- Configuraciones de windcon: https://github.com/praysimanjuntak/windcon (`experiments/annotation_free/configs`)
- Datos públicos CT, normales de lasagna y tracks: bucket `vesuvius-challenge-open-data`
- Repositorio villa (`spiral-fitting` en el commit 5a4388f y `atlas_surface`): URL no disponible en la información proporcionada
