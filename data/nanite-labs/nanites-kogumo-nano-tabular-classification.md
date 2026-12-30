# Nanite-Labs/nanites-kogumo-nano-tabular-classification

## Resumen

Kogumo nano es un modelo fundacional tabular a escala nano (2,19 millones de parametros) para clasificacion multiclase, desarrollado por Nanite-Labs como version reducida de KumoTabular de NVIDIA (arXiv:2611.23001). Resuelve un problema concreto: clasificar filas no etiquetadas de una tabla tabular sin entrenamiento por conjunto de datos, mediante un unico pase hacia delante (*in-context learning*) que toma filas etiquetadas como contexto.

La arquitectura combina un codificador de celdas con embeddings de Fourier agrupados, atencion intercalada de columnas y filas con escala LogScale, y un transformer ICL de 192 dimensiones, 6 capas y 6 cabezas, rematado por una cabeza clasificadora de dos capas con 10 logits. Se entreno exclusivamente con tablas sinteticas generadas desde un prior de modelos causales estructurales adaptado a clasificacion.

Su relevancia actual es la de un modelo de referencia extremadamente ligero: cabe en CPU o en cualquier GPU de consumo, se ejecuta en 0,3-1,0 s por split segun el autor y sirve como linea base reproducible para investigacion en modelos fundacionales tabulares y para validar el pipeline de inferencia del ecosistema Kumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de celdas + transformer ICL (192 dimensiones, 6 capas, 6 cabezas) con atencion intercalada de columnas y filas, LogScale y cabeza clasificadora de dos capas |
| Parametros totales | 2.185.926 entrenables (2,19 M); el checkpoint incluye ademas 40 elementos de buffer `inv_freq` de RoPE |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Hasta 4096 filas en contexto (protocolo de benchmark); entrenado con tablas de 256-4096 filas y 2-32 columnas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no de lenguaje) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | PyTorch (`model.pt`), safetensors float32 (`model.safetensors`), checkpoint de etapa 1 (`stage1.pt`) |

## Arquitectura y entrenamiento

El modelo procesa una tabla comprimiendo cada fila en una representacion numerica mediante un codificador de celdas con dimension 64 y tres etapas intercaladas de codificador (lectura por induccion en 64 dimensiones, F16 y K3), con embeddings de Fourier agrupados por grupos de tres columnas. Sobre esa representacion actua un transformer de contexto con atencion intercalada de columnas y filas, escalado de atencion dependiente de la longitud (LogScale) y embeddings posicionales rotatorios (RoPE). La salida es un vector de 10 logits transformado por una cabeza de dos capas; por encima puede aplicarse un envoltorio ECOC para cubrir K > 10 clases en inferencia, que no se activa en conjuntos con K <= 10.

El preentrenamiento consta de dos etapas sobre muestras frescas del prior sintetico. La etapa 1 usa 512 filas, 40.000 pasos con 64 tablas por lote y tasa de aprendizaje 3e-4 con decaimiento coseno; los ultimos 3.000 pasos se completaron a LR residual tras un fallo del host reanudando desde el paso 37.000. La etapa 2 usa entre 256 y 4096 filas, 10.000 pasos con LR 4e-5 y aumentos de realismo y valores faltantes activados. La funcion de perdida es entropia cruzada con mascara de clases presentes en el contexto, de modo que las clases ausentes del contexto se enmascaran por carecer de significado cruzado entre tablas. Se emplearon Muon y AdamW como optimizadores. El numero total de tokens no se detalla mas alla de los pasos y lotes indicados.

## Capacidades

- Clasificacion multiclase in-context de filas tabulares con K nativo de 2 a 10 clases.
- Envoltorio ECOC para K > 10 clases en inferencia (no evaluado).
- Inferencia sin entrenamiento por conjunto de datos: un unico pase hacia delante con filas de contexto etiquetadas.
- Soporte de multiples estimadores (`num_estimators=4` en el ejemplo de uso) para agregar predicciones.
- Manejo de valores faltantes y aumentos de realismo incorporados en la etapa 2.
- Capacidad multilingue: no disponible.
- Tool calling, agentes, vision, audio, modo de razonamiento: no disponibles.

## Casos de uso

- Clasificacion rapida de tablas pequenas: para conjuntos con pocas clases (K <= 10) y hasta 4096 filas de contexto, el modelo predice probabilidades de clase sin reentrenar, con tiempos de ajuste declarados de 0,3-1,0 s.
- Linea base para investigacion en modelos tabulares: permite reproducir experimentos de in-context learning tabular sobre un checkpoint publico de 2,19 M de parametros con licencia permisiva.
- Prototipado de pipelines de AutoML: sustitucion o complemento de bosques aleatorios de AutoGluon para evaluar fidelidad de predicciones en el flujo de validacion cruzada.
- Despliegue en entornos sin GPU: al caber en CPU y en VRAM minima, permite clasificar loteadamente tablas en portatiles o estaciones sin acelerador.
- Validacion de datos etiquetados por humanos: uso de las probabilidades de clase para señalar filas ambiguas o contradictorias respecto al contexto etiquetado.
- Experimentos de robustez frente a cambios de distribucion: al estar entrenado sobre tablas sinteticas con aumentos de realismo y valores faltantes, sirve como control en pruebas de sensibilidad.
- Ensenanza y demos de clasificacion tabular: modelo pequeno con inferencia en segundos, adecuado para talleres o cuadernos reproducibles.

## Benchmarks y rendimiento

Piloto de clasificacion de TabArena con 3 conjuntos y 30 splits por conjunto. Protocolo: contexto limitado a 4096 filas, maximo 100 columnas por estimador, 4 estimadores; RF = RandomForest por defecto de AutoGluon sobre los mismos splits.

| Conjunto | Metrica | kogumo-nano-cls | RF (defaults) | Victorias emparejadas |
|---|---|---:|---:|---:|
| anneal (K=5) | log loss | 0,0307 ± 0,0160 | 0,0461 ± 0,0095 | 28/30 |
| MIC (K=8) | log loss | 0,4390 ± 0,0183 | 0,5121 ± 0,0321 | 30/30 |
| blood-transfusion (K=2) | ROC AUC | ≈0,751 (1−AUC 0,2490) | ≈0,682 (0,3180) | 30/30 |

Total: 88 de 90 splits emparejados con mejor resultado que RF. El autor no ha publicado todavia el resultado completo del conjunto de 38 datasets de TabArena.

## Requisitos de hardware

- VRAM estimada: el checkpoint float32 ocupa 2,19 M de parametros, es decir, unos 8,7 MB de pesos; con estados intermedios, contexto de hasta 4096 filas y 4 estimadores, el consumo es del orden de cientos de MB a pocos GB, pero no se proporciona una cifra medida.
- GPU recomendadas: cabe en cualquier GPU de consumo; el autor realizo las mediciones en una GPU de portatil compartida con otro trabajo de entrenamiento.
- Ejecucion en CPU: viable, ya que el modelo es de 2,19 M de parametros.
- Opciones de despliegue: libreria `kogumo` (PyTorch) mediante `NanoKumoTabular.from_pretrained`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 0,3-1,0 s por split en el piloto, medido en una GPU de portatil que compartia carga con otro trabajo, por lo que son cifras solo indicativas.
- Tokens de contexto: no aplica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| Kogumo nano (clasificacion) | 2,19 M | hasta 4096 filas de contexto | Apache-2.0 | Modelo de la ficha |
| Kogumo nano (regresion) | no disponible | no disponible | Apache-2.0 | Hermano del mismo autor, predice 99 cuantiles |
| RandomForest (AutoGluon, defaults) | no aplica (modelo de arboles) | limitado por memoria | biblioteca de terceros | Linea base del benchmark; 88/90 splits peor que Kogumo nano |
| KumoTabular (NVIDIA, upstream) | no disponible | no disponible | OpenMDW-1.1 | Modelo original del que deriva el shrink; pesos no redistribuidos |

Los resultados de la comparativa con RandomForest provienen del piloto del propio autor y no de una evaluacion independiente.

## Limitaciones y advertencias

- Solo clasificacion: para regresion hay que usar el repositorio hermano `nanites-kogumo-nano-tabular`.
- K nativo limitado a 10 clases; el envoltorio ECOC para K mayores no tiene resultados de benchmark publicados.
- Entrenado con tablas sinteticas iid de hasta 4096 filas y 32 columnas; los cambios de distribucion agrupados o temporales quedan fuera de alcance, y la receta de inferencia limita a 100 columnas por estimador.
- Evaluacion limitada a 3 conjuntos y un unico piloto; la ejecucion completa de 38 datasets de TabArena esta pendiente.
- Un solo semilla de preentrenamiento, lo que reduce la robustez estadistica de las cifras reportadas.
- Las mediciones de velocidad son relojes de pared de un solo portatil con GPU compartida.
- Riesgo de alucinacion en el sentido estricto del termino: no es un modelo de lenguaje; el riesgo analogo es de predicciones mal calibradas, no cuantificado estadisticamente fuera del piloto.
- Restricciones de licencia: Apache-2.0 para codigo y pesos, sin redistribucion de los pesos originales de NVIDIA; el codigo del backbone deriva de structured-data-models con avisos retenidos.
- No se documentan sesgos conocidos ni cobertura multilingue por no ser aplicable a un modelo tabular.
- Dependencia de la libreria `kogumo` y de `sdm` (`TableTensors`), con API concreta para la entrada; no se documentan formatos alternativos de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanite-Labs/nanites-kogumo-nano-tabular-classification
- Modelo hermano de regresion: https://huggingface.co/Nanite-Labs/nanites-kogumo-nano-tabular
- Repositorio y libreria: https://github.com/frankiethull/kogumo
- Paper de referencia: arXiv:2611.23001 (https://arxiv.org/abs/2611.23001)
- Resultado de busqueda web no relacionado con el modelo: https://fr.wikipedia.org/wiki/Nanorobot
