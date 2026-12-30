# Dexverse-CSI/DexJoCo-X_OPFA_space_combined_left_held-out

## Resumen

DexJoCo-X_OPFA_space_combined_left_held-out es un repositorio de pesos de robotica publicado por Dexverse-CSI el 30 de diciembre de 2026. No se trata de un modelo de lenguaje, sino de una politica de manipulacion diestra que representa el espacio latente de la mano izquierda (espacio OPFA, 1024-D proyectado a sus 32 coordenadas principales) dentro del benchmark DexJoCo-X, disenado para entrenar una unica politica valida tanto en tareas de un solo brazo como bimanuales.

El artefacto corresponde a la mitad izquierda de una politica combinada; la mano derecha se distribuye en un repositorio hermano (DexJoCo-X_OPFA_space_combined_right_held-out). El entrenamiento cubre 18 "celdas" (configuraciones de tarea y mano o morfologia) y deja tres celdas fuera para evaluacion generalizacion cross-embodiment: bimanual_microwave_cook:xhand, bimanual_photograph:allegro y bimanual_unlock_ipad:wuji.

Su relevancia es limitada pero especifica: el repo pesa 0,1 GB, no registra descargas ni likes, y su interes se reduce a investigadores que reproduzcan el benchmark DexJoCo-X o quieran inspeccionar la representacion latente OPFA en 32 dimensiones para transferencia entre morfologias de mano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | politica de manipulacion diestra sobre espacio latente OPFA (no se detalla el backbone) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: modelo de robotica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica: modelo de robotica) |
| Licencia | no disponible |
| Formato de pesos | no disponible (tamano del repo: 0,1 GB) |

## Arquitectura y entrenamiento

La model card indica unicamente que el modelo opera en el "OPFA hand latent (1024-D) in its 32 principal coordinates", es decir, una representacion latente de la mano comprimida a 32 dimensiones principales mediante reduccion de dimensionalidad sobre un espacio de 1024 dimensiones. El modelo se especializa en la mano izquierda y forma la mitad de una politica combinada entrenada para el benchmark DexJoCo-X, que evalua una sola politica sobre tareas de brazo unico y bimanuales.

El entrenamiento emplea 18 celdas y deja fuera tres celdas de evaluacion: bimanual_microwave_cook con morfologia xhand, bimanual_photograph con allegro y bimanual_unlock_ipad con wuji. Esto configura un diseno de evaluacion cross-embodiment, verificando la generalizacion a combinaciones tarea-morfologia no vistas. Los hiperparametros estan declarados en el archivo settings.json del repositorio, pero no se reproducen en la model card. No se especifica el numero de tokens, episodios o transiciones de entrenamiento, ni si hubo fases de reinforcement learning o imitation learning supervisado. Tampoco se documentan innovaciones tecnicas mas alla de la definicion del espacio latente OPFA.

## Capacidades

- Generacion de acciones para manipulacion diestra con una mano izquierda en tareas del benchmark DexJoCo-X.
- Soporte de tareas de brazo unico y bimanuales dentro de una misma politica combinada.
- Representacion latente compacta (32 dimensiones derivadas de un espacio OPFA de 1024-D) potencialmente usable como interfaz entre morfologias.
- Evaluacion de generalizacion cross-embodiment frente a tres celdas no vistas (xhand, allegro, wuji).
- No soporta generacion de texto, razonamiento simbolico, codigo, matematicas, vision general, tool calling ni agentes.
- No se documentan capacidades multilingues, modo think, vision ni audio.

## Casos de uso

- Reproduccion del benchmark DexJoCo-X: emplear los pesos junto con el repositorio de la mano derecha para reconstruir la politica combinada y medir el rendimiento en las 18 celdas de entrenamiento y las tres de test.
- Investigacion en transferencia cross-embodiment: usar las 32 coordenadas del espacio OPFA como representacion comun para comparar morfologias xhand, allegro y wuji en las celdas held-out.
- Analisis de latentes de mano: inspeccionar las componentes principales del espacio OPFA para estudiar que rasgos de la mano izquierda capturan las primeras 32 dimensiones.
- Ablaciones de politica bimanual: entrenar variantes de la mitad derecha manteniendo fija la izquierda y medir el impacto en tareas como bimanual_photograph.
- Curriculo de manipulacion diestra: inicializar experimentos con una politica entrenada en 18 configuraciones heterogeneas para reducir el coste de preentrenamiento en entornos simulados.
- Verificacion de pipelines de evaluacion: como artefacto pequeno (0,1 GB) sirve para probar infraestructura de ejecucion de politicas y carga de settings.json antes de desplegar checkpoints mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 0,1 GB, por lo que el checkpoint cabe con holgura en cualquier GPU de consumo, aunque el coste real depende del entorno de simulacion.
- GPU recomendadas: no disponible; al tratarse de una politica de robotica de repositorio reducido, cualquier GPU con soporte para el framework de simulacion empleado seria suficiente.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano (0,1 GB), aunque no se documenta confirmacion del autor.
- Opciones de despliegue: no se documentan frameworks de servicio (no se mencionan vLLM, llama.cpp, Ollama ni TGI; no aplican a este tipo de modelo). El repo incluye settings.json para reproducir la configuracion de entrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no referencia politicas comparables fuera del propio benchmark DexJoCo-X y su repositorio hermano de la mano derecha, del que solo se conoce la URL.

| Modelo | Mano o parte | Espacio latente | Celdas de entrenamiento | Celdas held-out | Licencia |
|---|---|---|---|---|---|
| DexJoCo-X_OPFA_space_combined_left_held-out | izquierda | OPFA 1024-D, 32 coordenadas principales | 18 | 3 | no disponible |
| DexJoCo-X_OPFA_space_combined_right_held-out | derecha | no disponible en la informacion | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo cubre la mano izquierda; utilizarlo sin el repositorio de la mano derecha produce una politica incompleta.
- No hay licencia declarada en la model card ni en los metadatos: el uso comercial queda sin autorizacion expresa y debe consultarse con el autor antes de cualquier despliegue.
- No se especifica el backbone, el protocolo de entrenamiento ni los datos usados, lo que impide auditar sesgos o puntos de fallo.
- Los pesos solo se han entrenado en 18 celdas; tres configuraciones (xhand, allegro, wuji) se mantienen held-out y su comportamiento real no se reporta en la card.
- Sin descargas ni likes registrados, y con una unica actualizacion a los 11 segundos de la creacion: el artefacto puede ser provisional y no se documenta mantenimiento.
- Al ser un modelo generador de acciones en simulacion, el paso a robot real requiere calibracion, deteccion de sim-to-real gap y validacion de seguridad que no se abordan en el repositorio.
- Riesgo de alucinacion no aplica en el sentido de texto, pero si existe riesgo de acciones fisicamente invalidas fuera de la distribucion de entrenamiento.
- No se documentan limitaciones de idioma porque el artefacto no procesa lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_OPFA_space_combined_left_held-out
- Repositorio de la mano derecha: https://huggingface.co/Dexverse-CSI/DexJoCo-X_OPFA_space_combined_right_held-out
- Perfil del autor: https://huggingface.co/Dexverse-CSI
- Paper, blog, demo o codigo adicional: no disponibles en la informacion proporcionada.
