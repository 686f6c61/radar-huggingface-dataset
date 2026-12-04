# garipovroma/inkling2-mini-restart-r60

## Resumen

Inkling 2 Mini restart-lens maps (run C, R60) es un conjunto de artefactos de interpretabilidad publicados por el usuario garipovroma sobre el modelo base thinkingmachines/Inkling-2-Mini (revision `c9d028302cd0f035fdf8e7e91f089a4ce94d2195`). No es un modelo de lenguaje generativo: son mapas de reinicio (restart maps) por visita de capa, entrenados con el entrenador restart-lens del equipo asselism, que permiten leer la distribucion de siguiente token en cada visita intermedia de un transformer con bucles.

El modelo base es un transformer con capas reutilizadas: las visitas se numeran de 0 a 47 y las capas 6 a 17 se ejecutan tres veces. El mapa sustituye el estado que entra en una visita de capa en el ultimo token mediante una transformacion de rango 32 (`x = h / rms(h); h_new = rms(h) * (x + (x @ X) @ Y + z)`), y la distribucion de siguiente token resultante actua como lectura (readout). Esto convierte el artefacto en una herramienta para estudiar como evoluciona la prediccion a lo largo de las visitas recurrentes.

La relevancia es acotada pero clara: se enmarca en el reto looped-lens-challenge sobre modelos con capas en bucle, un area con poco soporte de herramientas de interpretabilidad. La run C mejora marginalmente a la run B (0,997 frente a 0,993 en pass sobre el conjunto de test limpio) y supera de forma muy amplia a la lectura logit lens clasica (0,089). El repositorio ocupa 0,1 GB y no contiene codigo de entrenamiento, solo pesos de los mapas, bundles, readouts y resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapas de reinicio por visita (rank 32) sobre transformer con bucles Inkling-2-Mini; no es un modelo generativo |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | other / mixed (ver LICENSE.md y la model card del dataset) |
| Formato de pesos | safetensors |
| Modelo base | thinkingmachines/Inkling-2-Mini (revision c9d028302cd0f035fdf8e7e91f089a4ce94d2195) |
| Visitas entrenadas | 12 a 47 (36 visitas) |
| Rango de la transformacion | 32 |
| Tamano del repositorio | 0,1 GB |
| Fecha de creacion | 2026-12-02 |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo nuevo, sino un mapa por visita que actua sobre el estado oculto del ultimo token. La transformacion aplicada es `x = h / rms(h); h_new = rms(h) * (x + (x @ X) @ Y + z)`, con matrices `X{v}`, `Y{v}` y vector `z{v}` de rango 32 almacenados por visita. Tras aplicar el mapa, el modelo continua su ejecucion normal y la distribucion de siguiente token en esa posicion se usa como lectura. Las visitas se numeran de 0 a 47, con las capas 6 a 17 ejecutandose tres veces.

El entrenamiento reutiliza la receta y los pesos de muestreo de la run B (garipovroma/inkling2-mini-restart-r56, commit `a38926ab407f1f5e0340ba5fd22117bc3d2cee40`), con mezclas limitadas `base_ext` (etapa 1) y `full_ext` (etapa 2), y solo cambia el dataset: garipovroma/inkling2-mini-restart-families-r60 en el commit `cad26d9b7417d0de4dec3fafed8612fa512aa23c`. La etapa 1 usa 1000 pasos con lr 2e-3 (1e-3 si la perdida supera 5 en el paso 200); la etapa 2 parte del mapa de la etapa 1 y usa 1500 pasos (visitas hasta 34) o 1200, con lr 1e-3 y batch 16. Las familias sin ningun item limpio de entrenamiento se omiten y el resto se muestrea por peso relativo. El entrenador es el restart-lens del equipo asselism (`restart-lens-dec1/train.py`, sin cambios) a traves de sus herramientas de etapa 0.

## Capacidades

- Lectura de la distribucion de siguiente token en visitas intermedias de un transformer con bucles, sin necesidad de ejecutar la red completa hasta la capa final.
- Evaluacion de hipotesis de interpretabilidad mecanicista sobre capas reutilizadas, comparando la lectura por mapa de reinicio con logit lens.
- Votacion agregada entre visitas (12, 24, 34, 36, 38, 39 y 40) para producir una prediccion intermedia combinada.
- Analisis por visita, grupo y familia mediante los readouts almacenados (top-20 token ids y probabilidades).
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues: es un conjunto de pesos auxiliares, no un modelo de chat.
- No incluye modo thinking, vision ni audio.

## Casos de uso

- Investigacion en interpretabilidad de transformers con bucles: aplicar los mapas por visita para estudiar en que punto del calculo recurrente emerge la prediccion correcta, usando los readouts de `readouts/runC/`.
- Comparacion de metodos de lectura: contrastar restart lens con logit lens sobre el mismo modelo base, ya que el repositorio incluye ambas lecturas en los ficheros `.pt` (campos `restart_ids`, `restart_p`, `logit_ids`, `logit_p`).
- Reproduccion de experimentos: reentrenar con el entrenador de asselism usando la receta documentada (etapas 1 y 2, learning rates y pasos especificados) para validar los resultados de la run C.
- Auditoria de robustez de la lectura: analizar el desglose de fallos por visita, grupo y familia en `results/SCORES.md` para identificar visitas donde la lectura degrada.
- Desarrollo de herramientas de interpretabilidad: usar los bundles `runC-all.safetensors` y `runC-ref7.safetensors` como referencia para construir pipelines de evaluacion de mapas de reinicio en otros modelos con capas reutilizadas.
- Docencia y divulgacion: ilustrar como un estado intermedio de un transformer contiene informacion predictiva suficiente para acertar el siguiente token con alta tasa (0,997 en pass), frente a la lectura logit lens (0,089).

## Benchmarks y rendimiento

Resultados sobre el conjunto de test limpio, con votacion agregada de las visitas 12, 24, 34, 36, 38, 39 y 40. `pass`: el intermedio obtiene mas votos que cualquiera de las otras 5 opciones. `h2h0`: el intermedio gana un enfrentamiento estricto 1 contra 1 frente a cualquier token en cualquier lectura. Puntuado localmente por coincidencia exacta, es una cota inferior del juez del leaderboard.

| Run | pass | h2h0 |
|---|---|---|
| B (R56, datos originales) | 0,993 | 0,982 |
| C (datos limpios, R60) | 0,997 | 0,983 |
| logit lens | 0,089 | 0,001 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el artefacto no es un modelo de lenguaje evaluable de forma convencional.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB y los mapas son de rango 32, por lo que el peso de los artefactos es minimo, pero la ejecucion requiere cargar el modelo base Inkling-2-Mini, cuyos requisitos no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible para el modelo base; los mapas en si caben en cualquier GPU consumer con memoria suficiente para el modelo base.
- Cabe en GPU consumer: los mapas si; el modelo base depende de su tamano, no especificado.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el uso previsto es mediante scripts de evaluacion que carguen los safetensors y ejecuten el modelo base con el entrenador de asselism.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Modelo base | Tipo | Metrica principal (pass) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| garipovroma/inkling2-mini-restart-r60 (run C) | Inkling-2-Mini | Mapas de reinicio por visita, rank 32 | 0,997 | other / mixed | Hugging Face, 0 descargas |
| garipovroma/inkling2-mini-restart-r56 (run B) | Inkling-2-Mini | Mapas de reinicio por visita | 0,993 | other / mixed | Hugging Face |
| logit lens (referencia del propio repositorio) | Inkling-2-Mini | Lectura directa del logit | 0,089 | no aplica | Implementacion de referencia en el propio repo |

No se dispone de informacion sobre otros conjuntos de mapas de reinicio comparables para modelos con bucles en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts; usarlo como modelo conversacional no tiene sentido.
- Dependencia estricta de la revision del modelo base (`c9d028302cd0f035fdf8e7e91f089a4ce94d2195`) y del entrenador de asselism en un commit concreto; cambios en cualquiera de los dos invalidan los mapas.
- Los resultados (0,997 pass, 0,983 h2h0) se han puntuado localmente por coincidencia exacta y son una cota inferior del juez del leaderboard; no deben presentarse como metricas oficiales.
- Los readouts excluyen las filas de `cc_bridge`, `wsbfull_assoc` y `wsbfull_user`, lo que limita el analisis a las familias restantes.
- Licencia mixta: los mapas se entrenaron con datos bajo varias licencias; es obligatorio revisar LICENSE.md y la model card del dataset antes de cualquier uso, incluido el comercial.
- Riesgo de sobreajuste a las familias del dataset de entrenamiento; el desglose por familia en `results/SCORES.md` es la referencia para evaluar generalizacion.
- Sin informacion sobre sesgos, idiomas o alucinacion, al no tratarse de un modelo generativo.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso independiente ni validacion externa de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/garipovroma/inkling2-mini-restart-r60
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Run B (artefacto previo): https://huggingface.co/garipovroma/inkling2-mini-restart-r56
- Dataset de familias limpias R60: https://huggingface.co/datasets/garipovroma/inkling2-mini-restart-families-r60
- Repositorio del equipo asselism (puntero, sin codigo incluido): https://github.com/asselism/inkling2-mini-looped-transformer-challenge (commit `016d9a1d6a4cfd7094a7b52558871c2889d5f41a`)
- Entrenador restart-lens: `restart-lens-dec1/train.py` (referenciado en la model card, sin URL directa en la informacion disponible)
- Resultados detallados: `results/SCORES.md` dentro del repositorio de Hugging Face
