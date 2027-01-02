# kammakamma/KammaTransit

## Resumen

KammaTransit (`KAMMA-PLA-01`) es un modelo de clasificacion tabular desarrollado por KammaKamma que distingue planetas confirmados de falsos positivos en senales de transito de las misiones Kepler y TESS. No procesa curvas de luz: trabaja con valores de catalogo del objeto candidato (periodo, duracion del transito, profundidad, radio planetario, insolacion, temperatura de equilibrio y parametros estelares como temperatura efectiva, log g y radio).

Tecnicamente es un conjunto (ensemble) de arboles con boosting de gradiente, promediado sobre varios entrenamientos con diferentes semillas y sobre copias de los datos con entradas ausentes o ruidosas. Se distribuye en dos ficheros separados, uno para Kepler y otro para TESS, y se ejecuta en CPU sin dependencias de deep learning.

Su relevancia practica radica en el filtrado previo de candidatos: con AUC de 0,970 en Kepler (agrupado por estrella) y 0,957 en TESS, permite priorizar que senales merecen seguimiento detallado (espectroscopia, fotometria de alta resolucion) antes de invertir recursos de observacion. Es un modelo pequeno, de licencia permisiva (CC BY 4.0 para pesos y textos, MIT para el codigo) y pensado para clasificacion binaria de candidatos a partir de tablas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de arboles con boosting de gradiente (promedio de varios modelos entrenados con datos ruidosos/incompletos) |
| Parametros totales | No disponible (no se publica numero de arboles ni profundidad) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, entrada de 9 caracteristicas numericas) |
| Tipos de cuantizacion | No aplica (no hay pesos neuronales; ejecucion en CPU con numpy) |
| Idiomas soportados | Ingles (documentacion y etiquetas); la entrada es numerica |
| Licencia | CC BY 4.0 (pesos y textos); MIT (codigo) |
| Formato de pesos | Ficheros propios cargados mediante `kamma_models.load`; sin ficheros pickle |

## Arquitectura y entrenamiento

KammaTransit es un ensemble de arboles con boosting de gradiente construido como promedio de varios modelos entrenados de forma distinta, incluyendo copias del conjunto de entrenamiento con entradas ausentes y con ruido anadido. Esta estrategia busca robustez frente a catalogos incompletos o con incertidumbre, algo habitual en tablas de candidatos KOI (Kepler) y TOI (TESS).

Los datos provienen del NASA Exoplanet Archive: 7.587 senales de Kepler con veredicto final y 10.476 filas de TESS que incluyen las senales de Kepler. El conjunto de Kepler se evaluo agrupando por estrella para evitar fuga de informacion entre candidatos del mismo sistema. Las entradas son nueve caracteristicas: periodo en dias, duracion del transito en horas, profundidad en ppm, radio del planeta en radios terrestres, insolacion en unidades terrestres, temperatura de equilibrio, temperatura efectiva de la estrella, log g y radio estelar en radios solares. El autor no documenta uso de RLHF, DPO ni tecnicas de ajuste por preferencias, lo cual es coherente con un modelo tabular.

## Capacidades

- Clasificacion binaria tabular de candidatos a transito: separa planetas de falsos positivos.
- Dos cabezales/ficheros especializados por mision (`mission="kepler"` y `mission="tess"`).
- Robustez ante entradas parcialmente ausentes o con mayor ruido, gracias al entrenamiento con copias degradadas.
- Ejecucion en CPU con solo `numpy` y `huggingface_hub`, sin ficheros pickle (carga segura).
- Salida en forma de puntuacion ordenada para priorizacion de candidatos.
- No soporta tool calling, agentes, vision, audio, modo de razonamiento explicito ni generacion de texto.
- Capacidad multilingue no aplica: las entradas son numericas y la salida es una puntuacion.

## Casos de uso

- Priorizacion de candidatos TESS en pipelines de ciencia ciudadana: ordenar la lista de TOI por puntuacion del modelo para asignar primero el tiempo de seguimiento a los candidatos mas prometedores.
- Triaje previo a espectroscopia de confirmacion: descartar falsos positivos evidentes antes de solicitar tiempo en telescopios de alta resolucion, usando la puntuacion como filtro con umbral ajustado al presupuesto de observacion.
- Validacion cruzada de catalogos: comparar el veredicto del modelo con el estado publicado de un KOI/TOI para detectar discrepancias que merezcan revision manual.
- Analisis de sensibilidad de pipelines: ejecutar el modelo sobre copias de una tabla con valores imputados o con ruido para estimar como cambia la clasificacion cuando faltan parametros estelares.
- Docencia y prototipado en astrofisica computacional: ejemplo ligero, reproducible y sin GPU para ensenar clasificacion tabular aplicada a datos de exoplanetas.
- Integracion en cuadernos de analisis: cargar el modelo desde Hugging Face con `snapshot_download` y puntuar lotes de candidatos dentro de un flujo de trabajo en Python.
- Filtrado de candidatos en estudios de poblacion: generar una etiqueta preliminar de alta precision a bajo coste computacional sobre muestras grandes de KOI y TOI antes de un analisis estadistico mas fino.

## Benchmarks y rendimiento

| Conjunto | Metrica | KammaTransit | Version simple del mismo modelo |
|---|---|---|---|
| Kepler (agrupado por estrella) | AUC | 0,970 | No disponible |
| Kepler, entradas ausentes o con ruido | AUC | 0,890 | 0,807 |
| TESS | AUC | 0,957 | Mejora no significativa frente a la version simple |
| Transferencia Kepler -> TESS | AUC | No disponible | 0,81 (modelo entrenado solo en Kepler) |

| Conjunto | Recuperacion de planetas a 1 % de falsos positivos | Recuperacion a 5 % de falsos positivos |
|---|---|---|
| Kepler | 49 % | 84 % |
| TESS | No disponible | 75 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no son aplicables a un modelo tabular.

## Requisitos de hardware

- VRAM: no requiere GPU; ejecucion en CPU con `numpy`.
- GPU recomendadas: no aplica. Cualquier CPU moderna es suficiente.
- GPU de consumo: no aplica (no necesita GPU).
- Despliegue: carga mediante `kamma_models.load` tras `snapshot_download` de Hugging Face; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; al tratarse de un ensemble de arboles sobre 9 caracteristicas, la inferencia es del orden de microsegundos a milisegundos por fila en CPU, aunque el dato no esta medido en la model card.
- Tamano del repositorio: 0,0 GB segun metadatos de Hugging Face (ficheros muy pequenos).

## Comparativa con modelos similares

| Modelo | Tipo | Entradas | AUC Kepler | AUC TESS | Licencia |
|---|---|---|---|---|---|
| KammaTransit (KAMMA-PLA-01) | Ensemble de arboles con boosting | 9 valores de catalogo | 0,970 | 0,957 | CC BY 4.0 / MIT |
| Version simple del mismo modelo | Ensemble de arboles sin aumento por ruido | 9 valores de catalogo | No disponible | Inferior, sin mejora significativa | CC BY 4.0 / MIT |
| Modelo entrenado solo en Kepler | Ensemble de arboles | 9 valores de catalogo | No disponible | 0,81 | No disponible |
| Clasificadores de transito basados en curvas de luz (Robovetter de Kepler/TESS, redes neuronales tipo ExoMiner) | Reglas o redes neuronales sobre fotometria | Curva de luz completa | No comparable directamente | No comparable directamente | Varía segun proyecto |

No se dispone de datos de benchmarks de terceros en la informacion proporcionada; la comparativa se limita a las variantes documentadas por el autor.

## Limitaciones y advertencias

- Usa valores de catalogo, no la curva de luz; no puede detectar falsos positivos que solo se revelan en la forma de la senal fotometrica.
- Los veredictos usados como verdad parcialmente se construyeron a partir de los mismos valores de catalogo, lo que puede inflar el rendimiento aparente.
- La salida no es una probabilidad calibrada: es una puntuacion que ordena bien los objetos, pero el umbral debe fijarse sobre una muestra propia.
- El modelo de TESS incluye las senales de Kepler en su entrenamiento; su AUC de 0,957 no es directamente comparable con el de Kepler evaluado agrupado por estrella.
- El rendimiento cae de AUC 0,970 a 0,890 cuando faltan entradas o estas son mas ruidosas.
- La recuperacion a 1 % de falsos positivos en Kepler es del 49 %, insuficiente para uso como filtro de alta precision sin revision humana.
- Sesgos conocidos no documentados en la model card; al entrenarse con catalogos de misiones concretas, la generalizacion a otras misiones o a muestras con distribuciones distintas no esta garantizada.
- El autor indica que el modelo se hizo con ayuda de IA (Claude), lo que conviene tener en cuenta al auditar la metodologia.
- Licencia CC BY 4.0 para pesos y textos y MIT para el codigo: permite uso comercial con atribucion; el credito sugerido por el autor debe incluirse en publicaciones.
- No hay ficheros pickle, lo que reduce el riesgo de ejecucion de codigo arbitrario al cargar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/kammakamma/KammaTransit
- Repositorio GitHub (modelos, tests y lista de exclusiones): https://github.com/KammaKamma/kamma-models
- NASA Exoplanet Archive (Kepler KOI y TESS TOI): https://exoplanetarchive.ipac.caltech.edu/
- Credit sugerido: "Found with the help of KammaTransit v1.0 (KAMMA-PLA-01) by KammaKamma, https://github.com/KammaKamma/kamma-models"
