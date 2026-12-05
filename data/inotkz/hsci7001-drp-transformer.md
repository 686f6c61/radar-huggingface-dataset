# InotKZ/hsci7001-drp-transformer

## Resumen

HSCI7001 DRP Transformer es un prototipo de investigación desarrollado como proyecto final del curso HSCI7001 *Artificial Intelligence in Medicine* de la Universidad de Macao. El modelo predice la sensibilidad de una línea celular cancerosa a un fármaco concreto, estimando el valor de ln IC50 a partir de la representación SMILES del compuesto y del perfil de expresión génica de la línea celular. Se trata de un transformer pequeño, con apenas 610.753 parámetros, diseñado para explorar la viabilidad de arquitecturas de atención en el modelado de respuesta a fármacos a escala académica.

El modelo combina una rama de fármaco basada en transformer con una rama de línea celular implementada como perceptrón multicapa sobre 2.000 genes, fusionadas mediante capas densas. Se entrenó sobre un subconjunto de 80.088 pares (línea celular, fármaco) del conjunto GDSC curated release, cubriendo 966 líneas celulares y 282 fármacos. Su relevancia es fundamentalmente didáctica y metodológica: ilustra cómo formular la predicción de respuesta a fármacos como un problema supervisado multimodal y evidencia empíricamente las dificultades del arranque en frío con fármacos no vistos.

No es un modelo listo para producción ni para uso clínico, como el propio autor advierte. Su utilidad práctica se limita a experimentación académica, reproducción de resultados y como punto de partida para arquitecturas más ambiciosas en farmacogenómica computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (rama de fármaco con 2 bloques transformer + rama de línea celular MLP, fusionadas) |
| Parametros totales | 610.753 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 76 tokens (longitud máxima de SMILES) |
| Tipos de cuantizacion | no disponible (pesos en precisión original, sin versiones cuantizadas publicadas) |
| Idiomas soportados | en (etiquetas y documentación; el modelo no procesa lenguaje natural) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`pytorch_model.bin`, `checkpoint_drug_cold.pt`, `checkpoint_cell_cold.pt`) |

## Arquitectura y entrenamiento

El modelo se estructura en dos ramas paralelas. La rama de fármaco procesa la secuencia SMILES mediante embeddings de token de dimensión 64, codificación posicional y dos bloques transformer con 4 cabezas de atención, feed-forward de 128 unidades y pre-LN, seguidos de un masked mean pooling que produce un vector de 64 dimensiones. La rama de línea celular recibe un vector de 2.000 genes estandarizados y lo proyecta mediante dos capas densas (2.000 → 256 → 64) con activación ReLU y dropout de 0,2. La fusión concatena ambas representaciones (128 dimensiones) y pasa por dos capas densas (128 → 64 → 1) que producen el valor escalar de ln IC50.

El entrenamiento se realizó sobre la GDSC curated release (Zenodo 7060305, CC-BY-4.0), que contiene 233.738 pares (línea celular, fármaco), 966 líneas celulares y 282 fármacos. Los pesos publicados corresponden a un subconjunto estratificado por fármaco de 80.088 pares (34 % del total) que mantiene cobertura completa de todas las líneas y fármacos. Las características de entrada son los 2.000 genes más variables seleccionados sobre las células de entrenamiento, un vocabulario SMILES de 30 tokens con longitud máxima 76, y estandarización por gen con media y desviación típica almacenadas en `scaler_stats.json`. El autor reporta tres particiones de evaluación (aleatoria, fármaco nuevo y línea celular nueva) y entrena un modelo independiente por partición. No se menciona uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de regresión biológica.

## Capacidades

- Predicción de ln IC50 (logaritmo de la concentración inhibitoria semimáxima) para pares (fármaco, línea celular) como tarea de regresión escalar.
- Procesamiento de representaciones moleculares en formato SMILES con un vocabulario cerrado de 30 tokens.
- Integración de perfiles de expresión génica de 2.000 genes estandarizados por gen.
- Generalización a líneas celulares no vistas durante el entrenamiento (cold start de línea celular) con degradación moderada del rendimiento.
- Generalización limitada a fármacos no vistos (cold start de fármaco), con colapso del rendimiento según reporta el autor.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni generación de texto libre.
- Capacidad multilingüe inexistente: no es un modelo de lenguaje.

## Casos de uso

- Docencia y reproducción de experimentos en cursos de IA aplicada a medicina: el repositorio incluye `prepare.py`, `train.py` y `evaluate.py`, y el autor documenta un tiempo de entrenamiento de 20-25 minutos en CPU por partición, lo que permite reproducir el pipeline completo en un portátil.
- Comparación de arquitecturas multimodales en farmacogenómica: sirve como referencia transformer frente a baselines Ridge y MLP, con métricas publicadas en las tres particiones para contextualizar mejoras.
- Estudio de estrategias de partición y fuga de información: las particiones estratificadas por entidad (fármaco, línea celular) permiten analizar cuánto del rendimiento depende de la identidad del fármaco frente a la biología de la línea celular.
- Prototipado de pipelines de features genómicas: el código de selección de los 2.000 genes más variables y de estandarización por gen es reutilizable en proyectos que necesiten construir entradas tabulares a partir de matrices de expresión.
- Demostración interactiva en el aula: el espacio de Hugging Face permite seleccionar fármaco y línea celular y obtener una predicción en el navegador, útil para ilustrar el flujo entrada-salida de un modelo multimodal sin instalación.
- Punto de partida para extensiones: al ser código abierto y con pesos publicados, se puede sustituir la rama MLP por un encoder génico más potente, ampliar el vocabulario SMILES o incorporar descriptores moleculares adicionales.

## Benchmarks y rendimiento

Resultados publicados por el autor (RMSE sobre ln IC50 en test, menor es mejor; se incluyen los baselines reportados en la misma model card):

| Modelo | Split aleatorio (RMSE / Pearson / Spearman) | Fármaco nuevo (RMSE / Pearson / Spearman) | Línea nueva (RMSE / Pearson / Spearman) |
|---|---|---|---|
| DRP Transformer | 1,206 / 0,888 / 0,865 | 2,371 / 0,424 / 0,358 | 1,363 / 0,865 / 0,843 |
| MLP | 1,167 / no disponible / no disponible | 2,273 / no disponible / no disponible | 1,371 / no disponible / no disponible |
| Ridge solo fármaco | 1,623 / no disponible / no disponible | 12,041 / no disponible / no disponible | 1,707 / no disponible / no disponible |
| Ridge solo célula | 2,568 / no disponible / no disponible | 2,529 / no disponible / no disponible | 2,829 / no disponible / no disponible |

El transformer supera a los baselines lineales en el split aleatorio y en el de línea celular nueva, pero queda ligeramente por detrás del MLP en RMSE en los tres escenarios. En el split de fármaco nuevo el modelo diverge y el autor detalla que el entrenamiento se detuvo tras 4 épocas por divergencia en validación. No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) porque el modelo no realiza tareas de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32, dado el tamaño de 610.753 parámetros (aproximadamente 2,4 MB solo en pesos, más los buffers de entrada de 2.000 genes y 76 tokens). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; el autor reporta entrenamiento en CPU en 20-25 minutos por partición. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) acelera la inferencia de forma trivial.
- Cabe en GPU consumer: sí, en todas, incluidas iGPU y CPUs modernas.
- Opciones de despliegue: PyTorch nativo mediante `modeling_drp.py` y `load_local()`; el autor no publica integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de regresión.
- Latencia y throughput estimados: no disponibles de forma explícita; por el tamaño del modelo, la inferencia por muestra es del orden de milisegundos en CPU y microsegundos en GPU, aunque el cuello de botella real es la preparación del vector de expresión génica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HSCI7001 DRP Transformer | 610.753 | 76 tokens SMILES + 2.000 genes | Regresión ln IC50 | CC-BY-4.0 | Pesos en HF |
| MLP (baseline del autor) | no disponible | 2.000 genes + representación de fármaco | Regresión ln IC50 | no disponible | Solo métricas en la model card |
| Ridge solo fármaco | no disponible | Representación de fármaco | Regresión ln IC50 | no disponible | Solo métricas en la model card |
| Ridge solo célula | no disponible | 2.000 genes | Regresión ln IC50 | no disponible | Solo métricas en la model card |

No se dispone de información sobre otros modelos públicos comparables de predicción de respuesta a fármacos en la documentación proporcionada; los únicos puntos de comparación son los baselines internos del propio autor.

## Limitaciones y advertencias

- Prototipo de investigación: el autor indica explícitamente "not for clinical use"; no debe emplearse para decisiones terapéuticas ni diagnóstico.
- Colapso en arranque en frío con fármacos nuevos: RMSE de 2,371 frente a 1,206 en el split aleatorio, con divergencia en validación y parada tras 4 épocas. La mayor parte de la señal en el split aleatorio proviene de la identidad del fármaco, no de la biología de la línea celular.
- Rendimiento inferior al MLP en RMSE en las tres particiones, lo que sugiere que la atención sobre SMILES no aporta ventaja frente a una representación tabular simple a esta escala.
- Vocabulario SMILES cerrado de 30 tokens y longitud máxima de 76: los fármacos fuera de ese vocabulario se mapean a `<unk>` y degradan la predicción.
- Dependencia estricta del orden de los 2.000 genes y de las estadísticas de estandarización: cualquier desviación en el orden de columnas o en el cálculo de media y desviación típica invalida las predicciones.
- Entrenado sobre un subconjunto del 34 % de los pares disponibles (80.088 de 233.738), lo que limita la cobertura de combinaciones farmacológicas.
- Sesgos potenciales derivados del conjunto GDSC: sobrerrepresentación de determinadas líneas celulares y familias de fármacos, y sesgo hacia compuestos oncológicos.
- Riesgo de alucinación no aplicable en sentido estricto (no genera texto), pero sí de predicciones con apariencia precisa y error elevado, especialmente en fármacos no vistos.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el carácter de prototipo y la falta de validación externa desaconsejan cualquier aplicación clínica o industrial sin reevaluación.
- Documentación con erratas en los comandos de la model card (por ejemplo, `ash`, `	rain.py`, `esults/03_main.csv`) y discrepancia entre el ID del repositorio citado en el comando de clonado y el ID publicado, lo que puede dificultar la reproducción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InotKZ/hsci7001-drp-transformer
- Demo interactiva: https://inotkz-hsci7001-drp-demo.static.hf.space
- Dataset GDSC curated release (Zenodo 7060305): https://zenodo.org/records/7060305
- Referencia del dataset: Shen (2022), GDSC curated release, CC-BY-4.0
- Repositorio citado en la model card para clonado: https://huggingface.co/hsci7001-group8/hsci7001-drp-transformer (el ID no coincide con el publicado; verificar disponibilidad)
