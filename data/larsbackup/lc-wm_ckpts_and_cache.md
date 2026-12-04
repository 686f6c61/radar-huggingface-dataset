# larsbackup/LC-WM_ckpts_and_cache

## Resumen

LC-WM_ckpts_and_cache es un repositorio de artefactos de investigación publicado por el usuario larsbackup en Hugging Face. No contiene un modelo generativo al uso, sino los checkpoints y las cachés de características de LC-WM, un estudio temprano (septiembre de 2026) sobre la eficacia de predictores latentes de características futuras en distintos horizontes temporales dentro del contexto de conducción autónoma. El proyecto exploraba dos espacios de representación: uno geométrico (características del world model de conducción WA-JEPA) y otro semántico (características de imagen SigLIP).

La hipótesis del proyecto, un cruce entre ambos espacios a lo largo del horizonte de predicción, no se confirmó en una revisión estricta y el proyecto se detuvo. Por ello, el repositorio tiene valor como material de procedencia y reproducibilidad parcial, no como modelo listo para producción. Ocupa 16,1 GB repartidos en 2.081 ficheros, con los checkpoints (1,68 GB) y las cachés de características (14,4 GB) almacenados en sus rutas relativas originales.

El código, los registros y los resultados del proyecto no forman parte del repositorio, lo que limita seriamente su reutilización directa: los artefactos están, pero falta la lógica que los consume. El repositorio se distribuye con licencia "other" y hereda las restricciones de investigación no comercial de NAVSIM/OpenScene y nuPlan.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Predictores latentes sobre características preextraídas (WA-JEPA geométricas y SigLIP semánticas); no es un transformer generativo completo |
| Parámetros totales | no disponible (checkpoints pequeños; cifra exacta no publicada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en `.pt`, sin versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | other (hereda términos de investigación no comercial de NAVSIM/OpenScene/nuPlan) |
| Formato de pesos | PyTorch `.pt` (checkpoints); cachés en `.npz`, índices en `.parquet` y `.pkl` |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo único sino un conjunto de predictores latentes entrenados sobre características preextraídas de fotogramas de NAVSIM. En el espacio geométrico se usan latentes de paso de WA-JEPA de 512 dimensiones; en el espacio semántico, características SigLIP de 1.152 dimensiones. Se incluye además un tercer espacio de características, ReCogDrive-VLM de 1.536 dimensiones, empleado como referencia. Los predictores se organizan en tres variantes por espacio (`s0`, `v21`, `v21r`), cada una entrenada durante 20 épocas, con `best.pt`, `last.pt`, estadísticas de normalización (`feat_stats.npz`) e historial de MSE de entrenamiento y validación por época.

Junto a los predictores se publican dos probes pequeños (15 épocas) que leen un mapa de ocupación BEV a partir de las características predichas, con historial de IoU y BCE de validación. Las diferencias precisas entre las variantes `s0`, `v21` y `v21r` las define el código del proyecto, que no se incluye. No hay información sobre volumen de tokens de entrenamiento, composición del dataset más allá de los fotogramas de NAVSIM, ni sobre RLHF/DPO, ya que no se trata de un modelo de lenguaje.

## Capacidades

- Predicción latente de características futuras en dos espacios (geométrico WA-JEPA y semántico SigLIP) a distintos horizontes temporales.
- Lectura de ocupación BEV a partir de características predichas mediante los probes incluidos.
- Evaluación de planificadores sobre NAVSIM navtest: el repositorio incluye tablas de PDM score de planificadores de reserva y de salidas de WA-JEPA.
- Índices de escenas, posiciones, segmentos y trayectorias de referencia de las escenas de NAVSIM utilizadas.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.
- No incluye visión, audio ni modo de razonamiento; las características visuales son entradas precalculadas, no capacidades del artefacto.

## Casos de uso

- Reproducción parcial de experimentos de predicción latente: los checkpoints y las cachés permiten recalcular MSE de validación sobre los mismos fotogramas, aunque sin el código original habrá que reconstruir el pipeline de carga.
- Estudio de representaciones para world models de conducción: comparar la utilidad de características geométricas (WA-JEPA) frente a semánticas (SigLIP) en tareas de predicción futura.
- Investigación sobre probes de ocupación BEV: los probes `probe_geo` y `probe_sem` sirven como punto de partida para evaluar cuánta información espacial conservan las características predichas.
- Análisis de planificadores en NAVSIM: las tablas de PDM score y los ficheros de submission permiten contrastar planificadores de reserva con salidas de WA-JEPA sobre navtest.
- Construcción de índices de escenas reutilizables: los `.parquet` de anclajes, posiciones y segmentos, junto con `token2logpos.pkl` y las trayectorias de referencia, pueden reutilizarse para montar evaluaciones propias sobre las mismas escenas.
- Auditoría de procedencia y reproducibilidad: `manifest.tsv` con tamaño y sha256 de cada fichero facilita verificar la integridad de la descarga y documentar el origen de los artefactos en un artículo o informe.
- Docencia o experimentación con cachés de características: las 844 entradas `.npz` por espacio permiten practicar el entrenamiento de predictores ligeros sin necesidad de ejecutar los modelos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye historiales de entrenamiento (`history.json` con MSE por época e IoU/BCE de validación de los probes) y tablas de PDM score sobre NAVSIM navtest, pero la model card no reporta cifras concretas ni comparaciones con otros métodos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los checkpoints son pequeños (1,68 GB en total para todos los predictores y probes), por lo que cabrían holgadamente en cualquier GPU consumer, pero la carga requiere conocer la arquitectura definida en el código no incluido.
- GPU recomendadas: no disponible. Para procesar las cachés de características no se necesita GPU; para reentrenar predictores sobre ellas basta una GPU de gama media.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el tamaño reducido de los checkpoints, aunque no se puede confirmar sin el código.
- Opciones de despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje. El uso previsto es PyTorch con carga manual de los `.pt` y lectura de los `.npz`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (predictores latentes de características para world models de conducción) con los que establecer una comparación de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El proyecto se detuvo porque su hipótesis principal (el cruce entre espacios geométrico y semántico a lo largo del horizonte) no se confirmó en una revisión estricta; los artefactos no representan un resultado validado.
- El código, los registros y los resultados no están incluidos: sin ellos, la reutilización de los checkpoints exige reconstruir el pipeline de carga y las diferencias entre las variantes `s0`, `v21` y `v21r`.
- Licencia "other" con herencia de los términos de investigación no comercial de NAVSIM/OpenScene y nuPlan: el uso comercial de las características, índices, trayectorias y tablas de puntuación derivadas está restringido.
- Los modelos que generaron las características (WA-JEPA, SigLIP, ReCogDrive) son de terceros, con sus propias licencias, y no se incluyen en el repositorio.
- 22 ficheros de texto pequeños y los argumentos serializados de seis checkpoints contienen rutas absolutas del servidor original; son solo procedencia, pero conviene revisarlas antes de publicar derivados.
- No hay información sobre sesgos, alucinación o cobertura idiomática porque el artefacto no es un modelo de lenguaje; esas categorías de riesgo no aplican directamente.
- El repositorio se publicó en diciembre de 2026 con cero descargas y cero likes, sin validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/larsbackup/LC-WM_ckpts_and_cache
- No se han encontrado en la búsqueda web papers, blogs, repositorios de código ni demos adicionales asociados al proyecto.
