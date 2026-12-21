# cagataydev/microduck-arena-afterburner

## Resumen

Afterburner es una política de control robótico especializada para el entorno de simulación MicroDuck Arena, concretamente en la modalidad de sprint de 2 metros. Lo desarrolla el usuario de Hugging Face cagataydev y se distribuye como un grafo ONNX de 0,0 GB, pensado para ejecutarse en el simulador MuJoCo a 50 Hz. No es un modelo de lenguaje: es una política de control (policy) que genera objetivos articulares para un robot tipo MicroDuck, con 14 objetivos por paso de control.

El modelo se construye como un merge de dos políticas previas: jrubiosainz/microduck-sprint-d18 (licencia Apache 2.0) y cagataydev/microduck-arena-overdrive. Combina secuencias de movimiento optimizadas en MuJoCo con una red de retroalimentación PPO que actúa cuando el estado observado se aleja de las trayectorias registradas. Su resultado oficial en la Arena es de 0,816 s con 5/5 finalizaciones sobre los cinco arranques estándar.

Su relevancia es acotada pero clara: demuestra una estrategia híbrida de control (trayectorias grabadas + PPO para estados no familiares) aplicada a un benchmark de robótica simulado, con evaluación reproducible mediante scripts, checksums y comparaciones estadísticas frente al líder del evento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control híbrida: secuencias de objetivos articulares optimizadas en MuJoCo combinadas con red de retroalimentación PPO; exportada como grafo ONNX |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica; política de control por pasos) |
| Tipos de cuantizacion | No disponible (no aplica; exportación ONNX) |
| Idiomas soportados | No disponibles (no aplica; modelo de robótica) |
| Licencia | Apache 2.0 (según LICENSE y NOTICE del repositorio; el campo de licencia de la ficha de HF figura como no disponible) |
| Formato de pesos | ONNX (policy.onnx) |
| Frecuencia de control | 50 Hz, 14 objetivos articulares por paso |
| Pipeline | robotics |
| Libreria | microduck |
| Modelo base | jrubiosainz/microduck-sprint-d18 y cagataydev/microduck-arena-overdrive (relación: merge) |
| Tamaño del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

La política no es una red neuronal única de extremo a extremo, sino un sistema compuesto. Por un lado, contiene secuencias de objetivos articulares optimizadas en MuJoCo sobre Hugging Face Jobs, variando 14 objetivos articulares en ventanas solapadas. La selección de candidatos se hizo por tiempo de finalización, orientación del tronco y holgura respecto al suelo en los cinco arranques estándar. Por otro, incorpora la red de retroalimentación PPO de Overdrive: el grafo ONNX compara gravedad proyectada, ángulos articulares y acción previa con observaciones grabadas; si la distancia ponderada es inferior a 0,003, aplica la acción motora correspondiente a la trayectoria grabada, y en cualquier otro estado recurre a PPO.

El punto de partida fue jrubiosainz/microduck-sprint-d18 (Apache 2.0), del que se heredan enfoque y estados iniciales. La reconstrucción del grafo ONNX es reproducible con `python source/rebuild.py` usando NumPy 2.4.1 y ONNX 1.23.0, y se verifica mediante SHA-256 contra la evaluación. No se especifican en la información disponible el número de tokens de entrenamiento (no aplica), la composición del dataset ni si hubo RLHF o DPO, dado que no es un modelo de lenguaje.

## Capacidades

- Control de locomoción en simulación para el sprint de 2 metros de MicroDuck Arena, entrenado sobre los cinco arranques de puntuación.
- Ejecución de trayectorias motoras optimizadas con 14 objetivos articulares por paso a 50 Hz.
- Conmutación automática a una política PPO ante estados no familiares mediante umbral de distancia ponderada de 0,003.
- Desplazamiento a velocidad de consigna de 1,20 m/s (entrada de control, independiente de la velocidad real).
- Capacidad de finalizar el recorrido en 5/5 arranques estándar y 254/256 arranques en validación.
- No dispone de generación de texto, visión, tool calling, agentes, capacidades multilingües ni modo de razonamiento: no es un modelo de lenguaje.
- Restricción explícita de uso: solo simulación ("simulation only").

## Casos de uso

- Evaluación de políticas de locomoción en benchmarks simulados: sirve como referencia reproducible en MicroDuck Arena, con scripts de reconstrucción y checksums que permiten verificar el grafo antes de puntuar.
- Investigación en control híbrido trayectoria + PPO: permite estudiar cuándo conviene ejecutar una trayectoria grabada y cuándo delegar en la red de retroalimentación, ajustando el umbral de distancia de 0,003.
- Comparación estadística de políticas: el repositorio incluye comparaciones con bootstrap pareado (10.000 remuestreos, intervalos de confianza al 95 %) sobre 1.024 arranques nuevos, útil como metodología de evaluación rigurosa.
- Reproducción de resultados de competición: el modelo permite reproducir la puntuación oficial de 0,816 s en Linux x86-64 con Arena runner 5 y las semillas documentadas.
- Desarrollo de políticas derivadas: al ser un merge con licencia Apache 2.0 y con archivos de reconstrucción, puede servir de base para optimizar nuevas secuencias motoras en MuJoCo.
- Análisis de robustez ante arranques no vistos: los datos de 256 arranques adicionales (254/256 finalizaciones, media de 1,489 s con penalizaciones) permiten estudiar la generalización fuera del curso de entrenamiento.

## Benchmarks y rendimiento

| Métrica | Afterburner | Overdrive (base) | jrubiosainz (líder del evento) |
|---|---:|---:|---:|
| Puntuación oficial (5 arranques) | 0,816 s | 1,099 s | 0,811 s |
| Finalizaciones (5 arranques) | 5/5 | No disponible | No disponible |
| Finalizaciones (1.024 arranques nuevos) | 1019/1024 | No disponible | 1018/1024 |
| Mediana en éxitos (1.024 arranques) | 1,105 s | No disponible | 1,040 s |
| Media con penalizaciones (1.024 arranques) | 1,349 s | No disponible | 1,330 s |
| Finalizaciones (256 arranques nuevos) | 254/256 | 254/256 | No disponible |
| Mediana (256 arranques) | 1,105 s | 1,105 s | No disponible |
| Todos los arranques (256) | 1,489 s | 1,489 s | No disponible |
| Validación Linux (256 arranques) | 254/256, media 1,493 s | No disponible | No disponible |

Notas de los datos proporcionados: cada fallo cuenta como 50 s. En la comparación independiente con el líder del evento, el tiempo estimado ahorrado por Afterburner fue de -0,019 s de media, con intervalo bootstrap pareado al 95 % de -0,308 a +0,269 s; como el intervalo incluye cero, la diferencia media es inconcluyente. En los 256 arranques posteriores al envío, Overdrive y Afterburner produjeron puntuaciones y resultados idénticos en todos los arranques; la ventaja de 0,816 s es específica del curso de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,0 GB y el grafo ONNX es de tamaño reducido, por lo que la inferencia no requiere GPU dedicada en la práctica.
- GPU recomendadas: no disponibles. La evaluación oficial se ejecutó en Linux x86-64 con Arena runner 5; el clip de vista previa se grabó en Apple silicon.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna e incluso en CPU, dado el tamaño del artefacto (0,0 GB).
- Opciones de despliegue: ejecución del grafo ONNX con ONNX Runtime; reconstrucción con `python source/rebuild.py` (NumPy 2.4.1, ONNX 1.23.0); simulación en MuJoCo a 50 Hz.
- Latencia y throughput estimados: no disponibles. Se conoce la frecuencia de control de 50 Hz y que la política fija 14 objetivos por paso.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación oficial | Finalizaciones (1.024 arranques) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Afterburner (cagataydev) | Política híbrida trayectoria + PPO, ONNX | 0,816 s | 1019/1024 | Apache 2.0 (según LICENSE) | Hugging Face, repo público |
| Overdrive (cagataydev) | Política base del merge | 1,099 s | No disponible | No disponible | Hugging Face, repo público |
| microduck-sprint-d18 (jrubiosainz) | Política base del merge | No disponible | No disponible | Apache 2.0 | Hugging Face, repo público |
| Política de jrubiosainz en el evento | Política del líder | 0,811 s | 1018/1024 | No disponible | Arena de Hugging Face |

## Limitaciones y advertencias

- Restricción de uso: el modelo es "simulation only"; no hay evidencia de transferencia a hardware real.
- Sobreajuste al curso de entrenamiento: la ventaja de 0,816 s solo se manifiesta en los cinco arranques estándar; en 256 arranques nuevos rinde igual que Overdrive (254/256, 1,489 s con penalizaciones).
- Inestabilidad posterior a la línea de meta: la model card advierte que la política puede volcar inmediatamente después de cruzar la línea, ya que el curso premia la velocidad.
- Comparación con el líder del evento no concluyente: la diferencia media de -0,019 s tiene un intervalo al 95 % de -0,308 a +0,269 s, que incluye cero.
- Dependencia de umbrales: la conmutación a PPO depende de un umbral de distancia ponderada de 0,003, sensible a la fidelidad de las observaciones.
- Licencia: el campo de licencia de la ficha de Hugging Face figura como no disponible, aunque el repositorio incluye LICENSE Apache 2.0 y NOTICE con atribución; conviene verificar antes de uso comercial.
- Idiomas y sesgos: no aplica (no es un modelo de lenguaje); no hay información sobre sesgos.
- Riesgo de alucinación: no aplica en el sentido habitual; el riesgo equivalente es la divergencia entre la trayectoria grabada y el estado real, mitigada parcialmente por la red PPO.
- Reproducibilidad dependiente del entorno: la reconstrucción exige versiones concretas (NumPy 2.4.1, ONNX 1.23.0) y la evaluación oficial depende de Arena runner 5 en Linux x86-64.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-afterburner
- Modelo base Overdrive: https://huggingface.co/cagataydev/microduck-arena-overdrive
- Modelo base microduck-sprint-d18: https://huggingface.co/jrubiosainz/microduck-sprint-d18
- Arena de MicroDuck: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABEEVNPJ4RBTRAAS6XE
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-afterburner/tree/886f8f44c0ec31beffa03b785cc29f3ab0204485
- Política ONNX: https://huggingface.co/cagataydev/microduck-arena-afterburner/resolve/main/policy.onnx
- Manifiesto: https://huggingface.co/cagataydev/microduck-arena-afterburner/resolve/main/manifest.json
- Datos de evaluación: https://huggingface.co/cagataydev/microduck-arena-afterburner/resolve/main/evaluation.json
- Checksums: https://huggingface.co/cagataydev/microduck-arena-afterburner/resolve/main/SHA256SUMS
- Resultados oficiales: https://huggingface.co/cagataydev/microduck-arena-afterburner/resolve/main/official.json
- Comparación con el líder: https://huggingface.co/cagataydev/microduck-arena-afterburner/resolve/main/leader-check.json
- Comparación posterior al envío: https://huggingface.co/cagataydev/microduck-arena-afterburner/resolve/main/comparison.json
- Vídeo de vista previa: https://huggingface.co/cagataydev/microduck-arena-afterburner/resolve/main/media/preview.mp4
- Replay: https://huggingface.co/cagataydev/microduck-arena-afterburner/resolve/main/replay.mp4
- Archivos de reconstrucción: https://huggingface.co/cagataydev/microduck-arena-afterburner/tree/main/source
- Licencia: https://huggingface.co/cagataydev/microduck-arena-afterburner/resolve/main/LICENSE
- Atribución y cambios: https://huggingface.co/cagataydev/microduck-arena-afterburner/resolve/main/NOTICE
