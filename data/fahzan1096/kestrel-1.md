# Fahzan1096/kestrel-1

## Resumen

Kestrel 1 (`KNN1`) es la red de valor en int8 del motor de ajedrez Kestrel 1, desarrollado por el autor Fahzan1096 (repositorio `fahzan1296/kestrel`). No es un modelo de lenguaje: es una red neuronal pequeña (hasta 256 unidades ocultas, fichero de 99 368 bytes) que sustituye al evaluador PSQT integrado del motor cuando se carga con `--model`, sin modificar el resto de la búsqueda.

El problema que resuelve es la evaluación de posiciones de ajedrez: dado un tablero codificado como 770 características one-hot, predice dos cabezas de salida (valor en centipeones y resultado de la partida). Es relevante en el contexto de motores de ajedrez ligeros y "freestanding" (C11 sin libc ni heap), donde un evaluador aprendido de menos de 100 KB puede desplegarse en dispositivos con recursos muy limitados.

La arquitectura es un perceptrón multicapa con una capa oculta de hasta 256 neuronas y dos cabezas, cuantizado a int8 con una escala compartida. El entrenamiento se realizó con datos de self-play del propio motor y un ajuste final con straight-through estimator para alinear la inferencia entera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP: 770 características one-hot → capa oculta (≤256) → dos cabezas (valor en centipeones, resultado de partida) |
| Parametros totales | No disponible explícitamente; el fichero de pesos ocupa 99 368 bytes en int8 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (evaluador de posición, no modelo de secuencia) |
| Tipos de cuantizacion | int8 con una escala compartida por matriz (`skala1`, `skala2` en cabecera) |
| Idiomas soportados | No aplica (dominio ajedrez); la model card declara `en` |
| Licencia | CC BY 4.0 para los pesos; código del motor Apache 2.0 |
| Formato de pesos | `KNN1`: cabecera de 32 bytes + matrices int8 en row-major |

## Arquitectura y entrenamiento

La red es un MLP de tres etapas: entrada de 770 características one-hot (representación del tablero), una capa oculta de hasta 256 unidades y dos cabezas de salida independientes (valor en centipeones y resultado esperado de la partida). Los pesos se almacenan en int8 con una única escala por matriz, y el fichero incluye una cabecera con el magic `KNN1`, tamaños de capa y escalas de salida. El cargador valida magic, layout de cabecera, strides y límites antes de aceptar el fichero, rechazando ficheros truncados o malformados.

El entrenamiento se hizo en tres fases documentadas: (1) generación de datos de self-play con el propio motor, escribiendo registros `KMRCDS01` con FEN, etiquetas de búsqueda y resultado; (2) ajuste con numpy usando MSE sobre valor en centipeones y resultado, optimizador Adam; (3) refinamiento con una pasada int8-aware de straight-through para que la emulación del entrenador coincida con el forward entero del motor. Cada ejecución registra un `manifest.json` con SHA-256 del shard, configuración, commit y métricas de holdout, y una línea por época en `epoch.jsonl`. La promoción de un candidato solo se acepta si gana un duelo contra el modelo vigente.

## Capacidades

- Evaluación de posiciones de ajedrez: devuelve un valor en centipeones y una estimación del resultado de la partida.
- Integración directa en el motor Kestrel 1 mediante `--model`, sustituyendo al evaluador PSQT (`Penilai`).
- Inferencia con forward entero en int8, sin dependencias de libc ni asignación dinámica de memoria en el motor.
- Validación estricta del fichero de pesos en carga (magic, cabecera, strides y límites).
- No dispone de cabeza de política ni predicción de jugadas.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, ni razonamiento multi-paso, ni capacidades multilingües.

## Casos de uso

- Motores de ajedrez embebidos: el fichero de 97 KB y la inferencia int8 permiten desplegar un evaluador aprendido en dispositivos con memoria muy limitada, sustituyendo al PSQT sin cambiar la búsqueda.
- Análisis de posiciones en herramientas de ajedrez: el subcomando `eval` del motor devuelve el valor en centipeones de una FEN concreta, útil para anotar partidas o construir datasets etiquetados.
- Búsqueda con profundidad fija en entornos de test: el subcomando `cari` permite ejecutar búsquedas con el evaluador aprendido para comparar comportamiento frente al PSQT.
- Experimentación con duelos controlados: el subcomando `duel` permite enfrentar el modelo contra el evaluador base con aperturas fijas, útil para validar cambios en el pipeline de entrenamiento.
- Investigación en evaluación de ajedrez con redes pequeñas: sirve como referencia reproducible (formato, procedencia de datos, manifiestos y métricas de holdout) para estudiar evaluadores de bajo coste.
- Integración en pipelines de datos de self-play: combinado con el dataset publicado `Fahzan1096/kestrel-positions-selfplay`, permite reproducir el ciclo de generación, entrenamiento y selección por duelos.
- Descarga programática desde Python: mediante `huggingface_hub.hf_hub_download` se puede obtener el fichero `kestrel-1.knn` en scripts de evaluación o automatización.

## Benchmarks y rendimiento

Métricas publicadas en la model card sobre el split de holdout del entrenamiento:

| Metrica | KNN1 (este fichero) | Baseline PSQT |
|---|---|---|
| Error absoluto medio | 373 cp | 652,5 cp |
| Correlación de Pearson | 0,851 | No disponible |

Duelos con aperturas fijas contra el evaluador PSQT, con colores intercambiados:

| Protocolo | Resultado |
|---|---|
| Profundidad 3, n=20 | 55 % – 45 % |
| Profundidad 4, n=20 | 50 % – 50 % |
| Profundidad 6, n=6 | 4W – 1L – 1U |

La model card advierte explícitamente de que estos protocolos muestran ausencia de regresión frente al PSQT en muestras pequeñas, pero no constituyen mediciones de Elo; las afirmaciones de Elo requieren el protocolo de duelos con aperturas aleatorizadas de `tools/orkestrator/duel_ab/`.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el fichero de pesos ocupa 99 368 bytes y el motor es C11 freestanding sin heap, por lo que el consumo de memoria es mínimo.
- GPU recomendadas: no disponible; el motor está pensado para ejecución en CPU (el release incluye un binario `kestrel-1-linux-aarch64`).
- Cabe en cualquier GPU consumer y en CPU de arquitectura ARM64; no se documentan requisitos de aceleración.
- Opciones de despliegue: binario del motor Kestrel 1 desde el release de GitHub; descarga del fichero de pesos vía `huggingface_hub` para uso desde Python.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros evaluadores de ajedrez comparables con datos de parámetros, contexto o rendimiento. El único punto de comparación documentado es el evaluador PSQT integrado en el propio motor Kestrel 1, cuyas métricas se recogen en la sección de benchmarks.

## Limitaciones y advertencias

- La red es únicamente un evaluador de valor: no tiene cabeza de política ni predicción de jugadas.
- Los resultados de duelos con aperturas fijas demuestran paridad con el PSQT en muestras pequeñas, no una ganancia de Elo medida.
- Los pesos están ligados al formato `KNN1` del motor Kestrel 1; cambios posteriores de formato requieren un nuevo repositorio de modelo.
- La licencia CC BY 4.0 exige atribución a "Kestrel contributors" para reutilización, adaptación y redistribución de los pesos.
- El código del motor que lee los pesos es Apache 2.0, con licencia independiente de la de los pesos.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de NLP ni usarse para tareas de texto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Fahzan1096/kestrel-1
- Fichero de pesos: https://huggingface.co/Fahzan1096/kestrel-1/resolve/main/kestrel-1.knn
- Dataset de self-play: https://huggingface.co/datasets/Fahzan1096/kestrel-positions-selfplay
- Repositorio del motor: https://github.com/fahzan1296/kestrel
- Release Kestrel 1: https://github.com/fahzan1296/kestrel/releases/tag/kestrel-1
- Documentación del formato y arquitectura: https://github.com/fahzan1296/kestrel/blob/main/docs/training-architecture.md
- Cargador del modelo: https://github.com/fahzan1296/kestrel/blob/main/devices/host/model/berkas.c
- Documentación de pesos: https://github.com/fahzan1296/kestrel/blob/main/models/README.md
- Licencia del motor: https://github.com/fahzan1296/kestrel/blob/main/LICENSE
- NOTICE: https://github.com/fahzan1296/kestrel/blob/main/NOTICE
