# calvoseko/minigolfo-frases-compuerta-s101

## Resumen

Minigolfo · Frases y compuerta, semilla 101 es un ajuste publicado por el usuario calvoseko sobre la red MoE de 128 expertos `Pablosc528/minigolfo-moe128-memoria-conjunta-s101`. El modelo está orientado a la evaluación de probabilidades de continuación de texto en ventanas de 1.000 tokens y forma parte del proyecto Parámetro Golfo de Cervantes Labs, una competición centrada en modelos de lenguaje en lenguas iberorromances.

La contribución de este corte no modifica los pesos de la red base: añade mecanismos de búsqueda de frases, ajuste por pares BPE y una compuerta con 483 parámetros aprendidos, almacenada en `config.json`. El resultado reportado por el autor es de 0,940892941492 BPB sobre los 600 documentos de la prueba pública v1.2, una cifra pendiente de reproducción por el equipo del proyecto.

Su relevancia es principalmente metodológica: documenta de forma explícita el coste de entrenamiento (299,739396 PFLOPs), el procedimiento de calibración y las dudas sobre si dicho procedimiento respeta las reglas de repetición de la competición, lo que lo convierte en un caso de estudio útil para cualquiera que diseñe evaluaciones de modelos con recuperación de n-gramas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de 128 expertos con memoria de n-gramas y compuerta adicional de frases (custom_code) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000 tokens (ventana de evaluación) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors para carga en float32) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors` por corte, carpetas `ck_010` a `ck_100`) |

Datos adicionales: 483 valores aprendidos de la compuerta en `config.json`; tamaño del repositorio de 25,1 GB; el cargador requiere `tokenizer.json` y construye en CPU cuatro tablas fijas a partir de la partición oficial del dataset y del tokenizador.

## Arquitectura y entrenamiento

El modelo hereda la red y la memoria de n-gramas de `Pablosc528/minigolfo-moe128-memoria-conjunta-s101`, en la revisión `b5e20944bd8478e69000e213cde74d63394693f4` asociada a la PR 267 del repositorio de Parámetro Golfo. Sobre esa distribución congelada se aplican tres componentes: búsqueda de frases, ajuste por pares BPE y una compuerta cuya función es ponderar la combinación entre la salida de la red y los componentes de recuperación. Cada `model.safetensors` conserva exactamente los pesos y las tablas de su corte.

El entrenamiento consistió en una calibración de la compuerta, no en un reentrenamiento de la red. Se leyeron dos tramos de 1.024 filas del dataset `rubenfb23/parametro-golfo-train`, comenzando en las filas 191.232 y 382.464 (numeración desde cero), cada uno a continuación del prefijo de su corte, procesados por separado y en orden. Los cortes `ck_010` y `ck_025` usan compuerta fija; `ck_050` emplea el primer ajuste y `ck_075` y `ck_100` el segundo. La progresión de BPB ponderado documentada es 1,172450 (76.480 filas indexadas), 1,046559 (191.232), 0,987607 (382.464), 0,957218 (500.000) y 0,940893 (500.000). No consta uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Modelado de lenguaje y puntuación de probabilidades de continuación en ventanas de hasta 1.000 tokens.
- Recuperación de frases y ajuste por pares BPE sobre la distribución de la red base.
- Ponderación mediante compuerta con 483 parámetros aprendidos.
- Cobertura multilingüe limitada a castellano, catalán, gallego y euskera.
- Evaluación compatible con `lm_eval[hf]` 0.4.13 mediante la tarea `spanislm_bpb_heldout`.
- Compatible con endpoints (etiqueta `endpoints_compatible` en Hugging Face).
- No consta soporte de tool calling, agentes, visión, audio, matemáticas avanzadas ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de BPB en lenguas iberorromances: el modelo está diseñado para puntuar documentos de la prueba pública v1.2 con la tarea `spanislm_bpb_heldout`, de modo que un equipo puede reproducir el 0,940893 BPB reportado sobre los 600 documentos.
- Investigación sobre recuperación de n-gramas: los cortes `ck_010` a `ck_100` permiten aislar el efecto de la memoria de n-gramas frente a la red congelada, comparando el BPB de cada corte con el número de filas indexadas.
- Estudio de calibración de compuertas con datos escasos: los dos ajustes leyendo únicamente dos tramos de 1.024 filas sirven como referencia para medir cuánto rinde una calibración mínima sobre un MoE de 128 expertos.
- Auditoría de metodología de competición: documentar el coste de 299,739396 PFLOPs y el procedimiento de lectura de tramos ayuda a otros participantes a evaluar si sus propios métodos cumplen las reglas de repetición.
- Reproducción de artefactos: el paquete de reproducción del release reconstruye la exportación original de dos ficheros, incluidos los índices, y permite cotejar cada SHA-256, útil como caso de verificación de pipelines de publicación.
- Análisis de contaminación: dado que el mecanismo de recuperación puede reproducir fragmentos del entrenamiento, el modelo sirve para estudiar este fenómeno en artefactos que combinan red y memoria explícita.
- Referencia para modelos multilingües de bajo recursos: el alcance a castellano, catalán, gallego y euskera resulta útil para pruebas de probabilidad en textos de gallego y euskera, menos cubiertos por los modelos habituales.

## Benchmarks y rendimiento

Medidas del autor sobre los 600 documentos de la prueba pública v1.2, pendientes de reproducción y revisión por el equipo de Parámetro Golfo:

| Corte | Filas indexadas | Compuerta | BPB ponderado |
|---|---:|---|---:|
| ck_010 | 76.480 | Fija | 1,172450 |
| ck_025 | 191.232 | Fija | 1,046559 |
| ck_050 | 382.464 | Primer ajuste | 0,987607 |
| ck_075 | 500.000 | Segundo ajuste | 0,957218 |
| ck_100 | 500.000 | Segundo ajuste | 0,940893 |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estándar en la información disponible. Coste de entrenamiento estimado, incluida la base: 299,739396 PFLOPs.

## Requisitos de hardware

- VRAM recomendada: 24 GB; el procedimiento de evaluación indicado usa `dtype=float32`, sin cuantización documentada.
- RAM: 32 GB o más, en un único proceso.
- Versiones del entorno de referencia: Python 3.12, PyTorch con CUDA, Transformers 4.57.6, huggingface_hub 0.36.2, PyArrow 27.0.0, NumPy 2.3.5, safetensors, lm_eval[hf] 0.4.13.
- GPU recomendadas: no se especifica lista concreta; 24 GB de VRAM es el umbral declarado, compatible con RTX 4090, A5000 o A10. El tamaño del repositorio (25,1 GB) exige almacenamiento local amplio para la descarga completa de los cortes.
- No consta que quepa en GPUs de consumo con menos de 24 GB ni hay datos de cuantización para reducir el requisito.
- Latencia y throughput: no disponibles.
- Opciones de despliegue: carga mediante `transformers` con `trust_remote_code=True` y evaluación con `lm_eval --model hf`; el paquete de reproducción del release cubre la reconstrucción offline. La construcción inicial de las cuatro tablas en CPU a partir de la partición oficial añade un coste notable de tiempo y RAM, y requiere `tokenizer.json` en la ruta local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| calvoseko/minigolfo-frases-compuerta-s101 | no disponible (MoE de 128 expertos) | 1.000 tokens | 0,940893 BPB ponderado (prueba pública v1.2, autor) | apache-2.0 | Hugging Face |
| Pablosc528/minigolfo-moe128-memoria-conjunta-s101 | no disponible (MoE de 128 expertos) | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Otros modelos de Parámetro Golfo | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con alternativas de la misma categoría no puede completarse con la información disponible; los datos de parámetros y de rendimiento de los modelos de referencia no están publicados en el material consultado.

## Limitaciones y advertencias

- El resultado de 0,940892941492 BPB es una medición del autor, pendiente de reproducción y de revisión por el equipo de Parámetro Golfo.
- El procedimiento de calibración (dos tramos de 1.024 filas leídos por separado y en orden) está explícitamente sometido a revisión para comprobar si cumple la regla de repetición de la competición.
- El examen se utilizó para evaluar varias propuestas, lo que limita la independencia de la comparación.
- El mecanismo de recuperación de frases puede reproducir fragmentos del entrenamiento en las respuestas; no es adecuado como sistema conversacional.
- La ventana de 1.000 tokens restringe el uso a puntuación de continuaciones cortas; no es un modelo de generación de contexto largo.
- Cobertura lingüística limitada a es, ca, gl y eu; el rendimiento fuera de estas lenguas no está documentado.
- Requiere ejecutar código personalizado (`trust_remote_code=True`); debe revisarse la versión concreta del código antes de cargarlo.
- La construcción inicial de las tablas en CPU consume RAM y tiempo, y depende de descargar la partición del dataset oficial; conviene verificar las huellas SHA-256 antes de puntuar.
- No hay datos de sesgos, de alucinación en generación libre ni de cuantización de ventana, por lo que no se puede certificar su comportamiento en producción fuera del caso de evaluación de BPB.
- No se ha confirmado el cumplimiento de las reglas de la competición; la licencia Apache 2.0 permite uso comercial, pero las atribuciones y avisos adicionales deben respetarse según el fichero `NOTICE`.

## Enlaces

- Hugging Face: https://huggingface.co/calvoseko/minigolfo-frases-compuerta-s101
- Modelo base: https://huggingface.co/Pablosc528/minigolfo-moe128-memoria-conjunta-s101/tree/b5e20944bd8478e69000e213cde74d63394693f4
- Dataset: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
- Repositorio de Parámetro Golfo: https://github.com/cervanteslabs/parametro-golfo
- PR 267: https://github.com/cervanteslabs/parametro-golfo/pull/267
- Paquete de reproducción: https://github.com/CalvoSeko/parametro-golfo/releases/tag/minigolfo-frases-compuerta-s101
