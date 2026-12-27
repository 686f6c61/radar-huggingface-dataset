# finetunes/resnet50-seed_16-waterbirds

## Resumen

`finetunes/resnet50-seed_16-waterbirds` es un ajuste fino completo de `microsoft/resnet-50`, una red neuronal convolucional ResNet-50 de 23,56 millones de parametros, sobre el conjunto de datos Waterbirds (dos clases: ave terrestre y ave acuatica). Lo publica la organizacion `finetunes` como una de las 20 ejecuciones (semillas 0 a 19) con el mismo backbone, los mismos datos y los mismos hiperparametros, diferenciandose unicamente en la semilla de ajuste fino. El objetivo declarado es el estudio de la multiplicidad predictiva, es decir, cuantificar cuanto varian las predicciones de modelos aparentemente identicos segun la semilla de entrenamiento.

El modelo es relevante en el contexto de investigacion sobre robustez y sesgo de correlaciones espurias: Waterbirds es un benchmark clasico de sesgo donde las aves acuaticas suelen aparecer en fondos de agua y las terrestres en fondos de tierra, de modo que un modelo puede aprovechar el fondo en lugar del objeto. La ficha reporta metricas desglosadas por grupo, incluida una precision de peor grupo del 82,55 %, lo que permite medir la brecha de robustez frente a la correlacion espuria. Su licencia Apache 2.0 y su formato estandar de `transformers` lo hacen directamente reutilizable.

Se trata de un modelo pequeno (0,1 GB de repositorio), entrenado en 1,6 minutos sobre una NVIDIA GeForce RTX 5070 Ti, por lo que su interes no es de rendimiento maximo sino de reproducibilidad y analisis cientifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red neuronal convolucional) con nueva cabeza de clasificacion |
| Parametros totales | 23.565.250 |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors en precision de entrenamiento; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de vision sin capacidades linguisticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es ResNet-50, un backbone convolucional con bloques residuales, partiendo de `microsoft/resnet-50` (commit `34c2154c194f829b11125337b98c8f5f9965ff19`) mediante ajuste fino completo y una cabeza de clasificacion nueva para las dos clases de Waterbirds. La entrada es de 224 px: en entrenamiento se aplica `RandomResizedCrop` con escala [0,5, 1,0] y volteo horizontal; en evaluacion se redimensiona a 256 y se realiza un recorte central.

El conjunto de datos es `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), entrenando sobre la particion `train` y evaluando sobre `test`. El entrenamiento se realizo durante 10 epocas con tamano de lote 32, AdamW con tasa de aprendizaje 0,0003, decaimiento de pesos 0,05 (sin aplicar a sesgos ni capas de normalizacion), calentamiento del 10 % seguido de decaimiento coseno, recorte de gradiente de 1,0 y autocast bf16. No hubo seleccion de modelo: se publica el modelo resultante de la ultima epoca. La semilla de ajuste fino es 16 y afecta a la inicializacion de la cabeza, el aumento de datos, el dropout y el orden de los datos. Se habilitaron algoritmos deterministas; la igualdad bit a bit se espera solo con la misma GPU y pila de software (NVIDIA GeForce RTX 5070 Ti, CUDA 13.2, cuDNN 92801). No se documenta RLHF, DPO ni otras fases de alineacion (no aplica a este tipo de modelo).

## Capacidades

- Clasificacion de imagenes binaria (ave terrestre frente a ave acuatica) a partir de imagenes de 224 px.
- Extraccion de caracteristicas visuales mediante el backbone ResNet-50; el repositorio incluye `eval_embeddings.npy` (float16) con la entrada de la ultima capa lineal para cada ejemplo de test.
- Analisis de multiplicidad predictiva y robustez: el repositorio incluye `eval_logits.npy` con los logits de cada ejemplo de test en el orden del conjunto de datos, junto con las otras 19 ejecuciones de semilla del mismo experimento.
- Evaluacion desglosada por grupo (ave terrestre/tierra, ave terrestre/agua, ave acuatica/tierra, ave acuatica/agua) para medir el sesgo por correlacion espuria.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision-lenguaje, tool calling, agentes, capacidades multilingues ni modos de pensamiento: es un clasificador de imagenes puro.

## Casos de uso

- Investigacion sobre multiplicidad predictiva: usando los logits de `eval_logits.npy` de esta semilla junto con los de las otras 19 ejecuciones, se puede cuantificar la varianza de las predicciones entre modelos con identico backbone y datos, identificando ejemplos cuyo etiquetado es inestable segun la semilla.
- Estudio de sesgo por correlacion espuria: las metricas desglosadas por grupo permiten comparar la precision en grupos mayoritarios y minoritarios y analizar la brecha de peor grupo (82,55 %) frente a la precision global (92,25 %), util para evaluar tecnicas de mitigacion de sesgo.
- Linea base reproducible para experimentos de clasificacion binaria: con 10 epocas, 1,6 minutos de entrenamiento en una RTX 5070 Ti y un `uv.lock` incluido, sirve como punto de partida controlado para comparar metodos de reequilibrado, aumento de datos o regularizacion.
- Analisis de representaciones: los `eval_embeddings.npy` de la capa previa a la lineal final permiten estudiar la separabilidad de clases y de grupos en el espacio de caracteristicas, por ejemplo con tecnicas de visualizacion o sondas lineales.
- Filtrado o clasificacion preliminar de imagenes de aves en conjuntos de datos cientificos: etiquetar de forma rapida imagenes de fauna como terrestre o acuatica para tareas de curacion de datos, siempre que el dominio se parezca al de Waterbirds.
- Evaluacion comparativa de robustez en pipelines de investigacion: integrar el modelo como caso de estudio en articulos que comparen distintas semillas o arquitecturas bajo un protocolo identico de entrenamiento y evaluacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card para la particion `test` de `grodino/waterbirds` (no verificados):

| Metrica (test) | Valor |
|---|---|
| Precision (accuracy) | 0,9225 |
| Macro F1 | 0,8929 |
| Precision de peor grupo (worst-group accuracy) | 0,8255 |
| Precision, ave terrestre / tierra | 0,9969 |
| Precision, ave terrestre / agua | 0,8639 |
| Precision, ave acuatica / tierra | 0,8255 |
| Precision, ave acuatica / agua | 0,9642 |

No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K) en la informacion disponible; no aplican a un clasificador de imagenes.

## Requisitos de hardware

- Inferencia muy ligera: 23,56 millones de parametros y un repositorio de 0,1 GB, por lo que el modelo cabe con holgura en cualquier GPU de consumo, e incluso en CPU para lotes pequenos.
- GPU utilizadas en entrenamiento: NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801); un ajuste fino completo de 10 epocas en Waterbirds completo en 1,6 minutos.
- Opciones de despliegue: `transformers` (pipeline `image-classification`), segun indica la model card; el repositorio tiene el tag `endpoints_compatible`, lo que sugiere compatibilidad con endpoints gestionados de Hugging Face. No se documentan integraciones con vLLM, llama.cpp u Ollama, que no son aplicables a un clasificador convolucional de este tipo.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/resnet50-seed_16-waterbirds | 23,56 M | Clasificacion binaria de imagenes (Waterbirds) | no aplica | apache-2.0 | Hugging Face, 0 descargas |
| microsoft/resnet-50 | 25,56 M (standard) | Clasificacion de imagenes (ImageNet-1k) | no aplica | apache-2.0 | Hugging Face, ampliamente usado |
| Otras ejecuciones de semilla del mismo experimento (finetunes, semillas 0 a 19) | 23,56 M | Clasificacion binaria de imagenes (Waterbirds) | no aplica | apache-2.0 | Publicadas por el mismo autor |

No se dispone de datos comparativos de rendimiento de modelos alternativos sobre el conjunto Waterbirds en la informacion proporcionada; la comparativa se limita a parametros, tarea y licencia.

## Limitaciones y advertencias

- Es un modelo de dos clases entrenado exclusivamente sobre Waterbirds; no etiqueta especies concretas de ave ni ninguna otra categoria fuera de "ave terrestre" o "ave acuatica".
- Riesgo de correlacion espuria: la precision de peor grupo (0,8255, ave acuatica sobre fondo de tierra) es notablemente inferior a la precision global (0,9225), lo que indica dependencia del fondo en algunos casos.
- No se realizo seleccion de modelo: se publica el estado de la ultima epoca, sin garantia de que sea el mejor punto de la trayectoria de entrenamiento.
- La reproducibilidad bit a bit solo se garantiza con la misma GPU y pila de software (RTX 5070 Ti, CUDA 13.2); en otro hardware puede haber diferencias numericas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo hereda las posibles limitaciones del conjunto de datos `grodino/waterbirds`, cuyos terminos no se detallan en la informacion disponible.
- No hay idiomas ni capacidades de generacion: no debe esperarse comportamiento de modelo de lenguaje.
- El repositorio no tiene descargas ni valoraciones; el soporte de la comunidad es minimo.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/resnet50-seed_16-waterbirds
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Conjunto de datos: https://huggingface.co/datasets/grodino/waterbirds
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo (incluye config y `uv.lock`)
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada
