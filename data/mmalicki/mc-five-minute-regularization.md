# mmalicki/mc-five-minute-regularization

## Resumen

`mc-five-minute-regularization` es una ablación abierta de síntesis de voz (TTS) en polaco desarrollada por el usuario de Hugging Face `mmalicki` como continuación de su experimento "five-minute" (`mc-five-minute-tts`). El modelo estima secuencias de tokens discretos (IDs FSQ del decodificador Kanade) a partir de una secuencia de fonos MFA con marcadores de frontera, y necesita un decodificador FiLM congelado y externo para producir audio. El objetivo no es el estado del arte, sino medir qué estrategias de regularización y qué profundidad de red funcionan mejor con un presupuesto mínimo de datos: entre 97 y 102 enunciados de entrenamiento emparejados (~300 segundos de audio), un solo hablante y 250 actualizaciones de 16 enunciados.

Es relevante ahora porque documenta de forma inusualmente rigurosa un caso de estudio de entrenamiento extremadamente bajo en datos para TTS en un idioma con menos recursos que el inglés, con cuatro variantes de regularización (embedding articulatorio entrenable, código de 4 dimensiones aprendido por fono, perturbación de fronteras y dropout de fonos) y dos profundidades de red (L: tres bloques BiParaGRU antes y cuatro después del regulador de longitud suave; S: uno antes y dos después, ambos con 32 canales). El modelo no está pensado para uso en producción: no incluye pesos de audio ni decodificador, el repositorio pesa 0,0 GB y la licencia no está declarada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red recurrente bidireccional con bloques BiParaGRU (3+4 en la variante L, 1+2 en la variante S, 32 canales) alrededor de un regulador de longitud suave; predicción de IDs FSQ de Kanade |
| Parámetros totales | No disponible de forma desglosada; entre 22.304 y 49.416 pesos entrenables por variante, más tabla fija de características articulatorias en R y X |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; trabaja sobre secuencias de fonos MFA del enunciado completo |
| Tipos de cuantización | No disponible (el modelo no distribuye pesos de audio cuantizados) |
| Idiomas soportados | Polaco (pl) |
| Licencia | No disponible |
| Formato de pesos | No disponible en la información proporcionada; el repositorio ocupa 0,0 GB y la inferencia devuelve un array NumPy de IDs FSQ |

## Arquitectura y entrenamiento

La arquitectura es una pila recurrente bidireccional (BiParaGRU) dividida en dos tramos separados por un regulador de longitud suave: tres bloques antes y cuatro después en la variante L, y uno antes y dos después en la variante S, siempre con 32 canales. La capa de mezcla mantiene un dropout de 0,08 en todas las variantes. La primera letra del nombre de cada ejecución indica la profundidad (L o S) y el sufijo numérico (73, 74, 75) identifica tanto el sorteo de datos como la semilla de entrenamiento, correspondiente a subconjuntos aleatorios originales de 100, 97 y 102 enunciados con duraciones de 298,52, 299,40 y 299,58 segundos.

La segunda letra codifica la regularización: B usa un embedding totalmente entrenable inicializado con características articulatorias (49.416 o 23.688 pesos entrenables); R combina características articulatorias congeladas con un código 4D aprendido por fono proyectado linealmente a 32 dimensiones (48.032 o 22.304 pesos más tabla fija); J perturba las fronteras internas hasta 0,2 tramas (8 ms) respetando las duraciones vecinas, manteniendo longitud total, etiquetas de duración y audio objetivo; D anula al completo el embedding de ocurrencias individuales de fonos con probabilidad 0,05 durante el entrenamiento, preservando fronteras de palabra y tokens especiales; y X combina R, J y D. La tabla y el residual de las variantes R y X pueden fusionarse en inferencia.

El entrenamiento se realiza sobre el dataset MC Speech Kanade (derivado de MC Speech de Mateusz Czyżnikiewicz): 250 actualizaciones de 16 enunciados con el planificador OneCycle original de 1.000 pasos truncado en el paso 250. Las secuencias de teléfonos MFA, los tokens del profesor y el decodificador FiLM están congelados y son externos. No se especifica el número total de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Predicción de tokens discretos de voz (IDs FSQ del decodificador Kanade) a partir de secuencias de fonos MFA en polaco.
- Generación de audio condicionada por predictor de duraciones (la evaluación usa duraciones predichas y un vector de condicionamiento `g1` fijo).
- Inferencia en CPU mediante `python regpredict.py SB73 output.npy --example 0`, con opción `--phones` para secuencias de fonos separadas por espacios con marcadores de frontera.
- Reproducción parcial del entrenamiento: scripts `regprep.py`, `regular.py`, `tokinit.sh`, `asr5.py`, `regeval.py`, `regsummary.py`, `regheld.py`, `regaudio.py` y `regpairs.py`.
- Un solo hablante; no hay soporte multilingüe, clonación de voz, control de emociones ni diálogo.
- No se documentan capacidades de tool calling, razonamiento o agentes.

## Casos de uso

- Investigación en TTS de muy bajos recursos: reproducción del experimento completo con `train.parquet` (revisión `941963acca2797bc092933d7cb0cefaa1451fa5d` del dataset), el script `regprep.py` y `regular.py`, para validar cuánto afecta la regularización con ~300 segundos de audio.
- Ablación de profundidad en arquitecturas recurrentes: comparar las 12 configuraciones (L/S × B/R/J/D/X con semillas 73, 74, 75) sobre el mismo conjunto de desarrollo de 256 ejemplos con tiempos MFA para medir el efecto de la profundidad en CER y MAE de duración.
- Estudio de selección de modelo y sobreajuste: comparar el CER en el conjunto reutilizado de 32 frases frente al conjunto nuevo de 48 frases (diferencia de 28,39% → 19,98% en LB frente a 22,57% → 23,03% en LD) para documentar cómo la selección por CER sintético no se traslada a textos nuevos.
- Evaluación de regularización de fronteras temporales: usar la variante J para estudiar el impacto de desplazamientos de 0,2 tramas (8 ms) en la alineación entre fonos y tokens objetivo, integrando `regpairs.py` para contrastes emparejados con intervalos bootstrap.
- Investigación sobre embeddings articulatorios: emplear B y R para medir si un código de 4 dimensiones por fono (proyectado a 32) preserva novedad articulatoria frente a un embedding entrenable de 49.416 pesos.
- Reproducción de métricas objetivo: usar `teacher.json` como referencia (CER del 9,89% de TinyASR sobre los tokens del profesor con el mismo decodificador) y como suelo de error para calibrar los resultados de los modelos entrenados con 250 actualizaciones.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre vídeo sintético con duraciones predichas y un vector `g1` fijo:

| Modelo | CER en 32 frases | CER en 48 frases | WER en 48 frases |
|---|---:|---:|---:|
| LB | 28,39% | 19,98% | 37,18% |
| LD | 22,57% | 23,03% | 39,15% |
| SB | 24,60% | 24,18% | 42,31% |
| SD | 21,62% | 21,79% | 39,15% |

| Métrica adicional | Valor |
|---|---|
| Diferencia SD − LB en las 48 frases nuevas | +1,81 puntos porcentuales |
| Intervalo bootstrap emparejado al 95% | −4,22 a +9,55 puntos |
| CER de TinyASR sobre tokens del profesor (mismo decodificador) | 9,89% |

El muestreo no establece ni superioridad ni equivalencia de SD frente a LB; las variantes con dropout de fonos fueron las mejores en CER medio en las 32 frases reutilizadas, pero el orden cambió en las 48 frases adicionales. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar por ser un modelo de TTS.

## Requisitos de hardware

- Inferencia: el modelo es de tamaño muy reducido, con entre 22.304 y 49.416 pesos entrenables efectivos, y la propia model card indica ejecución en CPU (`python regpredict.py SB73 output.npy --example 0`), por lo que cabe en cualquier equipo sin GPU.
- VRAM estimada: no disponible; no se distribuyen pesos de audio y el consumo se limita a los pesos del predictor y del decodificador externo.
- GPU recomendadas: no disponible; el entrenamiento se documenta sobre PyTorch 2.8 CUDA y Triton, con un coste de cómputo mínimo (250 actualizaciones de 16 enunciados).
- Opciones de despliegue: solo los scripts del repositorio (`regpredict.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a esta arquitectura.
- Latencia y throughput: no disponibles. La síntesis completa requiere Node 24 y un decodificador externo (Kanade) que puede requerir permisos de acceso, más TinyASR para la evaluación.

## Comparativa con modelos similares

| Modelo | Autores | Uso | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mc-five-minute-regularization` | mmalicki | Predictor de tokens FSQ para TTS (decodificador externo) | pl | No disponible | Publicado en Hugging Face, 0 descargas, 0 likes |
| `mc-five-minute-tts` | mmalicki | Experimento base de TTS en cinco minutos | pl | No disponible | Publicado en Hugging Face |
| MC Speech | Mateusz Czyżnikiewicz | Dataset de voz en polaco, base del anterior | pl | No disponible en la información | `czyzi0/the-mc-speech-dataset` |
| MC Speech Kanade | mmalicki | Dataset derivado con tokens FSQ del decodificador Kanade | pl | No disponible en la información | `mmalicki/mc-speech-kanade` |

No se dispone de comparativas cuantitativas frente a otros sistemas TTS en polaco en la información proporcionada; los únicos puntos de referencia publicados son el CER del 9,89% de TinyASR sobre los tokens del profesor y las tasas de error de las 12 configuraciones internas.

## Limitaciones y advertencias

- Los modelos son solo predictores de tokens FSQ: sin el decodificador FiLM Kanade (externo y no incluido, con posibles permisos de acceso) y el predictor de duraciones no pueden sintetizar audio.
- El CER y el WER se miden sobre habla sintética con duraciones predichas, por lo que incluyen errores del ASR y reconocimientos vacíos; no son comparables con métricas perceptuales como MOS.
- Un solo hablante y un único idioma (polaco): no hay soporte multilingüe ni variabilidad de voz.
- El presupuesto de datos y pasos es mínimo (97-102 enunciados, ~300 segundos, 250 actualizaciones), por lo que las cifras no son representativas de sistemas TTS de producción.
- El conjunto de 32 frases reutilizado para selección es el mismo empleado para comparar; las 48 frases nuevas muestran que la clasificación se invierte en parte, y el intervalo bootstrap (−4,22 a +9,55 puntos) no permite afirmar superioridad ni equivalencia de SD frente a LB.
- El diagnóstico `both_cer`, que compara solo pares con salida ASR no vacía en ambos modelos, puede introducir sesgo de selección.
- No se declara licencia: no se puede verificar la permisibilidad de uso comercial de los pesos ni de las derivaciones del dataset (MC Speech y MC Speech Kanade), ni de las dependencias externas.
- El repositorio pesa 0,0 GB y no contiene pesos de audio: la reproducibilidad depende de descargar `train.parquet`, ejecutar numerosos scripts y contar con Node 24, Python, PyTorch 2.8 CUDA, Triton, NumPy, SciPy y PyArrow.
- No hay datos de cuantización, de latencia ni de throughput, y las variantes R y X dependen de una tabla fija de características articulatorias cuyo contenido no se detalla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmalicki/mc-five-minute-regularization
- Experimento base: https://huggingface.co/mmalicki/mc-five-minute-tts
- Dataset MC Speech Kanade: https://huggingface.co/datasets/mmalicki/mc-speech-kanade (revisión `941963acca2797bc092933d7cb0cefaa1451fa5d`)
- Dataset MC Speech original: https://huggingface.co/datasets/czyzi0/the-mc-speech-dataset
