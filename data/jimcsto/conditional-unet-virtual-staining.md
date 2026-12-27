# Jimcsto/conditional-unet-virtual-staining

## Resumen

Conditional U-Net for Virtual Staining es un modelo de vision por computador desarrollado por el usuario Jimcsto (publicado en Hugging Face el 24 de diciembre de 2026) que implementa traduccion imagen-a-imagen condicionada en PyTorch para tincion virtual ("virtual staining") en microscopia. El modelo predice canales fluorescentes de organulos intracelulares (gotas lipidicas y mitocondrias) a partir de canales estructurales basicos de microscopia de luz transmitida, evitando el uso de colorantes quimicos invasivos o toxicos.

La arquitectura es una U-Net condicional que concatena una etiqueta de condicion en one-hot codificada espacialmente a los canales de entrada, y se entrena con una funcion de perdida que incorpora gradiente espacial. Segun la model card, alcanza una correlacion de Pearson (PCC) de 0,917 en gotas lipidicas (BODIPY) y de 0,585 (hasta 0,92) en mitocondrias (MitoTracker), medido estrictamente dentro de la mascara celular, y una correlacion de r = 0,948 en mediciones biologicas derivadas de un pipeline de extraccion de caracteristicas.

Es relevante ahora porque la tincion virtual permite abaratar y acelerar el cribado de farmacos y la monitorizacion de celulas vivas sin fototoxicidad. Sin embargo, el repositorio es extremadamente reciente y con 0 descargas y 0 likes, y el tamano del repo aparece como 0,0 GB, por lo que la disponibilidad efectiva de pesos y codigo no esta confirmada en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net condicional (encoder-decoder con skip connections) con condicionamiento espacial one-hot concatenado a la entrada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, no aplica lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repo figura con tamano 0,0 GB; libreria: PyTorch) |

Datos adicionales de la model card: requisitos indicados de PyTorch 2.1+ y Python 3.10+, pipeline `image-to-image`, tarea `computer-vision`, etiquetas `u-net`, `virtual-staining`, `microscopy`.

## Arquitectura y entrenamiento

La arquitectura es una U-Net condicional con flujo de datos explicito en la model card: se recibe una imagen de entrada `[B, C_in, H, W]` junto con una etiqueta de condicion one-hot en 2D `[B, N, H, W]`; ambos se concatenan a `[B, C_in + N, H, W]` y pasan por un encoder de downsampling, un bottleneck y un decoder de upsampling con skip connections, produciendo una salida `[B, C_out, H, W]`. El condicionamiento espacial temprano (broadcast de la etiqueta de perturbacion) permite al modelo modular la prediccion segun el tratamiento experimental de la celula.

El entrenamiento emplea una funcion de perdida con gradiente espacial ("spatial gradient loss"), segun la descripcion de la model card. No se especifican en la informacion proporcionada el numero de tokens (no aplica), el tamano del dataset de entrenamiento, la composicion del conjunto de datos ni el uso de tecnicas como RLHF o DPO (no aplicables a este tipo de modelo). La evaluacion se realizo sobre 150 celulas hepaticas no vistas durante el entrenamiento bajo distintas condiciones de estres metabolico.

## Capacidades

- Traduccion imagen-a-imagen condicionada por etiqueta de perturbacion categorica (one-hot).
- Prediccion de canales fluorescentes ocultos (organulos) a partir de canales estructurales de microscopia de luz transmitida.
- Reconstruccion de gotas lipidicas (BODIPY) con PCC de 0,917 dentro de la mascara celular.
- Reconstruccion de mitocondrias (MitoTracker) con PCC de 0,585 de media y hasta 0,92 en algunos casos.
- Preservacion de mediciones biologicas: correlacion r = 0,948 entre caracteristicas medidas sobre imagenes reales y sobre imagenes generadas mediante el pipeline `FeatureExtractor`.
- Condicionamiento multimodal en el sentido de combinar imagen y etiqueta categorica de tratamiento (condicion espacial).
- Soporte de ejecucion en Google Colab segun la model card.
- No se describen capacidades de generacion de texto, codigo, matematicas, tool calling, agentes, vision general ni audio.

## Casos de uso

- Cribado de farmacos de alto rendimiento: el modelo permite perfilar miles de celulas bajo compuestos quimicos distintos clasificando su respuesta metabolica (acumulacion lipidica, estres mitocondrial) sin reactivos fluorescentes costosos, generando imagenes de organulos a partir de imagenes de luz transmitida.
- Toxicologia in vitro: al predecir gotas lipidicas y mitocondrias con correlacion r = 0,948 en mediciones biologicas, puede integrarse en pipelines de cribado de hepatotoxicidad sobre celulas hepaticas.
- Monitorizacion de celulas vivas no invasiva: sustituye la excitacion laser y los colorantes fluorescentes por imagenes de luz transmitida, evitando la fototoxicidad y permitiendo seguir la dinamica celular durante dias.
- Perfilado morfologico unicelular: quantifica distribucion y morfologia de organulos por celula para clasificar respuestas a perturbaciones geneticas o quimicas a escala.
- Validacion de modelos de microscopia: sirve como referencia reproducible para investigar traduccion imagen-a-imagen condicionada con U-Net en el dominio de imagen biomedica.
- Prototipado academico en Google Colab: la model card indica compatibilidad con Colab, lo que facilita experimentar con condicionamiento espacial y perdida de gradiente en entornos docentes o de investigacion.
- Generacion de conjuntos sinteticos de aumento de datos: reconstruir canales fluorescentes puede ampliar datasets microscopicos escasos o costosos para entrenar otros modelos de segmentacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (medidos dentro de la mascara celular `cell_mask` y sobre 150 celulas hepaticas no vistas):

| Metrica | Resultado |
|---|---|
| PCC gotas lipidicas (BODIPY) | 0,917 |
| PCC mitocondrias (MitoTracker) | 0,585 (hasta 0,92) |
| Correlacion de mediciones biologicas (FeatureExtractor) | r = 0,948 |

No se han publicado resultados de benchmarks en la informacion disponible en terminos de MMLU, HumanEval, GSM8K u otros (no aplicables a un modelo de imagen), ni comparativas cuantitativas frente a otros modelos de tincion virtual.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al no publicarse el numero de parametros ni el tamano de los tensores de entrada (`C_in`, `C_out`, `H`, `W`), no se puede estimar con rigor. Una U-Net de microscopia de este tipo suele ejecutarse en GPUs de consumo si los canales y resoluciones son moderados, pero es una inferencia, no un dato de la model card.
- GPU recomendadas: Google Colab (segun la model card) como entorno de referencia; no se especifican GPUs concretas (A100, H100, RTX 4090 u otras).
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: inferencia directa en PyTorch 2.1+ y Python 3.10+; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision).
- Latencia y throughput: no disponible.
- Tamano del repositorio: 0,0 GB, lo que sugiere que los pesos podrian no estar subidos; conviene verificar antes de planificar despliegue.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. No obstante, sentencias generales del ambito incluyen métodos de tincion virtual basados en U-Net (por ejemplo, propuestas de tincion virtual de histopatologia en literatura abierta), pero no se puede establecer comparacion cuantitativa fiable con los datos disponibles.

| Aspecto | Conditional U-Net Virtual Staining | Alternativas comparables |
|---|---|---|
| Parametros | no disponible | no disponible |
| Contexto / resolucion | no disponible | no disponible |
| PCC gotas lipidicas | 0,917 | no disponible |
| Correlacion mediciones biologicas | r = 0,948 | no disponible |
| Licencia | MIT | no disponible |
| Disponibilidad de pesos | repo 0,0 GB (no confirmado) | no disponible |

## Limitaciones y advertencias

- Los pesos pueden no estar disponibles en el repositorio (tamano 0,0 GB), lo que impediria reproducir los resultados.
- La model card no documenta el tamano de los parametros, la arquitectura exacta en capas, el dataset de entrenamiento ni el procedimiento de validacion externa.
- Los resultados se reportan sobre 150 celulas hepaticas de un unico dominio; la generalizacion a otros tipos celulares, tejidos o microscopios no esta demostrada.
- El rendimiento en mitocondrias cae notablemente en condiciones de hipoxia (PCC medio 0,585), lo que implica menor fiabilidad en condiciones de estres severo.
- Riesgo de alucinacion en sentido de reconstruccion de estructuras inexistentes o distorsion de la morfologia real; la model card indica que la precision se midio solo dentro de la mascara celular, por lo que fuera de la celula la salida no esta validada.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: MIT, permite uso comercial, modificacion y redistribucion con atribucion; aun asi, el modelo debe ser validado antes de uso clinico o regulatorio porque es un prototipo de investigacion.
- No esta claro el mantenimiento ni el soporte: el repositorio es de diciembre de 2026 con 0 descargas.
- No se documentan limitaciones de idioma (no aplica) ni de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jimcsto/conditional-unet-virtual-staining
- Repositorio del autor en Hugging Face: https://huggingface.co/Jimcsto
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
