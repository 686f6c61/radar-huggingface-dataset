# hsci7001-group8/hsci7001-drp-transformer

## Resumen

El HSCI7001 DRP Transformer es un prototipo de investigación desarrollado como proyecto de curso para la asignatura *Artificial Intelligence in Medicine* (HSCI7001) de la Universidad de Macao. Se trata de un transformer de pequeño tamaño (610.753 parámetros) que predice la sensibilidad de una línea celular cancerosa a un fármaco, expresada como el logaritmo natural de la IC50 (ln IC50). La entrada combina la representación SMILES del fármaco con el perfil de expresión génica de la línea celular.

El modelo aborda un problema clásico de farmacogenómica: la predicción de respuesta a fármacos (*drug response prediction*, DRP) a partir de datos moleculares. Está entrenado sobre el conjunto de datos GDSC curated release (Zenodo 7060305), que contiene 233.738 pares (línea celular, fármaco) correspondientes a 966 líneas celulares y 282 fármacos. Los pesos publicados se entrenaron sobre un subconjunto estratificado de 80.088 pares (34 % del total).

Es relevante como ejemplo didáctico de pipeline completo de aprendizaje profundo aplicado a biomedicina, con código reproducible, demo en navegador y pesos separados para distintos regímenes de evaluación (split aleatorio y *cold start*). No obstante, sus propios autores lo etiquetan explícitamente como prototipo de investigación no apto para uso clínico, y sus métricas en escenarios de fármacos no vistos son pobres.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder de dos ramas (fármaco + línea celular) con fusión por concatenación |
| Parámetros totales | 610.753 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 76 tokens (longitud máxima de la secuencia SMILES) |
| Tipos de cuantización | no disponible (pesos en FP32; no se publican variantes cuantizadas) |
| Idiomas soportados | en (inglés, a nivel de documentación; la entrada es SMILES y vectores numéricos) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `pytorch_model.bin` (PyTorch), `checkpoint_drug_cold.pt`, `checkpoint_cell_cold.pt` |

## Arquitectura y entrenamiento

El modelo consta de dos ramas independientes que se fusionan al final. La rama del fármaco aplica *token embedding* de dimensión 64 más codificación posicional, seguida de dos bloques Transformer (4 cabezas, FFN de 128, pre-LN) y *masked mean pooling*, produciendo una representación de 64 dimensiones. La rama celular proyecta los 2.000 genes más variables mediante dos capas densas (2.000 → 256 → 64) con activación ReLU y dropout de 0,2. La fusión concatena ambas representaciones (128 dimensiones) y pasa por dos capas (128 → 64 → 1) que emiten el valor escalar de ln IC50.

El entrenamiento se realizó sobre el GDSC curated release, usando los 2.000 genes más variables seleccionados sobre las células de entrenamiento y un vocabulario SMILES de 30 tokens con longitud máxima de 76. Los pesos publicados corresponden a un subconjunto de 80.088 pares (34 % del total) que cubre las 966 líneas celulares y los 282 fármacos. Se definieron tres particiones a nivel de entidad: aleatoria, fármaco nuevo (*cold start*) y línea celular nueva (*cold start*). No se documenta uso de RLHF, DPO ni técnicas de alineación; el entrenamiento es supervisado con pérdida de regresión (MSE sobre ln IC50). Un entrenamiento completo tarda aproximadamente 20-25 minutos en CPU. El modelo *cold start* de fármacos se detuvo tras 4 épocas porque la validación divergió.

## Capacidades

- Predicción de sensibilidad a fármacos: estima ln IC50 a partir de SMILES del fármaco y expresión génica de la línea celular.
- Procesamiento de representaciones moleculares: tokeniza cadenas SMILES con vocabulario propio de 30 tokens.
- Integración multimodal tabular-secuencial: combina un vector numérico de 2.000 genes con una secuencia discreta.
- Inferencia ligera: 610.753 parámetros permiten ejecución en CPU en segundos.
- Reproducibilidad: incluye código de preparación de datos, entrenamiento y evaluación.
- No soporta *tool calling*, agentes, razonamiento multi-paso, visión, audio ni generación de texto libre.
- No es un modelo de lenguaje: no genera texto ni mantiene conversaciones.

## Casos de uso

- Docencia y formación en IA biomédica: sirve como ejemplo completo y reproducible de pipeline DRP para asignaturas de machine learning aplicado a medicina, con código de entrenamiento y evaluación incluido.
- Prototipado de cribado virtual: permite estimar de forma rápida la sensibilidad de líneas celulares a fármacos concretos antes de experimentos de laboratorio, usando el demo o la API local.
- Análisis de expresión génica como predictor: útil para estudiar qué fracción de la señal de respuesta proviene del perfil transcriptómico frente a la identidad del fármaco (el propio modelo demuestra que la mayor parte de la señal en el split aleatorio proviene del fármaco).
- Benchmark de referencia interna: sus métricas por split (RMSE, Pearson, Spearman) y las líneas base publicadas (MLP, Ridge) permiten comparar nuevas arquitecturas DRP sobre el mismo conjunto GDSC.
- Exploración de generalización *cold start*: los checkpoints separados para fármaco nuevo y línea celular nueva permiten estudiar el comportamiento del modelo ante entidades no vistas.
- Integración en pipelines de investigación: el helper `load_local()` y el código `modeling_drp.py` permiten incorporar el modelo en scripts de análisis farmacogenómico existentes.

## Benchmarks y rendimiento

Métricas de test sobre ln IC50 (RMSE menor es mejor), según la model card:

| Split | RMSE | Pearson | Spearman |
|---|---|---|---|
| Aleatorio | 1,206 | 0,888 | 0,865 |
| Fármaco nuevo (cold start) | 2,371 | 0,424 | 0,358 |
| Línea celular nueva (cold start) | 1,363 | 0,865 | 0,843 |

Líneas base de referencia en las mismas particiones:

| Modelo | RMSE aleatorio | RMSE fármaco nuevo | RMSE línea nueva |
|---|---|---|---|
| MLP | 1,167 | 2,273 | 1,371 |
| Ridge solo fármaco | 1,623 | 12,041 | 1,707 |
| Ridge solo célula | 2,568 | 2,529 | 2,829 |

El transformer no supera al MLP en el split aleatorio (1,206 frente a 1,167) y su rendimiento se degrada notablemente con fármacos no vistos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB (610.753 parámetros en FP32, aproximadamente 2,4 MB de pesos más activaciones mínimas).
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. Una GPU consumer (GTX 1650, RTX 3060 o superior) no aporta ventaja significativa.
- Cabe en cualquier GPU consumer y en CPU sin problemas.
- Opciones de despliegue: PyTorch nativo mediante `modeling_drp.py` y `load_local()`; no se publican integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles de forma explícita; el entrenamiento completo tarda 20-25 minutos en CPU, lo que sugiere inferencia en el orden de milisegundos por muestra.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | RMSE aleatorio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HSCI7001 DRP Transformer | 610.753 | SMILES (76) + 2.000 genes | 1,206 | CC-BY-4.0 | Hugging Face |
| MLP (línea base del mismo estudio) | no disponible | 2.000 genes + fármaco | 1,167 | no disponible | no disponible |
| Ridge solo fármaco | no aplica | fármaco | 1,623 | no disponible | no disponible |
| Ridge solo célula | no aplica | 2.000 genes | 2,568 | no disponible | no disponible |

Las únicas alternativas documentadas son las líneas base incluidas en el propio estudio. No se dispone de información sobre otros modelos DRP comparables (por ejemplo, arquitecturas basadas en grafos moleculares) en la documentación proporcionada.

## Limitaciones y advertencias

- Prototipo de investigación: los autores indican explícitamente que no es apto para uso clínico.
- Rendimiento pobre con fármacos no vistos: RMSE de 2,371 y correlación de Pearson de 0,424 en *cold start* de fármaco; el modelo de ese split se detuvo tras 4 épocas por divergencia en validación.
- La mayor parte de la señal en el split aleatorio proviene de la identidad del fármaco, no de la biología celular, lo que limita la utilidad predictiva real.
- Entrenado sobre un subconjunto del 34 % del GDSC (80.088 de 233.738 pares), lo que puede infrautilizar la información disponible.
- Sesgos potenciales derivados del GDSC: cobertura limitada de fármacos (282) y líneas celulares (966), predominantemente de cáncer; el modelo no generaliza a fármacos o tejidos fuera de esa distribución.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de predicciones erróneas con apariencia de precisión en fármacos o líneas celulares fuera del vocabulario de entrenamiento.
- Idiomas: la entrada es SMILES y vectores numéricos; la documentación está en inglés y no hay soporte multilingüe.
- Licencia CC-BY-4.0 permite uso comercial con atribución, pero el estado de prototipo y la ausencia de validación clínica desaconsejan cualquier uso en producción sanitaria.
- No se publican variantes cuantizadas ni integraciones con servidores de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hsci7001-group8/hsci7001-drp-transformer
- Demo en navegador: https://inotkz-hsci7001-drp-demo.static.hf.space
- Dataset GDSC curated release (Zenodo): https://zenodo.org/records/7060305
