# Dexverse-CSI/DexJoCo-X_XL-VLA_space_bimanual_right_held-out

## Resumen

DexJoCo-X_XL-VLA_space_bimanual_right_held-out es un espacio latente (latent space) de 32 dimensiones asociado a la mano derecha de politicas bimanuales, desarrollado por Dexverse-CSI en el marco del benchmark DexJoCo-X de manipulacion diestra. No es un modelo de lenguaje ni un VLA completo, sino un espacio latente entrenado sobre 18 celdas de entrenamiento que codifica y decodifica configuraciones de mano derecha para politicas bimanuales con transferencia entre morfologias (cross-embodiment).

El espacio se evalua mediante el error de codificacion-decodificacion: 0,31 grados de media y 0,62 grados en el peor caso sobre las celdas de entrenamiento, y entre 0,93 y 3,19 grados en tres celdas retenidas (bimanual_microwave_cook:xhand, bimanual_photograph:allegro y bimanual_unlock_ipad:wuji). Su relevancia radica en que permite reutilizar politicas entre manos y morfologias distintas sin reentrenar desde cero, un problema central en robotica de manipulacion diestra.

El repositorio aparece vacio (0,0 GB) y sin descargas ni likes en el momento de la consulta, por lo que la informacion disponible se limita a la model card. Debe usarse exclusivamente para la mano derecha; la mano izquierda corresponde a un espacio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | espacio latente de 32 dimensiones (XL-VLA hand latent); arquitectura del codificador/decodificador no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible (tamano del repo: 0,0 GB) |

## Arquitectura y entrenamiento

La model card describe un espacio latente de 32 dimensiones ("XL-VLA hand latent") para la mano derecha de politicas bimanuales. Se entrenó sobre 18 celdas del benchmark DexJoCo-X, con tres celdas retenidas fuera del entrenamiento: bimanual_microwave_cook:xhand, bimanual_photograph:allegro y bimanual_unlock_ipad:wuji. No se especifica el tipo de red (transformer, MLP, VAE o similar) ni el numero de parametros.

La metrica reportada es el error de codificacion-decodificacion en grados: media de 0,31 grados y peor caso de 0,62 grados en las celdas de entrenamiento; 3,19 grados (microwave_cook:xhand), 1,32 grados (photograph:allegro) y 0,93 grados (unlock_ipad:wuji) en las celdas retenidas. Los ajustes de entrenamiento se encuentran en `settings.json`. No se detallan datos de RLHF, DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Codificacion y decodificacion de configuraciones de la mano derecha en un espacio latente de 32 dimensiones.
- Transferencia entre morfologias (cross-embodiment): el espacio se comparte entre manos de distinta morfologia (xhand, allegro, wuji) en tareas bimanuales.
- Soporte para politicas bimanuales, emparejado con el espacio de la mano izquierda.
- Evaluacion de generalizacion mediante celdas retenidas.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Entrenamiento de politicas bimanuales de manipulacion diestra: usar el espacio como representacion de la mano derecha para reducir la dimensionalidad de la accion y facilitar el aprendizaje de politicas.
- Transferencia entre manos: aplicar una politica entrenada con una morfologia (por ejemplo, allegro) a otra (xhand o wuji) mediante el espacio latente compartido, con errores de 0,93 a 3,19 grados en las celdas retenidas.
- Evaluacion de generalizacion cross-embodiment: utilizar las tres celdas retenidas como test para medir la degradacion del espacio ante morfologias no vistas.
- Investigacion en representaciones latentes de accion: comparar el espacio de 32 dimensiones con alternativas de mayor o menor dimensionalidad en tareas de manipulacion.
- Integracion en pipelines de robotica: combinar este espacio con el de la mano izquierda para construir politicas bimanuales completas en tareas como microondas, fotografia o desbloqueo de tablet.
- Analisis de fidelidad de reconstruccion: usar la metrica de error en grados para decidir si el espacio es adecuado para control de precision en una tarea concreta.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Error encode-decode, celdas de entrenamiento (media) | 0,31 grados |
| Error encode-decode, celdas de entrenamiento (peor caso) | 0,62 grados |
| Error encode-decode, bimanual_microwave_cook:xhand (retenida) | 3,19 grados |
| Error encode-decode, bimanual_photograph:allegro (retenida) | 1,32 grados |
| Error encode-decode, bimanual_unlock_ipad:wuji (retenida) | 0,93 grados |

No se han publicado resultados de benchmarks adicionales (tasa de exito de tareas, MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 0,0 GB y no se especifica el tamano del codificador/decodificador).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension latente | Licencia | Disponibilidad |
|---|---|---|---|---|
| DexJoCo-X_XL-VLA_space_bimanual_right_held-out | espacio latente mano derecha | 32-D | no disponible | Hugging Face |
| DexJoCo-X_XL-VLA_space_bimanual_left_held-out | espacio latente mano izquierda | no disponible | no disponible | Hugging Face |

No se dispone de informacion sobre otros espacios latentes o modelos VLA comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Uso restringido a la mano derecha; para la mano izquierda debe usarse el espacio correspondiente.
- El error de reconstruccion en celdas retenidas alcanza 3,19 grados, lo que puede ser insuficiente para tareas de precision con morfologias no vistas.
- Licencia no disponible: no puede confirmarse el uso comercial.
- El repositorio figura con 0,0 GB, por lo que los pesos pueden no estar publicados o no ser accesibles.
- No se especifica la arquitectura ni el numero de parametros, lo que dificulta estimar requisitos de computo.
- No es un modelo de lenguaje: no soporta texto, codigo, vision ni tool calling.
- No se han publicado tasas de exito de tareas, solo errores de codificacion-decodificacion.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_XL-VLA_space_bimanual_right_held-out
- Espacio de la mano izquierda: https://huggingface.co/Dexverse-CSI/DexJoCo-X_XL-VLA_space_bimanual_left_held-out
