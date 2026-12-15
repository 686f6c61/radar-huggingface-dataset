# Meh-11/molvision-lora

## Resumen

MolVision LoRA es un conjunto de adaptadores PEFT (LoRA) publicados por el usuario Meh-11 sobre el modelo base `Salesforce/blip2-opt-2.7b`, orientados a la predicción de propiedades moleculares a partir de la imagen 2D de una molécula y su cadena SMILES. El repositorio reproduce, como proyecto de curso (Machine Learning Project, otoño de 2026), el trabajo *MolVision: Molecular Property Prediction with Vision Language Models* (Adak, Rawat y Vyas, NeurIPS 2025 Datasets & Benchmarks), empleando el modo "both" del artículo (imagen + texto).

El repositorio contiene cuatro adaptadores independientes, uno por tarea: ClinTox-V (aprobación FDA y toxicidad clínica, clasificación binaria), BBBP-V (penetración de la barrera hematoencefálica, clasificación binaria), BACE-V (inhibición de BACE-1, clasificación binaria) y ESOL-V (solubilidad acuosa, regresión). Cada adaptador ocupa unos 42 MB en formato `safetensors`, y el repositorio completo suma 0,2 GB.

Su relevancia es acotada: no es un modelo de propósito general ni un lanzamiento de producción, sino una reproducción académica que además incluye un experimento adicional sobre si el adaptador realmente utiliza la información visual de la imagen molecular. Los resultados de esa ablación indican que, al menos en BBBP-V, sustituir la imagen por un cuadrado blanco no degrada el rendimiento, lo que sugiere un comportamiento de clasificador basado solo en SMILES.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BLIP-2 con decodificador OPT-2.7B (vision encoder congelado + Q-Former congelado + decoder OPT con adaptadores LoRA) |
| Parametros totales | ~2.700 millones en el modelo base; adaptadores LoRA de ~42 MB cada uno (rango r = 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base BLIP-2 OPT-2.7B) |
| Tipos de cuantizacion | Base cargado en 4-bit NF4 durante el entrenamiento (QLoRA); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | No disponible (las tareas son de quimica y las respuestas son "Yes"/"No" o valores numericos) |
| Licencia | No disponible |
| Formato de pesos | PEFT LoRA: `adapter_config.json` + `adapter_model.safetensors` |
| Pipeline | image-text-to-text |
| Libreria | peft |
| Modelo base | Salesforce/blip2-opt-2.7b |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo base es BLIP-2 con OPT-2.7B como decodificador de lenguaje. La arquitectura combina un codificador visual congelado, un módulo Q-Former congelado que proyecta las características visuales al espacio del decodificador, y un decoder OPT-2.7B al que se le aplican adaptadores LoRA únicamente en las proyecciones `q_proj`, `k_proj`, `v_proj` y `out_proj`. El entrenamiento se realizó con QLoRA: base cargado en 4-bit NF4, rango r = 16, `lora_alpha` = 32, dropout 0,05, siguiendo la configuración del artículo original.

La entrada es la imagen 2D de la molécula más su SMILES dentro de un prompt específico de tarea (modo "both"). La partición de datos usa semilla 42, con los repositorios de test oficiales de MolVision cuando estaban disponibles y, en caso contrario, una división estratificada 70/10/20. Para clasificación, la lectura se hace con softmax sobre los logits del siguiente token "Yes"/"No", con pérdida ponderada por clase y umbral de decisión ajustado en validación (almacenado en `inference_config.json`). Para regresión (ESOL-V), el modelo genera un número con un máximo de 8 tokens nuevos.

## Capacidades

- Predicción de propiedades moleculares a partir de imagen 2D + SMILES: clasificación binaria (ClinTox-V, BBBP-V, BACE-V) y regresión numérica (ESOL-V).
- Clasificación mediante lectura de logits "Yes"/"No" con umbral ajustable por tarea.
- Regresión mediante generación de un valor numérico acotado a 8 tokens.
- No soporta tool calling ni function calling.
- No está entrenado para agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; las salidas son binarias o numéricas.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras capacidades fuera de la tarea química.
- Incluye un cuaderno de análisis de desajuste de imagen (experimento adicional de solo inferencia).

## Casos de uso

- Cribado temprano de toxicidad clínica: el adaptador ClinTox-V permite clasificar moléculas candidatas como aprobadas o tóxicas a partir de su representación 2D y SMILES, útil como filtro previo en pipelines de descubrimiento de fármacos donde se descartan compuestos antes de ensayos costosos.
- Evaluación de penetración de la barrera hematoencefálica: el adaptador BBBP-V sirve para priorizar compuestos destinados a fármacos del sistema nervioso central, ya que la predicción de BBBP es un criterio de selección habitual en fases tempranas.
- Filtrado de inhibidores de BACE-1: el adaptador BACE-V puede integrarse en un flujo de selección de candidatos para enfermedad de Alzheimer, aunque su rendimiento cercano al azar (AUC 0,628) lo hace apto solo como experimento académico y no como filtro de producción.
- Estimación de solubilidad acuosa: el adaptador ESOL-V permite obtener una estimación aproximada de log mol/L para priorizar formulaciones, si bien la colapsación de predicciones a dos valores (−2,8 y −3,8) limita su utilidad práctica.
- Reproducción y docencia en visión-lenguaje aplicada a química: el repositorio sirve como material didáctico para estudiar QLoRA sobre BLIP-2, la lectura de logits para clasificación y el diseño de ablaciones de fidelidad multimodal.
- Auditoría de modelos multimodales: el cuaderno `additional_experiment/` permite reproducir el estudio de desajuste de imagen (condiciones A/B/C/D) y verificar si un adaptador realmente explota la información visual, una práctica recomendable antes de confiar en mejoras atribuidas a la visión.

## Benchmarks y rendimiento

Resultados en los conjuntos de test propios frente a los publicados en el artículo (BLIP-2 con LoRA, modo Image+Text, tablas 4 y 6):

| Dataset | Test n | Exactitud propia | F1 propio | ROC-AUC propio | Exactitud del articulo (F1) |
|---|---|---|---|---|---|
| ClinTox-V | 269 | 0,993 | 0,996 | 0,995 | 0,89 (0,93) |
| BBBP-V | 368 | 0,889 | 0,922 | 0,953 | 0,93 (0,96) |
| BACE-V | 121 | 0,587 | 0,590 | 0,628 | 0,86 (0,83) |

| Dataset | Test n | RMSE propio | MAE propio | RMSE del articulo |
|---|---|---|---|---|
| ESOL-V | 40 | 1,82 | 1,50 | 1,07 |

Las métricas de clasificación se calculan con umbral 0,5. En BACE-V, con su umbral ajustado (0,51), se obtiene exactitud 0,603 y F1 0,500.

Ablación de imagen (BBBP-V, n = 368):

| Condicion | Exactitud | F1 | AUC | Tasa de cambio vs A | Cambio de AUC vs A [IC 95%] |
|---|---|---|---|---|---|
| A: imagen correcta | 0,891 | 0,924 | 0,953 | — | — |
| B: imagen aleatoria | 0,886 | 0,921 | 0,952 | 2,5% | −0,001 [−0,003, +0,002] |
| D: imagen en blanco | 0,894 | 0,925 | 0,954 | 3,5% | +0,002 [−0,003, +0,006] |

Ablación de imagen (BACE-V, n = 117):

| Condicion | Exactitud | AUC | Tasa de cambio vs A | Cambio de AUC vs A [IC 95%] |
|---|---|---|---|---|
| A: imagen correcta | 0,607 | 0,633 | — | — |
| B: imagen aleatoria | 0,621 | 0,629 | 7,9% | −0,003 [−0,038, +0,028] |
| D: imagen en blanco | 0,453 | 0,431 | 65,0% | −0,201 [−0,378, −0,012] |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base BLIP-2 OPT-2.7B en precisión completa ronda los 5-6 GB, y en 4-bit NF4 aproximadamente 2-3 GB, más el coste de la imagen y del codificador visual.
- GPU recomendadas: no especificadas por el autor. Por tamano del base, una RTX 3090 o RTX 4090 (24 GB) es suficiente; A100 o H100 no son necesarias.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más en 4-bit, aunque el autor no publica requisitos verificados.
- Opciones de despliegue: PEFT sobre `Salesforce/blip2-opt-2.7b` con la librería `transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato LoRA no es directamente compatible con llama.cpp sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MolVision LoRA (este) | Base ~2,7B + LoRA r=16 | No disponible | Imagen 2D + SMILES para propiedades moleculares | No disponible | Hugging Face, 0 descargas, 1 like |
| BLIP-2 OPT-2.7B (Salesforce) | ~2,7B | No disponible | Modelo base vision-lenguaje general | No disponible en la informacion | Hugging Face, ampliamente usado |
| MolVision original (articulo NeurIPS 2025) | No disponible | No disponible | Metodologia de referencia con resultados publicados | No disponible | Articulo y benchmarks publicados |

No se dispone de datos suficientes para comparar con otros adaptadores específicos de predicción de propiedades moleculares.

## Limitaciones y advertencias

- El adaptador de BBBP-V parece funcionar como un clasificador basado solo en SMILES: sustituir la imagen por un cuadrado blanco no altera el rendimiento (AUC 0,953 frente a 0,954), lo que cuestiona que la información visual se esté utilizando.
- BACE-V está muy por debajo del artículo y cerca del azar (exactitud 0,587, AUC 0,628); el mejor AUC de validación no se registró (`NaN` en `metrics.json`), por lo que la selección de época y el ajuste de umbral no son fiables.
- ESOL-V colapsa sus predicciones a dos valores (−2,8 y −3,8); el RMSE (1,82) solo mejora ligeramente respecto a predecir siempre la media de entrenamiento (RMSE 1,91), y el conjunto de test tiene solo 40 moléculas.
- ClinTox-V está fuertemente desbalanceado (~93% positivos en el test), por lo que exactitud y F1 están inflados; la exactitud balanceada es 0,996 y el AUC 0,995.
- La ablación de imagen solo se realizó en inferencia: demuestra que el modelo entrenado no usa la imagen al predecir, pero no que las imágenes sean inútiles durante el entrenamiento.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor y al modelo base.
- Repositorio con 0 descargas y 1 like: no hay evidencia de uso en producción ni validación externa.
- Riesgo de alucinación en la tarea de regresión: las salidas numéricas generadas libremente pueden ser inconsistentes, como muestra la colapsación observada en ESOL-V.
- No hay información sobre sesgos, cobertura de idiomas ni robustez frente a entradas fuera de distribución.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Meh-11/molvision-lora
- Modelo base: https://huggingface.co/Salesforce/blip2-opt-2.7b
- Articulo de referencia: MolVision: Molecular Property Prediction with Vision Language Models (Adak, Rawat y Vyas, NeurIPS 2025 Datasets & Benchmarks); no se proporciona URL directa en la informacion disponible.
