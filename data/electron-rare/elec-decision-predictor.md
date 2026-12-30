# electron-rare/elec-decision-predictor

## Resumen

`electron-rare/elec-decision-predictor` es un clasificador tabular de pequeñas dimensiones (518.480 parámetros por miembro, 2,59 M en total al agrupar los cinco miembros de cada ensemble) desarrollado por el autor `electron-rare` para predecir si una acción propuesta en un episodio de diseño y diagnóstico de circuitos electrónicos (simulados con ngspice) superará las verificaciones (`passed`). Acompaña a un "témoin par permutation" (control por permutación) que sirve como línea base negativa: se entrena con etiquetas permutadas dentro de cada familia y se evalúa con las etiquetas correctas, de modo que su AUC mide cuánta señal proviene de la estructura del episodio y no de la acción en sí.

El modelo trabaja sobre vectores de 131 características derivadas de medidas de simulación, parámetros de componentes y metadatos de la acción (SET, SCALE, ENABLE, DISABLE, PROBE, DIAGNOSE, SUBMIT, etc.). Es relevante porque acompaña al modelo con un diagnóstico honesto de fuga de información: el control alcanza AUC 0,945 global frente al 0,975 del predictor, lo que obliga a interpretar con cautela las métricas por familia (especialmente en la familia `c`, con 9 aciertos de 1.401 frente a 463 de 591 en la familia `d`).

No es un modelo de lenguaje: se trata de un ensemble de redes MLP muy pequeñas orientadas a clasificación tabular en el dominio de la electrónica. Se publica junto al dataset `electron-rare/elec-decision-trajectories` (47.549 transiciones de entrenamiento, 52.019 verificadas localmente) y scripts NumPy de reproducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 5 MLP (2 capas ocultas de 256 neuronas con ReLU + salida sigmoide) por tarea; tabular-classification |
| Parametros totales | 518.480 por miembro (metadatos Hub); 2.592.400 aproximados si se cuentan 5 miembros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo tabular, entrada de 131 características por muestra) |
| Tipos de cuantizacion | No disponible (pesos en float32 safetensors; el autor solo documenta export NumPy) |
| Idiomas soportados | fr (etiqueta de la model card; el modelo procesa features numéricas, no texto) |
| Licencia | No disponible (la model card indica "Aucune licence de réutilisation supplémentaire n'est accordée ici") |
| Formato de pesos | safetensors (dos archivos: predictor y témoin); export también en NumPy |

## Arquitectura y entrenamiento

Cada miembro del predictor es un perceptrón multicapa de dos capas ocultas con 256 neuronas y activación ReLU, seguido de una salida sigmoide. La probabilidad final es la media de las cinco sigmoideas. El témoin (control) replica la misma arquitectura, pero cada miembro recibe una permutación distinta de las etiquetas dentro de su familia, y en validación se le devuelven las etiquetas correctas. Esto permite separar la señal atribuible a la acción (predictor) de la atribuible al orden y estructura del episodio (control). La entrada es un vector de 131 características construidas a partir de: indicadores de gabarito (a1, a3, b1, c1, c2, d1), parámetros transformados con L(x) = log10(max(|x|, 1e-15))/6, magnitudes de simulación con asinh(1000 x)/10, indicadores de tipo de acción, identificadores de objetivo y modos de diagnóstico. Los datos provienen del dataset `electron-rare/elec-decision-trajectories` (transiciones de `F_rand` y `F_cd`): 47.549 transiciones para entrenar y 52.019 verificadas localmente. El entrenamiento se realizó en CPU sobre un GB300. No se documenta RLHF, DPO ni técnicas de alineamiento; el objetivo y el procedimiento son de aprendizaje supervisado clásico con parada temprana usando el conjunto de validación.

## Capacidades

- Clasificación binaria de éxito (`passed`) de una acción propuesta en un episodio de simulación electrónica.
- Regresión auxiliar de 14 salidas continuas transformadas (vout, iq, iavg, ipk, pavg, ovs, ringr, vfin, v0 y v(n1)–v(n5)) y de una marge transformada acotada a [-5, 1] con -log(1-m) para marge negativa.
- Manejo de acciones discretas codificadas como indicadores: SET, SCALE, ENABLE, DISABLE, PROBE, DIAGNOSE, SUBMIT.
- Identificación de 8 parámetros objetivo, 3 emplazamientos activables, 5 nodos n1–n5, Rs1–Rs5 y Rp1–Rp5.
- Codificación de modos de diagnóstico: drift_up, drift_down, open, short.
- Incorporación del paso del episodio normalizado (step-1)/8.
- Inferencia en CPU con NumPy y safetensors; no requiere GPU.
- Salida reproducible: el autor afirma equivalencia exacta entre el export NumPy y el cálculo original en 52.019 transiciones.
- No dispone de tool calling, agentes, capacidades multimodales ni generación de texto.

## Casos de uso

- Filtrado previo en bucles de diseño automático: usar la probabilidad del predictor como señal de aceptación antes de lanzar una simulación ngspice completa, ahorrando tiempo de cómputo en cada iteración del bucle de búsqueda de valores de componentes.
- Selección de acciones en episodios de diagnóstico: con las 4 clases de diagnóstico (drift_up, drift_down, open, short) y el indicador de tipo de acción, el modelo ordena las hipótesis para que un planificador explore primero la más probable.
- Detección de episodios con fuga de información: el témoin por permutación sirve para auditar conjuntos de validación en los que la estructura del episodio (agrupación por familia, tareas repetidas) hace que los modelos parezcan buenos predictores por azar.
- Priorización de experimentos en un pipeline de identificación de parámetros: la predicción continua de las 14 magnitudes transformadas permite descartar configuraciones con vout, iq o ipk fuera de rango antes de simulaciones completas.
- Clasificación de transiciones en datasets de trayectorias: con 47.549 transiciones de entrenamiento y 52.019 verificadas, el modelo puede etiquetar automáticamente nuevas trayectorias con `passed` como tarea de preetiquetado en aprendizaje activo.
- Auditoría de benchmarks por familia: las métricas desagregadas (a, b, c, d) permiten a un equipo de investigación identificar qué familias tienen un rendimiento genuino y cuáles están infladas por sesgos de episodio, guiando la recolección de más datos.
- Referencia educativa sobre comparación con controles por permutación: el repo incluye `predict.py` y el cálculo reproducible, lo que lo hace útil para enseñar cómo diseñar líneas base negativas en problemas tabulares.
- Predicción de marge de viabilidad: con la columna de marge acotada a [-5, 1] (ignorada en diagnóstico) se puede usar como puntuación continua para ordenar configuraciones de componentes candidatas.

## Benchmarks y rendimiento

| Familia | Transiciones | AUC predictor | AUC témoin |
|---|---:|---:|---:|
| a | 1.359 | 0,822 | 0,568 |
| b | 1.119 | 0,974 | 0,679 |
| c | 1.401 | 0,995 | 0,384 |
| d | 591 | 0,957 | 0,558 |
| Ensemble | 4.470 | 0,975 | 0,945 |

Datos adicionales de la model card: en la familia `c`, 9 acciones de 1.401 pasan; en la familia `d`, 463 de 591 y con diagnóstico obligatorio. El autor advierte explícitamente que estos números no indican qué proporción de montajes superará todas las verificaciones.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplica a este modelo, que no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: el modelo pesa aproximadamente 518.480 parámetros por miembro (unos 2 MB en float32). Cabe holgadamente en CPU y en cualquier GPU consumer; con los 5 miembros el conjunto completo ocupa unos 10 MB en float32.
- GPU recomendadas: ninguna en particular; el autor entrenó en CPU (GB300) y la inferencia documentada es con NumPy.
- Cabe en GPU consumer: sí, en cualquier RTX, GTX o incluso en un SoC ARM sin GPU.
- Opciones de despliegue: el script `predict.py` con NumPy y safetensors; el autor no documenta vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo tabular).
- Latencia y throughput: no disponibles; al ser un MLP de 2×256 neuronas y una matriz de 131 entradas, la inferencia es de microsegundos por muestra en CPU, pero no hay medición publicada.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de clasificación tabular para toma de decisiones en simulación ngspice ni referencias a alternativas del mismo autor o dominio.

## Limitaciones y advertencias

- Fuga de información estructural: el témoin por permutación obtiene AUC global de 0,945, muy cercano al 0,975 del predictor, lo que indica que gran parte del rendimiento aparente se explica por el orden y la familia del episodio, no por la acción. La familia `c` (AUC témoin 0,384) y la familia `d` (AUC 0,558) muestran comportamientos muy distintos y requieren revisión por separado.
- Tamaño de muestra reducido en algunas familias: 591 transiciones en `d`, con solo 463 casos positivos y 591 evaluados; las métricas tienen alta varianza.
- Las métricas no indican la tasa de montajes que superan todas las verificaciones; el uso en producción debe calibrar umbrales por familia.
- Licencia: no se concede licencia de reutilización adicional según la model card; sin licencia explícita, el uso comercial y la redistribución quedan en zona incierta y requieren consulta con el autor.
- El modelo no es un modelo de lenguaje: no debe usarse para generación de texto, tool calling, agentes ni razonamiento simbólico.
- Idioma: la etiqueta `fr` aplica a la documentación, no a la entrada; el modelo solo consume features numéricas con columnas predefinidas en posiciones concretas (131 columnas). Cualquier cambio de orden invalida la inferencia.
- Transformaciones de features (L(x), asinh(1000x)/10, log10, (step-1)/8) deben replicarse exactamente; los valores ausentes deben codificarse como cero en las parejas (valor, presencia).
- La columna de marge (última salida) debe ignorarse en diagnóstico según la model card; usarla con fines de decisión puede introducir sesgo.
- Riesgo de sobreajuste a los gabaritos a1, a3, b1, c1, c2, d1 del dataset; su generalización a topologías o librerías de componentes distintas no está documentada.
- Los 52.019 episodios verificados localmente incluyen repetición de tareas entre episodios, lo que puede inflar la precisión en validación si no se agrupa por tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/electron-rare/elec-decision-predictor
- Dataset: https://huggingface.co/datasets/electron-rare/elec-decision-trajectories
- Resultados de búsqueda web: no relevantes (los enlaces devueltos corresponden al framework Electron y al concepto físico de electrón, sin relación con este modelo). No se dispone de paper, blog, repositorio adicional ni demo en la información proporcionada.
