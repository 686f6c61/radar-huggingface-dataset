# cagataydev/microduck-arena-springboard

## Resumen

Springboard es una política de control (policy) para robótica simulada, publicada por el usuario cagataydev dentro del ecosistema MicroDuck Arena. No es un modelo de lenguaje: es un controlador entrenado para una prueba concreta de locomoción de un robot tipo pato en un circuito de 6 metros con paradas y arranques ("6 m Sock Heist"), con una fase de frenado cuando un "gigante" gira. El artefacto distribuido es un fichero ONNX que almacena pares estado-acción exitosos y los recupera por vecindad, con respaldo en un controlador PPO.

Su relevancia es acotada pero clara: sirve como referencia reproducible de una política de locomoción entrenada con PPO en MuJoCo (mjlab) y optimizada en Hugging Face Jobs, con resultados medidos y verificables (4,958 s de media en las cinco salidas estándar en Linux, 5/5 llegadas). El repositorio ocupa 0,0 GB y no declara licencia ni idiomas, lo que condiciona su reutilización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es una red neuronal de lenguaje: política de control con recuperación por vecindad sobre pares estado-acción almacenados en ONNX, con respaldo en un controlador PPO ("Dash Force PPO", el mismo de Aftershock) |
| Parámetros totales | No disponible (el artefacto es un fichero ONNX de recuperación, no se publica recuento de parámetros) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de texto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica / no disponible |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`), acompañado de `manifest.json`, `evaluation.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

La política se entrenó partiendo de controladores PPO propios de mjlab y optimizando trayectorias en MuJoCo sobre Hugging Face Jobs. Las búsquedas cubrieron aceleración del primer paso, contactos de frenado, movimiento alterno de patas en el rearranque y objetivos articulares en las últimas zancadas. Cada movimiento debía funcionar dentro de una carrera completa para incorporarse al controlador final. Ambos modelos (Springboard y su predecesor Aftershock) ensayaron las cinco salidas estándar con el circuito, la dinámica de actuadores y el calendario de luces de la Arena.

El ONNX resultante no ejecuta una inferencia neuronal convencional: almacena pares estado-acción exitosos y compara la orientación, articulaciones, objetivos previos y comando actual en vivo contra esos estados. Dentro de una distancia ponderada de 0,003 recupera la acción asociada; con peso unitario en la pose durante la postura inicial, y con peso 0,005 en pose y 0,75 en la acción previa cuando la norma del vector de acción anterior supera 1 (lo que permite más variación postural en secuencias ya establecidas). Fuera de ese radio recurre al controlador PPO de Dash Force. No recibe semilla ni calendario futuro de luces. Todos los comandos hacia delante positivos piden esprintar; el cero indica frenar. Los 21 ajustes de comando empataron en la primera salida.

## Capacidades

- Control de locomoción bípeda simulada para un robot tipo pato en un circuito de 6 m con paradas y arranques.
- Frenado controlado durante la fase de giro del "gigante": el giro dura 0,4 s y después se marca la posición del tronco; alejarse más de 30 mm durante la vigilancia termina la carrera.
- Rearranque tras la luz verde: en los primeros 0,4 s de la salida 2 cubrió 43,1 cm, frente a 31,8 cm de Aftershock.
- Gestión de comandos de velocidad: el comando hacia delante seleccionado es 0,20 m/s (entrada de control, independiente de la velocidad real); comando cero activa el frenado.
- Generalización limitada fuera de las cinco salidas estándar: 64/64 llegadas en ejecuciones adicionales en Linux, con media de 7,586 s.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Evaluación reproducible de políticas de locomoción: el repositorio incluye `evaluation.json`, `official.json`, `manifest.json` y `SHA256SUMS`, lo que permite reproducir la puntuación de 4,958 s en Linux y comparar contra Aftershock con las mismas salidas.
- Investigación en control con PPO y MuJoCo: sirve como punto de partida para estudiar cómo las fases de frenado y los contactos alternos de pata afectan al tiempo total de carrera en un circuito con paradas.
- Benchmark de transferencia entre máquinas: el autor documenta que en Apple silicon las cinco carreras usaron 1.367 acciones recuperadas y 0 del controlador PPO, y que Springboard cayó 10/10 veces en extensiones de un segundo; es un caso útil para medir sensibilidad al entorno de ejecución.
- Desarrollo de controladores híbridos recuperación-PPO: el mecanismo de radio de recuperación (0,003) con respaldo PPO es un patrón replicable para combinar trayectorias memorizadas con un controlador general.
- Validación de robustez ante perturbaciones de horario: el modelo no recibe el calendario futuro de luces, por lo que puede emplearse para probar políticas que reaccionan solo a la señal presente.
- Competición en MicroDuck Arena: la política está registrada en el Space de la Arena con una revisión de competición concreta, y puede compararse directamente con otras entradas del ranking.
- Docencia en robótica simulada: el vídeo de repetición, las tablas de deriva y los márgenes de 1,5 mm en la salida 1 ilustran de forma medible los compromisos entre velocidad y precisión de posicionamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (tiempos en segundos por salida; menor es mejor):

| Salida | Aftershock (s) | Springboard (s) | Springboard en Apple (s) | Primera marca (m) | Deriva (mm) |
|---|---:|---:|---:|---:|---:|
| 1 | 4,780 | 4,770 | 4,770 | 1,848 | 28,5 |
| 2 | 5,350 | 5,310 | 5,310 | 1,811 | 28,4 |
| 3 | 4,855 | 4,855 | 4,855 | 2,315 | 28,0 |
| 4 | 4,885 | 4,865 | 4,875 | 2,242 | 28,5 |
| 5 | 5,005 | 4,990 | 4,990 | 1,839 | 28,4 |

Resumen de métricas declaradas:

| Métrica | Valor |
|---|---|
| Resultado oficial | 4,958 s, 5/5 llegadas |
| Mejora media frente a Aftershock (Linux, 5 salidas) | 17 ms (mejora en 4 de 5) |
| Mayor mejora (salida 2) | 5,350 s a 5,310 s |
| Distancia en los primeros 0,4 s tras verde (salida 2) | 43,1 cm frente a 31,8 cm |
| Validación adicional en Linux | 64/64 llegadas, media 7,586 s |
| Comparación con Aftershock en esas 64 salidas | 64/64 pares con estado y tiempo idénticos |
| Margen mínimo dentro del radio de vigilancia | 1,5 mm (salida 1) |
| Resolución de medición del cruce en Linux | 5 ms (repetición muestreada cada 20 ms) |
| Diferencia mínima al segundo reloj | 130 ms |
| Extensiones de un segundo en Apple silicon | 10/10 caídas |

## Requisitos de hardware

- VRAM estimada: no disponible. El artefacto es un ONNX de recuperación de pares estado-acción y el repositorio ocupa 0,0 GB, por lo que no se requiere GPU para la recuperación en sí.
- GPU recomendadas: no se especifican. El entrenamiento se realizó con PPO en MuJoCo sobre Hugging Face Jobs; la inferencia documentada se ejecuta en Linux y en Apple silicon.
- Cabe en GPU de consumo: no hay datos de VRAM; el cuello de botella es la simulación física (MuJoCo) y la fidelidad del entorno, no la memoria de la GPU.
- Opciones de despliegue: ejecución del fichero `policy.onnx` con la librería `microduck` (etiqueta de librería del repositorio) dentro del entorno de simulación MicroDuck Arena; el Space `pollen-robotics/microduck-arena` aloja la evaluación oficial.
- Latencia y throughput: no disponibles como métricas de inferencia. Sí se documenta la resolución temporal del entorno: cruce medido en incrementos de 5 ms en Linux y poses muestreadas cada 20 ms en la repetición.
- Advertencia de portabilidad: en Apple silicon, pequeñas diferencias entre máquinas pueden sacar al pato del radio de recuperación y cambiar el resto de la carrera (1.367 acciones recuperadas y 0 del PPO en las cinco carreras medidas).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Springboard | Política de control (ONNX + respaldo PPO) | No disponible | No aplica | 4,958 s oficiales, 5/5; 64/64 en validación (7,586 s) | No disponible | Hugging Face, repo de 0,0 GB |
| Aftershock (`cagataydev/microduck-arena-aftershock`) | Política de control predecesora | No disponible | No aplica | 17 ms más lento de media en las 5 salidas; 64/64 idénticos en la validación adicional | No disponible | Hugging Face |
| Otras entradas de MicroDuck Arena | Políticas de control de la competición | No disponible | No aplica | Ranking en el Space de la Arena | Variable, no disponible | Space `pollen-robotics/microduck-arena` |

No se dispone de comparativas con modelos de lenguaje ni con políticas de locomoción ajenas al ecosistema MicroDuck Arena en la información proporcionada.

## Limitaciones y advertencias

- Alcance muy restringido: la política está ajustada a un circuito de 6 m, a la dinámica de actuadores y al calendario de luces de la Arena; no es un controlador general de locomoción.
- Generalización fuera de las cinco salidas estándar: el rendimiento cae de 4,958 s a una media de 7,586 s en las 64 ejecuciones adicionales, y el modelo no recibe semilla ni calendario futuro de luces.
- Sensibilidad al entorno de ejecución: en Apple silicon las cinco carreras dependieron por completo de la recuperación (0 acciones del PPO) y el modelo cayó 10/10 veces en extensiones de un segundo; diferencias entre máquinas pueden alterar el radio de recuperación.
- Restricción física dura: alejarse más de 30 mm de la marca durante la vigilancia de 0,4 s termina la carrera; el margen mínimo medido fue de 1,5 mm en la salida 1.
- Licencia no disponible: no se declara licencia, por lo que no puede asumirse uso comercial ni redistribución.
- Sin datos de parámetros, cuantización, idiomas ni benchmarks fuera del circuito: cualquier afirmación sobre eficiencia computacional o capacidades generales sería especulativa.
- Solo simulación: la model card indica explícitamente "Simulation only"; no hay evidencia de transferencia a hardware físico.
- El comando de 0,20 m/s es una entrada de control, no una velocidad real medida; no debe interpretarse como velocidad de desplazamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-springboard
- Política ONNX: https://huggingface.co/cagataydev/microduck-arena-springboard/blob/main/policy.onnx
- Manifest: https://huggingface.co/cagataydev/microduck-arena-springboard/blob/main/manifest.json
- Datos de evaluación: https://huggingface.co/cagataydev/microduck-arena-springboard/blob/main/evaluation.json
- Resultados oficiales de las cinco salidas: https://huggingface.co/cagataydev/microduck-arena-springboard/blob/main/official.json
- Checksums: https://huggingface.co/cagataydev/microduck-arena-springboard/blob/main/SHA256SUMS
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-springboard/tree/ded36606c0bbc50c93cb9e865694ad101bc9fee3
- Arena oficial: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABSN6XXY4G8GZW49PEE
- Modelo predecesor (Aftershock): https://huggingface.co/cagataydev/microduck-arena-aftershock
- Vídeo de repetición: https://huggingface.co/cagataydev/microduck-arena-springboard/resolve/main/replay.mp4
- Vídeo de vista previa: https://huggingface.co/cagataydev/microduck-arena-springboard/resolve/main/media/preview.mp4
- Simulación local: https://huggingface.co/cagataydev/microduck-arena-springboard/resolve/main/race.mp4
- Detalles del film: https://huggingface.co/cagataydev/microduck-arena-springboard/resolve/main/film.json
