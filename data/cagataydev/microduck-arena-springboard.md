# cagataydev/microduck-arena-springboard

## Resumen

Springboard es una política de control (controller) entrenada para la competición de simulación "MicroDuck Arena · 6 m Sock Heist", un sprint de 6 m con arranques y paradas sobre un patrón de luces. Lo desarrolla el usuario cagataydev y se publica como fichero ONNX de tamaño despreciable (el repositorio ocupa 0,0 GB), pensado para ejecutarse dentro del simulador de la Arena.

No es un modelo de lenguaje: es una política de robótica (pipeline `robotics`, librería `microduck`) que mapea el estado observado —orientación, articulaciones, objetivos previos y comando actual— a una acción de control. La model card reporta un resultado oficial de 4,958 s con 5/5 llegadas a meta sobre los cinco arranques estándar, y una validación separada de 64/64 llegadas con una media de 7,586 s.

Su relevancia es acotada pero clara dentro del ecosistema de simulación open source: sirve como referencia reproducible de una política entrenada con PPO en MuJoCo/mjlab, con artefactos de verificación (replays, JSON de evaluación y checksums) que permiten auditar el resultado. La model card advierte explícitamente de que solo está validada en simulación y de que no generaliza a arranques desconocidos: sobre 1.024 arranques adicionales, la tasa de llegada es de 1.023/1.024 pero con una media de 7,5467 s, idéntica a la del controlador Aftershock.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de control por recuperación de estados y acciones (state-action retrieval) sobre traza de PPO; inferencia en ONNX |
| Parámetros totales | no disponible (el artefacto es un ONNX de tabla de pares estado-acción; el repositorio ocupa 0,0 GB) |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (no es un modelo de secuencia; entrada = orientación, articulaciones, objetivos previos y comando actual) |
| Tipos de cuantización | no disponible (el artefacto es ONNX; no se documenta cuantización) |
| Idiomas soportados | no aplica (política de robótica; no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La política se construye sobre controladores PPO propios del autor, entrenados con mjlab y optimizados en MuJoCo sobre Hugging Face Jobs. Las búsquedas cubrieron la aceleración del primer paso, los contactos de frenado, los movimientos alternos de piernas en el reinicio y los objetivos articulares de las últimas zancadas. Cada movimiento candidato debía funcionar dentro de una carrera completa para ser admitido en el controlador final. Ambos modelos ensayaron los cinco arranques estándar usando el circuito de la Arena, la dinámica de los actuadores y el calendario de luces.

La inferencia no es una red neuronal densa: el ONNX almacena pares estado-acción exitosos y, en tiempo de ejecución, compara la orientación, las articulaciones, los objetivos previos y el comando actual con esos estados; dentro de una distancia ponderada de 0,003 recupera la acción asociada. La model card no detalla más allá la formulación de la distancia ni los pesos por componente. La métrica clave de entrenamiento es el tiempo de carrera: frente a Aftershock, Springboard ahorra 17 ms de media en los cinco arranques estándar y mejora en 4 de los 5 (por ejemplo, de 5,350 s a 5,310 s en el arranque 2, con 43,1 cm recorridos en los primeros 0,4 s tras el verde frente a 31,8 cm de Aftershock).

## Capacidades

- Control de locomoción en simulación: ejecuta un sprint de 6 m con arranques, frenado y reinicio ante secuencias de luces.
- Generalización limitada a los cinco arranques estándar de la Arena, usados durante el entrenamiento.
- Comando de avance seleccionado de 0,20 m/s como entrada de control.
- Mantenimiento dentro del radio de vigilancia del "giant": deriva horizontal máxima de 28,5 mm frente a un límite de 30 mm.
- Ejecución determinista en ONNX, con artefactos de verificación reproducibles (replay, manifest, evaluation y checksums).
- No dispone de capacidades de texto, visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Validación de políticas de referencia en competiciones de simulación: servir como línea base de 4,958 s para comparar nuevos controladores en el mismo circuito y calendario de luces.
- Investigación en control de locomoción PPO: reproducir el pipeline mjlab + MuJoCo y comparar curvas de recompensa frente a Aftershock, que obtuvo 4,975 s.
- Auditoría de resultados: el repositorio incluye replay, evaluación y checksums, lo que permite verificar de forma independiente los tiempos reportados antes de aceptar una reclamación.
- Estudio de robustez ante perturbaciones: las pruebas de 1.024 arranques adicionales muestran que la mejora en los cinco arranques conocidos no se traslada a arranques desconocidos (media 7,5467 s).
- Experimentos de latencia y portabilidad: comparar la ejecución en Linux (5/5 llegadas) frente a Apple silicon, donde la model card reporta 10/10 caídas en extensiones de un segundo.
- Referencia docente sobre "simulation only": ilustra el riesgo de sobreajustar al calendario de entrenamiento y la necesidad de evaluar con arranques fuera de distribución.
- Prototipado de reemplazo de política: al ser un ONNX de tamaño despreciable, se puede integrar en un bucle de simulación para probar sustitutos sin reentrenar.

## Benchmarks y rendimiento

Los únicos datos publicados son los resultados de la competición y de la validación, no benchmarks de ML.

| Métrica | Springboard | Aftershock | Líder en tiempo de test |
|---|---:|---:|---:|
| Resultado oficial (5 arranques estándar) | 4,9580 s | 4,9750 s | 4,7520 s |
| Llegadas oficiales | 5 / 5 | no disponible | no disponible |
| Media en 1.024 arranques extra | 7,5467 s | 7,5467 s | 40,0000 s |
| Mediana en 1.024 arranques extra | 7,6650 s | 7,6650 s | 40,0000 s |
| Llegadas en 1.024 arranques extra | 1.023 / 1.024 | 1.023 / 1.024 | 0 / 1.024 |
| Validación separada | 64/64 llegadas, media 7,586 s | no disponible | no disponible |

Tiempos por arranque estándar en simulación Linux (Springboard frente a Aftershock, y Springboard en Apple):

| Arranque | Aftershock (s) | Springboard (s) | Springboard en Apple (s) | Primera marca (m) | Deriva (mm) |
|---|---:|---:|---:|---:|---:|
| 1 | 4,780 | 4,770 | 4,770 | 1,848 | 28,5 |
| 2 | 5,350 | 5,310 | 5,310 | 1,811 | 28,4 |
| 3 | 4,855 | 4,855 | 4,855 | 2,315 | 28,0 |
| 4 | 4,885 | 4,865 | 4,875 | 2,242 | 28,5 |
| 5 | 5,005 | 4,990 | 4,990 | 1,839 | 28,4 |

No se han publicado resultados de benchmarks de ML en la información disponible.

## Requisitos de hardware

- VRAM: no disponible; el repositorio ocupa 0,0 GB y el artefacto es un ONNX de recuperación de estados, sin red neuronal densa documentada.
- GPU recomendada: no disponible; no se documenta requisito de aceleración.
- Cabe en GPU de consumo: sí, sin requisitos documentados; el requisito real es ejecutar el simulador y el runtime microduck.
- Opciones de despliegue: runtime `microduck` con `policy.onnx`; ejecución verificada en Linux (5/5 llegadas) y en Apple silicon con fallos reportados en extensiones de un segundo.
- Latencia y throughput: el runner en Linux mide el cruce en incrementos de 5 ms y el replay muestrea poses cada 20 ms; la model card no publica latencia de inferencia ni throughput.
- Nota de precisión: el margen de deriva más estrecho es de 1,5 mm en el arranque 1 frente al límite de 30 mm, por lo que pequeñas diferencias en la simulación pueden alterar el resultado.

## Comparativa con modelos similares

| Modelo | Resultado oficial | Media en 1.024 arranques extra | Llegadas extra | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Springboard (este) | 4,9580 s | 7,5467 s | 1.023 / 1.024 | no disponible | Hugging Face, ONNX |
| Aftershock (cagataydev) | 4,9750 s | 7,5467 s | 1.023 / 1.024 | no disponible | Hugging Face |
| Líder en tiempo de test | 4,7520 s | 40,0000 s | 0 / 1.024 | no disponible | Arena |

Springboard y Aftershock obtienen puntuaciones idénticas en los 1.024 arranques adicionales; la ventaja de Springboard (17 ms de media) se concentra en los cinco arranques usados en optimización. El líder en tiempo de test es más rápido en los arranques conocidos pero no completa ninguno de los 1.024 arranques extra.

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente "Simulation only"; no hay evidencia de transferencia a hardware real.
- Sobreajuste a los cinco arranques estándar: la mejora frente a Aftershock no se traslada a arranques desconocidos, donde ambos empatan (7,5467 s de media).
- Portabilidad problemática: en extensiones de un segundo sobre Apple silicon, Springboard cae 10/10 veces.
- Margen físico muy estrecho: deriva máxima de 28,5 mm frente a un límite de 30 mm; el margen mínimo es de 1,5 mm.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- Idiomas y sesgos: no aplica al no ser un modelo de texto; no se documentan sesgos.
- Riesgo de alucinación: no aplica; el riesgo equivalente es un fallo de control o una colisión con el límite de vigilancia.
- Los tests de 1.024 arranques no otorgan puntos de Arena; solo la Arena fija la puntuación oficial.
- Tracción mínima: 39 descargas y 0 likes en el momento de la consulta, con una única revisión de competición publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-springboard
- Política ONNX: https://huggingface.co/cagataydev/microduck-arena-springboard/blob/main/policy.onnx
- Manifest: https://huggingface.co/cagataydev/microduck-arena-springboard/blob/main/manifest.json
- Datos de test: https://huggingface.co/cagataydev/microduck-arena-springboard/blob/main/evaluation.json
- Checksums: https://huggingface.co/cagataydev/microduck-arena-springboard/blob/main/SHA256SUMS
- Replay: https://huggingface.co/cagataydev/microduck-arena-springboard/blob/main/replay.mp4
- Detalles del film: https://huggingface.co/cagataydev/microduck-arena-springboard/blob/main/film.json
- Resultados oficiales: https://huggingface.co/cagataydev/microduck-arena-springboard/blob/main/official.json
- Resumen de la prueba de campo: https://huggingface.co/cagataydev/microduck-arena-springboard/blob/main/field-check.json
- Replicación en arranques 37130951–37131974: https://huggingface.co/cagataydev/microduck-arena-springboard/blob/main/replication.json
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-springboard/tree/ded36606c0bbc50c93cb9e865694ad101bc9fee3
- Arena (pollen-robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABSN6XXY4G8GZW49PEE
- Replay de Springboard en la Arena: https://pollen-robotics-microduck-arena.hf.space/#/r/01MABSN6XXY4G8GZW49PEE
- Modelo comparable Aftershock: https://huggingface.co/cagataydev/microduck-arena-aftershock
