# cagataydev/microduck-arena-blackout

## Resumen

Blackout es una política de control para robótica presentada en el entorno de simulación MicroDuck Arena, dentro de la categoría "6 m Sock Heist". El modelo, publicado por el usuario cagataydev bajo el identificador `cagataydev/microduck-arena-blackout`, resuelve una carrera de 6 metros con paradas y arranques ("stop-and-go") en la que un robot debe frenar cuando un "gigante" gira y reanudar la marcha según las señales luminosas. No es un modelo de lenguaje: es un controlador de política (policy) exportado en formato ONNX que mapea observaciones de estado (pose actual, objetivos previos de actuadores y comando) a acciones de control.

La relevancia del artefacto es doble. Por un lado, documenta un resultado oficial de 5.698 s de media sobre las cinco salidas estándar con 5/5 finalizaciones, y un 256/256 en pruebas posteriores. Por otro lado, el autor publica de forma inusualmente transparente el método de entrenamiento, las revisiones exactas evaluadas, los ficheros de resultados y las diferencias de comportamiento entre Linux x86-64 y Apple silicon, lo que permite auditar la reproducibilidad de una política de control entrenada con PPO en 4.096 mundos paralelos.

El modelo combina una política PPO entrenada con mjlab (Brake 1900) con una tabla de acciones grabadas durante rollouts exitosos, seleccionadas por distancia euclídea ponderada (radio 0.003) sobre las 61 entradas estándar. Es un controlador únicamente de simulación, sin capacidades de visión, lenguaje ni interacción fuera del entorno MicroDuck.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de control (PPO actor) con tabla de acciones grabadas y fallback a política PPO; entrada de 61 observaciones, salida de comandos de actuador |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica; ventana de observación basada en pose actual, objetivos previos y comando |
| Tipos de cuantización | No disponible (artefacto ONNX) |
| Idiomas soportados | No aplica (modelo de robótica, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) |
| Librería | microduck |
| Pipeline | robotics |
| Tamaño del repo | 0.0 GB |
| Entorno de simulación | MicroDuck Arena, evento "6 m Sock Heist" |
| Entrada estándar | 61 observaciones |
| Radio de coincidencia de tabla | 0.003 (distancia euclídea ponderada) |
| Comando forward seleccionado | 0.20 m/s |

## Arquitectura y entrenamiento

La política se entrenó con PPO en mjlab sobre Hugging Face Jobs, ejecutando 4.096 mundos en paralelo. El punto de partida fueron checkpoints propios denominados Brake y Burst, sobre los que se optimizaron aproximaciones, paradas y sprints en las salidas simuladas 1 a 5. Los rollouts exitosos se grabaron en Linux y Apple silicon y se incorporaron a una tabla de acciones observadas. En inferencia, el ONNX compara la pose actual, los objetivos previos de actuador y el comando con esos estados grabados: si la distancia euclídea ponderada es inferior a 0.003, aplica la acción registrada; en caso contrario, recurre a Silent Alarm, el actor PPO Brake 1900 con calibración de velocidad forward.

El controlador es de tipo run/stop: cualquier comando forward positivo implica avanzar y un valor cero dispara frenado y retención. El fallback ve 1.05 en verde antes de su calibración de velocidad, y el barrido de comandos reporta 0.20 porque las 21 velocidades de entrada empataron en la salida de cribado. El robot comienza con el asentamiento estacionario estándar y el "gigante" concede 0.4 s de giro antes de vigilar el movimiento, por lo que algunas aproximaciones ensayadas alcanzan la meta durante ese giro. Los últimos 33 fotogramas de control de la primera ruta en Linux se optimizaron con búsqueda por entropía cruzada; en Apple silicon el mismo enfoque requiere una parada extra, de ahí que el modelo incluya una trayectoria de recuperación más larga. No se utiliza semilla ni señal futura como entrada.

## Capacidades

- Control de movimiento run/stop en simulación: avanza con comando forward positivo y frena y mantiene posición con comando cero.
- Parada con tolerancia de 3 cm en una carrera de 6 m.
- Gestión de secuencias de luz estándar (cinco salidas) y de secuencias de luz no familiares mediante el fallback PPO.
- Ejecución de trayectorias de aproximación, parada y sprint optimizadas sobre las salidas 1 a 5.
- Trayectoria de recuperación adicional para compensar diferencias numéricas del simulador en Apple silicon.
- Inferencia determinista basada en tabla de acciones grabadas más política PPO de respaldo.
- No dispone de visión, lenguaje, tool calling, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Benchmarking de políticas de control en MicroDuck Arena: el modelo sirve como referencia reproducible con resultado oficial de 5.698 s y 5/5 finalizaciones, útil para comparar nuevas políticas bajo el mismo runner y las mismas salidas.
- Validación de reproducibilidad entre plataformas: al publicar resultados separados para Linux x86-64 y Apple silicon (con derivas observadas de 16.9 a 28.1 mm), permite estudiar la sensibilidad de una política a la numerica del simulador.
- Estudio de políticas híbridas tabla más PPO: el diseño de coincidencia por radio 0.003 y fallback a un actor PPO es un caso práctico para investigar memorización de rollouts frente a generalización.
- Control de parada y arranque en robótica simulada: el controlador implementa frenado con tolerancia de 3 cm y reanudación condicionada a señales, aplicable como bloque base en tareas stop-and-go.
- Evaluación estadística de políticas: los ficheros de comparación con 1.024 y 256 salidas nuevas, intervalos bootstrap pareados y penalización de 40 s por fallo sirven como plantilla de protocolo de evaluación.
- Docencia y divulgación en aprendizaje por refuerzo: el material (vídeos, manifiesto, checksums, ficheros JSON de resultados) permite explicar un ciclo completo de entrenamiento PPO, exportación a ONNX y verificación independiente.

## Benchmarks y rendimiento

| Política | Resultado oficial | Finalizaciones | Mediana en éxitos | Media con penalizaciones |
|---|---:|---:|---:|---:|
| Blackout (cagataydev) | 5.698 s | 1024/1024 | 8.038 s | 8.028 s |
| alinalabaz | 4.752 s | 0/1024 | — | 40.000 s |

Comparación independiente sobre 1.024 salidas nuevas (semillas 82401501 a 82402524, 10.000 remuestreos bootstrap pareados): la política Blackout ahorra una media estimada de +31.972 s frente a la política líder del evento, con intervalo del 95 % de +31.945 a +31.997 s.

| Política | Puntuación estándar | Finalizaciones | Mediana | Todas las salidas |
|---|---:|---:|---:|---:|
| Silent Alarm | 8.073 s | 256/256 | 8.025 s | 8.001 s |
| Blackout | 5.698 s | 256/256 | 8.027 s | 8.019 s |

Prueba posterior de 256 salidas nuevas (semillas 97534151 a 97534406, runner 5 en Linux x86-64). Validación previa a la entrega: 5.698 s en las cinco salidas estándar (5/5 finalizaciones) y 64/64 finalizaciones con media de 8.074 s en la ejecución de validación separada. Mejora del 29.4 % en tiempo medio frente a Silent Alarm en las cinco salidas estándar.

| Salida | Linux | Apple silicon | Deriva observada en Apple silicon |
|---|---:|---:|---:|
| 1 | 5.160 s | 7.065 s | 16.9 mm |
| 2 | 7.290 s | 7.295 s | 28.1 mm |
| 3 | 5.285 s | 5.285 s | 17.3 mm |
| 4 | 5.365 s | 5.370 s | 20.2 mm |
| 5 | 5.390 s | 5.390 s | 20.1 mm |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y el artefacto es un ONNX de política de control, por lo que no requiere memoria de GPU significativa.
- GPU recomendadas: no disponible; el modelo se ejecuta en el runner de MicroDuck Arena y en simuladores mjlab, con resultados reportados en Linux x86-64 y Apple silicon.
- Compatibilidad con GPU de consumo: no disponible; el autor reporta ejecución en Apple silicon a velocidad real, lo que sugiere que cabe en hardware de consumo.
- Opciones de despliegue: runner de MicroDuck Arena (runner 5), ejecución local del ONNX con la librería `microduck` y simulación mjlab.
- Latencia y throughput: no disponibles; los tiempos reportados (5.698 s oficial, 8.038 s de mediana en 1.024 salidas) corresponden a la duración de la carrera simulada, no a latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado oficial | Finalizaciones (1.024 salidas) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Blackout | Política de control run/stop | 5.698 s | 1024/1024 | No disponible | Hugging Face (`cagataydev/microduck-arena-blackout`) |
| Silent Alarm | Política de control (Brake 1900 PPO) | 8.073 s | 256/256 en 256 salidas | No disponible | Hugging Face (`cagataydev/microduck-arena-silent-alarm`) |
| alinalabaz | Política de control | 4.752 s | 0/1024 | No disponible | Hugging Face Space de MicroDuck Arena |

Comparativa centrada en el evento "6 m Sock Heist": Blackout mejora a Silent Alarm en un 29.4 % en las cinco salidas estándar, mientras que la política de alinalabaz obtiene mejor marca oficial (4.752 s) pero no completa ninguna de las 1.024 salidas nuevas, lo que arroja 40.000 s de media con penalizaciones frente a 8.028 s de Blackout.

## Limitaciones y advertencias

- Modelo exclusivamente de simulación: no está validado en hardware físico y el propio autor lo etiqueta como "simulation only".
- Sesgo de sobreajuste al circuito: las cinco salidas estándar estuvieron disponibles durante el ajuste y la selección de la política se basó en ellas; el resultado de 256 salidas refleja el ajuste de velocidad de respaldo.
- Sensibilidad a la numerica del simulador: la salida 1 pasa de 5.160 s en Linux a 7.065 s en Apple silicon, con deriva observada de hasta 28.1 mm, y requiere una parada extra en Apple silicon.
- Riesgo de fallo ante secuencias de luz no familiares: fuera del radio de 0.003 de la tabla de acciones grabadas se delega en el fallback PPO, cuyo comportamiento en esas condiciones no está cuantificado en la información disponible.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución del artefacto ONNX.
- Sin datos de parámetros, cuantización ni latencia: no es posible estimar coste de cómputo ni requisitos de memoria a partir de la información publicada.
- El resultado oficial (5.698 s) y las pruebas de 1.024 y 256 salidas no son directamente comparables entre sí: la Arena puntúa únicamente las cinco salidas originales.
- Ausencia de mecanismos de seguridad o parada de emergencia documentados fuera del protocolo del entorno MicroDuck.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-blackout
- Política ONNX: https://huggingface.co/cagataydev/microduck-arena-blackout/blob/main/policy.onnx
- Manifiesto: https://huggingface.co/cagataydev/microduck-arena-blackout/blob/main/manifest.json
- Datos de evaluación: https://huggingface.co/cagataydev/microduck-arena-blackout/blob/main/evaluation.json
- Checksums: https://huggingface.co/cagataydev/microduck-arena-blackout/blob/main/SHA256SUMS
- Resultados oficiales de las cinco salidas: https://huggingface.co/cagataydev/microduck-arena-blackout/blob/main/official.json
- Comparación independiente: https://huggingface.co/cagataydev/microduck-arena-blackout/blob/main/leader-check.json
- Comparación posterior a la entrega: https://huggingface.co/cagataydev/microduck-arena-blackout/blob/main/comparison.json
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-blackout/tree/76740497e200e377568c1fe588f65013e615993c
- Arena de MicroDuck: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABEPWP2N3GN53J0ZZXA
- Política Silent Alarm: https://huggingface.co/cagataydev/microduck-arena-silent-alarm/tree/630256f6d41a756589a2065f7d1eacbed410d4a9
- Repetición de la carrera: https://huggingface.co/cagataydev/microduck-arena-blackout/blob/main/replay.mp4
- Vídeo de vista previa: https://huggingface.co/cagataydev/microduck-arena-blackout/blob/main/media/preview.mp4
- Detalles del film: https://huggingface.co/cagataydev/microduck-arena-blackout/blob/main/film.json
