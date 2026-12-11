# Boehringer-Ingelheim/crps-solubility-pretrained

## Resumen

El modelo CRPS Solubility (COSMO-RS pretrained) es una red neuronal de grafos de tipo distribucional desarrollada por Boehringer-Ingelheim para la prediccion de solubilidad de compuestos quimicos. A diferencia de los modelos convencionales que devuelven una unica estimacion puntual, este modelo predice un histograma de 50 bins sobre el logaritmo de la solubilidad relativa, entrenado mediante la Continuous Ranked Probability Score (CRPS), lo que permite cuantificar la incertidumbre de forma nativa.

Se trata de un checkpoint preentrenado sobre 100 millones de solubilidades relativas generadas con COSMO-RS, combinando solutos del conjunto QMugs con 104 disolventes. El modelo forma parte del trabajo *Beyond Point Estimates: Distributional Regression with Physics-Based Pretraining for Solubility Prediction*, y esta disenado para tareas de extraccion de caracteristicas y prediccion en el dominio de la quimica computacional.

Con 11,1 millones de parametros, es un modelo compacto y especializado, no un modelo de lenguaje. Su relevancia actual radica en el uso de preentrenamiento fisico-quimico (COSMO-RS) combinado con regresion distribucional, un enfoque que mejora la calibracion de la incertidumbre en predicciones de propiedades moleculares, un aspecto critico en el descubrimiento de farmacos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos (graph neural network) distribucional |
| Parametros totales | 11.112.342 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a modelos de grafos moleculares) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de quimica, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una red neuronal de grafos que opera sobre representaciones moleculares de soluto y disolvente. En lugar de producir un unico valor, la cabeza de prediccion genera un histograma de 50 bins sobre el logaritmo de la solubilidad relativa respecto al liquido puro, y se optimiza con la Continuous Ranked Probability Score (CRPS), una metrica que evalua la calidad de distribuciones predictivas completas.

El checkpoint es la version preentrenada: se entreno durante 50 epocas sobre 100 millones de solubilidades relativas calculadas con COSMO-RS, usando solutos del conjunto QMugs combinados con 104 disolventes. Durante esta fase solo se entrena la cabeza de solubilidad relativa (`cosmo_log_sol_rel`). En una muestra aleatoria de 10.000 pares soluto-disolvente de COSMO-RS, el modelo alcanza un MAE de 0,83 frente a 5,53 de una prediccion aleatoria. El preentrenamiento con datos fisico-quimicos (COSMO-RS) actua como una forma de transferencia de conocimiento del dominio que mejora la calibracion antes de un ajuste fino posterior.

## Capacidades

- Prediccion distribucional de solubilidad relativa: devuelve un histograma de 50 bins, centros de bin y una estimacion puntual (media).
- Cuantificacion de incertidumbre nativa mediante la distribucion predictiva.
- Extraccion de caracteristicas (feature-extraction) para moleculas y pares soluto-disolvente.
- Acepta entrada de soluto en formato SMILES, disolvente y temperatura en kelvin.
- Modelo especializado en quimica computacional, no en generacion de texto ni en tareas linguisticas.
- No soporta tool calling, agentes ni razonamiento multi-step en el sentido de los LLM.

## Casos de uso

- Prediccion de solubilidad en descubrimiento de farmacos: el modelo estima la distribucion de solubilidad relativa de candidatos a partir de su SMILES y un disolvente, permitiendo priorizar compuestos con mayor probabilidad de cumplir criterios de solubilidad.
- Filtrado virtual con incertidumbre: al devolver una distribucion completa, permite descartar compuestos no solo por su media sino por la dispersion de la prediccion, reduciendo falsos positivos en cribados masivos.
- Seleccion de disolventes en formulacion: dado un soluto y una lista de 104 disolventes, el modelo permite comparar la solubilidad relativa predicha y elegir el mas adecuado.
- Preentrenamiento base para ajuste fino: el checkpoint sirve como inicializacion para modelos de solubilidad especificos de un dominio o conjunto de datos experimental.
- Analisis de sensibilidad a temperatura: al aceptar temperatura en kelvin, permite estudiar como varia la distribucion de solubilidad con la temperatura en procesos de cristalizacion.
- Extraccion de embeddings moleculares: la salida del modelo puede usarse como representacion en pipelines de aprendizaje automatico para propiedades fisico-quimicas.
- Control de calidad en modelos QSAR: la calibracion de la incertidumbre permite detectar predicciones poco fiables antes de incorporarlas a modelos predictivos mayores.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia |
|---|---|---|
| MAE en solubilidad relativa (10.000 pares COSMO-RS) | 0,83 | Prediccion aleatoria: 5,53 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K no aplican a este dominio).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en precision completa (11,1 M de parametros), por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien ejecutable en CPU para inferencia puntual.
- Cabe en GPU consumer: si, incluidas GTX 1050, RTX 3060 o superiores.
- Opciones de despliegue: transformers con `trust_remote_code=True`; requiere `torch`, `torch-geometric==2.5.2`, `molfeat==0.10.1`, `datamol` y `rdkit`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de prediccion de solubilidad con regresion distribucional.

## Limitaciones y advertencias

- Es un checkpoint preentrenado sobre datos sinteticos de COSMO-RS, no sobre solubilidades experimentales; su uso directo en produccion puede requerir ajuste fino con datos reales.
- Solo se entrena la cabeza de solubilidad relativa (`cosmo_log_sol_rel`); otras tareas no estan cubiertas por este checkpoint.
- El MAE de 0,83 se mide frente a COSMO-RS, no frente a experimentos, por lo que el error real puede ser mayor.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene revisar el codigo antes de desplegarlo.
- Dependencias especificas y versionadas (`torch-geometric==2.5.2`, `molfeat==0.10.1`) que pueden complicar la integracion en entornos existentes.
- Modelo de dominio muy especifico (quimica); no es aplicable a tareas de lenguaje, vision ni agentes.
- Licencia MIT permite uso comercial, pero no se documentan sesgos ni limitaciones de generalizacion fuera de los 104 disolventes y el espacio quimico de QMugs.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Boehringer-Ingelheim/crps-solubility-pretrained
- Boehringer-Ingelheim: https://www.boehringer-ingelheim.com/
- Contacto del autor: florian.rottach@boehringer-ingelheim.com
