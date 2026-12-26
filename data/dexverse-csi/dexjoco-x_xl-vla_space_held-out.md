# Dexverse-CSI/DexJoCo-X_XL-VLA_space_held-out

## Resumen

DexJoCo-X_XL-VLA_space_held-out es un policy de vision-lenguaje-accion (VLA) para manipulacion diestra en robotica, publicado por Dexverse-CSI. El modelo se entrena para tareas de un solo brazo con mano derecha dentro del benchmark DexJoCo-X y emplea un espacio latente de 32 dimensiones etiquetado como XL-VLA hand latent, orientado a transferencia entre morfologias (cross-embodiment).

La variante "held-out" documenta explicitamente el comportamiento sobre celdas no vistas durante el entrenamiento, lo que la convierte en una referencia util para evaluar generalizacion a manos y tareas nuevas en lugar de solo el rendimiento en distribucion. El entrenamiento cubre 18 celdas y deja fuera tres combinaciones tarea-mano: hammer_nail con xhand, pick_bucket con allegro y single_hand_hanoi con wuji.

El repositorio se creo el 23 de diciembre de 2026, no tiene descargas ni likes, y su tamano reportado es de 0.0 GB, por lo que a fecha de esta ficha no hay pesos ni configuracion completos accesibles en Hugging Face. La relevancia es limitada pero especifica: aporta metricas de error de codificacion-decodificacion en el espacio latente que sirven para analizar la fidelidad de la representacion de manos en politicas cross-embodiment.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) con espacio latente de mano XL-VLA de 32 dimensiones; detalles de backbone no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se reporta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (tamano del repo: 0.0 GB) |

## Arquitectura y entrenamiento

El modelo se presenta como un policy VLA para tareas de manipulacion de un solo brazo con mano derecha. La pieza tecnica clave es un espacio latente de mano de 32 dimensiones ("XL-VLA hand latent") que codifica la configuracion de la mano y permite intercambiar morfologias (cross-embodiment) entre distintos disenos de mano robotica. No se detalla el backbone visual, el modelo de lenguaje subyacente ni el numero de parametros.

El entrenamiento cubre 18 celdas del benchmark DexJoCo-X en tareas single-arm. Tres celdas quedan retenidas para evaluacion: hammer_nail con mano xhand, pick_bucket con mano allegro y single_hand_hanoi con mano wuji. Los ajustes de entrenamiento se remiten a un archivo `settings.json` no incluido en la informacion disponible. La fidelidad del espacio latente se mide mediante error de codificacion-decodificacion angular en grados.

## Capacidades

- Generacion de acciones de manipulacion diestra para politicas de un solo brazo (mano derecha).
- Representacion latente de configuracion de mano en 32 dimensiones, con codificacion y decodificacion a angulos articulares.
- Transferencia cross-embodiment entre distintas manos roboticas mediante el espacio latente compartido.
- Evaluacion de generalizacion a celdas tarea-mano no vistas durante el entrenamiento.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes, multilingue, audio ni modo de razonamiento extendido.

## Casos de uso

- Control de manipulacion con mano derecha en tareas single-arm: el policy se usaria para generar acciones articulares en tareas como pick_bucket o single_hand_hanoi con la mano derecha, dentro del benchmark DexJoCo-X.
- Transferencia entre manos roboticas: el espacio latente de 32 dimensiones permitiria adaptar un policy entrenado con una mano a otra (xhand, allegro, wuji) sin reentrenar todo el pipeline de accion, reduciendo el coste de portar politicas entre plataformas.
- Analisis de fidelidad de representacion: con errores de codificacion-decodificacion de 0.41 grados de media (peor caso 0.77 grados) en celdas de entrenamiento, el modelo sirve como referencia para validar cuan fiel es el latente de mano antes de desplegarlo.
- Evaluacion de generalizacion a morfologias no vistas: las tres celdas retenidas (errores de 3.18, 0.88 y 4.49 grados) permiten medir la degradacion al cambiar de mano y decidir si hace falta ajuste fino.
- Seleccion de morfologia para una tarea: comparando los errores por celda retenida, un equipo puede estimar en que combinaciones tarea-mano el latente transfiere mejor (pick_bucket:allegro, 0.88 grados) y en cuales falla (single_hand_hanoi:wuji, 4.49 grados).
- Investigacion academica en políticas cross-embodiment: el repositorio documenta un protocolo de evaluacion con celdas held-out explicitas, util como punto de comparacion en estudios de transferencia entre manos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta unicamente errores de codificacion-decodificacion en el espacio latente:

| Celda | Estado | Error de codificacion-decodificacion |
|---|---|---|
| Celdas de entrenamiento (conjunto, 18 celdas) | Entrenamiento | Media 0.41 grados; peor caso 0.77 grados |
| hammer_nail:xhand | Held-out | 3.18 grados |
| pick_bucket:allegro | Held-out | 0.88 grados |
| single_hand_hanoi:wuji | Held-out | 4.49 grados |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del repo es 0.0 GB y no se publican parametros ni pesos).
- GPU recomendadas: no disponibles.
- Cabe en GPU consumer: no determinable con la informacion disponible.
- Opciones de despliegue: no disponibles; no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni frameworks de robotica concretos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DexJoCo-X_XL-VLA_space_held-out | VLA para manipulacion diestra single-arm, cross-embodiment | no disponible | no disponible | Error latente: 0.41 grados en entrenamiento; 0.88-4.49 grados en held-out | no disponible | repo de 0.0 GB, sin pesos aparentes |
| Alternativas de la misma categoria | VLA / policies de manipulacion | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada, por lo que no se establece una comparacion cuantitativa.

## Limitaciones y advertencias

- Variables y siguientes no se documentan sesgos conocidos; no hay informacion sobre composicion de datos ni demografia de los entornos de entrenamiento.
- Riesgo de alucinacion: en un policy VLA la fidelidad se mide por el error de codificacion-decodificacion; el salto de 0.41 grados de media en entrenamiento a 4.49 grados en single_hand_hanoi:wuji indica degradacion marcada en celdas no vistas y riesgo de acciones imprecisas al cambiar de combinacion tarea-mano.
- El modelo esta restringido a politicas de un solo brazo y mano derecha; no cubre bimanual ni mano izquierda.
- Solo se cubren tareas del benchmark DexJoCo-X; no hay evidencia de generalizacion a tareas, objetos o sensores fuera de ese conjunto.
- Idiomas soportados: no disponible; no hay informacion sobre instrucciones en lenguaje natural.
- Licencia no disponible: sin terminos explicitos no se puede asumir uso comercial permitido.
- Tamano del repo de 0.0 GB y ausencia de archivos de pesos y de `settings.json` en la informacion disponible: imposibilita reproducir el entrenamiento o desplegar el modelo tal cual.
- Sin datos de contexto, cuantizacion ni requisitos de hardware: la viabilidad de despliegue en produccion no puede evaluarse.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_XL-VLA_space_held-out
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
