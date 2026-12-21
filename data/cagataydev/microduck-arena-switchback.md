# cagataydev/microduck-arena-switchback

## Resumen

Switchback es una política de control para robótica (pipeline `robotics`) publicada por el usuario cagataydev dentro del ecosistema MicroDuck Arena. No es un modelo de lenguaje: se trata de un grafo ONNX de control motriz entrenado para completar el circuito de simulación "1.5 m Hill Climb" de MicroDuck Arena, una competición de locomoción simulada en MuJoCo. El modelo deriva de dos políticas previas: `jrubiosainz/hill-d18-s4-s3-6b4cc14d-20261218-sealed` (de la que hereda el enfoque y los estados iniciales) y `cagataydev/microduck-arena-ridgeline` (de la que reutiliza la red de retroalimentación).

La política combina secuencias motrices optimizadas offline en MuJoCo con un controlador PPO separado que se activa en estados no familiares. El resultado oficial declarado es de 0,739 s de media con 5/5 finalizaciones sobre los cinco puntos de salida estándar del circuito, y 1.020/1.024 finalizaciones en una prueba independiente de 1.024 salidas nuevas.

Su relevancia es acotada pero clara: demuestra un flujo de trabajo reproducible de optimización de políticas robóticas en simulación (hill climbing sobre objetivos articulares, destilación a ONNX, validación con bootstrap emparejado) y expone de forma explícita las limitaciones de generalización de las políticas sobreajustadas al circuito de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control híbrida: red de retroalimentación PPO (Ridgeline) combinada con secuencias de acciones motrices precomputadas; exportada como grafo ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control con observaciones por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 (según LICENSE y NOTICE del repositorio) |
| Formato de pesos | ONNX (`policy.onnx`) |

Otros datos técnicos relevantes: frecuencia de control de 50 Hz, 14 objetivos articulares por paso, entrada de observación compuesta por gravedad proyectada, ángulos articulares y acción previa, umbral de distancia ponderada de 0,003 para usar la acción motriz memorizada en lugar de PPO.

## Arquitectura y entrenamiento

La política es un sistema de dos capas. Por un lado, un conjunto de secuencias de objetivos articulares (14 objetivos por paso a 50 Hz) optimizadas en MuJoCo mediante búsqueda tipo hill climbing sobre ventanas solapadas, partiendo de los estados iniciales proporcionados por el modelo base de jrubiosainz. La selección de candidatos se hizo maximizando velocidad de finalización, orientación del tronco y holgura respecto al suelo sobre los cinco puntos de salida estándar. Por otro, una red de retroalimentación PPO (la política Ridgeline del mismo autor) que se consulta cuando el estado observado se aleja de las observaciones registradas: si la distancia ponderada entre la observación actual y las grabadas es inferior a 0,003, se emite la acción motriz correspondiente; en caso contrario, se delega en PPO.

El entrenamiento se ejecutó en MuJoCo sobre Hugging Face Jobs. El grafo ONNX final se puede reconstruir de forma determinista con `python source/rebuild.py` usando NumPy 2.4.1 y ONNX 1.23.0, y el script verifica el SHA-256 del resultado contra el fichero de evaluación. La política no acepta semilla como entrada. El autor documenta además los cambios respecto a la política inicial (entre 22 y 31 pasos de control actualizados y entre 192 y 360 objetivos modificados por salida) y una comparación independiente contra la política líder del evento usando 10.000 remuestreos bootstrap emparejados.

## Capacidades

- Control locomotor en simulación: completa el circuito "1.5 m Hill Climb" de MicroDuck Arena con 5/5 finalizaciones sobre los puntos de salida estándar.
- Control reactivo en estados no familiares mediante el controlador PPO acoplado.
- Ejecución determinista: sin entrada de semilla, el mismo estado produce la misma acción.
- Reproducibilidad verificable: reconstrucción del grafo ONNX con comprobación de SHA-256.
- Evaluación estadística incorporada: intervalos de confianza bootstrap emparejados sobre 1.024 salidas nuevas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es una política de control numérico, no un modelo de lenguaje.

## Casos de uso

- Benchmark de locomoción simulada: usar la política como referencia de velocidad en el circuito Hill Climb de MicroDuck Arena, comparando tiempos de finalización y tasas de éxito frente a otras políticas del mismo evento.
- Estudio de sobreajuste en políticas de control: comparar el rendimiento en los cinco puntos de salida de entrenamiento (0,739 s) con el rendimiento en 256 salidas nuevas (mismos resultados que Ridgeline, 252/256 finalizaciones), lo que ilustra cómo una política puede especializarse en el circuito de entrenamiento sin mejorar la generalización.
- Línea base para investigación en optimización de trayectorias: el pipeline de hill climbing sobre objetivos articulares en MuJoCo sirve como punto de partida reproducible para experimentar con ventanas solapadas y criterios de selección multiobjetivo (tiempo, orientación, holgura).
- Validación de pipelines de exportación ONNX: el repositorio incluye script de reconstrucción con verificación de checksum, útil como plantilla para auditar que un grafo exportado corresponde exactamente a la política evaluada.
- Docencia en robótica simulada: el material (vídeos, manifiesto, ficheros de evaluación, comparativas) permite explicar conceptos de control híbrido entre política aprendida y controlador de respaldo.
- Integración en entornos de simulación propios: al ser un grafo ONNX sin dependencias de framework de entrenamiento, puede cargarse en un runner compatible con el formato de observación documentado (gravedad proyectada, ángulos articulares, acción previa) para pruebas de locomoción en MuJoCo.

## Benchmarks y rendimiento

| Metrica | Switchback | jrubiosainz (líder del evento) |
|---|---:|---:|
| Resultado oficial (5 salidas estándar) | 0,739 s | 0,735 s |
| Finalizaciones en 1.024 salidas nuevas | 1.020/1.024 | 745/1.024 |
| Mediana en éxitos (1.024 salidas) | 1,075 s | 0,845 s |
| Media con penalizaciones (1.024 salidas) | 1,311 s | 16,975 s |
| Tiempo estimado ahorrado (bootstrap 95 %) | +15,664 s (IC +14,053 a +17,285 s) | — |

| Metrica | Switchback | Ridgeline |
|---|---:|---:|
| Resultado estándar | 0,739 s | 1,069 s |
| Finalizaciones en 256 salidas nuevas | 252/256 | 252/256 |
| Mediana | 1,070 s | 1,070 s |
| Todas las salidas (con penalizaciones) | 2,001 s | 2,001 s |

Validación previa al envío en Linux: 0,739 s sobre las cinco salidas estándar (5/5 finalizaciones); validación separada con 253/256 finalizaciones y media de 1,773 s. Cada fallo cuenta como 60 s de penalización. Las semillas usadas en la comparación independiente van de 82401501 a 82402524; las de la comparación posterior al envío, de 97534151 a 97534406. Runner 5 sobre Linux x86-64.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el artefacto principal es un grafo ONNX de política de control, por lo que la huella de memoria es muy reducida (órdenes de kilobytes a pocos megabytes).
- GPU recomendadas: no se especifican; el autor menciona una ejecución de ensayo en Apple silicon y evaluaciones en Linux x86-64. Al ser inferencia de política a 50 Hz, cualquier CPU moderna o GPU de gama baja es suficiente.
- Cabe en GPU de consumo: sí, con margen amplio; no requiere acelerador dedicado.
- Opciones de despliegue: carga directa del grafo ONNX mediante ONNX Runtime o cualquier runtime compatible; el repositorio incluye `policy.onnx`, `manifest.json` y el script `source/rebuild.py` para reconstrucción y verificación.
- Latencia y throughput: no disponibles de forma explícita; la frecuencia de control del entorno es de 50 Hz (20 ms por paso) con 14 objetivos articulares por paso.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado oficial | Finalizaciones (1.024 salidas) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Switchback (cagataydev) | Política ONNX híbrida (secuencias + PPO) | 0,739 s | 1.020/1.024 | Apache 2.0 | Hugging Face |
| jrubiosainz hill-d18-s4-s3-6b4cc14d | Política base del evento | 0,735 s | 745/1.024 | Apache 2.0 | Hugging Face |
| Ridgeline (cagataydev) | Política de retroalimentación PPO | 1,069 s | 252/256 (en 256 salidas) | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables fuera de los citados en la información proporcionada.

## Limitaciones y advertencias

- Especialización excesiva en el circuito: el resultado de 0,739 s es específico del circuito de entrenamiento; en 256 salidas nuevas, Switchback y Ridgeline producen resultados idénticos (252/256, mediana 1,070 s), lo que indica que la ventaja de velocidad no se transfiere fuera de las salidas conocidas.
- Riesgo de vuelco: el autor advierte explícitamente de que el circuito estándar premia la velocidad y que la política puede volcar inmediatamente después de cruzar la línea.
- Solo simulación: el modelo está entrenado y validado únicamente en MuJoCo; no hay evidencia de transferencia a hardware real.
- Sin entrada de semilla: el comportamiento es determinista, lo que limita la diversidad de trayectorias ante perturbaciones no modeladas.
- Dependencia de estados familiares: fuera del umbral de distancia ponderada de 0,003, la política delega en PPO, cuyo rendimiento no se detalla por separado.
- Licencia: el repositorio declara Apache 2.0 en LICENSE y NOTICE, aunque el campo de licencia de la ficha de Hugging Face aparece como "no disponible"; conviene verificar los ficheros del repositorio antes de uso comercial.
- Idiomas y sesgos: no aplican al no ser un modelo de lenguaje; no hay información sobre sesgos de otro tipo.
- Ausencia de métricas de hardware: no se publican latencias, throughput ni requisitos de VRAM medidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-switchback
- Política ONNX: https://huggingface.co/cagataydev/microduck-arena-switchback/blob/main/policy.onnx
- Manifiesto: https://huggingface.co/cagataydev/microduck-arena-switchback/blob/main/manifest.json
- Datos de evaluación: https://huggingface.co/cagataydev/microduck-arena-switchback/blob/main/evaluation.json
- Checksums: https://huggingface.co/cagataydev/microduck-arena-switchback/blob/main/SHA256SUMS
- Resultado oficial: https://huggingface.co/cagataydev/microduck-arena-switchback/blob/main/official.json
- Comparación independiente: https://huggingface.co/cagataydev/microduck-arena-switchback/blob/main/leader-check.json
- Comparación posterior al envío: https://huggingface.co/cagataydev/microduck-arena-switchback/blob/main/comparison.json
- Licencia: https://huggingface.co/cagataydev/microduck-arena-switchback/blob/main/LICENSE
- Atribución y cambios: https://huggingface.co/cagataydev/microduck-arena-switchback/blob/main/NOTICE
- Ficheros de reconstrucción: https://huggingface.co/cagataydev/microduck-arena-switchback/tree/main/source
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-switchback/tree/6ac9dfdd0af32babeb48092bb3b8b49dbf207960
- Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABEF8ZMFKWP30RYE8GR
- Modelo base jrubiosainz: https://huggingface.co/jrubiosainz/hill-d18-s4-s3-6b4cc14d-20261218-sealed
- Modelo base Ridgeline: https://huggingface.co/cagataydev/microduck-arena-ridgeline
