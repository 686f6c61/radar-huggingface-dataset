# garipovroma/inkling2-mini-restart-echo

## Resumen

Inkling 2 Mini restart-echo (run E) es un artefacto de interpretabilidad construido sobre el modelo base thinkingmachines/Inkling-2-Mini. No es un modelo generativo independiente, sino un conjunto de mapas de reinicio (*restart maps*) por visita de capa que sustituyen el estado que entra en una capa concreta en el ultimo token, dejando que el modelo continue su ejecucion normal para producir una distribucion de siguiente token. Lo desarrolla el usuario garipovroma en el contexto del denominado *looped-lens-challenge*, un esfuerzo por leer informacion intermedia en modelos con capas repetidas.

El modelo base Inkling-2-Mini tiene una estructura con visitas de capa numeradas 0-47, en la que las capas 6-17 se ejecutan tres veces. El run E parte del run D (garipovroma/inkling2-mini-restart-r62) y se afina durante 600 pasos por visita sobre cuatro familias de datos (alpha_v2, BRAVO, DELTA y DELTA-1), con pesos de mezcla documentados en `results/weights_echo.json`. El resultado son mapas lineales de rango bajo que permiten decodificar el estado oculto en puntos intermedios del calculo.

La relevancia es acotada pero clara: se trata de una herramienta de investigacion para interpretabilidad mecanistica, no de un modelo para produccion. El repositorio ocupa 0,2 GB y contiene mapas, bundles agregados, readouts de tokens y puntuaciones, pero no los pesos completos del modelo base. Cualquier uso requiere descargar por separado Inkling-2-Mini en la revision indicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapas lineales de reinicio sobre un transformer con capas repetidas (visitas 0-47; capas 6-17 ejecutadas tres veces) |
| Parametros totales | no disponible (el artefacto son mapas por visita, no un modelo completo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision original) |
| Idiomas soportados | no disponible |
| Licencia | Mixta (mixed), ver LICENSE.md |
| Formato de pesos | safetensors (mapas por visita y bundles agregados); readouts en .pt |

## Arquitectura y entrenamiento

Cada mapa sigue la formulacion `x = h / rms(h); h_new = rms(h) * (x + (x @ X) @ Y + z)`, almacenada como `X{v}`, `Y{v}`, `z{v}` por visita `v`. El mapa reemplaza el estado que entra en una visita de capa en el ultimo token; a continuacion el modelo base ejecuta su pasada normal y la distribucion de siguiente token en esa posicion constituye la lectura (*readout*). Se entrenan mapas para las visitas 12 a 47, es decir, 36 visitas en total.

El entrenamiento parte del run D (commit `e4db350f42d65c15e3847379b9ac94528525277e`) y aplica 600 pasos por visita con learning rate 3e-4, reducido a 1e-4 en las visitas cuyo loss en el paso 100 superaba 1,5, y batch de 16. Los datos se componen de cuatro partes: las familias version-2 del run D re-limpiadas (alpha_v2), las familias puente publicas BRAVO (dataset `garipovroma/inkling2-mini-public-bridges-bravo`), y las familias DELTA y DELTA-1 construidas a partir de fuentes publicas (dataset `garipovroma/inkling2-mini-dfamilies-echo`). Dos familias DELTA-1 (`d_held_transform`, `d_letter_ops`) se reservan exclusivamente para evaluacion, y una familia adicional basada en RiddleSense se uso solo para entrenamiento y no se distribuye. El entrenador es el *restart-lens trainer* del equipo asselism (`restart-lens-dec1/train.py`), sin modificaciones.

## Capacidades

- Lectura de estados intermedios: permite decodificar la distribucion de siguiente token a partir del estado oculto en visitas concretas (12-47) del modelo base.
- Agregacion por votacion: los bundles ref7, set9 y best9 combinan varias visitas mediante votacion para producir una prediccion mas robusta.
- Evaluacion de hipotesis de interpretabilidad: sirve para medir si la informacion intermedia es linealmente accesible y si el modelo la conserva entre visitas.
- Comparacion con logit lens: los readouts incluyen tanto el restart readout como el logit lens, lo que permite contrastar ambos metodos.
- Diagnostico de familias de tareas: las tablas por grupo y familia permiten aislar fallos por tipo de item.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues por si mismo: hereda lo que haga el modelo base, pero el artefacto no anade ninguna de esas funciones.

## Casos de uso

- Investigacion en interpretabilidad mecanistica: usar los mapas para comprobar en que visitas se forma la prediccion de siguiente token y como evoluciona la representacion, comparando restart readout frente a logit lens.
- Auditoria de modelos con capas repetidas: analizar si las capas 6-17, ejecutadas tres veces, mantienen o transforman la informacion en cada pasada.
- Validacion de tecnicas de lectura: emplear los bundles ref7, set9 y best9 como referencia para evaluar nuevos metodos de decodificacion de estados ocultos.
- Reproduccion de experimentos: reentrenar o extender los mapas con el trainer de asselism y los datasets publicados, usando los pesos de mezcla documentados.
- Estudio de robustez por familia de tareas: las tablas de fallos por familia (alpha_v2, BRAVO, DELTA, DELTA-1) permiten identificar que tipos de item se leen peor en cada visita.
- Docencia y divulgacion: ilustrar con datos concretos como funciona un *lens* sobre un transformer con capas repetidas, usando los readouts y las puntuaciones publicadas.

## Benchmarks y rendimiento

Resultados publicados en la model card (val y test agrupados; test entre parentesis). `pass` indica que el intermedio obtiene mas votos que cualquiera de las 5 opciones; `h2h0` indica que gana un enfrentamiento estricto 1 contra 1 frente a cualquier token en cualquier readout. La puntuacion se calculo localmente por coincidencia exacta, lo que constituye una cota inferior respecto al juez del leaderboard.

| Run | Conjunto | Overall pass | Overall h2h0 | D-like + d-public pass | Public-bridges pass | Diagnostic pass |
|---|---|---|---|---|---|---|
| D | ref7 | 0,982 (0,981) | 0,852 (0,847) | 0,989 (0,990) | 0,920 (0,906) | 0,828 (0,800) |
| D | set9 | 0,982 (0,981) | 0,856 (0,853) | 0,991 (0,991) | 0,916 (0,900) | 0,759 (0,700) |
| D | best9 | 0,982 (0,981) | 0,843 (0,840) | 0,990 (0,990) | 0,922 (0,909) | 0,724 (0,650) |
| E | ref7 | 0,991 (0,992) | 0,908 (0,906) | 0,995 (0,995) | 0,962 (0,959) | 0,862 (0,800) |
| E | set9 | 0,991 (0,991) | 0,911 (0,910) | 0,996 (0,996) | 0,956 (0,953) | 0,897 (0,850) |
| E | best9 | 0,991 (0,991) | 0,906 (0,904) | 0,996 (0,996) | 0,956 (0,953) | 0,931 (0,900) |

Conjuntos de visitas: ref7 = 12, 24, 34, 36, 38, 39, 40; set9 = 12, 20, 24, 27, 34, 36, 43, 46, 47; best9 = 20, 24, 27, 34, 36, 41, 43, 46, 47. La lectura recomendada es run E con best9 (`bundles/runE-best9.safetensors`). El desglose por visita, grupo y familia esta en `results/SCORES.md`.

## Requisitos de hardware

- El artefacto en si ocupa 0,2 GB, por lo que cabe en cualquier disco y en memoria de sistema convencional.
- Para ejecutar los mapas es necesario cargar el modelo base thinkingmachines/Inkling-2-Mini en la revision `c9d028302cd0f035fdf8e7e91f089a4ce94d2195`; los requisitos de VRAM dependen de ese modelo, no del artefacto, y no estan disponibles en la informacion proporcionada.
- GPU recomendadas: no disponibles para el modelo base; para el artefacto, cualquier GPU con memoria suficiente para el modelo base.
- No se dispone de datos de latencia ni throughput.
- Opciones de despliegue: el artefacto se usa con el trainer y el codigo de lectura documentados en `code/` y `results/`; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Los readouts en `.pt` requieren PyTorch para su inspeccion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| garipovroma/inkling2-mini-restart-echo (run E) | Mapas de reinicio sobre Inkling-2-Mini | no disponible (mapas por visita) | no disponible | Mixta | Hugging Face, 0 descargas |
| garipovroma/inkling2-mini-restart-r62 (run D) | Mapas de reinicio, version previa | no disponible | no disponible | no disponible | Hugging Face |
| garipovroma/inkling2-mini-restart-r56 (run B) | Mapas de reinicio, version previa | no disponible | no disponible | no disponible | Hugging Face |
| thinkingmachines/Inkling-2-Mini | Modelo base generativo | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los runs B y D mas alla de los publicados en esta model card, ni de modelos comparables de otros autores en la misma categoria.

## Limitaciones y advertencias

- No es un modelo generativo: sin el modelo base cargado, los mapas no producen ninguna salida util.
- Las puntuaciones se calcularon por coincidencia exacta local, que es una cota inferior del juez del leaderboard; no deben compararse directamente con metricas de otros benchmarks.
- El conjunto de evaluacion incluye familias construidas por el propio autor, con riesgo de sesgo de seleccion; dos familias DELTA-1 son de evaluacion exclusiva, pero el resto participo en entrenamiento.
- Una familia basada en RiddleSense se uso solo para entrenamiento y no se distribuye, lo que limita la reproducibilidad completa.
- La licencia es mixta y remite a LICENSE.md; no se detallan en la informacion disponible las restricciones para uso comercial.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni comportamiento multilingue del modelo base en esta ficha.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.
- El codigo del trainer de asselism no se incluye en el repositorio; solo se referencia.
- El modelo base esta fijado a una revision concreta; usar otra revision invalida los mapas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/garipovroma/inkling2-mini-restart-echo
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Run D (version previa): https://huggingface.co/garipovroma/inkling2-mini-restart-r62
- Run B (version previa): https://huggingface.co/garipovroma/inkling2-mini-restart-r56
- Dataset de puentes publicos BRAVO: https://huggingface.co/datasets/garipovroma/inkling2-mini-public-bridges-bravo
- Dataset de familias DELTA y DELTA-1: https://huggingface.co/datasets/garipovroma/inkling2-mini-dfamilies-echo
