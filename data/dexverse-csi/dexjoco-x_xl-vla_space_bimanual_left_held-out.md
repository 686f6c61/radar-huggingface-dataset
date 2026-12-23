# Dexverse-CSI/DexJoCo-X_XL-VLA_space_bimanual_left_held-out

## Resumen

DexJoCo-X_XL-VLA_space_bimanual_left_held-out es un espacio latente (latent space) de 32 dimensiones para la mano izquierda de politicas bimanuales de manipulacion diestra, publicado por Dexverse-CSI dentro del benchmark DexJoCo-X. No es un modelo de lenguaje generativo, sino un componente de representacion de manos (hand latent) disenado para integrarse en arquitecturas VLA (vision-language-action) aplicadas a robotica. El espacio se entrena con 18 celdas de entrenamiento y se evalua en 3 celdas held-out (no vistas durante el entrenamiento) correspondientes a tareas bimanuales concretas: `bimanual_microwave_cook:xhand`, `bimanual_photograph:allegro` y `bimanual_unlock_ipad:wuji`.

La relevancia de este artefacto radica en la evaluacion de generalizacion cross-embodiment: el espacio latente debe codificar y decodificar configuraciones de mano entre distintas morfologias (xhand, allegro, wuji) sin reentrenamiento. El error de encode-decode en las celdas de entrenamiento es bajo (media 0,38 grados, peor caso 0,78 grados), mientras que en las celdas held-out se degrada de forma significativa (hasta 11,12 grados en `bimanual_microwave_cook:xhand`), lo que convierte a este espacio en una referencia para medir la transferencia a manos y tareas no vistas.

El repo tiene un tamano de 0,0 GB, 0 descargas y 0 likes en el momento de la consulta, y la informacion publicada se limita a la model card y a los ajustes de entrenamiento en `settings.json`. No se dispone de datos sobre arquitectura interna, parametros, licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (espacio latente de mano de 32 dimensiones para politicas VLA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 0,0 GB; ajustes en `settings.json`) |

## Arquitectura y entrenamiento

La informacion disponible describe un espacio latente de 32 dimensiones (`XL-VLA hand latent (32-D)`) especifico para la mano izquierda de politicas bimanuales. El espacio se entrena sobre 18 celdas del benchmark DexJoCo-X y se evalua en 3 celdas held-out no utilizadas durante el entrenamiento. La tarea de evaluacion es encode-decode de configuraciones de mano, medida en grados de error angular.

Los resultados de error de encode-decode publicados son: media de 0,38 grados y peor caso de 0,78 grados en las celdas de entrenamiento; en las celdas held-out, 11,12 grados para `bimanual_microwave_cook:xhand`, 4,09 grados para `bimanual_photograph:allegro` y 2,54 grados para `bimanual_unlock_ipad:wuji`. No se detalla en la model card el tipo de arquitectura (transformer, MLP, autoencoder, etc.), el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO. Los ajustes de entrenamiento se remiten al archivo `settings.json` del repositorio.

## Capacidades

- Codificacion y decodificacion de configuraciones de la mano izquierda en un espacio latente de 32 dimensiones.
- Integracion en politicas bimanuales VLA: el espacio esta pensado para combinarse con el espacio de la mano derecha (`DexJoCo-X_XL-VLA_space_bimanual_right_held-out`).
- Evaluacion de generalizacion cross-embodiment sobre tres morfologias de mano distintas (xhand, allegro, wuji).
- Soporte de tareas bimanuales del benchmark DexJoCo-X (cocina de microondas, fotografia, desbloqueo de iPad, entre otras celdas de entrenamiento).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes, multilingue, thinking mode, audio ni ninguna otra capacidad fuera del ambito de representacion de manos.

## Casos de uso

- Entrenamiento de politicas bimanuales VLA: el espacio latente de 32 dimensiones se usaria como representacion compacta de la mano izquierda para reducir la dimensionalidad de la accion en el policy head, facilitando el aprendizaje con menos datos.
- Transferencia cross-embodiment: al codificar configuraciones de mano de distintas morfologias (xhand, allegro, wuji) en un espacio comun, se puede reutilizar una politica entrenada en una mano para otra sin reentrenar desde cero.
- Evaluacion de generalizacion en robotica: las celdas held-out publicadas permiten medir el error de encode-decode en tareas y manos no vistas, sirviendo como referencia para comparar espacios latentes alternativos.
- Control bimanual de manipulacion diestra: combinado con el espacio de la mano derecha, permite construir politicas que coordinen ambas manos en tareas como cocinar en microondas o desbloquear un iPad.
- Investigacion en representaciones de accion: el espacio sirve como baseline para estudiar cuantos grados de error angular se toleran antes de que la politica falle en tareas de precision.
- Integracion en pipelines de simulacion: el espacio puede emplearse en entornos simulados (DexJoCo-X) para validar politicas antes de transferirlas a hardware real.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Error encode-decode, celdas de entrenamiento (media) | 0,38 grados |
| Error encode-decode, celdas de entrenamiento (peor caso) | 0,78 grados |
| Error encode-decode, `bimanual_microwave_cook:xhand` (held-out) | 11,12 grados |
| Error encode-decode, `bimanual_photograph:allegro` (held-out) | 4,09 grados |
| Error encode-decode, `bimanual_unlock_ipad:wuji` (held-out) | 2,54 grados |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repo ocupa 0,0 GB y no se especifica el tamano del modelo).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: no disponible (no se documentan formatos de pesos ni servidores de inferencia como vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension del espacio | Celdas de entrenamiento | Error en held-out | Licencia |
|---|---|---|---|---|---|
| DexJoCo-X_XL-VLA_space_bimanual_left_held-out | Espacio latente de mano izquierda | 32-D | 18 | 2,54 a 11,12 grados | no disponible |
| DexJoCo-X_XL-VLA_space_bimanual_right_held-out | Espacio latente de mano derecha | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros espacios latentes comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- El espacio esta disenado exclusivamente para la mano izquierda de politicas bimanuales; usarlo para la mano derecha requiere el espacio correspondiente (`DexJoCo-X_XL-VLA_space_bimanual_right_held-out`).
- El error de encode-decode en celdas held-out es notablemente superior al de entrenamiento (hasta 11,12 grados en `bimanual_microwave_cook:xhand`), lo que indica una generalizacion limitada a manos y tareas no vistas.
- No se especifica la licencia, por lo que no se puede asumir uso comercial sin consultar al autor.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma porque el artefacto no es un modelo de lenguaje.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0,0 GB, lo que sugiere que los pesos o artefactos completos no estan publicados o no son accesibles en el momento de la consulta.
- No se dispone de informacion sobre la arquitectura interna ni sobre los datos de entrenamiento, lo que limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_XL-VLA_space_bimanual_left_held-out
- Espacio de la mano derecha: https://huggingface.co/Dexverse-CSI/DexJoCo-X_XL-VLA_space_bimanual_right_held-out
