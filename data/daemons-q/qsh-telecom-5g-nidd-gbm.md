# Daemons-Q/qsh-telecom-5g-nidd-gbm

## Resumen

qsh-telecom-5g-nidd-gbm es un clasificador tabular de ataques de red para entornos 5G, desarrollado por Daemons-Q como parte del proyecto QSMPC-QKD-QHE-AI-Hybrid, una demostración de orquestación quantum-safe. El modelo distingue entre 9 clases de tráfico de red (Benign, UDPFlood, HTTPFlood, SlowrateDoS, TCPConnectScan, entre otras) a partir de 46 características estadísticas de flujo extraídas de capturas reales de red 5G. No es un modelo de lenguaje: es un gradient-boosted tree exportado a ONNX para clasificación tabular, pensado para ejecutarse en el navegador mediante onnxruntime-web.

El modelo se entrenó sobre el dataset público 5G-NIDD (1.215.890 flujos reales y 113 columnas), aunque el autor reporta métricas sobre un subconjunto depurado de 934.361 filas tras eliminar una copia duplicada de tráfico Benign. La model card es inusualmente transparente sobre las limitaciones metodológicas de los benchmarks publicados, y documenta con detalle los problemas de fuga de información (data leakage) del corpus original.

Su relevancia radica en dos aspectos: por un lado, demuestra un pipeline completo de detección de intrusiones en red con despliegue ligero en navegador; por otro, el autor documenta explícitamente que buena parte de las cifras de referencia del dataset 5G-NIDD descansan sobre columnas de posición de fichero (Seq, Offset) que no son features de red legítimas, lo que convierte la ficha en un caso de estudio sobre evaluación rigurosa en seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient-boosted trees (GBM) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, 46 features de entrada) |
| Tipos de cuantizacion | no disponible (formato ONNX; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es un conjunto de árboles con boosting de gradiente (gradient-boosted trees) que opera sobre 46 características estadísticas de flujo de red, sin componente neuronal ni atención. Se exporta a formato ONNX para permitir inferencia portable con onnxruntime y onnxruntime-web, lo que habilita su ejecución tanto en servidor como directamente en el navegador del cliente.

El entrenamiento se realizó sobre el dataset 5G-NIDD (fichero BTS1_BTS2_fields_preserved.csv), que contiene 1.215.890 flujos reales de 5G con 113 columnas y 9 clases. El autor reporta 934.361 muestras tras eliminar la copia duplicada de Benign, con un reparto estratificado aleatorio y 233.591 muestras de evaluación. No se documenta el número de estimadores, profundidad, tasa de aprendizaje ni la función de pérdida. La innovación destacable no está en la arquitectura, sino en la auditoría metodológica: el autor mide explícitamente el impacto de las columnas de posición de fichero (Unnamed: 0, Rank, Seq, Offset, IdleTime) y demuestra que sin ellas ningún modelo puede superar el 0,7685 de accuracy binaria sobre las filas tal como se publicaron.

## Capacidades

- Clasificación multiclase de tráfico de red en 9 categorías de ataque y tráfico benigno.
- Detección de ataques de denegación de servicio (UDPFlood, HTTPFlood, SlowrateDoS) y de escaneo de conexiones (TCPConnectScan).
- Inferencia en navegador mediante onnxruntime-web, sin necesidad de backend.
- Procesamiento de 46 features tabulares por muestra, con throughput medido de 233.591 evaluaciones en 134,3 segundos (aproximadamente 1.739 muestras por segundo).
- Integración en pipelines de orquestación quantum-safe (proyecto QSMPC-QKD-QHE-AI-Hybrid).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es un clasificador tabular puro.

## Casos de uso

- Detección de intrusiones en redes 5G en tiempo real: el modelo clasifica flujos individuales a partir de estadísticas agregadas, adecuado para despliegue en el plano de datos con latencia de milisegundos por muestra.
- Monitorización en el navegador: al ejecutarse con onnxruntime-web, permite construir paneles de seguridad que clasifiquen tráfico capturado sin enviar datos a un servidor, útil en entornos con requisitos de privacidad.
- Filtrado previo en SOC (Security Operations Center): como clasificador de primera línea para etiquetar flujos sospechosos antes de escalar a analistas humanos, aprovechando su bajo coste computacional.
- Prototipado de investigación en seguridad 5G: sirve como baseline reproducible sobre 5G-NIDD con métricas documentadas y advertencias explícitas sobre fugas de información.
- Validación de pipelines de captura: la discrepancia entre las métricas sobre filas publicadas (0,7616 sin identificadores) y filas depuradas (0,9979) permite auditar si un sistema de captura está introduciendo columnas de posición de fichero.
- Demostración de orquestación quantum-safe: integrado en el proyecto QSMPC-QKD-QHE-AI-Hybrid como caso de uso de clasificación de telecomunicaciones dentro de un flujo con criptografía post-cuántica.
- Evaluación comparativa de modelos de detección: sus métricas detalladas (accuracy agregada, macro F1, baseline de mayoría, contrafactual de fuga) permiten comparar clasificadores tabulares sobre el mismo corpus.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| aggregate_accuracy | 0,997932 |
| macro_f1 | 0,997244 |
| leak_counterfactual_accuracy | 0,999987 |
| leak_counterfactual_accuracy_gain | 0,002055 |
| leak_counterfactual_macro_f1 | 0,99977 |
| majority_baseline | 0,489468 |
| n_classes | 9 |
| n_classes_predicted | 9 |
| n_eval | 233.591 |
| n_features | 46 |
| n_samples | 934.361 |
| wall_clock_s | 134,3 |

Anclas publicadas sobre 5G-NIDD (no comparaciones directas, según el autor):

| Referencia | Metrica | Valor | Tarea |
|---|---|---|---|
| Wang, Fok & Thing (CNN clásica) | accuracy | 99,61 % | binaria benigno/malicioso |
| Wang, Fok & Thing (Quan-ConvCNN híbrida) | accuracy | 99,71 % | binaria benigno/malicioso |
| Samarakoon et al. (random forest, arXiv:2212.01298) | accuracy | 99,48 % | 9 clases, top-10 features |
| BiTAD (Future Internet 17(11):482) | accuracy | 90,47 % | multiclase |
| Este modelo (filas publicadas, sin identificadores) | accuracy | 0,7616 | binaria |
| Este modelo (filas publicadas, con IdleTime) | accuracy | 0,9829 | binaria |
| Este modelo (28 inputs de Wang et al., con Offset) | accuracy | 0,9599 | binaria |
| Este modelo (28 inputs de Wang et al., sin Offset) | accuracy | 0,7643 | binaria |
| Este modelo (validación cruzada entre estaciones base, con copias) | accuracy | 0,4199 / 0,6059 | binaria |
| Este modelo (validación cruzada entre estaciones base, sin copias) | accuracy | 0,9973 / 0,9877 | binaria |

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo es tabular y se ejecuta en CPU. El tamaño del repositorio es de 0,0 GB según Hugging Face, lo que sugiere un artefacto ONNX muy pequeño (decenas de MB como máximo).
- GPU recomendadas: ninguna necesaria; funciona en CPU convencional y en navegador.
- Compatibilidad con GPU de consumo: irrelevante, no requiere aceleración gráfica.
- Opciones de despliegue: onnxruntime (servidor), onnxruntime-web (navegador), y cualquier runtime compatible con ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos tabulares.
- Latencia y throughput: 233.591 evaluaciones en 134,3 segundos, aproximadamente 1.739 muestras por segundo en el entorno de medida del autor (hardware no especificado).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| qsh-telecom-5g-nidd-gbm | GBM sobre ONNX | no disponible | no aplica | macro F1 0,9972 (9 clases, filas depuradas) | CC-BY-4.0 | Hugging Face |
| Random forest de Samarakoon et al. | Random forest | no disponible | no aplica | accuracy 99,48 % (9 clases, top-10 features) | según paper | Publicación académica |
| BiTAD | no disponible | no disponible | no aplica | accuracy 90,47 % (multiclase) | según paper | Publicación académica |
| CNN de Wang, Fok & Thing | CNN | no disponible | no aplica | accuracy 99,61 % (binaria) | según paper | Publicación académica |
| Quan-ConvCNN de Wang, Fok & Thing | Híbrido cuántico-clásico | no disponible | no aplica | accuracy 99,71 % (binaria) | según paper | Publicación académica |

Las cifras no son directamente comparables: el autor advierte que las anclas binarias y las multiclase usan métricas distintas (accuracy frente a macro F1) y que las filas de evaluación difieren (filas publicadas frente a filas depuradas).

## Limitaciones y advertencias

- El modelo es un clasificador tabular, no un modelo de lenguaje: no genera texto, no razona y no admite instrucciones en lenguaje natural.
- Riesgo de fuga de información en el corpus original: sobre las 1.215.890 filas tal como se publicaron, ningún modelo que use solo features de red puede superar 0,7685 de accuracy binaria, porque una columna de posición de fichero (Offset) distingue las dos copias del mismo ataque etiquetadas de forma contradictoria.
- Las métricas de 0,9979 se obtuvieron sobre filas depuradas y con un reparto aleatorio estratificado; no reflejan el rendimiento en generalización a estaciones base no vistas (0,4199 y 0,6059 con las copias presentes, 0,9973 y 0,9877 sin ellas).
- El autor declara explícitamente que este es un modelo en texto plano: ningún camino de código lo evalúa bajo cifrado, pese a las etiquetas quantum-safe y privacy-preserving del repositorio.
- Sesgos conocidos: no documentados, aunque la composición del dataset (9 clases con fuerte desbalanceo, baseline de mayoría de 0,4895) puede favorecer las clases mayoritarias.
- Limitaciones de idioma: no aplica, pero la model card está en inglés y no hay documentación en castellano.
- Licencia CC-BY-4.0: permite uso comercial con atribución obligatoria a Y. Siriwardhana et al. y al dataset 5G-NIDD (doi:10.23729/e80ac9df-d9fb-47e7-8d0d-01384a415361).
- Para producción: la validación cruzada entre estaciones base muestra una caída drástica del rendimiento, por lo que no debe desplegarse en redes distintas de las de entrenamiento sin revalidación.
- Cero descargas y cero likes en Hugging Face: no hay evidencia de uso comunitario ni de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Daemons-Q/qsh-telecom-5g-nidd-gbm
- Repositorio del proyecto QSMPC-QKD-QHE-AI-Hybrid: https://github.com/Quantum-Daemons/QSMPC-QKD-QHE-AI-Hybrid
- Paper del dataset 5G-NIDD (Samarakoon et al.): https://arxiv.org/abs/2212.01298
- DOI del dataset 5G-NIDD: https://doi.org/10.23729/e80ac9df-d9fb-47e7-8d0d-01384a415361
- Descriptor del dataset (IEEE Data Descriptions): doi:10.1109/IEEEDATA.2025.3592888
- Referencia BiTAD: Future Internet 17(11):482
