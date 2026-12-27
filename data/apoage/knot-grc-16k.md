# apoage/Knot-GRC-16K

## Resumen

Knot-GRC-16K es un checkpoint experimental de un controlador recurrente con compuertas (gated recurrent controller) publicado por el usuario apoage dentro del proyecto de investigación independiente JEPA-play. No es un modelo de lenguaje: es una política entrenada para tomar decisiones secuenciales en entornos simulados pequenos, con un total de 15.727 valores FP32 almacenados (8.623 parametros aprendidos y 7.104 entradas fijas de comparación). El checkpoint acepta observaciones numericas de 78 valores y emite siete puntuaciones de acción junto con un estado recurrente actualizado de 32 valores.

El modelo resuelve un problema acotado: seguir una pista, guardar la posición actual, retroceder, consultar un almacén de memoria en busca de evidencia y decidir si responder o abstenerse, incluso cuando el almacén está desconectado. Su relevancia es de investigación: se libera como material reproducible (seed 2902, experimentos J464-467) para estudiar cómo un núcleo recurrente diminuto podría llegar a guiar una arquitectura de predicción conjunta (JEPA) en el futuro.

No incorpora decodificador de lenguaje, renderizador de imágenes ni conector con LLM. Toda la inferencia se ejecuta en CPU con JAX; el grafo, los puntos de referencia, el feedback de inspección, el bookmark, la búsqueda exacta y el límite de acciones los aporta el código Python del simulador.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente con compuertas (gated recurrent controller) implementada en JAX; una capa oculta de 88 unidades ReLU |
| Parametros totales | 15.727 valores FP32 almacenados (8.623 aprendidos + 7.104 entradas fijas de comparación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible. Estado recurrente de 32 valores (128 bytes); observación de 78 valores |
| Tipos de cuantizacion | FP32 únicamente; no se documentan otras precisiones |
| Idiomas soportados | No disponible (no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (63.748 bytes) y NPZ original (65.542 bytes); ambos contienen los mismos 11 tensores. Tensores crudos: 62.908 bytes (61,43 KiB) |

## Arquitectura y entrenamiento

El modelo es un controlador recurrente con compuertas de muy baja capacidad: 88 unidades ReLU en la capa oculta, estado recurrente de 32 valores y un vector de observación de 78 valores. Produce siete puntuaciones de acción: save, inspect 0, inspect 1, return, answer, abstain y read. La evaluación aplica además una penalización fija de distancia a la puntuación de answer usando 64 activaciones de comparación existentes, sin parametros almacenados adicionales.

Se entrenó sobre 3.968 trayectorias sintéticas con el optimizador Adam, learning rate 0,003, batch size de 64, 16 épocas y 992 actualizaciones. A las pérdidas supervisadas y de estabilidad existentes se anadió una penalización de cambio de estado en el primer desajuste, cuya ubicación selecciona el código de entrenamiento. El checkpoint pertenece a una serie de seis entrenamientos repartidos en dos máquinas; el seed 2902 fue uno de los cuatro que pasaron, y los seeds 2902 y 2903 pasaron en ambas máquinas, mientras que el 2901 falló dos casos limpios de memoria en cada una. Como el experimento exigía que todos los ajustes pasaran, el criterio global de fiabilidad no se cumplió. El checkpoint fue seleccionado después de la evaluación. No hay demostración del segundo algo mencionado en la documentación truncada.

## Capacidades

- Toma de decisiones secuenciales en mundos simulados pequeños mediante puntuaciones de acción (7 acciones).
- Seguimiento de pistas y navegación local: seguir una ruta conocida hasta un objetivo.
- Memoria externa: lectura ( acción read) de un almacén para obtener evidencia y reaccionar a respuestas válidas, claves ausentes o respuestas conflictivas.
- Gestión de posición: guardar bookmark y retroceder (return) para volver a un punto previo.
- Abstención explícita cuando el objetivo no es alcanzable o la evidencia falta.
- Cambio de política condicionado por la disponibilidad de memoria: el mismo checkpoint decide responder, inspeccionar o abstenerse según la evidencia recibida, con o sin almacén conectado.
- Compatibilidad con JAX y ejecución en CPU (JAX_PLATFORMS=cpu).
- No dispone de generación de texto, visión, audio, tool calling ni enrutado a LLM.

## Casos de uso

- Investigación reproducible en agentes pequeños: estudio de políticas recurrentes que deciden entre actuar, consultar memoria y abstenerse en entornos sintéticos, con coste de cómputo minimo y licencia MIT.
- Prototipado de mecanismos de abstención: reproducir el comportamiento de "responder frente a abstenerse" en tareas con rutas incompletas, útil como banco de pruebas para evaluar cómo introducir calibración en modelos más grandes.
- Integración en simuladores JEPA-*: como política de control en un bucle de simulación externo al que se le pasan observaciones de 78 valores y del que se leen 7 puntuaciones de acción.
- Reproducción de experimentos de trazabilidad: el repo y los seeds documentados (J464-467, seed 2902) permiten repetir el entrenamiento con Adam (lr 0,003, 16 épocas, 992 actualizaciones) y comparar resultados.
- Ablación de memoria conectada desconectada: validar cómo cambia la decisión al desconectar el almacén de evidencia en episodios con ruta completa o con un enlace ausente.
- Enseñanza de series recurrentes en JAX: ejemplo minimalista (8.623 parametros aprendidos) para explicar estado recurrente, gating y pérdidas de estabilidad sin depender de GPUs.
- Verificación de pipelines de serialización: los dos formatos (safetensors y NPZ) con los mismos 11 tensores sirven para probar herramientas de carga (safetensors.numpy.load_file) y checksums SHA256.

## Benchmarks y rendimiento

Tabla de evaluación del checkpoint seleccionado (seed 2902) en tareas sintéticas retenidas:

| Tarea sintética retenida | Checkpoint seleccionado |
|---|---:|
| Objetivo inmediato | 192 / 192 episodios |
| Una inspección extra | 192 / 192 pares |
| Dos inspecciones extra | 192 / 192 pares |
| Tareas de memoria familiares | 1.344 / 1.344 episodios |
| Respuestas no soportadas | 0 en ambas evaluaciones |

Un par exige encontrar un objetivo alcanzable y negarse cuando la ruta correspondiente termina. La evaluación de inspección comprende 960 episodios. Un script escrito a mano también logró resolverla perfectamente. Las puntuaciones establecen un rendimiento acotado en la tarea, pero no permiten concluir razonamiento general, comprensión de lenguaje ni el uso de un algoritmo interno de planificación.

Este checkpoint no dispone de resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares), porque no es un modelo de lenguaje. El resto de ajustes (seeds 2901, 2903 y los cuatro restantes) no se documenta con detalle numérico salvo que 2901 falló dos casos limpios de memoria en cada máquina.

## Requisitos de hardware

- VRAM estimada: no aplica; el estado recurrente ocupa 128 bytes y el checkpoint pesa 63,43 KiB en safetensors. La memoria necesaria es la del runtime JAX, no la de los pesos.
- GPU recomendadas: ninguna en particular; el ejemplo documentado se ejecuta en CPU con JAX_PLATFORMS=cpu. Cualquier CPU sirve. Cualquier GPU compatible con JAX aceleraría pasos individuales, pero no se reportan mediciones.
- Cabe en cualquier máquina doméstica; no hay dependencia de VRAM.
- Opciones de despliegue: JAX (revision 36700d3 del repositorio jepa-play con dependencias bloqueadas) y carga de pesos con huggingface_hub + safetensors.numpy.load_file. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se ejecuta con jax.jit y precisión de matmul "highest" en CPU. El tamaño de los tensiles hace esperar latencias de microsegundos a milisegundos, pero no hay medición publicada.

## Comparativa con modelos similares

No disponible. No se documentan modelos comparables de la misma categoría (controladores recurrentes gated de ~15K parámetros para toma de decisiones secuencial en mundos simulados) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no genera lenguaje y no se conecta a un LLM. Solicitudes en lenguaje natural requieren un pipeline externo no incluido.
- Capacidad acotada: 8.623 parametros aprendidos; la documentación advierte explícitamente de que las puntuaciones no demuestran razonamiento general ni comprensión del lenguaje.
- Fiabilidad experimental no demostrada: de seis ajustes en dos máquinas, solo cuatro pasaron; dos seeds (2902 y 2903) pasaron en ambas y 2901 falló dos casos limpios de memoria en cada máquina. El criterio global de que todos los ajustes pasaran no se cumplió.
- Requiere el simulador y el código Python para el grafo, los puntos de referencia, el bookmark, el feedback de inspección, la búsqueda exacta y el límite de acciones; los pesos solos no son funcionales.
- No se documentan sesgos, idiomas, longitud de contexto en tokens ni comportamiento fuera de las tareas sintéticas evaluadas.
- Riesgo de sobreajuste a los mundos sintéticos de entrenamiento (3.968 trayectorias, 16 épocas): no hay datos de transferencia a entornos nuevos.
- Licencia MIT permita uso comercial, pero el modelo es experimental y no hay garantías ni soporte publicados.
- La model card original está truncada ("There was no demonstration of the second..."); existe información no recogida en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apoage/Knot-GRC-16K
- Pesos safetensors: https://huggingface.co/apoage/Knot-GRC-16K/resolve/main/model.safetensors
- NPZ original: https://huggingface.co/apoage/Knot-GRC-16K/resolve/main/combination_mixed_s2902.npz
- Checksums SHA256: https://huggingface.co/apoage/Knot-GRC-16K/blob/main/SHA256SUMS
- Familia Knot: https://huggingface.co/apoage/Knot-GRC-16K/blob/main/FAMILY.md
- Repositorio JEPA-play: https://github.com/apoage/jepa-play
- Source del checkpoint (rev 36700d3): https://github.com/apoage/jepa-play/tree/36700d3103eef3e9d64de0a9534bd91b3b4c6121
