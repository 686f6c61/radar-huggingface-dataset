# AdityaKhowal/Polytopia-Qwen2.5-0.5B-MLX

## Resumen

Polytopia-Qwen2.5-0.5B-MLX es un conjunto de dos adaptadores LoRA independientes sobre el modelo base Qwen2.5-0.5B-Instruct en cuantizacion de 4 bits, publicados por AdityaKhowal para ejecutarse con MLX-LM en Apple Silicon. El objetivo no es jugar a Polytopia de forma autonoma, sino resolver dos tareas concretas de analisis de partidas: predecir el ganador eventual a partir de un resumen del turno 12 y seleccionar el movimiento final de mayor puntuacion esperada entre cuatro candidatos.

Los adaptadores se entrenaron en un Apple M1 Max con 32 GB de memoria, con rango 8 sobre las proyecciones query y value de las cuatro ultimas capas, lo que supone 90.112 parametros entrenables por adaptador. El primero usa ajuste supervisado (SFT) sobre 320 ejemplos archivados y el segundo usa aprendizaje por refuerzo offline con informacion completa sobre 951 mapas de entrenamiento. Ambos parten de la misma revision 4-bit del modelo base y se cargan por separado.

Su relevancia es metodologica: muestra un flujo reproducible de ajuste de un modelo de 0,5B con LoRA en hardware de consumo Apple, con tiempos de entrenamiento de 17,65 s y 63,63 s respectivamente, y con mejoras medibles en tareas acotadas. No es un modelo generalista ni un agente de juego completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptadores LoRA (rango 8, proyecciones query y value de las 4 ultimas capas) |
| Parametros totales | 0,5B en el modelo base; 90.112 parametros entrenables por adaptador LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | 4 bits (base mlx-community/Qwen2.5-0.5B-Instruct-4bit) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | MLX (adaptadores LoRA para mlx-lm; no se distribuyen los pesos base) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parametros, cargado en su revision cuantizada a 4 bits de mlx-community. Sobre el se aplican dos adaptadores LoRA independientes de rango 8 limitados a las proyecciones query y value de las cuatro ultimas capas, con 90.112 parametros entrenables cada uno. La inferencia se realiza con mlx-lm 0.32.2 en Python 3.12 sobre Apple Silicon, sin plantilla de chat: se usan prompts en bruto y se puntuan unicamente los tokens de respuesta listados.

El adaptador de prediccion de resultado (directorio raiz) se entreno con SFT de vocabulario completo sobre 320 ejemplos archivados, 96 de validacion y 434 de test con semillas de mapa y cadenas de resumen distintas. Se ejecutaron 8 epocas con lotes de 32; el mejor checkpoint de validacion fue la epoca 4, paso 40. El adaptador de seleccion de movimiento (subdirectorio menu-rl) uso aprendizaje por refuerzo offline con informacion completa: Polytopia ForkRL proporciono cuatro puntuaciones terminales por posicion elegible en modo Perfection, y el objetivo maximiza el retorno esperado entre las cuatro acciones candidatas. No se uso PPO ni adaptador SFT previo. El reparto fue de 951 mapas de entrenamiento, 128 de validacion y 507 de test (5 de 512 inicios de test no eran elegibles); la mejor puntuacion media de validacion selecciono la epoca 7 de 10, paso 210.

## Capacidades

- Prediccion binaria de resultado de partida (ganador eventual) a partir de un resumen textual del turno 12 con caracteristicas como numero de ciudades, ingresos, unidades y enemigos.
- Seleccion de accion entre cuatro candidatas en el turno final, maximizando la puntuacion esperada.
- Clasificacion restringida a un conjunto cerrado de tokens de respuesta (por ejemplo, " Yes"/" No" o las letras A, B, C, D), puntuando logits sobre esos tokens.
- Entrenamiento e inferencia ligeros en Apple Silicon con MLX-LM y adaptadores LoRA.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible; el modelo no esta disenado para ello.
- Capacidades multilingues: limitadas al ingles segun la metadata del repositorio.

## Casos de uso

- Analisis post-partida de Polytopia: dado un resumen textual del turno 12, el adaptador de prediccion estima la probabilidad de victoria del jugador, util para detectar posiciones ya perdidas o ganadas en revisiones de partidas.
- Evaluacion de politicas de juego: el adaptador menu-rl permite puntuar cuatro acciones finales candidatas y comparar la eleccion del modelo con heuristicas o tablas de valor, como ejercicio de analisis de decisiones.
- Investigacion sobre RL offline con informacion completa: el repositorio documenta un pipeline reproducible (ForkRL + MLX Tinkr) para entrenar preferencias sobre retornos medidos sin PPO, aplicable a otros dominios con puntuaciones terminales.
- Prototipado de ajuste fino en Apple Silicon: sirve como plantilla para entrenar adaptadores LoRA de rango 8 sobre un modelo de 0,5B en 4 bits en un M1 Max, con tiempos de decenas de segundos por ejecucion.
- Docencia y experimentacion en evaluacion de modelos: los resultados incluyen intervalos bootstrap y comparaciones con predictores triviales (siempre-gana, siempre-pierde), utiles como caso practico de validacion estadistica.
- Integracion en herramientas de analisis de partidas: el codigo de inferencia descarga los modelos y no requiere instalacion del juego, por lo que puede incrustarse en scripts de analisis de archivos de partida exportados.

## Benchmarks y rendimiento

| Tarea | Modelo base | Adaptado | Tamano de evaluacion |
|---|---:|---:|---:|
| Prediccion de ganador desde resumen del turno 12 (SFT) | 246/434 (56,7%) | 297/434 (68,4%) | 434 ejemplos |
| Seleccion de movimiento final de mayor puntuacion (RL) | 157/507 (31,0%) | 380/507 (75,0%) | 507 menus |
| Seleccion con optimo unico (RL) | 106/420 | 300/420 | 420 menus |

Notas de los resultados publicados: el intervalo bootstrap pareado al 95% para la mejora en prediccion de ganador fue de +7,6 a +15,9 puntos porcentuales. En un archivo separado de jugadores anteriores, el adaptador de prediccion obtuvo 234/339 (69,0%), por debajo de un predictor siempre-pierde con 85,0%. En seleccion de movimiento, una regla de investigacion puntuo 392/507 y una tabla de consulta accion-valor 480/507, ambas por encima del adaptador. Solo 10 menus podian cambiar el ganador. El autor advierte que estas cifras son de prediccion y seleccion de accion, no tasas de victoria en partida completa.

## Requisitos de hardware

- VRAM/memoria unificada: el modelo base de 0,5B en 4 bits ocupa del orden de unos cientos de MB; los adaptadores son de 90.112 parametros cada uno y anaden un coste despreciable.
- GPU recomendadas: Apple Silicon; el entrenamiento y la evaluacion se realizaron en un Apple M1 Max con 32 GB de memoria unificada.
- GPU de consumo: cabe con holgura en cualquier Mac con Apple Silicon; no se documenta soporte para CUDA en esta publicacion (formato MLX).
- Opciones de despliegue: mlx-lm 0.32.2 con Python 3.12 y huggingface_hub; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Los tiempos publicados son de entrenamiento (17,65 s para SFT y 63,63 s para RL, incluyendo carga, exportacion y evaluacion en el primer caso), no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Polytopia-Qwen2.5-0.5B-MLX | 0,5B + LoRA (90.112 por adaptador) | no disponible | Adaptadores LoRA para tareas de Polytopia en MLX | no disponible | Hugging Face, solo adaptadores |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | no disponible en la informacion proporcionada | Modelo instructivo generalista | no disponible en la informacion proporcionada | Hugging Face (mlx-community, 4 bits) |
| Regla de investigacion (baseline) | no aplica | no aplica | Heuristica sobre menus de Polytopia | no disponible | Descrita en la model card |
| Tabla accion-valor (baseline) | no aplica | no aplica | Consulta tabular | no disponible | Descrita en la model card |

No se dispone de datos de benchmarks de otros modelos de 0,5B en la informacion proporcionada para una comparativa mas amplia.

## Limitaciones y advertencias

- Las metricas publicadas son de prediccion de ganador y seleccion de accion, no tasas de victoria en partida completa; los adaptadores no juegan de forma autonoma.
- Los conjuntos de test historicos ya se habian visto en experimentos previos, segun el autor.
- En un archivo separado de jugadores anteriores, el adaptador de prediccion quedo por debajo de un predictor trivial siempre-pierde (69,0% frente a 85,0%).
- En seleccion de movimiento, heuristicas simples (regla de investigacion y tabla accion-valor) superan al adaptador.
- El modelo solo entiende ingles y espera prompts en bruto sin plantilla de chat; los espacios en los tokens de respuesta son significativos.
- Los resultados cuantizados pueden variar segun la forma del lote o el runtime; la evaluacion original uso lotes de hasta 32 prompts.
- La licencia no esta disponible en la informacion proporcionada, por lo que no puede confirmarse el uso comercial.
- Solo se distribuyen los adaptadores, la configuracion, la model card y metricas agregadas; los pesos base, registros de entrenamiento, simulador y estado del optimizador son independientes.
- Es un experimento independiente no afiliado al desarrollador del juego.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser un modelo de 0,5B con tareas muy restringidas, no debe usarse fuera de su dominio de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AdityaKhowal/Polytopia-Qwen2.5-0.5B-MLX
- Modelo base (revision 4 bits): https://huggingface.co/mlx-community/Qwen2.5-0.5B-Instruct-4bit/tree/a5339a4131f135d0fdc6a5c8b5bbed2753bbe0f3
- MLX Tinkr: https://github.com/AdityaKhowalGithub/mlx-tinkr
- Polytopia ForkRL: https://github.com/AdityaKhowalGithub/polytopia-forkrl
