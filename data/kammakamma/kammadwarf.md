# kammakamma/KammaDwarf

## Resumen

KammaDwarf (identificador KAMMA-STA-01) es un modelo de clasificacion tabular publicado por el usuario kammakamma que combina un ensemble de arboles con boosting de gradiente (gradient-boosted trees) para detectar enanas marrones y estrellas ultrarrojas (ultracool) y estimar su tipo espectral. El pipeline declarado en Hugging Face es tabular-classification, con etiquetas de astronomia, enanas marrones e infrarrojo. El modelo esta disenado para trabajar con fotometria infrarroja de 2MASS (bandas J, H, K) y WISE (bandas W1, W2) en sistema Vega, un formato de entrada muy extendido en catalogos astronomicos. Se entrena sobre 3.621 estrellas ultrarrojas y 54.187 fuentes de campo, con copias del dataset que incluyen entradas ausentes y ruidosas para hacer el modelo robusto ante fotometria incompleta o con error.

La relevancia actual del modelo radica en que aborda una tarea de seleccion de candidatos en catalogos masivos (millones de fuentes) donde la separacion entre enanas marrones tardias y estrellas gigantes rojas o galaxias es dificil y costosa en tiempo de telescopio. KammaDwarf ofrece una puntuacion y un subtipo espectral continuo (de M0 a Y0) que se ejecuta en CPU sin dependencias pesadas ni ficheros pickle, con un AUC de 0,960 en validacion cruzada. El modelo es pequeno, ligero y facil de integrar en pipelines de seleccion de objetivos, aunque su salida no es una probabilidad calibrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de arboles con boosting de gradiente (gradient-boosted tree ensembles) para clasificacion, mas un regresor con boosting de gradiente para el tipo espectral |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (entrada tabular de 5 caracteristicas: J, H, K, W1, W2) |
| Tipos de cuantizacion | no disponible (no es una red neuronal con pesos cuantizables; se ejecuta en CPU) |
| Idiomas soportados | en |
| Licencia | cc-by-4.0 (pesos y textos); codigo MIT |
| Formato de pesos | no disponible (el paquete se descarga via `snapshot_download`; la model card indica "no pickle files") |

## Arquitectura y entrenamiento

KammaDwarf es la media de varios ensembles de arboles con boosting de gradiente entrenados de forma diferenciada, incluyendo copias del dataset con entradas ausentes y con ruido, lo que aporta robustez ante fotometria incompleta (se permiten J, H y K ausentes). La estimacion del tipo espectral corre a cargo de un modelo de regresion con boosting de gradiente. No es un transformer ni un modelo de red neuronal profunda: es un modelo de aprendizaje automatico clasico sobre datos tabulares, lo que explica que pueda ejecutarse en CPU con solo numpy y huggingface_hub como dependencias.

El entrenamiento emplea 3.621 estrellas ultrarrojas y 54.187 fuentes de campo. Las cifras publicadas proceden de validacion cruzada con todos los pasos de entrenamiento dentro de los folds, y el fichero publicado se reentreno despues sobre todos los objetos. Las fuentes de datos son UltracoolSheet (Zenodo, CC BY 4.0), AllWISE, 2MASS y CatWISE2020 (Marocco et al. 2021). La model card indica que el modelo se desarrollo con ayuda de IA (Claude).

## Capacidades

- Deteccion y clasificacion de enanas marrones y estrellas ultrarrojas a partir de fotometria infrarroja 2MASS J, H, K y WISE W1, W2 (Vega).
- Estimacion regresiva del tipo espectral en una escala continua: 0 = M0, 10 = L0, 20 = T0, 30 = Y0.
- Robustez ante entradas parcialmente ausentes: se permiten J, H y K ausentes.
- Robustez ante ruido fotometrico, gracias al entrenamiento con copias ruidosas.
- Ejecucion en CPU sin GPU, sin ficheros pickle, con dependencias minimas (numpy y huggingface_hub).
- Entrada tabular por lotes mediante `m.predict([...])` sobre una lista de diccionarios con claves J, H, K, W1 y W2.
- No dispone de generacion de texto, vision, tool calling ni soporte de agentes.

## Casos de uso

- Seleccion de candidatos en catalogos AllWISE o CatWISE2020: aplicar el modelo a cientos de miles de fuentes con color infrarrojo implica ejecutarlo en CPU por lotes y establecer un umbral sobre la puntuacion para priorizar objetivos de seguimiento espectroscopico. Es adecuado porque la salida ordena bien las fuentes y se controla el porcentaje de falsas alarmas (63 % de deteccion al 1 % de falsas alarmas).
- Filtrado de contaminantes en estudios de galaxias y gigantes rojas: el modelo asigna puntuaciones bajas a fuentes que no son ultrarrojas; combinado con el movimiento propio, que recomienda la model card, permite descartar gigantes, galaxias y estrellas enrojecidas antes de invertir tiempo de telescopio.
- Estimacion rapida del subtipo espectral para priorizacion: con un error mediano de 0,95 subclases (76 % dentro de 2 subclases), el regresor permite agrupar candidatos en rangos M, L, T e Y y asignar diseno de observacion segun el rango.
- Deteccion de enanas T en estudios de campo: el modelo encuentra el 76 % de las enanas T al 1 % de falsas alarmas segun la comparativa con la version plana, lo que sirve para localizar objetos muy frios en relevamientos wide-field.
- Integracion en pipelines de analisis astronomico con datos incompletos: la tolerancia a J, H y K ausentes y al ruido permite usarlo cuando los catalogos tienen cobertura desigual entre bandas, por ejemplo en regiones con menor profundidad en 2MASS.
- Validacion cruzada con datos externos de verificacion: dado que la salida no es una probabilidad calibrada, el modelo se puede usar como ranker y calibrar el umbral con una muestra etiquetada propia antes de la produccion.
- Reproduccion y experimentacion en astronomia abierta: las fuentes son publicas y con licencia CC BY 4.0, y el modelo se ejecuta en un portatil sin GPU, lo que facilita que equipos pequenos reproduzcan la seleccion de candidatos y comparen con sus propios metodos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AUC en validacion cruzada | 0,960 |
| Deteccion al 1 % de falsas alarmas | 63 % |
| Deteccion al 5 % de falsas alarmas | 84 % |
| AUC con entradas parcialmente ausentes o ruidosas | 0,908 (version plana: 0,875) |
| Enanas T encontradas al 1 % de falsas alarmas (version plana) | 76 % |
| Enanas L encontradas al 1 % de falsas alarmas (version plana) | 55 % |
| Error mediano del tipo espectral | 0,95 subclases |
| Tipo espectral dentro de 2 subclases | 76 % |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de las metricas de validacion cruzada anteriores.

## Requisitos de hardware

- Inferencia en CPU: la model card indica explicitamente que el modelo se ejecuta en CPU; el tamano del repositorio es de 0,0 GB.
- VRAM estimada: no disponible; no requiere GPU.
- GPU recomendadas: no aplica; sirve cualquier CPU con Python, numpy y huggingface_hub.
- Cabe en GPU de consumo: no aplica, pero al ejecutarse en CPU tambien funciona en equipos sin GPU.
- Opciones de despliegue: descarga con `snapshot_download` de huggingface_hub y ejecucion local con `kamma_models.load("KAMMA-STA-01", folder=folder)`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KammaDwarf (KAMMA-STA-01) | Ensemble de arboles con boosting de gradiente + regresor | no disponible | no disponible (tabular, 5 entradas) | AUC 0,960 en CV; error mediano de tipo 0,95 subclases | CC BY 4.0 (pesos), MIT (codigo) | Hugging Face, ejecucion en CPU |
| Version plana del mismo modelo | Ensemble de arboles con boosting de gradiente | no disponible | no disponible | AUC 0,908 con entradas ruidosas (frente a 0,875 de la version plana); 76 % de T y 55 % de L al 1 % de falsas alarmas | no disponible | No disponible |
| Otros metodos de seleccion de enanas marrones | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables de terceros de la misma tarea; la unica comparativa documentada es la version plana del propio modelo.

## Limitaciones y advertencias

- Las enanas M tardias y L son dificiles de distinguir de estrellas rojas ordinarias.
- Gigantes, galaxias y estrellas enrojecidas pueden parecer similares; la model card recomienda comprobar el movimiento propio (proper motion) antes de confirmar candidatos.
- Solo habia 48 enanas Y en el entrenamiento; su tipo espectral tiene una incertidumbre superior a 2 subclases.
- La salida ordena bien los objetos, pero no es una probabilidad calibrada; hay que fijar un umbral sobre la propia muestra.
- El modelo esta orientado a datos tabulares infrarrojos 2MASS/WISE; no acepta imagenes, espectros ni texto, y no ofrece ampliacion de contexto.
- El idioma declarado es ingles; la model card esta en ingles.
- Licencia de pesos y textos CC BY 4.0 con atribucion; el codigo es MIT. La model card incluye una formula de credito: "Found with the help of KammaDwarf v1.0 (KAMMA-STA-01) by KammaKamma".
- El modelo se desarrolla con ayuda de IA (Claude) y tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso externo.
- La version documentada es la 1.0.

## Enlaces

- Hugging Face: https://huggingface.co/kammakamma/KammaDwarf
- Repositorio GitHub con modelos, tests y lista de datos excluidos: https://github.com/KammaKamma/kamma-models
- UltracoolSheet (Zenodo): https://doi.org/10.5281/zenodo.15802304
- AllWISE (NASA/JPL-Caltech/UCLA): no disponible
- 2MASS (University of Massachusetts, IPAC/Caltech, NASA, NSF): no disponible
- CatWISE2020 (Marocco et al. 2021): no disponible
