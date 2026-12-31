# Nanite-Labs/nanites-kogumo-atto-tabular-classification

## Resumen

Kogumo atto es un modelo fundacional tabular de escala nano (0,33 millones de parametros) especializado en clasificacion multiclase, desarrollado por Nanite-Labs. Implementa el paradigma de aprendizaje en contexto (in-context learning, ICL): un codificador de tabla comprime cada fila en un embedding y un transformer ICL predice las probabilidades de clase de filas sin etiquetar a partir de filas de contexto etiquetadas, en un solo pase hacia delante y sin entrenamiento por dataset.

Es la variante de clasificacion de la familia Kogumo, destilada del modelo profesor `nanites-kogumo-nano-tabular-classification` (2,19 M de parametros, aproximadamente 6,6 veces mayor) y entrenada exclusivamente con tablas sinteticas generadas a partir de un prior de modelo causal estructural adaptado a clasificacion (K entre 2 y 10 clases, 2 a 32 columnas).

Su relevancia radica en que ofrece inferencia tabular sin ajuste por dataset con requisitos de computo minimos: en el piloto de TabArena (3 datasets, 30 particiones cada uno) logra un tiempo de ajuste de 0,06 a 0,20 s y de inferencia de 0,01 a 0,05 s por particion en una GPU dedicada, superando a un RandomForest por defecto en 89 de 90 particiones emparejadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ICL con codificador de tabla intercalado (celda d32, 3 etapas: inducing 32, F8, K3 readout) y transformer ICL de 96 de ancho, 3 capas y 4 cabezas; embeddings de celda con Fourier agrupado (grupos de 3 columnas); atencion LogScale consciente de longitud; cabeza clasificadora de dos capas con 10 logits |
| Parametros totales | 333.450 entrenables (el checkpoint almacena ademas 40 elementos de buffer `inv_freq` de RoPE) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 4096 filas de contexto en el protocolo de evaluacion; entrenado con tablas de 256 a 4096 filas |
| Tipos de cuantizacion | No disponible (pesos distribuidos en float32; el autor no documenta cuantizaciones) |
| Idiomas soportados | No disponible (modelo tabular, sin entrada de texto) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | `model.pt` (checkpoint PyTorch de la etapa 2), `model.safetensors` (espejo exacto en float32 con todas las claves y metadatos), `stage1.pt` (checkpoint de la etapa 1) |

## Arquitectura y entrenamiento

El modelo consta de dos componentes: un codificador de tabla que procesa cada fila mediante embeddings de celda con Fourier agrupado en grupos de 3 columnas y atencion intercalada inducida sobre columnas y filas, y un transformer ICL de 96 dimensiones, 3 capas y 4 cabezas que atiende conjuntamente filas de contexto y de consulta. La cabeza clasificadora de dos capas emite 10 logits; un envoltorio ECOC por encima permite cubrir K > 10 clases en inferencia, aunque no esta activo en TabArena (cuyos conjuntos tienen K <= 10) y no ha sido evaluado.

El entrenamiento se realizo por destilacion desde cero (sin inicializar desde el backbone de regresion) con el mismo calendario en dos etapas que el profesor: etapa 1 con 512 filas, 40.000 pasos por 64 tablas y tasa de aprendizaje 3e-4 con decaimiento coseno; etapa 2 con 256 a 4096 filas, 10.000 pasos, tasa 4e-5 y aumentos de realismo activados. La funcion de perdida combina entropia cruzada con mascara de clases presentes del upstream y 1,0 * KL(profesor || estudiante) sobre las clases presentes, con el profesor congelado (`kogumo-nano-cls`, 2,19 M). Se emplearon los optimizadores Muon y AdamW. Los datos de preentrenamiento son exclusivamente tablas sinteticas con prior de modelo causal estructural para clasificacion.

## Capacidades

- Clasificacion tabular multiclase (K de 2 a 10 nativamente) mediante in-context learning, sin reentrenamiento por dataset.
- Aprendizaje en contexto: predice probabilidades de clase a partir de filas de contexto etiquetadas y filas de consulta.
- Salida de probabilidades por clase ordenadas segun las etiquetas del contexto.
- Soporte de hasta 4096 filas de contexto y hasta 100 columnas por estimador en la receta de inferencia.
- Soporte de múltiples estimadores (`num_estimators`, 4 en el protocolo de evaluacion).
- Envoltorio ECOC para K > 10 clases (no evaluado).
- No dispone de generacion de texto, codigo, vision, audio ni capacidades conversacionales: es un modelo exclusivamente tabular.

## Casos de uso

- Clasificacion rapida de datos tabulares en exploracion: con 0,06 a 0,20 s de ajuste por particion, permite obtener probabilidades de clase sobre un dataset pequeno durante el analisis exploratorio sin configurar pipelines de entrenamiento.
- Deteccion de riesgo en tablas de clientes o transacciones: el modelo maneja hasta 4096 filas de contexto con 100 columnas por estimador, adecuado para conjuntos de cientos o miles de filas con K entre 2 y 10 clases.
- Clasificacion de datos clinicos o de laboratorio de muestra limitada: en el piloto obtiene ROC AUC aproximada de 0,746 en blood-transfusion frente a 0,682 de RandomForest, lo que lo hace util como estimador base para datasets pequenos de diagnostico binario.
- Prototipado de modelos tabulares en entornos con hardware escaso: con 333.450 parametros se ejecuta en CPU y en GPU de portatil, sirviendo como linea base antes de entrenar modelos especificos.
- Evaluacion comparativa de pipelines tabulares: util como baseline reproducible para medir mejoras frente a modelos ajustados por dataset en tareas de K <= 10 clases.
- Clasificacion en produccion de bajo volumen y baja latencia: la inferencia de 0,01 a 0,05 s por particion permite atender peticiones por lotes pequenos sin servicio dedicado de entrenamiento.
- Clasificacion multiclase con mas de 10 clases (hasta el limite del envoltorio ECOC): escenario previsto por el autor, si bien no hay resultados de benchmark que lo validen.

## Benchmarks y rendimiento

Piloto de clasificacion de TabArena: 3 datasets, 30 particiones cada uno; contexto limitado a 4096 filas, <=100 columnas por estimador y 4 estimadores; RF corresponde a los valores por defecto de AutoGluon RandomForest sobre las mismas particiones.

| Dataset | Metrica | kogumo-atto-cls | kogumo-nano-cls (profesor) | RF (por defecto) |
|---|---|---:|---:|---:|
| anneal (K=5) | log loss | **0,0283 ± 0,0130** | 0,0307 ± 0,0160 | 0,0461 ± 0,0095 |
| MIC (K=8) | log loss | 0,4543 ± 0,0170 | **0,4390 ± 0,0183** | 0,5121 ± 0,0321 |
| blood-transfusion (K=2) | ROC AUC | ≈0,746 (1−AUC 0,2545) | **≈0,751** (0,2490) | ≈0,682 (0,3180) |

Comparado con RF: 89 de 90 particiones emparejadas favorables (anneal 29/30, MIC 30/30, blood-transfusion 30/30). El profesor, 6,6 veces mayor, mantiene una ligera ventaja en MIC y blood-transfusion (1/30 particiones cada uno) y empata en anneal. El resultado completo de 38 datasets de TabArena y la linea base del clasificador Kumo-Small estan pendientes.

Velocidad con GPU dedicada (esta ejecucion, GPU no compartida): ajuste de 0,06 a 0,20 s e inferencia de 0,01 a 0,05 s por particion en los 3 conjuntos del piloto (≈10,7 s de ajuste y ≈2,5 s de inferencia totales sobre 90 particiones).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 333.450 parametros en float32 los pesos ocupan aproximadamente 1,3 MB, por lo que la memoria dominante es la de las activaciones tabulares (contexto de hasta 4096 filas).
- GPU recomendadas: no hay recomendacion del autor; el modelo se ha ejecutado en GPU de portatil y admite `device="cuda"` o `"cpu"`.
- Cabe en cualquier GPU de consumo e incluso en CPU; no necesita A100, H100 ni RTX 4090.
- Opciones de despliegue: paquete `kogumo` sobre PyTorch (`NanoKumoTabular.from_pretrained`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo tabular.
- Latencia y throughput: ajuste 0,06–0,20 s por particion e inferencia 0,01–0,05 s por particion en GPU dedicada; mediciones de reloj de pared de un solo portatil con GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el piloto | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| kogumo-atto-cls (este modelo) | 0,33 M | hasta 4096 filas de contexto | anneal 0,0283; MIC 0,4543; blood AUC ≈0,746 | Apache-2.0 | Hugging Face |
| kogumo-nano-cls (profesor) | 2,19 M | hasta 4096 filas (mismo protocolo) | anneal 0,0307; MIC 0,4390; blood AUC ≈0,751 | no disponible en la informacion | Hugging Face (Nanite-Labs) |
| kogumo-atto-tabular (regresion) | no disponible | no disponible | no disponible (tarea de regresion) | no disponible en la informacion | Hugging Face (Nanite-Labs) |
| RandomForest de AutoGluon (valores por defecto) | no aplica | no aplica | anneal 0,0461; MIC 0,5121; blood AUC ≈0,682 | no disponible en la informacion | AutoGluon |

Frente a RF, el modelo gana en 89 de 90 particiones del piloto. Frente a su profesor, pierde ligeramente en 2 de los 3 conjuntos y gana en anneal, con 6,6 veces menos parametros.

## Limitaciones y advertencias

- Exclusivamente clasificacion: K <= 10 de forma nativa; el envoltorio ECOC para K > 10 no ha sido evaluado. Para regresion existe el repositorio hermano `nanites-kogumo-atto-tabular`.
- Preentrenado solo con tablas sinteticas iid de <=4096 filas, <=32 columnas y K <= 10; las derivas de distribucion agrupadas o temporales quedan fuera de alcance.
- La receta de inferencia limita a 100 columnas por estimador.
- Evaluacion limitada al piloto de 3 datasets; los resultados completos de 38 datasets de TabArena estan pendientes.
- Un unico seed de preentrenamiento; las velocidades reportadas son mediciones de reloj de pared en un portatil con GPU.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse con datos sinteticos, la generalizacion a tablas reales con esquemas no representados en el prior no esta garantizada.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las probabilidades de clase pueden ser mal calibradas fuera del dominio de entrenamiento.
- Licencia Apache-2.0, permisiva para uso comercial; los pesos upstream de KumoTabular (OpenMDW-1.1) no se redistribuyen, pero el codigo del backbone deriva de NVIDIA structured-data-models (Apache-2.0) con avisos retenidos.
- Caveat de produccion: sin calibracion ni validacion especifica por dominio, conviene contrastar la salida con un modelo ajustado por dataset antes de sustituir pipelines existentes.

## Enlaces

- Hugging Face: https://huggingface.co/Nanite-Labs/nanites-kogumo-atto-tabular-classification
- Modelo hermano de regresion: https://huggingface.co/Nanite-Labs/nanites-kogumo-atto-tabular
- Modelo profesor: https://huggingface.co/Nanite-Labs/nanites-kogumo-nano-tabular-classification
- Repositorio de codigo: https://github.com/frankiethull/kogumo
- Paper de referencia: arXiv:2611.23001
