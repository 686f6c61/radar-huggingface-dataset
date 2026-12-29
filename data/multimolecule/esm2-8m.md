# multimolecule/esm2-8m

## Resumen

ESM-2-8m es la variante más pequena de la familia ESM-2 (Evolutionary Scale Modeling 2), un modelo de lenguaje de proteinas con arquitectura encoder-only basada en transformer y objetivo de masked language modeling (MLM). Lo desarrolla Meta AI (Facebook Research) y esta implementacion concreta, publicada en Hugging Face por el equipo de MultiMolecule bajo el identificador `multimolecule/esm2-8m`, es una reimplementacion no oficial verificada que reproduce las representaciones intermedias de la implementacion original.

Con 7.513.766 parametros y un tamano de repositorio de 0,1 GB, el modelo predice aminoacidos enmascarados (token `<mask>`) a partir del contexto de la secuencia proteica. Su relevancia radica en que permite obtener representaciones de proteinas de forma muy ligera, apta para CPU y GPUs de consumo, lo que facilita tareas de analisis bioinformatico, extraccion de embeddings y filtrado previo en pipelines de proteinas sin depender de variantes de 650M o 15B parametros.

La licencia AGPL-3.0 y el caracter no oficial de la implementacion son factores determinantes a la hora de evaluar su uso, especialmente en entornos comerciales o de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (familia ESM-2) |
| Parametros totales | 7.513.766 (7,5 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | PyTorch / safetensors en precision nativa; no se documentan formatos cuantizados especificos (no disponible) |
| Idiomas soportados | No aplica (modelo de secuencias de proteinas; alfabeto de aminoacidos) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

ESM-2 es un modelo de lenguaje de proteinas encoder-only entrenado de forma auto-supervisada sobre millones de secuencias proteicas. Aprende representaciones prediciendo tokens de aminoacidos enmascarados a partir del contexto de la secuencia. La variante de 8M corresponde a la configuracion mas pequena de la familia, que incluye versiones de 8M, 35M, 150M, 650M, 3B y 15B parametros.

El modelo se entreno sobre el dataset `multimolecule/uniref` (UniRef). No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron fases de RLHF o DPO (no disponible). Tampoco se documentan innovaciones tecnicas adicionales especificas de esta variante de 8M mas alla del objetivo MLM estandar. La model card indica que la implementacion de MultiMolecule produce las mismas representaciones intermedias que la implementacion oficial de `facebookresearch/esm`.

## Capacidades

- Prediccion de aminoacidos enmascarados (tarea fill-mask) en secuencias de proteinas.
- Generacion de representaciones y embeddings por token y por secuencia para tareas downstream.
- Procesamiento de secuencias de proteinas de distintas especies y origenes (los ejemplos de la model card incluyen proteina prion, interleucina 10, Zaire ebolavirus, SARS coronavirus, insulina, inhibidor de quinasa dependiente de ciclina 2A y E6 de papilomavirus humano tipo 16).
- Extraccion de caracteristicas para clasificacion, regresion o analisis estructural downstream.
- Tokenizacion basada en el alfabeto de aminoacidos, con token especial `<mask>` para enmascaramiento.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues (no aplica al dominio proteico).

## Casos de uso

- Prediccion de residuos en posiciones concretas: dado un fragmento de secuencia con una posicion enmascarada, el modelo devuelve una distribucion de probabilidad sobre aminoacidos (por ejemplo, con la insulina la prediccion top es L con score 0,54). Util para analisis de variantes y estudios de mutacion.
- Extraccion de embeddings para clasificacion de proteinas: las representaciones por token o por secuencia pueden alimentar clasificadores ligeros para predecir localizacion celular, familia funcional o plegamiento, con la ventaja de un modelo de 7,5 M de parametros que cabe en CPU.
- Filtrado y priorizacion en pipelines bioinformaticos: por su baja huella de recursos, sirve como primera etapa de scoring sobre grandes colecciones de secuencias antes de pasar a modelos mayores (650M o 15B).
- Analisis de regiones conservadas y motivos: la prediccion de tokens enmascarados permite evaluar que aminoacidos son compatibles con el contexto de la secuencia.
- Herramienta docente o de prototipado: permite reproducir experimentos de protein language modeling en equipos sin GPU.
- Integracion en servidores de anotacion funcional: como modelo ligero para completar o validar secuencias parciales en bases de datos internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card proporciona ejemplos cualitativos de fill-mask (con puntuaciones de probabilidad para cada prediccion), pero no incluye metricas agregadas de evaluacion (por ejemplo, perplejidad o rendimiento en tareas downstream).

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida. Con 7,5 M de parametros, la memoria de los pesos en precision FP32 ronda decenas de megabytes; no se especifica memoria de activaciones, muy dependiente de la longitud de secuencia procesada.
- GPU recomendadas: no se especifican. El modelo es lo suficientemente pequeno para ejecutarse en cualquier GPU (A100, H100, RTX 4090 o inferiores) e incluso en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual y tambien en CPU.
- Opciones de despliegue: la libreria nativa es `multimolecule`. No se documenta en la informacion disponible el soporte de vLLM, llama.cpp, Ollama o TGI (no disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No hay datos de benchmarks ni de latencia en la informacion disponible para comparar rendimiento. La unica comparativa documentada es la de variantes de la misma familia dentro de MultiMolecule, diferenciadas por numero de parametros:

| Modelo | Parametros | Notas |
|---|---|---|
| multimolecule/esm2-8m | 7,5 M | Variante mas pequena, este modelo |
| multimolecule/esm2-35m | 35 M | Variante intermedia (no comparada con metricas) |
| multimolecule/esm2-150m | 150 M | Variante intermedia |
| multimolecule/esm2-650m | 650 M | Variante grande |
| multimolecule/esm2-3b | 3B | Variante muy grande |
| multimolecule/esm2-15b | 15B | Variante mas grande de la familia |

No se dispone de informacion sobre modelos comparables de otros proveedores (por ejemplo, modelos de proteinas de distinta familia) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo no oficial: la model card escribe explicitamente que el equipo que libero ESM-2 no es el autor de esta model card y que se trata de una implementacion no oficial mantenida por MultiMolecule.
- Licencia AGPL-3.0: puede imponer obligaciones copyleft en servicios comerciales o en productos derivados. Conviene revisarla con detalle antes de cualquier uso en produccion con fines comerciales.
- Riesgo de predicciones imprecisas: los ejemplos de la model card muestran distribuciones de probabilidad con puntuaciones bajas (por ejemplo, 0,31 para la mejor prediccion en la proteina prion), lo que refleja la ambiguedad del problema y un potencial tanto de errores de prediccion como de sesgo hacia aminoacidos frecuentes. No debe interpretarse como prediccion determinista.
- Capacidad limitada por tamano: al ser la variante de 7,5 M de parametros, el rendimiento en tareas complejas sera previsiblemente inferior al de las variantes 650M, 3B y 15B.
- Dominio restringido: solo procesa secuencias de proteinas; no es un modelo de lenguaje general, no soporta texto, codigo ni otras modalidades.
- Longitud de contexto y comportamiento con secuencias muy largas: no documentados (no disponible).
- Sin datos de sesgos ni de evaluacion de robustez publicados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/multimolecule/esm2-8m
- Paper original (Evolutionary-scale prediction of atomic-level protein structure with a language model): https://doi.org/10.1126/science.ade2574
- Repositorio oficial de ESM-2: https://github.com/facebookresearch/esm
- Variantes de la familia en MultiMolecule:
  - https://huggingface.co/multimolecule/esm2-15b
  - https://huggingface.co/multimolecule/esm2-3b
  - https://huggingface.co/multimolecule/esm2-650m
  - https://huggingface.co/multimolecule/esm2-150m
  - https://huggingface.co/multimolecule/esm2-35m
