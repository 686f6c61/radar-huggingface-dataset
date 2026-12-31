# iMaxxgx/openarm-imager-c2-sim-models

## Resumen

`openarm-imager-c2-sim-models` es un repositorio de politicas robóticas de tipo imager para una celda de manipulación OpenArm, basadas en pi0.5 y exportadas a OpenVINO para su uso con Physical AI Runtime. El autor, iMaxxgx, publica en un mismo repositorio varias variantes experimentales: un modelo entrenado solo con demostraciones reales (30.000 pasos y una versión posterior con finales recortados), un modelo entrenado en simulación (v6, 120.000 pasos) y un modelo mixto más reciente (25.000 pasos adicionales a partir del de simulación, mitad con datos reales y mitad simulados).

La tarea de la celda es denominada "cell imager" y consiste en manipular un plato, escanearlo y colocarlo en el soporte adecuado (rojo o cian), además de abrir y cerrar una bandeja. El repositorio ocupa 50,2 GB y no especifica licencia ni idiomas soportados. Ninguno de los modelos ha sido todavía validado en un robot real: las métricas publicadas corresponden a simulación y a comparaciones de trayectorias planificadas contra demostraciones reales no utilizadas en entrenamiento.

La relevancia actual reside en que combina un modelo de política robótica (pi0.5) con exportación a OpenVINO para ejecución en tiempo real con chunking, lo que apunta a despliegue en hardware de borde; sin embargo, la información disponible es incompleta en arquitectura, contexto y licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de politica pi0.5, exportado a OpenVINO; detalles de arquitectura no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de robotica, no de lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | OpenVINO (exportacion para Physical AI Runtime); otros formatos no disponibles |

## Arquitectura y entrenamiento

El modelo parte de pi0.5, una politica de manipulación robótica, ajustada para la tarea de la celda imager y exportada a OpenVINO para su ejecución en el Physical AI Runtime con chunking en tiempo real (`_ov_rtc_noisefix` aparece en el nombre de las variantes). El repositorio no documenta número de parámetros, configuración de capas ni detalles del proceso de exportación.

El entrenamiento se reparte en tres linajes documentados. El modelo de datos reales (`imager_real_v1_30k_30000_ov_rtc_noisefix`) se entrenó durante 30.000 pasos con batch 16 sobre 72 demostraciones grabadas por una persona, continuando un modelo v4 anterior; una versión posterior (`imager_real_v1_cut_10k_10000_ov_rtc_noisefix`) añade 10.000 pasos sobre esas mismas 72 demostraciones con los finales recortados. El modelo de simulación (`imager_pi05_v6_120000_ov_rtc_noisefix`) se entrenó 120.000 pasos con batch 16 sobre 1.017 demostraciones simuladas, partiendo del modelo de 30.000 pasos pero sin imágenes reales posteriores. El modelo mixto (`imager_pi05_mix_30k_25000_ov_rtc_noisefix`) se entrenó 25.000 pasos más con batch 16 a partir del de simulación v6, mitad sobre las 72 demostraciones reales con finales recortados y mitad sobre 1.347 simuladas (las de v6 más 330 nuevas sobre abrir y cerrar la bandeja). No se documenta uso de RLHF, DPO ni otros métodos de alineación.

## Capacidades

- Control de un brazo robótico de dos garras (izquierda y derecha) para abrir la máquina, colocar el plato, escanearlo y dejarlo en el soporte correcto (rojo o cian).
- Predicción de cierres y aperturas de garra: el modelo mixto predice el 99,3 % de los cierres y aperturas en demostraciones reales no vistas; el modelo de 30.000 pasos, el 99,6 %.
- Planificación de movimiento con horizonte de 1,6 s: error de posición de mano de 15 mm en el modelo mixto y 14 mm en el de 30.000 pasos, medido sobre 8 demostraciones reales no utilizadas en entrenamiento.
- Ejecución con chunking en tiempo real mediante OpenVINO y Physical AI Runtime.
- Gestión de variaciones de iluminación y entorno en simulación (el modelo v6 logró finalizar 70 de 96 ejecuciones completas, 34 de ellas en habitaciones no vistas en entrenamiento).
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión general, tool calling ni multilingüismo más allá de la tarea robótica descrita.

## Casos de uso

- Automatización de una celda de lavado y escaneado de platos: el modelo controla apertura de máquina, colocación, escaneo y depósito en soporte, gestionando la secuencia completa con horizonte de predicción de 1,6 s.
- Validación previa en simulación antes de despliegue real: las variantes v6 y mixta permiten ejecutar 96 arranques en simulación con habitaciones, luces y errores de posición variados para identificar fallos de la política antes de tocar el robot.
- Investigación sobre sim-a-real en robótica: el repositorio ofrece datos comparativos de tres regímenes de entrenamiento (solo real, solo simulación y mixto) sobre la misma tarea, útil para estudiar transferencia entre dominios.
- Integración en pipelines de Physical AI Runtime sobre OpenVINO: al estar exportados a OpenVINO, los modelos pueden desplegarse en el runtime de Intel para ejecución en hardware de borde con chunking en tiempo real.
- Evaluación de políticas mediante comparación con demostraciones humanas: las métricas de error de posición de mano y porcentaje de decisiones correctas de soporte permiten comparar variantes sin necesidad de ejecutar el robot.
- Uso como punto de partida para ajuste fino en tareas de manipulación con dos garras: el modelo de 30.000 pasos entrenado con datos reales sirve como base documentada para nuevos entrenamientos (como hicieron las variantes posteriores).
- Pruebas de apertura y cierre de bandeja: la variante mixta incorpora 330 demostraciones simuladas específicas sobre abrir y cerrar la bandeja, útiles para estudiar esa subtarea aislada.

## Benchmarks y rendimiento

Los datos publicados no son benchmarks estándar (MMLU, HumanEval, etc.), sino métricas de la tarea robótica. Se recogen a continuación.

| Metrica | Simulacion v6 | Mixto (25000 pasos) | Real 30k (endings cut) | Real 30k |
|---|---|---|---|---|
| Ejecuciones completas en simulacion | 64/96 (v6) frente a 69/96 (mixto, misma tanda) | 69/96 | 3/12 (luz constante) | 3/12 (luz constante) |
| Platos en soporte correcto en simulacion | 80/80 | 78/78 | no disponible | no disponible |
| Error de posicion de mano en reales no vistas (1,6 s) | 54 mm | 15 mm | 14 mm | 14 mm |
| Decision correcta de soporte en reales no vistas | 61 % | 98 % (cian 100 %, rojo 97 %) | 99 % | 99 % |
| Prediccion de cierres y aperturas de garra | 35 % | 99,3 % | 100 % | 99,6 % |
| Abre la maquina en 30 s con luz cambiante (simulacion) | no aplica | no aplica | 10/24 | 8/24 |
| Plato caido en simulacion, luz constante | 0 caidos en 84 platos | no disponible | 7/12 | 4/12 |

Los fallos conocidos del modelo v6 en simulación se concentran en la bandeja: no se empuja del todo tras colocar el plato (9 de 96), no se coloca el plato en el soporte tras el escaneo (6) y la bandeja no queda del todo cerrada (5). El autor advierte que las diferencias de hasta 5 ejecuciones están dentro del azar y que la simulación no ha demostrado predecir el éxito en el robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 50,2 GB, que incluye varias variantes de modelo, no un único checkpoint.
- GPU recomendadas: no disponibles. Los modelos están exportados a OpenVINO, lo que sugiere despliegue en hardware compatible con OpenVINO, incluido Intel, pero el autor no especifica modelos de GPU.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: Physical AI Runtime con OpenVINO y chunking en tiempo real; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openarm-imager-c2-sim-models (este) | no disponible | no disponible | 64-69/96 ejecuciones completas en simulacion; 14-54 mm de error de posicion | no disponible | Hugging Face, 50,2 GB |
| imager_real_v1_30k_30000_ov_rtc_noisefix (misma familia, linea real) | no disponible | no disponible | 3/12 ejecuciones completas en simulacion con luz constante | no disponible | Incluido en el repositorio |
| imager_pi05_v6_120000_ov_rtc_noisefix (misma familia, linea sim) | no disponible | no disponible | 80/80 platos en soporte correcto en simulacion | no disponible | Incluido en el repositorio |

No se han identificado modelos comparables externos en la información proporcionada.

## Limitaciones y advertencias

- Ninguno de los modelos ha sido probado en un robot real; todas las métricas de rendimiento en ejecución provienen de simulación y las de comparación con reales son de trayectorias planificadas, no de tasas de éxito.
- La simulación aún no ha demostrado predecir el éxito en el robot real, según el propio autor.
- El modelo mixto puede iniciar una nueva ronda por sí mismo al terminar; debe detenerse a mano cuando la bandeja esté cerrada.
- El modelo de datos reales puede quedarse quieto al inicio porque el inicio y el final de las demostraciones completas son la misma pose doméstica; la variante con finales recortados mitiga esto, pero en simulación no se ha demostrado la mejora.
- El modelo real de 30.000 pasos se entrenó en una sola habitación, una sola posición de máquina y una sola luz; se recomienda probarlo en las mismas condiciones.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no aplica de forma directa al ser un modelo de política robótica; sin embargo, la política puede ejecutar acciones erróneas (por ejemplo, dirigirse al soporte cian cuando corresponde el rojo) sin señal de detección.
- Restricciones de licencia para uso comercial: la licencia no está disponible, por lo que no puede asumirse uso comercial sin confirmación del autor.
- Limitaciones de idioma: no disponibles.
- Advertencia de seguridad explícita del autor: mantener la mano sobre la parada de emergencia y verificar la posición de la cámara y de la máquina antes de la primera ejecución.

## Enlaces

- Hugging Face: https://huggingface.co/iMaxxgx/openarm-imager-c2-sim-models
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
