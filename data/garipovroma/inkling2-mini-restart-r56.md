# garipovroma/inkling2-mini-restart-r56

## Resumen

Inkling 2 Mini restart-lens maps at every layer visit 12-47 (R56) es un artefacto de interpretabilidad publicado por el usuario garipovroma sobre el modelo base thinkingmachines/Inkling-2-Mini. No es un modelo generativo nuevo, sino un conjunto de mapas de reinicio (restart maps) por visita de capa que permiten leer la distribucion de siguiente token tras sustituir el estado oculto en la entrada de una visita concreta de una capa. El objetivo es estudiar el circuito interno de un transformer con capas repetidas (looped transformer), donde las capas 6-17 se ejecutan tres veces, dando lugar a 48 visitas numeradas de 0 a 47.

El trabajo se enmarca en el reto looped-lens-challenge y emplea el entrenador restart-lens del equipo asselism sin modificaciones. Cada mapa tiene rango 32 y se almacena en formato safetensors como tres tensores (X, Y, z) por visita y etapa de entrenamiento. El repositorio ocupa 0,2 GB y contiene mapas, bundles, readouts, resultados y logs, pero no incluye el codigo del entrenador, solo un puntero al commit correspondiente.

La relevancia es acotada: sirve a investigadores en interpretabilidad mecanicista que quieran reproducir o auditar lecturas por capa sobre Inkling 2 Mini, no a desarrolladores que busquen un modelo para produccion. La licencia es mixta porque los datos de entrenamiento de los mapas provienen de fuentes con licencias distintas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapas de reinicio de rango 32 sobre un transformer con capas repetidas (modelo base Inkling 2 Mini); no es un modelo autonomo |
| Parametros totales | no disponible (los mapas son tensores de rango 32 por visita; el modelo base no reporta cifra en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los mapas se distribuyen en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | mixta (license: other, license_name: mixed; ver LICENSE.md) |
| Formato de pesos | safetensors (mapas y bundles), .pt (readouts) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer con repeticion de capas: las capas 6 a 17 se ejecutan tres veces, lo que genera 48 visitas (0-47). Sobre esa estructura, cada mapa de reinicio aplica la transformacion `x = h / rms(h); h' = rms(h) * (x + (x @ X) @ Y + z)` con rango 32, sustituyendo el estado que entra en una visita concreta en el ultimo token. El modelo continua su ejecucion normal y la distribucion de siguiente token en esa posicion actua como lectura. La perdida de entrenamiento es el negativo del logaritmo de la probabilidad de cualquier token unico que escriba todo el intermedio.

Se documentan dos ejecuciones. La run A cubre las 30 familias originales con las mezclas base y full integradas en train.py. La run B cubre 35 familias, anadiendo htl_bridge, cc_bridge, math_two_sd, calendar y onehop_slice, con las mezclas limitadas base_ext y full_ext de weights_eff.json. Ambas cubren las visitas 12 a 47. La receta por visita es: etapa 1 con 1000 pasos a lr 2e-3 (1e-3 si la perdida supera 5 en el paso 200) y etapa 2 desde el mapa de la etapa 1 con 1500 pasos (1200 para visitas hasta 34) a lr 1e-3, con batch 16. Solo la run A recurrio al fallback de etapa 1, en la visita 47.

Los datos de entrenamiento y evaluacion estan en el dataset garipovroma/inkling2-mini-restart-families, con particiones train, val y test por familia. Tres familias (cc_bridge, wsbfull_assoc, wsbfull_user) se mantienen privadas y sus filas se excluyen de los readouts, aportando solo agregados.

## Capacidades

- Lectura por capa: permite inspeccionar la distribucion de siguiente token en cada visita de capa 12-47 sustituyendo el estado oculto.
- Comparacion con logit lens: los readouts incluyen tanto la lectura de reinicio como la de logit lens, lo que facilita contrastar ambas tecnicas.
- Votacion multi-visita: los resultados de referencia combinan las visitas 12, 24, 34, 36, 38, 39 y 40 mediante votacion.
- Analisis por familia y por grupo: los ficheros results/TABLES.md y results/metrics_*.json desglosan metricas por visita, familia y grupo.
- Verificacion de consistencia: se incluye una comprobacion de 64 items.
- Reproducibilidad: se publican curvas de entrenamiento, logs por paso y los scripts que ejecutaron el trabajo.
- No ofrece generacion de texto, codigo, vision, tool calling ni razonamiento autonomo: es un artefacto de analisis, no un modelo desplegable.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: aplicar los mapas de reinicio para localizar en que visita de capa se forma una decision concreta, comparando la lectura de reinicio con la de logit lens.
- Auditoria de transformers con capas repetidas: estudiar como evoluciona la representacion a lo largo de las tres ejecuciones de las capas 6-17, usando las visitas 12-47 como puntos de muestreo.
- Validacion de tecnicas de lectura: emplear los readouts publicados como referencia para contrastar nuevas tecnicas de lens sobre el mismo modelo base y las mismas familias.
- Reproduccion de experimentos: reentrenar los mapas con restart-lens-dec1/train.py y comparar contra las curvas y metricas publicadas en results/ y logs/.
- Analisis de familias de tareas: examinar el rendimiento por familia (incluidas las cinco anadidas en la run B) para identificar que tipos de tarea se leen mejor en cada visita.
- Docencia y divulgacion: usar los mapas y readouts como material didactico para explicar el funcionamiento interno de un transformer con repeticion de capas sin necesidad de entrenar desde cero.

## Benchmarks y rendimiento

Resultados en la particion de test con las 7 visitas de referencia (12, 24, 34, 36, 38, 39, 40) votando conjuntamente, con coincidencia exacta local:

| Run | Restart pass | Logit-lens pass |
|---|---|---|
| A | 0,923 | 0,092 |
| B | 0,932 | 0,092 |

La evaluacion local es por coincidencia exacta: un token nombra una opcion solo si coincide con ella, ignorando mayusculas y espaciado. El juez del leaderboard tambien acepta inflexiones y traducciones, por lo que estas cifras son una cota inferior de su puntuacion. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para los mapas; el repositorio completo ocupa 0,2 GB, por lo que caben en cualquier GPU consumer, pero la inferencia requiere cargar el modelo base Inkling 2 Mini, cuyos requisitos no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible para el modelo base; para manipular los mapas y readouts basta CPU o una GPU con unos pocos GB de VRAM.
- Ajuste en GPU consumer: los mapas si caben en cualquier GPU consumer; el modelo base depende de su tamano, no documentado aqui.
- Opciones de despliegue: no aplica como modelo generativo; los mapas se cargan con safetensors y los readouts con PyTorch (.pt).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Modelo base | Tipo | Cobertura | Licencia | Resultado publicado |
|---|---|---|---|---|---|
| Este repositorio (R56) | Inkling 2 Mini | Mapas de reinicio por visita | Visitas 12-47, runs A y B | Mixta | Restart 0,923 / 0,932; logit lens 0,092 |
| Logit lens (referencia interna) | Inkling 2 Mini | Lectura directa del estado | Mismas visitas | No aplica | Logit lens 0,092 |
| Restart-lens del equipo asselism | No especificado | Entrenador generico | No disponible | No disponible | No disponible |

No se dispone de otros artefactos comparables de mapas de reinicio sobre el mismo modelo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para producir texto, codigo ni respuestas; solo proporciona lecturas internas.
- Cobertura parcial: solo se entrenan y publican las visitas 12-47; las visitas 0-11 no estan cubiertas.
- Dependencia del commit exacto: los mapas se entrenaron contra la revision c9d028302cd0f035fdf8e7e91f089a4ce94d2195 de Inkling 2 Mini; otra revision puede invalidar las lecturas.
- Familias privadas: cc_bridge, wsbfull_assoc y wsbfull_user no se publican, por lo que la reproducibilidad completa no es posible para esas tres familias.
- Metricas locales vs. leaderboard: la evaluacion local por coincidencia exacta es una cota inferior; no debe compararse directamente con cifras del leaderboard que aceptan inflexiones y traducciones.
- Licencia mixta: los mapas se entrenaron con datos de varias licencias; el uso comercial exige revisar LICENSE.md y la ficha del dataset antes de cualquier explotacion.
- Sin datos de sesgo ni alucinacion propios: al no ser un modelo generativo, estas categorias no aplican directamente, pero hereda las del modelo base si se usa como herramienta de analisis sobre el.
- Sin soporte declarado de idiomas ni de contexto: no aplica al artefacto, y no se documenta para el modelo base en esta informacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/garipovroma/inkling2-mini-restart-r56
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de familias: https://huggingface.co/datasets/garipovroma/inkling2-mini-restart-families
- Repositorio del reto (puntero, commit 016d9a1d6a4cfd7094a7b52558871c2889d5f41a): asselism/inkling2-mini-looped-transformer-challenge
- Entrenador restart-lens (restart-lens-dec1/train.py): no disponible como enlace directo en la informacion proporcionada
- Licencia: LICENSE.md dentro del repositorio
