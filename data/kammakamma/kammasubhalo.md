# kammakamma/KammaSubhalo

## Resumen

KammaSubhalo (identificador interno `KAMMA-GAL-03`) es un modelo de clasificacion tabular desarrollado por el usuario kammakamma que distingue galaxias enanas con materia oscura de cumulos globulares a partir de parametros observacionales basicos. El problema que aborda es recurrente en astrofisica: separar objetos de aspecto similar en catalogos del Grupo Local, donde la confusion entre enanas ultra-debiles y cumulos globulares introduce sesgos en estudios de materia oscura.

El modelo es un conjunto (ensemble) de arboles con boosting de gradiente, entrenado con variantes de entradas ruidosas e incompletas para ganar robustez. Maneja cuatro caracteristicas: magnitud absoluta en banda V, radio de media luz en parsec, elipticidad y brillo superficial medio. Se publica bajo licencia CC BY 4.0 para pesos y textos, con codigo MIT, y su inferencia funciona en CPU sin dependencias de GPU.

Es relevante ahora como ejemplo de clasificador cientifico ligero, reproducible y auditable: el autor documenta explicitamente las limitaciones (no mide materia oscura, solo reproduce etiquetas de catalogo) y los datos provienen del Local Volume Database de Pace (2024), bajo dominio publico (CC0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de arboles con boosting de gradiente (gradient-boosted trees) |
| Parametros totales | No disponible (numero de arboles y profundidad no publicados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, sin contexto textual) |
| Tipos de cuantizacion | No aplica (no es un modelo de pesos en coma flotante tipo transformer) |
| Idiomas soportados | Ingles (etiquetas de documentacion); el modelo en si procesa caracteristicas numericas |
| Licencia | CC BY 4.0 (pesos y textos); MIT (codigo) |
| Formato de pesos | No disponible (el repositorio ocupa 0.0 GB y se carga con `kamma_models.load`; no se especifica formato de fichero) |

## Arquitectura y entrenamiento

KammaSubhalo es un ensemble que promedia varios modelos de arboles con boosting de gradiente entrenados de forma distinta, incluyendo copias con entradas ausentes y con ruido anadido. El objetivo es doble clasificacion binaria: galaxia enana frente a cumulo globular, usando cuatro variables tabulares (magnitud absoluta V, radio de media luz en pc, elipticidad y brillo superficial medio en mag/arcsec²). No hay informacion publicada sobre el numero de arboles, la profundidad maxima, la tasa de aprendizaje ni la funcion de perdida concreta; tampoco se indica si hubo ajuste de hiperparametros por busqueda sistematica.

Los datos de entrenamiento provienen del Local Volume Database de Pace (2024), con 729 galaxias enanas y 383 cumulos globulares. Las cifras de validacion se obtuvieron mediante validacion cruzada con todos los pasos de entrenamiento dentro de cada pliegue; el modelo publicado se reentreno despues con todos los objetos. El autor indica que el modelo se desarrollo con ayuda de IA (Claude). No se mencionan tecnicas de RLHF, DPO ni decodificacion especulativa, que no aplican a este tipo de modelo.

## Capacidades

- Clasificacion binaria tabular: distingue galaxias enanas de cumulos globulares a partir de cuatro caracteristicas numericas.
- Robustez ante entradas incompletas o ruidosas: el ensemble incluye variantes entrenadas con datos ausentes y ruido, lo que mantiene el AUC en 0,963 frente a 0,858 de la version simple en ese escenario.
- Inferencia en CPU sin pickle: carga segura mediante `kamma_models.load` y prediccion con listas de diccionarios.
- Funcionamiento offline una vez descargado el repositorio con `huggingface_hub`.
- No soporta generacion de texto, razonamiento en lenguaje natural, codigo ni vision.
- No soporta tool calling ni function calling.
- No esta disenado para agentes ni razonamiento multi-paso.
- Capacidades multilingues: no aplica, el modelo no procesa texto libre.

## Casos de uso

- Limpieza de catalogos del Grupo Local: aplicar el clasificador sobre tablas de candidatos a enanas ultra-debiles antes de un analisis de materia oscura, reduciendo la contaminacion por cumulos globulares en muestras de decenas a cientos de objetos.
- Triaje de candidatos en pipelines astronomicos: integrar la prediccion en un script de procesamiento de catalogos para marcar objetos ambiguos en el rango de radio de media luz de 10 a 60 pc, donde la version simple rinde al 95 % frente al 83 % de una regla fija a 30 pc.
- Validacion cruzada de reglas heuristicas: comparar el clasificador con reglas simples basadas en tamano para decidir si una nueva regla aporta valor sobre una separacion aprendida.
- Control de calidad de entradas incompletas: usar el ensemble en escenarios donde faltan magnitudes o brillo superficial, aprovechando su AUC de 0,963 frente a 0,858 de la version simple.
- Docencia y reproducion cientifica: como ejemplo minimo reproducible de un clasificador tabular astronomico con licencia abierta (CC BY 4.0 y MIT) y datos de origen publico (CC0).
- Empaquetado en servicios ligeros: desplegar el modelo en un contenedor CPU-only para exposicion via API interna, dado que no requiere GPU ni archivos pickle.
- Analisis de sensibilidad de catalogos: pasar variantes con ruido en magnitud o radio para medir cuantas clasificaciones cambian cerca del umbral de confusion.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| AUC global (validacion cruzada) | > 0,999 | El autor aclara que es facil porque la mayoria de objetos difieren en tamano |
| Precision en rango 10-60 pc (81 objetos), version publicada | 95 % correctas | Version simple del mismo modelo |
| Regla simple a 30 pc (referencia) | 83 % correctas | Mismo subconjunto de 81 objetos |
| AUC con entradas parcialmente ausentes o ruidosas | 0,963 | Version publicada |
| AUC con entradas parcialmente ausentes o ruidosas (version simple) | 0,858 | Misma version del modelo sin las variantes ruidosas |
| Tamano del conjunto de datos | 729 enanas, 383 cumulos globulares | Local Volume Database (Pace 2024) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo tabular de clasificacion binaria; las cifras anteriores son las unicas metricas reportadas por el autor.

## Requisitos de hardware

- VRAM: no aplica; el modelo no requiere GPU.
- GPU recomendadas: ninguna; ejecucion en CPU.
- Cabe en GPU de consumo: irrelevante, no necesita GPU.
- Despliegue: carga mediante `huggingface_hub.snapshot_download` y la funcion `kamma_models.load`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo tabular).
- Dependencias: numpy y huggingface_hub.
- Latencia y throughput: no disponibles; al ser un ensemble de arboles en CPU, la inferencia por objeto es de orden de milisegundos o menos, pero el autor no publica mediciones.
- Tamano del repositorio: 0.0 GB segun la informacion de Hugging Face.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KammaSubhalo (KAMMA-GAL-03) | Ensemble de arboles con boosting de gradiente, tabular | No disponible | No aplica | AUC > 0,999 global; 0,963 con ruido | CC BY 4.0 (pesos), MIT (codigo) | Hugging Face y GitHub |
| Version simple del mismo autor | Arboles con boosting de gradiente, tabular | No disponible | No aplica | 0,858 de AUC con ruido | Misma que el modelo publicado | Referenciada en la model card |
| Regla fija a 30 pc | Heuristica | No aplica | No aplica | 83 % en el rango 10-60 pc | No aplica | No aplica |

No se dispone de informacion sobre otros clasificadores tabulares de galaxias enanas frente a cumulos globulares en la informacion proporcionada, por lo que la comparativa con alternativas publicas queda como no disponible.

## Limitaciones y advertencias

- El modelo no mide materia oscura: aprende que etiqueta de catalogo corresponde a cada objeto, por lo que no debe interpretarse su salida como estimacion fisica de contenido de materia oscura.
- Sesgo en objetos muy pequenos: enanas muy debiles como Bootes V se clasifican erroneamente como cumulos globulares.
- El AUC superior a 0,999 esta inflado por la facil separacion por tamano de la mayoria de objetos; las metricas relevantes son las del intervalo 10-60 pc y las condiciones con ruido.
- Sensibilidad a datos de entrada: con entradas ausentes o ruidosas el AUC cae a 0,963; el rendimiento real dependera de la calidad de las magnitudes y radios de entrada.
- Entrenamiento con ayuda de IA (Claude): conviene revisar el codigo y las pruebas del repositorio GitHub antes de uso en produccion.
- Licencia CC BY 4.0: permite uso comercial con atribucion obligatoria segun la formula indicada por el autor; el codigo es MIT.
- Formato de pesos no documentado y repositorio de 0.0 GB: verificar el contenido real antes de desplegar.
- Validacion cruzada no independiente del reentrenamiento final: las metricas provienen de pliegues, mientras que el archivo publicado se entreno con todos los objetos, por lo que no hay una medida de generalizacion a datos nuevos.
- Sin datos publicados sobre calibracion de probabilidades ni umbral de decision recomendado.

## Enlaces

- Hugging Face: https://huggingface.co/kammakamma/KammaSubhalo
- Repositorio GitHub del proyecto: https://github.com/KammaKamma/kamma-models
- Local Volume Database (Pace 2024, CC0): https://github.com/apace7/local_volume_database
