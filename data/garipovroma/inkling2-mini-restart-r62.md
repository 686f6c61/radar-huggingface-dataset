# garipovroma/inkling2-mini-restart-r62

## Resumen

Inkling 2 Mini restart-lens maps (run D, R62) es un artefacto de interpretabilidad publicado por garipovroma sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer con capas repetidas (looped transformer) en el que las capas 6 a 17 se ejecutan tres veces, dando lugar a 48 visitas de capa numeradas de 0 a 47. El paquete contiene mapas de reinicio por visita: transformaciones de rango 32 que sustituyen el estado que entra en una visita de capa concreta en el ultimo token, de modo que la distribucion de siguiente token en esa posicion actua como lectura (readout) del estado interno del modelo.

El objetivo es responder a una pregunta de interpretabilidad mecanicista: si el estado residual en una visita intermedia contiene ya la informacion suficiente para predecir la salida, y como de bien puede recuperarse mediante una sonda entrenada. La comparacion con logit lens es el eje del experimento: mientras logit lens obtiene un pass de 0,198 en el conjunto ref7, los mapas de reinicio de esta ejecucion alcanzan 0,993.

La relevancia de esta publicacion es metodologica y de evaluacion: forma parte del looped-lens-challenge y publica resultados por visita, desglose de fallos y recuentos de contaminacion, ademas de las lecturas crudas (top-20 de ids y probabilidades por item y visita) para permitir replicacion. No es un modelo generativo desplegable, sino un conjunto de pesos auxiliares y resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapas de reinicio de rango 32 sobre transformer con capas repetidas (modelo base Inkling-2-Mini, visitas 0-47) |
| Parametros totales | no disponible (el repo ocupa 0,1 GB; los mapas son matrices X, Y y vector z por visita) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible |
| Licencia | mixta (other / mixed), ver LICENSE.md |
| Formato de pesos | safetensors (mapas por visita y bundles) y .pt para las lecturas |

## Arquitectura y entrenamiento

Cada mapa de reinicio se define como `x = h / rms(h); h_new = rms(h) * (x + (x @ X) @ Y + z)`, con rango 32 y almacenado como `X{v}`, `Y{v}` y `z{v}` por visita. El mapa reemplaza el estado que entra en una visita de capa en el ultimo token; despues el modelo continua su ejecucion normal y la distribucion de siguiente token en esa posicion se usa como readout. Se entrenaron mapas para 36 visitas (12 a 47), sobre la revision `c9d028302cd0f035fdf8e7e91f089a4ce94d2195` del modelo base, con el entrenador restart-lens del equipo asselism (`restart-lens-dec1/train.py`, sin modificaciones) a traves de sus herramientas de etapa 0.

El entrenamiento sigue la receta de las ejecuciones B y C, con mezclas limitadas `base_ext` (etapa 1) y `full_ext` (etapa 2), y omite las familias sin elemento de entrenamiento, muestreando el resto por peso relativo. La etapa 1 consta de 1000 pasos con lr 2e-3 (1e-3 si la perdida supera 5 en el paso 200); la etapa 2 parte del mapa de la etapa 1 y consta de 1500 pasos (visitas hasta 34) o 1200, con lr 1e-3 y batch 16. La unica diferencia respecto a B y C es el conjunto de datos: `garipovroma/inkling2-mini-restart-families-r62` en el commit `d0f957e57ab938947817f8067361969bf615fa67`.

## Capacidades

- Lectura del estado interno del modelo base por visita de capa: estima la distribucion de siguiente token a partir del estado residual en visitas 12 a 47.
- Evaluacion de hipotesis de interpretabilidad: permite comparar el contenido informativo del estado intermedio frente a logit lens.
- Agregacion por votacion: los conjuntos ref7 (visitas 12, 24, 34, 36, 38, 39, 40) y set9 (12, 20, 24, 27, 34, 36, 43, 46, 47) combinan lecturas de varias visitas.
- Analisis de fallos por visita, grupo y familia, con recuentos de contaminacion documentados en `results/SCORES.md`.
- Suministro de lecturas crudas (top-20 de ids y probabilidades por item y visita, tanto restart como logit lens) para reanalisis.
- No soporta generacion de texto, tool calling, agentes, vision ni capacidades multilingues por si mismo: es un artefacto de analisis sobre el modelo base.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: usar los mapas para medir en que visitas de capa el estado residual contiene informacion suficiente para predecir el siguiente token, comparando con logit lens como linea base.
- Auditoria de modelos con capas repetidas: aplicar el mismo protocolo de reinicio para estudiar como se transforma la representacion en cada reejecucion de las capas 6 a 17.
- Validacion de sondas lineales frente a sondas de rango bajo: el contraste entre logit lens (pass 0,198 en ref7) y los mapas de rango 32 (pass 0,993) sirve para disenar experimentos sobre la geometria del estado residual.
- Reproduccion de experimentos: las lecturas en `readouts/run{B,C,D}/` permiten recalcular metricas sin reejecutar el modelo, util para verificar resultados de terceros.
- Analisis de contaminacion de datos: los recuentos por visita, grupo y familia en `results/SCORES.md` sirven como caso de estudio sobre como un split por valor frente a un split por item altera las conclusiones en tareas aritmeticas.
- Desarrollo de metodos de evaluacion: las metricas pass y h2h0 (victoria estricta 1 contra 1 frente a cualquier token en cualquier readout) pueden reutilizarse como criterios en retos de interpretabilidad.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test version-2, segun la model card:

| Ejecucion | ref7 pass | ref7 h2h0 | set9 pass | set9 h2h0 |
|---|---|---|---|---|
| B (R56, datos R55) | 0,986 | 0,953 | 0,984 | 0,953 |
| C (R60, datos limpios R60) | 0,990 | 0,941 | 0,990 | 0,939 |
| D (este repositorio, datos version-2) | 0,993 | 0,958 | 0,991 | 0,960 |
| logit lens | 0,198 | 0,002 | 0,315 | 0,007 |

`pass`: el intermedio obtiene mas votos que cualquiera de las otras 5 opciones. `h2h0`: el intermedio gana un enfrentamiento estricto 1 contra 1 frente a cualquier token en cualquier readout. La puntuacion se calculo localmente por coincidencia exacta, por lo que es una cota inferior del juez del leaderboard. La aritmetica esta contaminada en B y C (la mayoria de los valores de test estaban en entrenamiento); D se entreno con un split por valor.

## Requisitos de hardware

- Los mapas son ligeros (repo de 0,1 GB), pero la inferencia requiere ejecutar el modelo base Inkling-2-Mini, cuyos requisitos de VRAM no se detallan en la informacion disponible.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible para el modelo base; los mapas en si caben en cualquier GPU.
- Opciones de despliegue: no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI; el flujo previsto es el entrenador restart-lens y scripts propios sobre PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Tipo | Enfoque | Pass (ref7) | Licencia |
|---|---|---|---|---|
| Run D (este repo) | Mapas de reinicio rango 32 | Sonda entrenada por visita | 0,993 | Mixta |
| Run C (R60) | Mapas de reinicio rango 32 | Sonda entrenada por visita | 0,990 | Mixta |
| Run B (R56) | Mapas de reinicio rango 32 | Sonda entrenada por visita | 0,986 | Mixta |
| logit lens | Proyeccion directa del estado | Sin entrenamiento | 0,198 | No aplica |

No se dispone de comparacion con otros modelos de la misma categoria fuera de las ejecuciones del mismo autor y la linea base logit lens.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para producir texto, codigo ni respuestas; solo proporciona lecturas del estado interno del modelo base.
- Dependencia estricta de la revision `c9d028302cd0f035fdf8e7e91f089a4ce94d2195` de Inkling-2-Mini; cambios en el modelo base invalidan los mapas.
- Solo cubre las visitas 12 a 47; las visitas 0 a 11 no tienen mapas entrenados.
- La metrica se calculo localmente por coincidencia exacta y es una cota inferior del juez del leaderboard, por lo que la comparacion con cifras oficiales puede no ser directa.
- Contaminacion aritmetica documentada en las ejecuciones B y C; en D se corrigio con un split por valor, pero el desglose de fallos y recuentos debe consultarse antes de extraer conclusiones.
- Licencia mixta: los mapas se entrenaron con datos bajo varias licencias, lo que puede restringir el uso comercial; es necesario revisar LICENSE.md y la ficha del dataset.
- No hay informacion sobre sesgos, idiomas ni riesgos de alucinacion del modelo base en la documentacion proporcionada.
- El repositorio no incluye el codigo del entrenador; solo apunta al commit del repositorio del equipo, lo que limita la reproducibilidad completa sin acceso a ese repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/garipovroma/inkling2-mini-restart-r62
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Ejecucion B: https://huggingface.co/garipovroma/inkling2-mini-restart-r56
- Ejecucion C: https://huggingface.co/garipovroma/inkling2-mini-restart-r60
- Dataset de familias: https://huggingface.co/datasets/garipovroma/inkling2-mini-restart-families-r62
- Repositorio del reto: https://huggingface.co/asselism/inkling2-mini-looped-transformer-challenge (commit `016d9a1d6a4cfd7094a7b52558871c2889d5f41a`)
