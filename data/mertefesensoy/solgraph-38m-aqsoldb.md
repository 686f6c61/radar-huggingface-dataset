# mertefesensoy/SolGraph-38M-AqSolDB

## Resumen

SolGraph-38M-AqSolDB es un modelo de predicción de propiedades moleculares desarrollado por mertefesensoy que estima la solubilidad acuosa (logS) directamente a partir de la estructura de una molécula representada como grafo. Con 37.996.913 parámetros, es un graph transformer de doce bloques que combina atención sobre átomos y enlaces con descriptores fisicoquímicos calculados mediante RDKit. El modelo se publica como un state dictionary en safetensors y se ejecuta en CPU con PyTorch y RDKit.

El modelo se entrenó sobre el benchmark AqSolDB, un conjunto de referencia de solubilidad acuosa, y se evaluó con una partición por scaffolds de Murcko que evita la fuga de información entre entrenamiento y test. La model card documenta de forma explícita las comparaciones controladas frente a un checkpoint previo de 6.4M y frente a un entrenamiento desde cero, incluyendo intervalos de confianza bootstrap, lo que resulta poco habitual en fichas de modelos de este tamaño.

Su relevancia es metodológica más que de escala: el autor muestra que aumentar de 6.4M a 38M parámetros no produce una mejora estadísticamente concluyente en MAE, mientras que el preentrenamiento con enmascaramiento de átomos sí aporta una reducción medible del error. Es un caso de estudio útil para quienes trabajan en modelos de química con datos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph transformer con sesgo de atención por tipo de enlace y distancia de grafo; 12 bloques, anchura 512, 8 cabezas, feed-forward de 2.048 |
| Parametros totales | 37.996.913 (37.996.968 segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre grafos moleculares, no sobre secuencias de texto) |
| Tipos de cuantizacion | no disponible (el autor solo distribuye pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (modelo de quimica, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | safetensors (state dictionary de PyTorch) |

## Arquitectura y entrenamiento

El modelo codifica cada atomo con un vector de atributos que incluye elemento, grado, numero de hidrogenos, carga, aromaticidad, hibridacion y pertenencia a anillo. Cada cabeza de atencion incorpora un sesgo aprendido para el tipo de enlace o para la distancia de grafo discretizada, de modo que la atencion incorpora informacion topologica explicita. La salida se obtiene mediante mean-pooling de los nodos validos, concatenando 24 descriptores RDKit estandarizados con estadisticos de entrenamiento, y una cabeza de dos capas que regresa logS.

El preentrenamiento es auto-supervisado por enmascaramiento de atributos atomicos: se ocultan todas las propiedades de aproximadamente el 15% de las posiciones conservando la conectividad y los enlaces, y se entrena sobre 400.000 grafos unicos muestreados de la particion de entrenamiento de MOSES, excluyendo estructuras coincidentes con AqSolDB y con los nucleos de evaluacion. Se reservan 2.048 grafos para una tarea fija de validacion de elemento enmascarado. El ajuste fino se realiza sobre AqSolDB con AdamW, precision mixta y seleccion de checkpoint por error de validacion. El entrenamiento completo, incluyendo validacion y checkpointing, duro 61 minutos y 4 segundos en una RTX 4070 Laptop GPU.

## Capacidades

- Prediccion de solubilidad acuosa en escala logS (logaritmo base 10 de la concentracion en mol/L) a partir de un SMILES.
- Regresion de una unica propiedad molecular; no es un modelo generativo ni multimodal.
- Aprendizaje de representaciones de atomos y enlaces mediante preentrenamiento con enmascaramiento de atributos atomicos, reutilizable potencialmente para otras tareas de regresion molecular.
- Inferencia en CPU con un script de Python (`predict.py`) y dependencias ligeras (PyTorch, RDKit, numpy, safetensors).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Filtrado temprano en descubrimiento de farmacos: estimar la solubilidad de candidatos antes de sintetizarlos, usando el SMILES como entrada, para descartar compuestos con logS incompatible con la via de administracion prevista.
- Priorizacion de librerias quimicas: puntuar grandes colecciones de estructuras en CPU con un modelo de 0.2 GB, sin necesidad de GPU, para ordenar compuestos por solubilidad estimada antes de campanas experimentales.
- Control de calidad de datos: comparar predicciones del modelo con mediciones experimentales de logS para detectar valores atipicos o errores de anotacion en bases de datos internas.
- Ensenanza e investigacion metodologica: el modelo y su documentacion de intervalos bootstrap sirven como ejemplo reproducible de evaluacion rigurosa con particiones por scaffolds en tareas de regresion molecular.
- Baseline en pipelines de quimioinformatica: integrar la prediccion como caracteristica adicional junto a descriptores RDKit en modelos downstream de ADMET, dado su coste de inferencia bajo.
- Analisis de sensibilidad estructural: al ser un graph transformer con sesgos de atencion por distancia, permite inspeccionar que subestructuras influyen en la prediccion, aunque el autor advierte que los mapas de atencion no establecen importancia causal.
- Prototipado en entornos sin GPU: al ejecutarse en CPU con Python 3.12 y RDKit, encaja en notebooks o contenedores ligeros para pruebas exploratorias.

## Benchmarks y rendimiento

Resultados retrospectivos sobre 1.452 estructuras de 505 grupos de scaffolds reservados (test MAE, RMSE y R² en unidades de logS):

| Modelo | MAE (logS) | RMSE (logS) | R² |
|---|---:|---:|---:|
| Random forest | 0.853 | 1.181 | 0.787 |
| SolGraph 6.4M preentrenado | 0.804 | 1.092 | 0.818 |
| SolGraph 38M desde cero | 0.871 | 1.150 | 0.798 |
| SolGraph 38M preentrenado | 0.808 | 1.073 | 0.824 |

El intervalo bootstrap pareado al 95% para la diferencia de MAE (6.4M menos 38M) es [-0.071, 0.071] logS sobre 5.000 replicas, por lo que la mejora por escala no es concluyente. El preentrenamiento frente a entrenamiento desde cero en 38M reduce el MAE en 0.063 logS, con intervalo pareado del 95% de [0.006, 0.131]. La media de MAE de test por semilla fue 0.839 ± 0.029 desde cero y 0.791 ± 0.016 con preentrenamiento (semillas 442, 812 y 1601).

En la tarea de validacion de elemento enmascarado, la precision fue del 94,90% sobre 6.761 posiciones enmascaradas, frente a una linea base de clase mayoritaria del 72,98%. El recall por elemento fue: C 98,2%, N 85,1%, O 92,0%, F 82,6%, S 80,4%, Cl 42,9% y Br 31,2%.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 para 38M parametros, mas el overhead de PyTorch y RDKit; el autor ejecuta la inferencia en CPU.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento documentado uso una RTX 4070 Laptop GPU. Para inferencia no se requiere GPU.
- Cabe en cualquier GPU consumer, incluida una GTX 1650 o integradas con suficiente memoria del sistema, y en CPU sin problemas.
- Opciones de despliegue: script de Python con PyTorch y RDKit; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma cuantificada; el entrenamiento completo duro 61 minutos en una RTX 4070 Laptop, lo que sugiere una inferencia por molecula del orden de milisegundos en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | MAE (logS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SolGraph 38M preentrenado | 37,99M | Grafo molecular + 24 descriptores RDKit | 0.808 | no disponible | Hugging Face |
| SolGraph 6.4M preentrenado | 6,4M | Grafo molecular + 24 descriptores RDKit | 0.804 | no disponible | Hugging Face |
| Random forest (referencia del autor) | no disponible | Descriptores | 0.853 | no disponible | Referencia interna del estudio |

No se dispone de datos en la informacion proporcionada para comparar con otros modelos publicos de prediccion de solubilidad mas alla de las alternativas incluidas por el autor en su propio benchmark.

## Limitaciones y advertencias

- El aumento de parametros de 6.4M a 38M no produce una mejora estadisticamente concluyente en MAE; el intervalo bootstrap incluye cero.
- El modelo predice una unica propiedad (solubilidad acuosa) y no es generalizable a otras propiedades moleculares sin reentrenamiento.
- El conjunto de datos es limitado: 9.682 estructuras tras filtrado y agrupacion, con 1.452 en test; el rendimiento fuera de la distribucion de AqSolDB y MOSES no esta caracterizado.
- El recall en elementos poco frecuentes es bajo (Cl 42,9%, Br 31,2%), lo que sugiere menor fiabilidad en moleculas con halogenos pesados.
- Los mapas de atencion por capa no establecen importancia causal de atomos o subestructuras, segun advierte el propio autor.
- La licencia no esta declarada, por lo que el uso comercial queda sin garantias legales explicitas.
- No hay informacion sobre sesgos de dominio, calibracion fuera del benchmark ni validacion prospectiva con datos experimentales nuevos.
- El checkpoint subido corresponde al preentrenamiento con ajuste fino de la semilla 442, epoca 11, seleccionado por validacion; no se ha reajustado sobre test.
- Diferencias de coma flotante entre CPU y GPU pueden alterar ligeramente las predicciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mertefesensoy/SolGraph-38M-AqSolDB
- Checkpoint previo de 6.4M: https://huggingface.co/mertefesensoy/SolGraph-6M-AqSolDB/tree/5904e873d7163897ab617f7df24d77458b3d2412
- Video de entrenamiento e inferencia: https://huggingface.co/mertefesensoy/SolGraph-38M-AqSolDB/resolve/main/SolGraph-38M.mp4
- Instrucciones de reproduccion: RUN.md (en el repositorio del modelo)
- Metricas detalladas: evaluation.json (en el repositorio del modelo)
- Paper de AqSolDB: https://doi.org/10.1038/s41597-019-0151-1
- Release de AqSolDB en Harvard Dataverse: https://doi.org/10.7910/DVN/OVHAW8
- Paper de MOSES: https://doi.org/10.3389/fphar.2020.565644
- Repositorio de MOSES: https://github.com/molecularsets/moses
