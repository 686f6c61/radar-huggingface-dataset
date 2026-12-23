# braindecode/ndt2-indy-pretrained

## Resumen

NDT2-Indy-Pretrained es un punto de control multi-sesion de Neural Data Transformer 2 (NDT2), un modelo fundacional para actividad neuronal de spikes intracorticales publicado por Ye et al. en NeurIPS 2023 y redistribuido en formato compatible con `braindecode` por el proyecto braindecode. El modelo es un autoencoder enmascarado de conteos de spikes agrupados en bins de 20 ms, preentrenado sobre 32 sesiones de grabacion de la corteza motora primaria (M1) del mono Indy durante una tarea de alcance a objetivos aleatorios.

El checkpoint redistribuido contiene 3.316.424 parametros y mantiene los valores bit a bit respecto al checkpoint original de los autores ("Indy multisession RTT", epoch 630), con los tensores renombrados para coincidir con `braindecode.models.NDT2` (braindecode 2.2 o superior). Su relevancia actual radica en que permite reutilizar un codificador preentrenado de spikes para decodificacion de movimiento en interfaces cerebro-maquina (BCI) sin entrenar desde cero, con resultados verificados de R² medio de 0.720 en velocidad de mano sobre sesiones no vistas.

La arquitectura trabaja sobre ventanas de 1 s (50 bins de 20 ms) y 96 canales de electrodos; el decodificador de comportamiento no viene preentrenado y debe ajustarse a la sesion concreta antes de usarse en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (autoencoder enmascarado de conteos de spikes; NDT2, Ye et al. 2023) |
| Parametros totales | 3.316.424 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 50 bins de 20 ms (ventana de 1 s en el preentrenamiento) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no aplica (entrada numerica: conteos de spikes) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` + `config.json`) |

## Arquitectura y entrenamiento

NDT2 es un transformer con autoencoder enmascarado (masked autoencoder) sobre conteos de spikes agrupados. La entrada es un tensor `(batch, n_chans, n_times)` de conteos de spikes en bins de 20 ms; el codificador proyecta los conteos mediante `count_embedding` y suma embeddings temporales (`encoder.time_embedding`) y espaciales (`encoder.space_embedding`), ademas de embeddings de sesion y de sujeto (`session_embedding`, `subject_embedding`, con sus indicadores `session_kind` y `subject_kind`). El objetivo de preentrenamiento es reconstruir las tasas de disparo logaritmicas de los parches enmascarados mediante `rate_decoder` y `rate_layer`. El codificador devuelve caracteristicas de dimension `(batch, n_times, 256)`.

El preentrenamiento se realizo sobre 32 grabaciones de la corteza motora M1 del mono Indy en una tarea de alcance a objetivos aleatorios (datos de Zenodo 3854034). El checkpoint original es la ejecucion de W&B `uych1wae`, epoch 630, del checkpoint "Indy multisession RTT" enlazado por los autores. La redistribucion renombra los 108 tensores sin modificar valores ni descartar ninguno. La verificacion reportada confirma igualdad bit a bit con la fuente, coincidencia con `BrainBertInterface` del repositorio `joel99/context_general_bci` (commit `0b3acbc`) dentro de 1e-14 en float64 y 1e-5 en float32, y sensibilidad del resultado a perturbaciones de 1e-3 en cualquier tensor individual. No se documenta en la informacion disponible el uso de RLHF o DPO, ni el numero total de tokens de entrenamiento.

## Capacidades

- Codificacion de actividad neuronal intracortical: procesa conteos de spikes de hasta 96 canales en ventanas de 1 s.
- Reconstruccion de tasas de disparo (`model.reconstruct`) de parches enmascarados, objetivo de preentrenamiento.
- Extraccion de caracteristicas del codificador (`model(x, return_features=True)["features"]`) de dimension 256 por paso temporal.
- Decodificacion de velocidad de mano tras ajuste fino de la cabeza de comportamiento (`query_token`, `behavior_decoder`, `final_layer`), que se inicializan aleatoriamente.
- Soporte de multiples sesiones mediante `session_ids` (32 sesiones de preentrenamiento) y embeddings de sujeto.
- Uso como modelo fundacional: transferencia a sesiones nuevas reiniciando el embedding de sesion.
- No dispone de generacion de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso; no es un modelo de lenguaje.

## Casos de uso

- Decodificacion de movimiento en interfaces cerebro-maquina: tras ajustar la cabeza de comportamiento con unos cientos de ensayos de la sesion, el modelo predice velocidad de mano a partir de spikes de M1, con R² medio de 0.720 en sesiones no vistas.
- Transferencia entre sesiones en BCI: reiniciando `session_embedding.weight[0]` y ajustando solo la cabeza de decodificacion, se reutiliza el codificador preentrenado para una sesion nueva sin reentrenar desde cero.
- Extraccion de representaciones para analisis neurocientifico: las caracteristicas de 256 dimensiones por paso temporal sirven como entrada para clasificadores de estado motor, analisis de poblaciones neuronales o clustering de ensayos.
- Deteccion de cambios de regimen neural: el error de reconstruccion de `model.reconstruct` sobre ventanas enmascaradas puede usarse como senal de anomalia o de cambio en la actividad de la poblacion.
- Simulacion y aumento de datos: reconstruir tasas de disparo de parches enmascarados permite generar ventanas sinteticas coherentes con la dinamica aprendida para aumentar conjuntos de entrenamiento pequenos.
- Investigacion reproducible en neurotecnologia: al estar los pesos verificados bit a bit frente al checkpoint original y con nombres compatibles con `braindecode 2.2+`, sirve como referencia para replicar resultados del paper de NDT2.
- Desarrollo de prototipos de calibracion rapida: con 300 ensayos por sesion se alcanza el rendimiento reportado, lo que permite evaluar viabilidad de un decodificador en minutos de datos etiquetados.

## Benchmarks y rendimiento

| Metrica | NDT2-Indy-Pretrained | NDT2 multi-sesion del paper (Fig. 3, unsorted) |
|---|---|---|
| R² medio en velocidad de mano (300 ensayos por sesion no vista, 3 semillas) | 0.720 | 0.712 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3.316.424 parametros en float32 el peso ocupa aproximadamente 13 MB, por lo que la memoria dominante es la de activaciones y lotes.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna (por ejemplo RTX 3060 o superior) es suficiente.
- Cabe en GPU consumer: si, con margen amplio; el modelo es de escala muy pequena.
- Opciones de despliegue: libreria `braindecode` (2.2 o superior) con PyTorch; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NDT2-Indy-Pretrained (este) | 3.316.424 | 50 bins de 20 ms, hasta 96 canales | R² 0.720 en velocidad de mano (3 semillas) | MIT | Hugging Face (`braindecode/ndt2-indy-pretrained`) |
| NDT2 multi-sesion original (Ye et al.) | no disponible | 50 bins de 20 ms | R² 0.712 (Fig. 3, unsorted) | MIT (repositorio de autores) | Google Drive / W&B de los autores |
| BrainBertInterface (`context_general_bci`, commit `0b3acbc`) | no disponible | misma entrada de spikes | salidas equivalentes a `NDT2.reconstruct` | MIT | GitHub `joel99/context_general_bci` |

No se dispone en la informacion proporcionada de comparativas con otros modelos fundacionales de spikes (por ejemplo, POYO o Neural Data Transformer 1) ni de sus cifras.

## Limitaciones y advertencias

- El decodificador de comportamiento no esta preentrenado: `query_token`, `behavior_decoder` y `final_layer` se inicializan aleatoriamente y requieren ajuste fino en la sesion antes de cualquier uso predictivo.
- Entrenado exclusivamente con datos de un unico sujeto (mono Indy) y una unica tarea (alcance a objetivos aleatorios); la generalizacion a otros sujetos, tareas o areas corticales no esta documentada.
- La entrada debe respetar el formato exacto: conteos de spikes en bins de 20 ms, un canal por electrodo (96 canales en el orden de los ficheros de grabacion) y ventanas de 1 s (50 bins).
- `session_ids` solo acepta las 32 sesiones de preentrenamiento listadas; para sesiones nuevas hay que reiniciar el embedding de sesion y ajustar.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de extrapolacion incorrecta si la distribucion de spikes de la sesion objetivo difiere de la de preentrenamiento.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero no se documentan garantias de idoneidad clinica ni regulatorias para uso en dispositivos medicos.
- No se documentan sesgos demograficos ni linguisticos porque el modelo no procesa texto ni imagenes; el sesgo relevante es el de dominio (un solo animal, una sola tarea).
- El repositorio ocupa 0.0 GB y registra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/ndt2-indy-pretrained
- Repositorio de los autores (NDT2 / context_general_bci): https://github.com/joel99/context_general_bci
- Checkpoint original (Google Drive): https://drive.google.com/file/d/1hhC4n1UyiYjCcv1nlO6ESljNhr8qVlUF/view
- Datos de preentrenamiento (Zenodo 3854034): https://zenodo.org/records/3854034
- Paper: Ye, J., Collinger, J. L., Wehbe, L., Gaunt, R. "Neural Data Transformer 2: Multi-context Pretraining for Neural Spiking Activity", NeurIPS 36, 2023.
