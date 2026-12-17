# Kai9987kai/Neural-digital-twin

## Resumen

Neural Digital Twin es un checkpoint de regresión tabular publicado en Hugging Face por el usuario Kai9987kai, orientado a neurociencia y, en concreto, a la predicción de la resistencia de entrada (en MΩ) de neuronas de la corteza motora primaria de ratón a partir de datos Patch-seq. No es un modelo de lenguaje, sino un conjunto de regresores clásicos y un pequeño perceptrón multicapa que se ejecutan en CPU.

El artefacto empaqueta en un fichero JSON varios especialistas de regresión ridge, fusiones de predicciones (ponderada por validación e igualitaria), un modelo ridge conjunto, una MLP pequeña con activación tanh y una línea base basada en la media de entrenamiento. Incluye el orden de las características, los escaladores, los coeficientes y los anchos de intervalo residual por máscara.

El modelo se entrenó y evaluó con particiones separadas por donante sobre 512 células emparejadas procedentes de 211 ratones del estudio de Scala et al. (Nature, 2020). Su relevancia radica en que ofrece una línea base reproducible y ligera para modelar fenotipos electrofisiológicos a partir de perfiles transcriptómicos, con métricas de error explícitas y una aplicación de estudio offline incluida en el repositorio fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de regresores ridge (especialistas y conjunto), fusión ponderada e igualitaria, MLP pequeña con activación tanh y línea base de media de entrenamiento |
| Parametros totales | No disponible (el artefacto es un JSON con coeficientes y parámetros; no se indica el recuento) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de regresión tabular) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | JSON (checkpoint con coeficientes, escaladores, orden de características y anchos de intervalo) |

## Arquitectura y entrenamiento

El modelo es un ensamblado de regresores tabulares: varios especialistas ridge entrenados por separado, dos esquemas de fusión (ponderada por validación e igualitaria), un ridge conjunto, una MLP pequeña con activación tanh y una línea base de media de entrenamiento. El JSON del checkpoint incluye el orden exacto de las características, los escaladores, los coeficientes y los anchos de intervalo residual por máscara, lo que permite reproducir la inferencia sin dependencias pesadas.

El entrenamiento y la evaluación se realizaron con particiones separadas por donante sobre 512 células emparejadas de 211 ratones procedentes del conjunto de datos de Scala et al. (DOI 10.1038/s41586-020-2907-3). En la partición principal de validación cruzada, el ridge conjunto obtuvo un MAE de 54,92 MΩ, la fusión ponderada 58,24 MΩ y la fusión igualitaria 59,06 MΩ. El autor señala que la ponderación incrementó el error bajo ruido artificial de expresión. No se documenta el número de tokens ni un proceso de ajuste fino con RLHF/DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Regresión tabular sobre características derivadas de datos Patch-seq para predecir resistencia de entrada (MΩ).
- Predicción puntual mediante múltiples variantes: especialistas ridge, ridge conjunto, fusiones ponderada e igualitaria, MLP tanh y línea base.
- Estimación de intervalos residuales por máscara, incluidos en el JSON del checkpoint.
- Ejecución en CPU sin GPU, con dependencias mínimas.
- Integración con el paquete fuente mediante el comando `python -m biomorph predict --cell <id> --model weighted`.
- Estudio offline incluido en el archivo `SONAPSE-BIOMORPH-source.zip` con barridos de características en vivo, comparaciones de neuronas emparejadas, cobertura de intervalos y mapas de error con signo.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Predicción de resistencia de entrada en neuronas de corteza motora primaria de ratón a partir de perfiles Patch-seq, usando el comando `biomorph predict` sobre células identificadas por su ID.
- Análisis exploratorio de sensibilidad de características: el estudio offline permite barrer valores de características y observar cómo cambia la predicción de resistencia de entrada.
- Comparación de neuronas emparejadas: el estudio offline incluye vistas de comparación entre células para detectar discrepancias entre fenotipos transcriptómicos y electrofisiológicos.
- Evaluación de cobertura de intervalos: los anchos de intervalo residual por máscara permiten comprobar si las predicciones están calibradas en nuevos lotes de datos.
- Diagnóstico de error con signo: los mapas de error del estudio offline ayudan a identificar sesgos sistemáticos por tipo de célula o condición experimental.
- Línea base reproducible en investigación: el checkpoint sirve como referencia para comparar modelos más complejos (redes profundas, modelos de lenguaje biológico) sobre el mismo conjunto de 512 células.
- Integración en pipelines de análisis transcriptómico: al ser un JSON con escaladores y coeficientes, puede cargarse en Python sin GPU y aplicarse por lotes a matrices tabulares derivadas de Patch-seq.

## Benchmarks y rendimiento

| Modelo | MAE en partición principal de validación (MΩ) |
|---|---|
| Ridge conjunto | 54,92 |
| Fusión ponderada | 58,24 |
| Fusión igualitaria | 59,06 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparación con modelos externos) en la información disponible. El autor indica que la ponderación incrementó el error bajo ruido artificial de expresión.

## Requisitos de hardware

- Inferencia en CPU: el checkpoint es un JSON con coeficientes y escaladores; no requiere GPU.
- VRAM estimada: no aplica (ejecución en CPU).
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente para el tamaño del artefacto (repo de 0,0 GB).
- Cabe en cualquier equipo consumer, incluidos portátiles sin GPU dedicada.
- Opciones de despliegue: paquete fuente `biomorph` (`python -m biomorph predict`), carga directa del JSON en Python y estudio offline basado en navegador (`applications/research_studio/index.html`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (regresión tabular para Patch-seq en neurociencia) con los que establecer una comparativa de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El uso en cohortes externas no está validado; las métricas proceden de particiones separadas por donante del conjunto de Scala et al.
- El uso clínico no está validado y el autor lo desaconseja explícitamente.
- La fusión ponderada empeora el error bajo ruido artificial de expresión, por lo que no es adecuada en escenarios con ruido sintético.
- El modelo predice una única magnitud (resistencia de entrada en MΩ) en una región y especie concretas (corteza motora primaria de ratón); no es extrapolable a otras regiones, especies o fenotipos sin reentrenamiento.
- Al ser un modelo de regresión tabular, no tiene capacidades de generación de texto, razonamiento, código ni multilingüismo.
- La licencia MIT permite uso comercial, pero la validez científica del modelo fuera del dominio de entrenamiento no está establecida.
- No se documentan sesgos específicos más allá de los derivados de la composición del conjunto de datos original (211 ratones, 512 células).

## Enlaces

- Hugging Face: https://huggingface.co/Kai9987kai/Neural-digital-twin
- Repositorio fuente (commit a0abfaebadccfafbda77134700504cee0ad8d9e2): https://github.com/kai9987kai/SONAPSE-BIOMORPH/tree/a0abfaebadccfafbda77134700504cee0ad8d9e2
- Artículo de datos original (Scala et al., Nature 2020): https://doi.org/10.1038/s41586-020-2907-3
- Archivo fuente y estudio offline: `SONAPSE-BIOMORPH-source.zip` (incluido en el repositorio de Hugging Face)
- Estudio offline (tras extraer el archivo): `applications/research_studio/index.html`
