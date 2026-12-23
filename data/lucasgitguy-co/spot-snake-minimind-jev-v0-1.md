# Lucasgitguy-co/spot-snake-minimind-jev-v0.1

## Resumen

Spot Snake MiniMind-JEV es un modelo de ranking de decisiones entrenado por Lucasgitguy-co para el juego Spot's Biscuit Snake, un clon del clasico Snake. No es un generador de texto: es una cabeza de ranking (ranking head) que, dado un conjunto de movimientos seguros que el propio juego ya ha filtrado, los ordena segun la preferencia de un profesor heuristico que maximiza el espacio libre disponible. Se construye sobre el modelo base `cnfeichen/minimind-jev-v0.1` y se post-entrena con el dataset `Lucasgitguy-co/spot-snake-decisions-v0.1`.

El modelo combina un encoder congelado `BAAI/bge-small-zh-v1.5` (almacenado en la carpeta `encoder/`) con una cabeza de ranking entrenada (`head.safetensors`). El repositorio ocupa aproximadamente 0,1 GB y la licencia es MIT. Su relevancia es acotada: sirve como ejemplo reproducible de post-entrenamiento de un modelo pequeno para una tarea de decision cerrada y como componente de una IA de juego, no como modelo de proposito general.

La metrica publicada es el acuerdo con el profesor (teacher agreement), no la puntuacion ni la tasa de victoria del juego, que el autor indica explicitamente que no se han medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder congelado BAAI/bge-small-zh-v1.5 mas cabeza de ranking entrenada (no es un transformer generativo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (sin GGUF; llama.cpp no tiene conversor para la cabeza de ranking personalizada) |
| Idiomas soportados | Ingles (tag `language: en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`head.safetensors` y carpeta `encoder/`) |

## Arquitectura y entrenamiento

El modelo no sigue una arquitectura de transformer generativo clasico. Reutiliza el encoder `BAAI/bge-small-zh-v1.5` en modo congelado para representar el estado de juego y los movimientos candidatos, y sobre esas representaciones entrena una cabeza de ranking que ordena los movimientos seguros que el juego expone. El modelo base declarado es `cnfeichen/minimind-jev-v0.1` (commit `fa26d3e20f`), pero la arquitectura efectiva de inferencia es la del encoder mas la cabeza.

El entrenamiento se realiza con el dataset `Lucasgitguy-co/spot-snake-decisions-v0.1`, donde un profesor heuristico etiqueta los movimientos preferidos segun el criterio de mantener el mayor espacio libre posible. Se entrenaron 5 epocas; la mejor epoca en validacion alcanzo un 57,70 % de acuerdo con el profesor frente a un 56,30 % del modelo base. El checkpoint seleccionado obtiene un 55,80 % en el conjunto de test retenido (1.708 filas) y un 56,25 % al recargar los ficheros guardados sobre un subconjunto de 32 filas. No se menciona uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Ranking de movimientos seguros en Spot's Biscuit Snake: ordena los movimientos que el juego ya marca como seguros.
- Aprendizaje por imitacion de un profesor heuristico que maximiza el espacio libre.
- Inferencia local mediante el script `scripts/serve.py`, que levanta el juego en `http://127.0.0.1:8000`.
- No es un generador de texto: el autor indica explicitamente que la cabeza es un ranker, no un generador.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades de vision, audio ni modo de pensamiento.
- Capacidad multilingue no disponible; el modelo esta etiquetado solo en ingles.

## Casos de uso

- IA de juego para Spot's Biscuit Snake: el modelo recibe el estado del tablero y la lista de movimientos seguros que el juego ya valida, y devuelve un orden de preferencia; se usa como politica de decision dentro del bucle del juego.
- Evaluacion de post-entrenamiento de modelos pequenos: sirve como caso reproducible de como adaptar un encoder congelado mas una cabeza de ranking a una tarea de decision cerrada con un dataset etiquetado por un profesor heuristico.
- Generacion de datos sinteticos de partidas: al integrarse en el servidor local (`scripts/serve.py`), permite ejecutar partidas automaticas y registrar decisiones para analizar el comportamiento de la politica.
- Comparacion de heuristicas: el acuerdo con el profesor (55,80 % en test) permite medir cuanto se acerca una politica aprendida a una heuristica simple de maximizacion de espacio libre.
- Docencia y prototipado de ranking: el modelo ilustra el flujo completo (dataset, entrenamiento de cabeza, metricas, recarga de checkpoint) con un repositorio de 0,1 GB y licencia MIT.
- Integracion en pipelines de evaluacion de agentes de juego: como componente de un entorno controlado donde las colisiones y la legalidad de movimientos siguen gestionandose por el juego, no por el modelo.

## Benchmarks y rendimiento

| Comprobacion | Acuerdo con el profesor |
|---|---|
| Modelo base, validacion | 56,30 % (1.785 filas) |
| Mejor de 5 epocas, validacion | 57,70 % (1.785 filas) |
| Checkpoint seleccionado, test retenido | 55,80 % (1.708 filas) |
| Ficheros guardados recargados, subconjunto de test | 56,25 % (32 filas) |

El autor advierte que esta metrica mide el acuerdo con el profesor heuristico y no la puntuacion, la tasa de victoria ni la velocidad del juego, que no se han medido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 0,1 GB, por lo que la huella en memoria es muy reducida y cabe en CPU.
- GPU recomendadas: no disponible; por el tamano del encoder (`bge-small-zh-v1.5`) y la cabeza de ranking, es viable en CPU y en cualquier GPU consumer.
- Cabe en GPU consumer: si, por el tamano del artefacto (0,1 GB), aunque no se publican requisitos concretos.
- Opciones de despliegue: `scripts/serve.py` incluido en el repositorio del dataset; no hay soporte GGUF ni conversor de llama.cpp para la cabeza de ranking personalizada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El modelo base declarado es `cnfeichen/minimind-jev-v0.1`, y el unico punto de comparacion publicado es el acuerdo con el profesor entre el modelo base (56,30 % en validacion) y el checkpoint entrenado (57,70 % en validacion, 55,80 % en test).

## Limitaciones y advertencias

- Solo ordena movimientos que el juego ya marca como seguros; las comprobaciones de colision deben mantenerse en el juego.
- El profesor es una heuristica, no un jugador optimo; igualarlo es el objetivo declarado y no implica un rendimiento de juego superior.
- Las puntuaciones de confianza no estan calibradas tras el entrenamiento.
- No se han medido puntuacion, tasa de victoria ni velocidad del juego.
- No es un generador de texto; no debe usarse para tareas de generacion, razonamiento o codigo.
- El encoder subyacente (`BAAI/bge-small-zh-v1.5`) es de origen chino y el modelo esta etiquetado solo en ingles; el soporte multilingue no esta documentado.
- No hay soporte GGUF ni compatibilidad con llama.cpp para la cabeza de ranking personalizada.
- Licencia MIT: permite uso comercial, pero deben conservarse los textos de `LICENSE`, `NOTICE` y `licenses/`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/spot-snake-minimind-jev-v0.1
- Dataset de decisiones: https://huggingface.co/datasets/Lucasgitguy-co/spot-snake-decisions-v0.1
- Coleccion Spot Snake models: https://huggingface.co/collections/Lucasgitguy-co/spot-snake-models-6aec255c05f37ecf15f1fe33
- Modelo base: https://huggingface.co/cnfeichen/minimind-jev-v0.1
- Repositorio del juego Spot's Biscuit Snake: https://github.com/Gitguy268/spot-snake
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Informe tecnico (referenciado en la model card): `docs/paper.md`, `docs/paper.pdf`, `docs/citation.bib` dentro del repositorio del modelo
