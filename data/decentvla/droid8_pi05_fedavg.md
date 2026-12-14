# DecentVLA/droid8_pi05_fedavg

## Resumen

droid8_pi05_fedavg es un checkpoint de robótica basado en π0.5 (pi05), el modelo de visión-lenguaje-acción (VLA) de Physical Intelligence, publicado por el colectivo DecentVLA. Se trata de un ajuste fino completo de `pi05_base` sobre el conjunto de datos DROID, entrenado mediante aprendizaje federado con el algoritmo FedAvg a través de ocho clientes, uno por cada edificio del dataset DROID. El resultado es un modelo que reproduce exactamente las entradas y salidas del checkpoint oficial `pi05_droid_jointpos` de openpi, por lo que puede servirse con la infraestructura estándar de openpi sin modificaciones.

El modelo resuelve el problema de entrenar políticas robóticas de manipulación sobre datos distribuidos geográficamente sin centralizar los datos de cada edificio. Cada cliente aporta sus demostraciones, y su actualización se pondera por el número de fotogramas, en 400 rondas de 250 pasos locales con batch de 32. El entrenamiento consume 38.979 episodios de DROID procedentes de los ocho edificios más grandes.

Es relevante porque demuestra que el aprendizaje federado puede producir políticas de manipulación de calidad comparable a un ajuste fino centralizado sobre un VLA de última generación, y porque entrega un checkpoint directamente desplegable en openpi junto con el cliente de robot real y el estado de entrenamiento para continuar el proceso. La licencia Apache 2.0 facilita su reutilización comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en π0.5 (openpi), transformer visión-lenguaje-acción con flujo de acciones |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: cámara exterior 1 + cámara de muñeca) |
| Tipos de cuantizacion | no disponible (checkpoint JAX en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo orientado a acciones robóticas, no a texto libre) |
| Licencia | Apache 2.0 |
| Formato de pesos | JAX (directorio `params/` de openpi) y checkpoint PyTorch `server_round_0400.pt` para decent-vla |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base`, el VLA π0.5 de openpi implementado en JAX, y aplica un ajuste fino completo sobre la receta DROID de posición articular conjunta (`joint-position`). La arquitectura es la de π0.5: un modelo visión-lenguaje-acción que combina percepción visual (cámara exterior y cámara de muñeca), instrucción en lenguaje natural y generación de secuencias de acciones. La salida son chunks de 15 pasos de objetivos articulares absolutos (7 posiciones articulares más pinza), igual que el checkpoint oficial `pi05_droid_jointpos`.

El entrenamiento es federado: ocho clientes, uno por edificio de DROID, cada uno entrenando sobre todas sus demostraciones utilizables. FedAvg agrega las actualizaciones ponderando cada cliente por su número de fotogramas, durante 400 rondas de 250 pasos locales con batch 32. El dataset de entrenamiento es `DecentVLA/droid8_openpi`, con 38.979 episodios de los ocho edificios más grandes. El repositorio incluye el checkpoint oficial de openpi con sus estadísticas de normalización (`assets/droid/norm_stats.json`), el checkpoint de decent-vla para reanudar el entrenamiento, el fichero de configuración YAML y el script cliente para robot DROID real.

## Capacidades

- Control robótico de manipulación por posición articular: genera chunks de 15 pasos de objetivos articulares absolutos más pinza a partir de observaciones visuales.
- Percepción multimodal: consume simultáneamente cámara exterior 1 y cámara de muñeca.
- Seguimiento de instrucciones en lenguaje natural para guiar la tarea de manipulación.
- Compatibilidad directa con openpi: se sirve con `scripts/serve_policy.py` y la configuración `pi05_droid_jointpos`.
- Evaluación en simulación mediante RoboLab y despliegue en robot DROID real mediante el cliente incluido.
- Control con límite de seguridad por paso articular (`--max-joint-step`, por defecto 0,25 rad).
- Reanudación de entrenamiento federado desde `server_round_0400.pt`.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en aprendizaje federado para robótica: el checkpoint permite reproducir y comparar el efecto de FedAvg frente a un ajuste fino centralizado sobre los mismos datos DROID, usando el estado `server_round_0400.pt` y el log de entrenamiento incluidos.
- Despliegue en robot DROID real: el script `droid_jointpos_main.py` conecta el modelo a una plataforma DROID con control por posición articular, con límite de seguridad configurable por paso, adecuado para pruebas de manipulación en laboratorio.
- Evaluación estandarizada en RoboLab: el modelo se integra con el fork de openpi de RoboLab y se evalúa en tareas como la variante `color`, lo que permite comparar políticas de forma reproducible.
- Punto de partida para ajuste fino adicional: al ser un fine-tune completo de `pi05_base` sobre DROID, sirve como inicialización para dominios o tareas específicas con menos datos.
- Servicio de política remoto: el servidor openpi expone el modelo por puerto y permite que varios clientes (simulación o robot) consuman la política, útil en configuraciones multi-robot o de laboratorio compartido.
- Estudio de privacidad y distribución de datos: al haberse entrenado sin centralizar los datos de cada edificio, es un caso de referencia para arquitecturas federadas en robótica con datos sensibles o dispersos.
- Base para investigación en VLA sobre datos DROID: permite analizar el comportamiento de π0.5 con la receta joint-position sobre 38.979 episodios, comparando con el checkpoint oficial de openpi.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA obligatoria; el modelo se sirve en JAX con openpi.
- Evaluación en RoboLab: RTX con al menos 48 GB de VRAM.
- Solo servicio (serving): al menos 16 GB de VRAM.
- El repositorio ocupa 18,7 GB, por lo que conviene disponer de espacio en disco suficiente para el checkpoint completo y los ficheros auxiliares.
- Despliegue mediante openpi (`scripts/serve_policy.py`) con la configuración `pi05_droid_jointpos`; se recomienda ajustar `XLA_PYTHON_CLIENT_MEM_FRACTION` (el ejemplo usa 0,5).
- Cliente real: `droid_jointpos_main.py` con parámetros `--remote-host`, `--remote-port`, `--external-camera` y `--max-joint-step`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Entrenamiento | Contexto / entradas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| droid8_pi05_fedavg | π0.5 (openpi) | FedAvg sobre 8 clientes DROID, 38.979 episodios | Cámara exterior + muñeca, chunk de 15 pasos | Apache 2.0 | Hugging Face (DecentVLA) |
| pi05_droid_jointpos (openpi) | π0.5 (openpi) | Ajuste fino centralizado sobre DROID | Cámara exterior + muñeca, chunk de 15 pasos | Según openpi (no disponible en la información) | openpi / Physical Intelligence |
| pi05_base | π0.5 (openpi) | Preentrenamiento base | no disponible | Según openpi (no disponible en la información) | openpi / Physical Intelligence |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en una única plataforma y receta: control por posición articular de DROID con cámara exterior 1 y cámara de muñeca; no es un modelo de propósito general.
- Entrenado solo con los ocho edificios más grandes de DROID, lo que puede limitar la generalización a otros entornos, cámaras o configuraciones físicas.
- Requiere respetar el límite de seguridad por paso articular (`--max-joint-step`, 0,25 rad por defecto) para evitar movimientos bruscos en el robot real.
- No se documentan sesgos, tasas de alucinación ni evaluación de robustez; al ser una política de acciones, los fallos se manifiestan como movimientos erróneos, no como texto incorrecto.
- Los ficheros llegan como pull request desde la ejecución de entrenamiento; hasta su fusión pueden no estar disponibles en la rama principal del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.
- Licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales sobre los datos DROID subyacentes.
- No hay información sobre cuantizaciones, latencia ni throughput, lo que dificulta planificar despliegues en producción.
- El tamaño de 18,7 GB y los requisitos de VRAM (48 GB para evaluación en RoboLab) limitan su uso a GPUs de gama alta o profesionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DecentVLA/droid8_pi05_fedavg
- Dataset de entrenamiento: https://huggingface.co/datasets/DecentVLA/droid8_openpi
- openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
- RoboLab (NVLabs): https://github.com/NVLabs/RoboLab
- Fork de openpi usado por RoboLab: https://github.com/xuningy/openpi
- Runbook y código decent-vla (tag `droid8-v1`): repositorio decent-vla, `examples/droid/README_droid8.md` (no se dispone de URL directa en la información proporcionada)
