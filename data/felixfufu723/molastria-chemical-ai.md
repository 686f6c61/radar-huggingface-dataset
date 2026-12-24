# felixfufu723/MolAstria-Chemical-AI

## Resumen

MolAstria Chemical AI 1.1 es un sistema de regresion tabular para predecir la solubilidad acuosa de moleculas a partir de una cadena SMILES. Lo desarrolla el usuario felixfufu723 y se distribuye en Hugging Face como release 1.1. El pipeline declarado es `tabular-regression` y el modelo no es un LLM generativo: es un ensamblado de cuatro ramas (CatBoost, un kernel multivista, una red de fusion con gating y un modelo tabular tipo TabICLv2) que opera sobre descriptores moleculares calculados con RDKit.

El problema que resuelve es concreto: estimar logS (y su equivalente en mol/L y mg/L) cerca de temperatura ambiente, junto con un intervalo de prediccion nominal al 90 % y valores medidos de moleculas similares. Esto es util en cribado inicial de compuestos, formulacion y logistica quimica, donde una estimacion rapida de solubilidad ahorra experimentos.

La relevancia actual es de nicho pero real: el sistema combina arboles de decision con modelos tabulares de tipo in-context learning sobre 6.096 moleculas de referencia y alcanza, en la particion EPA S2 evaluada por el autor, un MAE de 0,765 logS y un R² de 0,727. El repositorio pesa 0,6 GB e incluye los pesos, un inspector de tensores y documentacion tecnica detallada del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado hibrido de cuatro ramas: CatBoost (arboles), kernel multivista (Tanimoto, tendencia fisica, terminos lineal y racional-cuadratico), red de fusion con gating (MLP) y TabICLv2 (modelo tabular in-context) |
| Parametros totales | 97.766.990 parametros neuronales en inferencia de precision (CheMeleon 8.714.240, Monroe 58.641.357, TabICLv2 28.544.991, redes de fusion 933.201 cada una). Los recuentos excluyen buffers, arboles, coeficientes de kernel y filas de referencia |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica: no es un modelo de lenguaje |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | zh, en (documentacion y guias; la tarea no es linguistica) |
| Licencia | No disponible |
| Formato de pesos | No disponible en la informacion proporcionada; el repositorio contiene 987 tensores, 40 arrays y 5.810 arboles exportados segun la documentacion de parametros |

## Arquitectura y entrenamiento

La arquitectura es un ensamblado en la escala logaritmica de cuatro ramas especializadas. La rama CatBoost consume 121 descriptores y 414 bits de huella molecular y promedia dos estimadores (uno de 1.190 arboles y otro de 960). La rama de kernel multivista combina tendencia fisica, similitud de Tanimoto y terminos de regresion lineal y racional-cuadratica sobre 6.096 referencias. La red de fusion con gating tiene una capa de proyeccion de 2.889 entradas a 256, 192 y 128 neuronas, entrenada con dos semillas y ocho miembros por semilla. Finalmente, TabICLv2 recibe 37 descriptores y dos conjuntos de 24 componentes principales con 16 vistas de inferencia. Las cuatro ramas se ponderan (0,176394; 0,253531; 0,241408; 0,328668) y se combinan en el espacio logaritmico.

El entrenamiento parte de un fit original de 4.923 casos y la version 1.1 anade 1.173 estructuras EPA S1, con 260 casos de desarrollo y 219 de calibracion de intervalos. Se cargan los pesos padre, se reinicia AdamW y se repiten 1.536 casos padre por epoca, seleccionando la epoca 34 de 36 para el modelo con gating. Cada ensamblado de arboles gana 240 arboles, los coeficientes de kernel se actualizan de forma incremental y TabICLv2 usa un contexto de referencia ampliado. No se menciona RLHF ni DPO; el ajuste es supervisado sobre datos de solubilidad.

## Capacidades

- Prediccion de solubilidad acuosa a temperatura ambiente a partir de una cadena SMILES unica.
- Salida compuesta: logS, concentracion en mol/L, concentracion en mg/L, intervalo de prediccion nominal al 90 % y valores medidos de moleculas similares.
- Calculo de descriptores moleculares e impresiones Morgan mediante RDKit.
- Estimacion de error outsiders mediante diferencias de error emparejadas por scaffolds.
- Aplicable a moleculas fuera del dominio de entrenamiento con rendimiento declarado (MAE 0,875 en 250 moleculas de scaffolds no vistos).
- Sin soporte de tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- Sin capacidades de vision, audio ni generacion de texto.
- Interfaz local mediante Python, CLI y aplicacion de escritorio, segun la documentacion del autor.

## Casos de uso

- Cribado temprano de compuestos farmaceuticos: el sistema estima logS desde SMILES antes de sintesis o ensayos, ordenando bibliotecas de compuestos por probabilidad de alta solubilidad a partir de logS, mol/L y mg/L.
- Formulacion industrial de disolventes y aditivos: permite descartar candidatos con solubilidad acuosa insuficiente usando el intervalo al 90 % para acotar el riesgo antes de validar en laboratorio.
- Priorizacion en logistica de productos quimicos: transformar logS a mg/L ayuda a estimar concentraciones de trabajo y requisitos de dilucion en hojas de seguridad preliminares.
- Control de calidad en quimica analitica: el modulo de moleculas similares devuelve valores medidos para compuestos parecidos, lo que sirve como comprobacion cruzada frente a una estimacion experimental de un nuevo lote.
- Investigacion en modelos tabulares in-context learning: el ensamblado integra TabICLv2 y un kernel multivista con pesos documentados, util como referencia reproducible para comparar estrategias de fusion en regresion tabular cientifica.
- Integracion en pipelines de descubrimiento conduzidos por scripts: la interfaz Python y CLI del inspector permiten encadenar la prediccion con RDKit y herramientas de gestion de compuestos en flujos automatisados.
- Deteccion de moleculas problematicas en datasets: los 47 casos con errores superiores a 100 veces documentados en la evaluacion pueden usarse para definir reglas de exclusion o revision manual en pipelines de datos.

## Benchmarks y rendimiento

La model card reporta resultados en la particion EPA S2 de 605 moleculas:

| Metrica | Version padre | Version 1.1 |
|---|---|---|
| MAE (logS) | 0,819 | 0,765 |
| RMSE (logS) | 1,170 | 1,119 |
| R² | 0,701 | 0,727 |

Datos adicionales publicados por el autor:

| Metric | Valor |
|---|---|
| Intervalo bootstrap emparejado para el cambio de MAE al 95 % | [−0,076; −0,024] |
| MAE en 250 moleculas con scaffolds no vistos | 0,875 |
| Cobertura global de intervalos | 88,9 % |
| Casos con error superior a 100 veces | 47 |
| Diferencia de MAE entre fine-tuning simple y con gating | 0,00019 |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El sistema pesa 0,6 GB en el repositorio e incluye 97,7 millones de parametros neuronales, 5.810 arboles y 6.096 filas de referencia; un consumo de memoria en el orden de unos pocos gigabytes es plausible, pero no hay cifra oficial.
- GPU recomendadas: no disponibles. Las ramas CatBoost y de kernel pueden ejecutarse en CPU; las redes neuronales (CheMeleon, Monroe, TabICLv2 y fusiones) admiten ejecucion en GPU por PyTorch, sin especificacion de modelos concretos.
- Cabe en GPU consumer: no confirmado en la informacion; el tamano agregado no sugiere impedimento, pero no hay requisitos publicados.
- Opciones de despliegue: segun la documentacion, ejecucion local con Python, CLI y aplicacion de escritorio; el inspector de release en GitHub permite exportar tensores, arrays de kernel y umbrales de arboles. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MolAstria Chemical AI 1.1 | Ensamblado tabular (CatBoost + kernel + MLP gating + TabICLv2) | 97,7 M neuronales + 5.810 arboles | No aplica | MAE 0,765 logS; R² 0,727 en EPA S2 | No disponible | Hugging Face y GitHub del autor |
| Otros predictores de solubilidad basados en modelos de lenguaje quimico | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible | No disponible |
| Librerias de descriptores RDKit con regresion clasica | No disponible | No aplica | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma tarea.

## Limitaciones y advertencias

- Cobertura de intervalo: la cobertura nominal es del 90 % y la observada en la evaluacion es del 88,9 %, con 47 casos de error superior a 100 veces; el intervalo no garantiza precision en moleculas fuera de dominio.
- Ambiguedad del ejemplo publicado: la model card indica que la prediccion se hace a temperatura ambiente pero no detalla la temperatura exacta ni el pH de referencia, por lo que las concentraciones son estimaciones, no resultados experimentales.
- Uso de datos medidos: para concentraciones exactas, el propio autor recomienda consultar valores medidos; el modelo solo sirve como soporte a la estimacion.
- Licencia no disponible: sin terminos claros no se puede verificar si se permite uso comercial; esto bloquea su adopcion en entornos de produccion regulados.
- Alcance limitado: solo predice solubilidad acuosa; no cubre otras propiedades fisicoquimicas ni genera texto ni codigo.
- Sesgos de dominio: el entrenamiento combina conjuntos EPA S1 y S2 y datos originales; el comportamiento en familias quimicas no representadas, scaffolds muy distintos o moleculas ionicas o polares pueden caer fuera de la distribucion analizada.
- Idioma: la documentacion esta en zh y en, lo que puede limitar su adopcion en equipos hispanohablantes sin traduccion propia.
- Riesgo de alucinacion: no aplica como tal, pero el modelo puede producir predicciones con intervalos demasiado confiados en zonas de baja cobertura de datos, como indican los errores extremos documentados.
- Reproducibilidad: el repositorio incluye los 987 tensores, 40 arrays y 5.810 arboles, pero no consta un entorno de ejecucion con versiones fijadas en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/felixfufu723/MolAstria-Chemical-AI
- Guia en ingles: https://huggingface.co/felixfufu723/MolAstria-Chemical-AI/blob/main/README.en.md
- Guia en chino simplificado: https://huggingface.co/felixfufu723/MolAstria-Chemical-AI/blob/main/README.zh-CN.md
- Pesos: https://huggingface.co/felixfufu723/MolAstria-Chemical-AI/tree/main
- Repositorio GitHub: https://github.com/FelixJiashengFu/MolAstria-Chemical-AI
- Space de demostracion: https://huggingface.co/spaces/felixfufu723/MolAstria
- Creditos: https://huggingface.co/felixfufu723/MolAstria-Chemical-AI/blob/main/ATTRIBUTION.md
- Documentacion de encoders: https://huggingface.co/felixfufu723/MolAstria-Chemical-AI/blob/main/docs/ENCODERS.md
- Documentacion de entrenamiento: https://huggingface.co/felixfufu723/MolAstria-Chemical-AI/blob/main/docs/TRAINING.md
- Documentacion de evaluacion: https://huggingface.co/felixfufu723/MolAstria-Chemical-AI/blob/main/docs/EVALUATION.md
- Atlas de parametros: https://huggingface.co/felixfufu723/MolAstria-Chemical-AI/blob/main/docs/parameters/README.md
- Configuracion exacta: https://huggingface.co/felixfufu723/MolAstria-Chemical-AI/blob/main/docs/parameters/inventory.json
- Resultados emparejados: https://huggingface.co/felixfufu723/MolAstria-Chemical-AI/blob/main/results/comparison.json
- Inspector de release (GitHub): https://github.com/FelixJiashengFu/MolAstria-Chemical-AI/blob/c9b49529183911dd0b6fa6193ae457a3fc1badce/tools/inspect_release.py
