# kssrikar4/Mechanism-aware-retrosynthesis

## Resumen

Mechanism-aware-retrosynthesis es un modelo de aprendizaje profundo especializado en retrosíntesis química, es decir, la predicción de los precursores necesarios para sintetizar una molécula objetivo. Lo desarrolla el usuario kssrikar4 y se publica bajo licencia GPL-3.0. A diferencia de los grandes modelos de lenguaje químicos, este sistema no genera SMILES de forma autoregresiva, sino que opera en un espacio latente continuo de 256 dimensiones, donde proyecta tanto el producto objetivo como los candidatos de una base de datos para resolver la predicción mediante recuperación por similitud.

La arquitectura combina un proyector molecular que transforma una representación híbrida (fingerprint de Morgan de 1024 bits más 16 descriptores fisicoquímicos) en un vector latente normalizado, y un módulo recurrente basado en GRU denominado "dynamic thinking loop", que descompone la ruta sintética en pasos con un mecanismo de parada aprendido. El modelo se entrena con pérdida contrastiva InfoNCE, lo que permite un razonamiento químico rápido y sin truncamiento de secuencias.

Con aproximadamente 2 millones de parámetros y un repositorio de 0,1 GB, es un modelo muy ligero orientado a extracción de características y recuperación, no a generación de texto. Es relevante para quienes necesitan integrar retrosíntesis en pipelines de descubrimiento de fármacos o síntesis automatizada con requisitos de latencia bajos y sin depender de infraestructura de GPU de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: proyector MLP a espacio latente (256 dim) + módulo recurrente GRU con parada dinámica |
| Parametros totales | 1.999.233 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada fija de 1040 dimensiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo químico, no lingüístico; la model card declara `en`) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors (model.safetensors) + cache NPZ (preprocessed_routes_cache.npz) |

## Arquitectura y entrenamiento

El modelo se compone de dos bloques entrenables. El primero, `DynamicMolecularProjector`, recibe un vector de 1040 dimensiones (1024 bits de fingerprint de Morgan con radio 2 y 16 descriptores fisicoquímicos normalizados: peso molecular, LogP, TPSA, donadores y aceptores de enlaces de hidrógeno, enlaces rotables, fracción Csp3, anillos, heteroátomos, LabuteASA, etc.) y lo proyecta a una hipersuperficie unitaria de 256 dimensiones. El segundo, `DynamicThinkingRetroModel`, es una unidad recurrente GRU que "desenrolla" la ruta de retrosíntesis paso a paso y aprende cuándo detenerse mediante un mecanismo de halting, lo que permite manejar rutas de complejidad variable sin truncamiento.

El entrenamiento emplea pérdida contrastiva InfoNCE para alinear en el espacio latente productos y precursores, lo que habilita la predicción por recuperación del vecino más cercano sobre una tabla de candidatos precomputada. Los conjuntos de datos declarados son PaRoutes, USPTO y open-reaction-database/ord-data. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO (no aplica en un modelo químico de este tipo). La innovación destacable es el "dynamic thinking loop" con parada aprendida y la representación híbrida fingerprint + descriptores, que evita la generación secuencial de SMILES.

## Capacidades

- Predicción de precursores de retrosíntesis a partir de un SMILES de producto objetivo, devolviendo los top-k conjuntos de precursores con puntuación de similitud.
- Razonamiento químico en espacio latente continuo mediante recuperación por similitud coseno (espacio de 256 dimensiones normalizado).
- Descomposición de rutas sintéticas de complejidad variable mediante el módulo recurrente con parada dinámica.
- Extracción de características moleculares (pipeline `feature-extraction`): embeddings de 256 dimensiones para moléculas.
- Featurización híbrida integrada: fingerprint de Morgan (radio 2, 1024 bits) más 16 descriptores fisicoquímicos.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso general fuera del bucle retrosintético.
- Capacidades multilingües: no aplica; el modelo opera sobre representaciones químicas, no sobre texto.
- No dispone de modo thinking textual, visión ni audio.

## Casos de uso

- Planificación de síntesis en descubrimiento de fármacos: dado un SMILES de un compuesto candidato, el modelo devuelve los precursores más probables para que un químico medicinal evalúe rutas viables antes de sintetizar, gracias a la recuperación sobre una base de datos de reacciones conocidas.
- Integración en pipelines de síntesis automatizada: el modelo puede incrustarse como módulo de extracción de características y predicción en sistemas de planificación de rutas, con inferencia rápida al no generar secuencias token a token.
- Filtrado y priorización de librerías químicas: al proyectar moléculas a un espacio latente de 256 dimensiones, permite agrupar y recuperar compuestos con precursores similares para priorizar experimentos.
- Búsqueda de rutas alternativas: el mecanismo de parada dinámica permite obtener rutas de distinta profundidad para el mismo producto, útil cuando una ruta convencional falla por disponibilidad de reactivos.
- Análisis de reacciones en bases de datos: el modelo puede emplearse para enriquecer registros de USPTO u Open Reaction Database con embeddings y similitudes de precursores.
- Prototipado e investigación en química computacional: al ser ligero (2 M de parámetros, 0,1 GB), es adecuado para experimentos académicos en entornos con GPU modesta o incluso CPU.
- Enseñanza y demostraciones de retrosíntesis asistida por IA: su API de Python basada en RDKit permite construir demos interactivas de predicción de precursores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card declara las métricas top-k accuracy, similitud de Tanimoto y similitud coseno como métricas de evaluación, pero no incluye valores numéricos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos ocupan aproximadamente 8 MB en fp32 (2 M de parámetros). La tabla de candidatos precomputada en GPU puede requerir más memoria según el tamaño de la base de datos, pero no se especifica.
- GPU recomendadas: cualquier GPU CUDA moderna es suficiente; el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores. También funciona en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos unos pocos GB de VRAM.
- Opciones de despliegue: inferencia directa con PyTorch y safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles. Al ser un modelo de 2 M de parámetros con una única pasada por el proyector y búsqueda por similitud, la latencia por consulta debería ser del orden de milisegundos en GPU, aunque no se proporcionan cifras oficiales.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los sistemas de retrosíntesis habituales (por ejemplo, modelos seq2seq sobre USPTO o enfoques de búsqueda en árbol) no se detallan en la información disponible, por lo que no es posible establecer una comparativa con datos verificables.

## Limitaciones y advertencias

- Licencia GPL-3.0: el uso comercial implica obligaciones de copyleft; debe revisarse antes de integrarlo en productos propietarios.
- La predicción depende de una base de datos de candidatos (`preprocessed_routes_cache.npz`); sin ella, el modelo no puede resolver la recuperación, y la calidad depende de la cobertura de dicha base.
- Riesgo de predicciones químicamente inválidas o no viables: al ser un enfoque de recuperación por similitud, puede devolver precursores plausibles pero no sintetizables en la práctica.
- No se documentan sesgos específicos, pero la cobertura de los datasets (PaRoutes, USPTO, ORD) condiciona el dominio químico en el que el modelo es fiable.
- Limitaciones de idioma: no aplica, pero la model card declara `en` y no hay soporte multilingüe textual.
- El código de uso importa `train.py` (`DynamicMolecularProjector`, `DynamicThinkingRetroModel`), que debe estar disponible en el repositorio o en el entorno del usuario; no se garantiza su disponibilidad en la información proporcionada.
- No se han publicado métricas de rendimiento, por lo que su eficacia real frente a alternativas no está cuantificada.
- Modelo con muy pocas descargas (102) y sin likes, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kssrikar4/Mechanism-aware-retrosynthesis
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
