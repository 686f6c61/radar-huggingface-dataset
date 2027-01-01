# ExclusiveMovies/mrex-sovereign-small-dialect-wce-s1-8000steps-control-20261226

## Resumen

mrex-sovereign-small-dialect-wce-s1-8000steps-control-20261226 es un modelo de clasificación de dialectos del árabe publicado por ExclusiveMovies, concebido como punto final de un control pre-registrado: el mismo transformer y los mismos datos que el punto de control `mrex-sovereign-small-dialect-wce-s1`, pero entrenado durante 8.000 pasos en lugar de 800, evaluado sobre el mismo fichero de test.

El resultado documentado por el autor es negativo como demostración de capacidad: el macro-F1 de 4 clases pasa de 0,2890 (800 pasos) a 0,2906 (8.000 pasos), un avance de 0,0016, mientras que la exactitud sube de 0,4543 a 0,5900 a costa de colapsar la clase minoritaria (recall de gulf de 0,1584 a 0,0683). Un clasificador lineal sobre 2-4-gramas de caracteres con hashing obtiene 0,3527 en la misma métrica, 0,0621 por encima de este modelo.

El artefacto es relevante como evidencia empírica sobre el desbalance de clases y el diseño de objetivos en clasificación dialectal del árabe, no como modelo de producción. No se documenta en la model card ni el tamaño del transformer ni la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tipo de atención y número de capas: no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó secuencias de longitud menor o igual a 64) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | árabe (variantes dialectales: msa, egypt, gulf, levant, magreb) |
| Licencia | proprietary-exclusive-movies-ltd |
| Formato de pesos | no disponible (repositorio con librería PyTorch, tamaño 0,1 GB) |

Metadatos del repositorio: ID `ExclusiveMovies/mrex-sovereign-small-dialect-wce-s1-8000steps-control-20261226`, creado el 2026-12-28, actualizado el 2026-12-29, 0 descargas, 0 likes, pipeline no disponible.

## Arquitectura y entrenamiento

La model card describe el modelo como un transformer pequeño ("small") entrenado como clasificador de dialectos con la misma configuración que su run de referencia, partiendo del punto de control `mrex-sovereign-small-dialect-wce-s1`. La receta declarada es: entropía cruzada ponderada por clase (msa 0,2931; egypt 0,9381; gulf 3,8948; levant 4,0196; magreb 1,0), optimizador AdamW con tasa de aprendizaje 3e-4, planificador OneCycle de 8.000 pasos, tamaño de lote 32, longitud de secuencia menor o igual a 64, semilla 13, sobre un conjunto de 11.295 filas.

La evolución de pérdida recogida por el autor (primer lote 1,285922; último lote 0,085871; media de los últimos 20 lotes 0,039785) se presenta explícitamente como memorización, no como progreso, de modo que el modelo puede estar sobreajustando el conjunto de entrenamiento. No se documentan número de tokens de entrenamiento, composición detallada del corpus ni fases de RLHF o DPO; dado que la tarea es de clasificación, no procede esperar instrucción por preferencias.

## Capacidades

- Clasificación de texto árabe en cuatro clases dialectales evaluadas (msa, egypt, gulf, levant, con magreb también presente en la ponderación de pérdida).
- Salida de etiqueta de dialecto por secuencia, entrenada con pérdida de entropía cruzada ponderada.
- Capacidad de generalización limitada: la clase minoritaria (levant) alcanza 2 aciertos sobre 47 positivos, con precisión 0,0097, valor que el autor marca como no medible según la regla de soporte del experimento.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, uso como agente, modo de pensamiento ni multilingüismo fuera del árabe.
- No se documenta el pipeline de Hugging Face asociado.

## Casos de uso

- Auditoría metodológica de experimentos de clasificación: el modelo sirve como control para cuantificar cuánto aportan 7.200 pasos adicionales en una tarea desbalanceada; el autor documenta un delta de 0,0016 en macro-F1 frente a 800 pasos.
- Establecimiento de referencias (baselines) frente a métodos simples: permite comparar un transformer pequeño entrenado con pérdida ponderada contra un clasificador lineal de 2-4-gramas con hashing (0,3527 de macro-F1), que en este caso resulta superior.
- Estudio del efecto del desbalance de clases: con msa al 77% del conjunto de test, el artefacto ilustra cómo una pérdida que recompensa el acuerdo con la clase mayoritaria eleva la exactitud (0,4543 a 0,5900) mientras deprime el recall de las clases pequeñas.
- Investigación sobre memorización y sobreajuste: las curvas de pérdida registradas (0,039785 de media en los últimos 20 lotes sobre 11.295 filas) permiten analizar cuándo un modelo pequeño satura el conjunto de entrenamiento sin mejorar la métrica objetivo.
- Documentación reproducible de semillas y recetas: al fijar semilla 13, lote 32, OneCycle de 8.000 pasos y secuencia de hasta 64 tokens, el artefacto resulta copiable para replicar experimentos de ablación en clasificación dialectal.
- Caracterización de dialectos árabes como tarea de investigación: la partición de etiquetas (msa, egypt, gulf, levant, magreb) y la métrica por clase (322 positivos de gulf, 2.323 de msa, 47 de levant en test) sirven para dimensionar conjuntos de evaluación con soporte suficiente por clase.
- No se recomienda su uso en producción para etiquetado de dialectos: el rendimiento por debajo del clasificador lineal y el colapso de la clase minoritaria lo desaconsejan para cualquier aplicación real.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el mismo fichero de test, con 4 clases y macro-F1 como métrica principal:

| Pasos | Exactitud | Macro-F1 (4 clases) | Precisión / recall gulf (322) | Precisión msa (2.323) |
|---|---|---|---|---|
| 0 (base entregado) | 0,3850 | 0,2720 | 0,2324 / 0,3385 | 0,8634 |
| 800 | 0,4543 | 0,2890 | 0,2417 / 0,1584 | 0,8500 |
| 2.240 | 0,4943 | 0,2836 | 0,3146 / 0,0870 | 0,8411 |
| 8.000 (este artefacto) | 0,5900 | 0,2906 | 0,2716 / 0,0683 | 0,8133 |

| Referencia | Métrica | Valor |
|---|---|---|
| Este modelo (8.000 pasos) | Macro-F1 4 clases | 0,2906 |
| Modelo a 800 pasos | Macro-F1 4 clases | 0,2890 |
| Clasificador lineal sobre 2-4-gramas de caracteres con hashing | Macro-F1 4 clases | 0,3527 (23 segundos de entrenamiento) |
| Diferencia frente al clasificador lineal | Macro-F1 | -0,0621 |
| Clase levant (47 positivos) | Aciertos / precisión | 2 / 0,0097 (no medible según la regla de soporte) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible; la evaluación se limita a la clasificación dialectal descrita.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,1 GB, lo que sugiere un modelo muy pequeño, pero no se documenta el número de parámetros ni la huella real en memoria.
- GPU recomendadas: no disponibles.
- Encaje en GPU de consumo: no confirmado; por el tamaño del artefacto (0,1 GB) es plausible que quepa en cualquier GPU de consumo, incluso en CPU, pero no hay datos que lo acrediten.
- Opciones de despliegue: no disponibles. El repositorio declara `library_name: pytorch` y no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se indica que el entrenamiento usó lotes de 32 con secuencias de longitud menor o igual a 64.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (macro-F1 4 clases) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (8.000 pasos) | no disponible | no disponible (entrenamiento a <= 64 tokens) | 0,2906 | proprietary-exclusive-movies-ltd | Hugging Face, 0 descargas |
| mrex-sovereign-small-dialect-wce-s1 (800 pasos) | no disponible | no disponible | 0,2890 | proprietary-exclusive-movies-ltd | mismo repositorio del autor |
| Clasificador lineal sobre 2-4-gramas de caracteres con hashing | no aplica | no aplica | 0,3527 | no disponible | no disponible (referencia del propio autor) |

Otros modelos comparables de clasificación dialectal del árabe: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento inferior a un clasificador lineal simple: 0,2906 frente a 0,3527 de macro-F1 en la misma métrica, brecha de 0,0621.
- Colapso de la clase minoritaria: el recall de gulf cae de 0,1584 a 0,0683 entre 800 y 8.000 pasos; levant obtiene 2 aciertos sobre 47 positivos, marcado como no medible por la regla de soporte del experimento.
- Desbalance severo del conjunto de evaluación: msa representa el 77% del test, lo que favorece métricas de exactitud engañosas (0,5900 con macro-F1 plano).
- Sobreajuste documentado: la pérdida media de los últimos 20 lotes es 0,039785 sobre 11.295 filas, descrita por el autor como memorización.
- Sesgos: no se documentan sesgos específicos, pero el desbalance de clases y la ponderación asimétrica (levant 4,0196 frente a msa 0,2931) condicionan la salida del modelo hacia la clase mayoritaria.
- Riesgo de alucinación: no aplica directamente a una tarea de clasificación, aunque sí existe riesgo de etiquetas erróneas en entradas fuera de distribución.
- Idiomas: entrenado sobre árabe y variantes dialectales; no hay datos sobre su comportamiento en otras lenguas.
- Licencia restrictiva: propietaria de Exclusive Movies Ltd., con el fichero `LICENSE` en el repositorio; el uso comercial requiere revisión del texto de la licencia, que no se detalla en la información disponible.
- Documentación incompleta: no se especifican parámetros, contexto de inferencia, formato de pesos, cuantizaciones admitidas ni pipeline de Hugging Face, lo que dificulta su integración en producción.
- El autor advierte explícitamente de que la conclusión del experimento se refiere al objetivo de entrenamiento y no a la capacidad del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMovies/mrex-sovereign-small-dialect-wce-s1-8000steps-control-20261226
- Punto de control base citado (no verificado por URL directa): `mrex-sovereign-small-dialect-wce-s1`
- Fichero de licencia del repositorio: `LICENSE` (no se dispone de URL directa)
- Papers, blogs, repositorios adicionales o demos: no disponible.
