# LynnHenry/s4-spiral-fit-PHerc0125

## Resumen

LynnHenry/s4-spiral-fit-PHerc0125 no es un modelo de lenguajes en el sentido habitual, sino un repositorio de scripts, configuraciones y resultados experimentales para el ajuste espiral (*spiral fitting*) del papiro PHerc0125 dentro del Vesuvius Challenge. El objetivo es reconstruir la geometría de las capas enrolladas del papiro a partir de tomografía computarizada (TC), un paso previo necesario para poder leer la tinta y recuperar texto de los rollos carbonizados de Herculano.

El repositorio compara dos variantes de ajuste: una denominada S4, que incorpora cruces de espira (*winding crossings*) procedentes del modelo de superficie de enrollado WSM v3 a lo largo de rayos, y una variante de referencia (Ref) que solo usa *team_fit*. Los resultados se miden con métricas de área satisfecha por parches ATLAS y de saltos de enrollado entre vecinos. El autor documenta explícitamente un error en los ajustes (se ejecutaron sin las normales de *lasagna*) y que, una vez corregido, las comprobaciones de control fallan, por lo que la ventaja observada de S4 no se considera fiable.

El repositorio es relevante porque publica de forma abierta una receta reproducible, junto con sus controles negativos y sus límites, para un problema de reconstrucción geométrica de alto valor científico. El tamaño del repositorio es de 0,0 GB y no contiene pesos de modelo descargables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal propia; scripts de ajuste espiral sobre el modelo externo WSM v3 (*winding surface model v3*) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguajes) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (comentarios y docstrings en ingles; identificadores y mensajes de registro parcialmente en aleman) |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio no incluye pesos; los pesos de WSM v3 se cargan con `torch.load(weights_only=True)`) |

## Arquitectura y entrenamiento

El repositorio no entrena una red neuronal propia: contiene la receta y los controles para un ajuste espiral de PHerc0125 (escaneo 20250821151825, resolución de 9,362 µm) sobre el rango z 9600–13440, con sentido horario (CW), con y sin cruces de espira obtenidos del modelo de superficie de enrollado WSM v3 a lo largo de rayos. El ajuste se apoya en el código `spiral-fitting` de villa (commit 5a4388f) y en `atlas_surface` para la inferencia de WSM v3, cuyos pesos son `scrollprize/winding_surface_model_v3` alojados en Hugging Face.

Los datos de entrenamiento de WSM v3 no están completamente documentados: el código de entrenamiento del equipo nombra PHerc0332 como fuente y el autor no ha encontrado una entrada equivalente para PHerc0125, aunque no puede descartar que v3 haya visto alguna de estas superficies. En las configuraciones de `recipe/` figura `input_use_normals: true`, pero los ajustes de la sección de resultados se ejecutaron sin las normales de *lasagna* porque la reserva en caché solo cubría z 4992–9088 y el rango z 9600–13440 carecía de ellas (registro: "resident pool 1/34,722 bricks", `dense_normals = 0.0` en cada paso registrado). Según el autor, fue un error propio y no de los datos de villa.

## Capacidades

- Ajuste espiral de superficies de papiro a partir de volúmenes de TC, con y sin cruces de espira.
- Integración con el modelo externo de superficies de enrollado WSM v3 mediante inferencia con `atlas_surface`.
- Comparación controlada entre la variante S4 (`team_fit` + `rays_pair36`) y la variante Ref (`team_fit` solo) con semillas fijas del optimizador (1 y 2).
- Métricas de evaluación: área satisfecha por parches ATLAS (función estricta `get_patch_satisfied_areas`), saltos de enrollado cada 1000 pares vecinos, espaciado de enrollado incorrecto entre parches ATLAS contiguos y puntos de fibra AFV en una espira distinta a la de su fibra.
- Controles negativos: desplazamiento de los parches ATLAS media lámina y desplazamiento de media fibra en una lámina.
- Figuras de diagnóstico: cuatro secciones de TC (dos axiales y dos radiales por el eje del rollo) con las láminas de ambos ajustes y los parches ATLAS en verde.
- No es un modelo de lenguajes: no tiene generación de texto, razonamiento, código, visión general, *tool calling* ni modo de pensamiento.

## Casos de uso

- Reconstrucción geométrica de rollos de Herculano: los scripts generan una superficie de enrollado continua para PHerc0125 en el rango z 9600–13440, paso necesario para proyectar la tinta sobre ella y poder leer el texto.
- Reproducción de resultados científicos: la receta permite repetir los ajustes S4 y Ref con las mismas configuraciones (`team_fit_Va.json`, `team_fit_Vb.json`, `rays_pair36.json`) y comparar métricas con las publicadas.
- Auditoría de fallos de datos: el repositorio documenta el caso de reserva de normales incompleta (1 de 34.722 bricks), útil como ejemplo de diagnóstico y protocolo de verificación previa a ejecutar la receta.
- Diseño de controles negativos: los desplazamientos de media lámina y de media fibra se pueden reutilizar como prueba de sensibilidad para cualquier métrica de ajuste espiral.
- Extracción de puntos de fibra: el código procesa puntos de fibra AFV y comprueba si caen en la espira esperada, lo que permite validar la coherencia entre geometría ajustada y restos de fibras del papiro.
- Análisis de espaciado local: las figuras y la métrica de pares vecinos con |dk| > 0,5 permiten localizar zonas donde un ajuste acumula láminas en una banda demasiado estrecha (527 casos de Ref frente a 14 de S4 en 259 parches y 22,8 millones de pares vecinos, semilla 1).
- Comprobación de integridad con la cáscara externa: la variante S4 descarta pistas completamente fuera de la cáscara (6.575 de 3,73 millones, un 0,2 %) y omite en la pérdida de cruces los pares con algún punto fuera de ella.

## Benchmarks y rendimiento

Los datos adjuntos no son benchmarks de modelos de lenguajes, sino métricas internas del ajuste espiral. Se reproducen tal como aparecen.

Resultados sin normales de *lasagna* (semillas 1 / 2):

| Metrica | S4 (`team_fit` + `rays_pair36`) | Ref (`team_fit` solo) |
|---|---|---|
| Area satisfecha por parches ATLAS (estricta) | 67,6 % / 65,8 % | 56,2 % / 51,9 % |
| Saltos de enrollado ATLAS por 1000 pares vecinos | 0,0006 / 0,0005 | 0,023 / 0,022 |
| Parches ATLAS contiguos con espaciado de enrollado incorrecto | 41 % / 31 % | 59 % / 57 % |
| Puntos de fibra AFV en otra espira distinta a la de su fibra | 10,3 % / 10,2 % | 9,9 % / 9,9 % |

Una tercera semilla de S4 da un 64,5 % de área satisfecha, sin ejecución de Ref con esa misma semilla. El control falló para Ref: desplazar los parches ATLAS media lámina reduce el área solo 17,0 / 12,0 puntos (hasta 39,1 % / 39,9 %), por debajo del umbral de 20 puntos, mientras que S4 baja 23,7 / 24,4 puntos (hasta 43,9 % / 41,4 %). Por ello el autor no trata la ventaja de S4 en esta medida como un resultado fiable.

Repetición con normales activas (23 de diciembre de 2026, semillas 1 / 2):

| Metrica | S4 | Ref |
|---|---|---|
| Area satisfecha por parches ATLAS | 67,3 % / 66,2 % | 53,2 % / 53,0 % |
| Igual, con parches desplazados media lámina | 44,5 % / 41,8 % | 43,4 % / 42,7 % |

Regla 1: el desplazamiento debe bajar el área al menos 20 puntos; S4 pasa (22,8 / 24,4) y Ref falla (9,9 / 10,3). Regla 2: el valor desplazado debe estar como máximo 3 puntos por encima del 30,5 % (nivel de ajustes casi sin entrenar, 500 pasos) y al menos 10 puntos por debajo del valor sin desplazar; ambos brazos fallan. El autor concluye que la diferencia de 14,1 / 13,2 puntos no cuenta como ventaja de S4.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio no publica requisitos de memoria para la inferencia de WSM v3 ni para los ajustes espirales.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no aplica como servidor de inferencia. La ejecución requiere el código `spiral-fitting` de villa en el commit 5a4388f (`VILLA_SPIRAL`), el paquete `atlas_surface` de villa (`VILLA_ATLAS`) y los pesos `scrollprize/winding_surface_model_v3` cargados con `torch.load(weights_only=True)` (`ATLAS_CKPT`).
- Latencia y rendimiento: no disponibles. Solo se indica que los ajustes se comparan con semillas del optimizador 1 y 2 y que existen referencias de ajustes casi sin entrenar a 500 pasos.
- Datos y espacio en disco: CT del bucket `vesuvius-challenge-open-data` (volumen enmascarado de PHerc0125) y normales de *lasagna* del mismo bucket (`representations/predictions/lasagna`); el código aloja en caché los bricks de normales junto al zarr.

## Comparativa con modelos similares

| Modelo | Tipo | Uso principal | Licencia | Disponibilidad |
|---|---|---|---|---|
| LynnHenry/s4-spiral-fit-PHerc0125 | Scripts, receta y resultados (no es un modelo de pesos) | Ajuste espiral de PHerc0125 con cruces de espira WSM v3 | MIT | Hugging Face, 0 descargas y 0 me gusta en la informacion disponible |
| scrollprize/winding_surface_model_v3 | Modelo de superficies de enrollado | Inferencia de superficies de enrollado sobre TC | No disponible en la informacion proporcionada | Hugging Face |
| villa `spiral-fitting` (commit 5a4388f) | Código de ajuste espiral | Ejecuta `fit_spiral.py`, modelo y exportación | No disponible en la informacion proporcionada | Repositorio del proyecto villa |
| windcon (`team_fit_Va.json`, `team_fit_Vb.json`, `rays_pair36.json`) | Configuraciones de ajuste | Define las variantes S4 y Ref | No disponible en la informacion proporcionada | github.com/praysimanjuntak/windcon |

No hay disponibles comparativas en términos de parámetros, contexto o rendimiento de modelo, ya que el repositorio no es un modelo de pesos.

## Limitaciones y advertencias

- Error conocido: todos los ajustes de la sección de resultados, tanto S4 como Ref, se ejecutaron sin las normales de *lasagna* pese a que la receta indica `input_use_normals: true`. Al ejecutar la receta conviene borrar `lasagna_inputs/*.respool_*` una vez descargadas todas las normales y comprobar que `dense_normals` sea mayor que 0 en el registro.
- La repetición con normales activas no es fiable porque fallan los controles de las reglas 1 y 2 en ambos brazos.
- Los parches ATLAS-15k y las fibras AFV no fueron entradas del ajuste, pero se generaron automáticamente y no se revisaron a mano.
- El entrenamiento de WSM v3 no está completamente documentado: consta PHerc0332 como fuente y no hay entrada de PHerc0125, aunque no se puede descartar que v3 haya visto algunas de estas superficies.
- La fila de espaciado de enrollado se apoya en unos 100 pares de parches, una muestra pequeña; las fibras cubren solo z 9600–11986 y favorecen ligeramente a Ref.
- Las métricas son locales y no deciden el sentido del enrollado (CW según el equipo).
- La tinta (`ink_9um`) sobre la superficie S4 de la semilla 1 no muestra letras hasta la fecha: se trata solo de geometría.
- Ref no tiene cruces de espira; incluso una ventaja clara solo mostraría que los cruces junto con la cáscara externa ayudan, no que los cruces S4 sean mejores que otros.
- Ref se ejecutó sin la cáscara externa, que villa exige para los cruces de espira. En S4 la cáscara no tiene pérdida propia (peso 0).
- Restricción de licencia: el código de la carpeta es MIT, pero los pesos y códigos de terceros (WSM v3, villa, windcon) tienen sus propias licencias no indicadas en la información disponible.
- Sesgos y riesgo de alucinación: no aplican al no tratarse de un modelo generativo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/LynnHenry/s4-spiral-fit-PHerc0125
- Pesos del modelo de superficies de enrollado: https://huggingface.co/scrollprize/winding_surface_model_v3
- Configuraciones windcon: https://github.com/praysimanjuntak/windcon (ruta `experiments/annotation_free/configs`)
- Datos CT: bucket `vesuvius-challenge-open-data` (volumen enmascarado de PHerc0125)
- Normales de *lasagna*: bucket `vesuvius-challenge-open-data`, ruta `representations/predictions/lasagna`
- Código villa `spiral-fitting`: commit 5a4388f (variable de entorno `VILLA_SPIRAL`)
- Código villa `atlas_surface`: variable de entorno `VILLA_ATLAS`
- Figuras mencionadas: `figures/axial_z11616.png` y otras cuatro secciones en `figures/`
- Artículos, demostraciones o papers: no disponibles en la información proporcionada.
