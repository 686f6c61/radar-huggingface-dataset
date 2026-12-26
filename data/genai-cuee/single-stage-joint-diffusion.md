# GenAI-CUEE/single-stage-joint-diffusion

## Resumen

Single-stage joint diffusion es un modelo de difusion derivado de Stable Diffusion v1-5 mediante ajuste fino, desarrollado por Kanawut Suwandee y Suwichaya Suwanwimolkul en el marco del proyecto GenAI-CUEE. Su proposito es la prediccion probabilistica de irradiancia solar a muy corto plazo: genera conjuntamente imagenes del cielo y el indice de cielo despejado (clear-sky index) para los proximos dieciséis minutos en un unico proceso de difusion, partiendo solo de imagenes del cielo y covariables deterministas, sin necesidad de medir irradiancia en la entrada.

El modelo se presenta junto al articulo arXiv 2610.21795 (version revisada en evaluacion en *Energy and AI*, 2026) y se distribuye como pesos de investigacion entrenados y evaluados en un unico emplazamiento, el observatorio SIRTA (Francia), con datos de 2023. Es relevante porque plantea una alternativa generativa y probabilistica a los predictores deterministas clasicos para el problema de las rampas de irradiancia, que son los eventos de mayor impacto en la operacion de plantas fotovoltaicas.

El repositorio de Hugging Face es un espejo de la distribucion oficial enlazada desde el repositorio de GitHub y contiene dos checkpoints de la fase 2 del entrenamiento en cinco etapas descrito por los autores, ambos con un tamano de 2.722.231.685 bytes por archivo y un total de repositorio de 5,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (latent diffusion, derivado de Stable Diffusion v1-5 por ajuste fino, incluido su autoencoder) |
| Parametros totales | No disponible de forma explicita en la informacion proporcionada; los checkpoints pesan 2,72 GB cada uno en `pth` |
| Parametros activos | No aplica (no documentado como MoE) |
| Longitud de contexto | No disponible (modelo de vision generativa con condicionamiento; no existen longitudes de contexto en tokens documentadas) |
| Tipos de cuantizacion | No disponible (los pesos se publican en `.pth`; no se documentan variantes GGUF, ONNX ni cuantizadas) |
| Idiomas soportados | No disponibles (modelo de vision/regresion fisica, sin interfaz de texto documentada) |
| Licencia | CreativeML Open RAIL-M para los pesos; el codigo del repositorio de GitHub es Apache 2.0 |
| Formato de pesos | PyTorch `.pth` (dos checkpoints: `proposed_joint_future_sky_seed1_ep0959.pth` y `proposed_joint_past_sky_seed1_ep0954.pth`) |

## Arquitectura y entrenamiento

El modelo es un modelo de difusion generativa basado en Stable Diffusion v1-5 (arquitectura latent diffusion: autoencoder variational mas un U-Net de denoising condicionado), reentrenado por ajuste fino sobre imagenes del cielo y series de irradiancia. La variante principal, `proposed_joint_future_sky_seed1_ep0959.pth`, corresponde al ajuste denominado "joint, future sky" (epoca 959, configuracion `configs/joint_x0hat_seed1.yaml`); la segunda variante, `proposed_joint_past_sky_seed1_ep0954.pth`, corresponde a "joint, past sky" (epoca 954, configuracion `configs/joint_clean_seed1.yaml`). Ambos son checkpoints de la fase 2 del esquema de entrenamiento en cinco etapas documentado en el README de GitHub.

El modelo realiza una difusion conjunta de imagenes futuras del cielo y del indice de cielo despejado en una sola etapa, lo que permite obtener predicciones probabilisticas muestreando multiples realizaciones en lugar de un unico punto. Los datos de entrenamiento son imagenes del cielo e irradiancia del observatorio SIRTA (Francia) durante 2023, que no se redistribuyen y deben solicitarse segun la politica de datos del observatorio. No se proporciona en la informacion disponible el numero de tokens, la composicion exacta del conjunto ni si se aplicaron tecnicas como RLHF o DPO, que no son habituales en este tipo de modelo de vision (no disponible).

## Capacidades

- Prediccion generativa probabilistica de imagenes del cielo para un horizonte de 16 minutos.
- Prediccion conjunta del indice de cielo despejado (clear-sky index) para ese mismo horizonte.
- Inferencia condicionada solo por imagenes presentes del cielo y covariables deterministas, sin lectura de irradiancia medida en la entrada.
- Generacion de escenarios probabilisticos mediante muestreo multiple del proceso de difusion, lo que permite construir intervalos de prediccion.
- Dos variantes de condicionamiento (futuro del cielo y pasado del cielo) segun el checkpoint utilizado.
- No se documenta soporte de tool calling, function calling, agentes, generacion de texto, codigo, matematicas ni capacidades multilingues: es un modelo especializado de vision y regresion fisica.

## Casos de uso

- Gestion de la operacion de plantas fotovoltaicas: el modelo genera escenarios probabilisticos de irradiancia a 16 minutos que permiten a los sistemas de control anticipar subidas y bajadas de produccion y ajustar el despacho o el almacenamiento.
- Prevision de rampas de irradiancia en I+D: los autores lo orientan expresamente a rampas, eventos criticos para la estabilidad de la red; la salida conjunta de imagenes y parametro permite analizar la incertidumbre caso a caso.
- Investigacion academica en prediccion solar probabilistica: sirve como referencia reproducible (pesos con SHA-256 y configuraciones publicas) para comparar el enfoque de difusion conjunta frente a metodos deterministas o de ensamble.
- Analisis de incertidumbre en estudios de integracion de renovables: los intervalos generados por el muestreo de difusion alimentan estudios de reserva y red de distribucion, aunque con la advertencia de cobertura insuficiente en rampas.
- Base para experimentos de ajuste fino a otros emplazamientos: el pipeline de preprocesado y las configuraciones publicadas permiten reentrenar el modelo con datos de otra estacion meteorologica o de otro ano, siempre que se cumpla la licencia.
- Generacion de datos sinteticos para investigacion de vision atmosferica: las imagenes futuras de cielo generadas pueden emplearse para aumento de datos en tareas de clasificacion de nubes o segmentacion, siempre que se respete el uso permitido por la licencia Open RAIL-M.

## Benchmarks y rendimiento

Los datos de benchmarks disponibles se limitan a las metricas declaradas en la model card y en la informacion de la ficha. No se publican resultados tabulados de benchmarks generales (MMLU, HumanEval, GSM8K), que no son aplicables a este modelo de vision. Si se dispone de dos cifras comparativas del articulo:

| Metrica | Resultado |
|---|---|
| RMSE agrupado (pooled) del modelo probabilistico | 104,1 W m^-2 |
| RMSE agrupado de una red determinista que ademas lee irradiancia medida | 97,6 W m^-2 |

La model card advierte de que la exactitud puntual es "competitiva pero no la mejor": la red determinista con lectura de irradiancia medida obtiene un error menor. No se detallan en la informacion proporcionada mas resultados de benchmarks ni comparativas con modelos equivalentes.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; a partir del tamano de los checkpoints (2,72 GB cada uno) y de la arquitectura Stable Diffusion v1-5, se situa previsiblemente en el rango de 8 a 12 GB en precision fp16 para inferencia, y mas si se ejecutan varias muestras de difusion en paralelo o se mantiene el autoencoder y el U-Net en memoria simultaneamente. Cifra estimada, no confirmada por los autores.
- GPU recomendadas: no disponibles; por el perfil de modelo de difusion v1-5 son razonables tarjetas consumer con 8-16 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) y GPUs de centro de datos (A100 40/80 GB, H100) para entrenamiento o inferencia de mayor lote.
- Compatibilidad con GPU de consumo: probable segun el tamano de los pesos, pero no verificada ni documentada por los autores.
- Opciones de despliegue: no se documentan. El codigo de carga esta en el repositorio de GitHub; no constan integraciones con vLLM, llama.cpp, Ollama ni TGI, que ademas son herramientas orientadas a modelos de lenguaje y no a este tipo de modelo de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay en la informacion proporcionada comparativas publicadas con modelos de la misma categoria (prediccion solar probabilistica mediante difusion), ni las metricas del articulo se comparan aqui con alternativas de generacion de imagenes o de prediccion meteorologica. Se indica la comparativa interna disponible:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (difusion conjunta, SIRTA 2023) | No disponible (checkpoints de 2,72 GB) | No aplica | RMSE agrupado 104,1 W m^-2; intervalos con cobertura insuficiente en rampas | CreativeML Open RAIL-M (pesos), Apache 2.0 (codigo) | Pesos en Hugging Face, codigo en GitHub |
| Red determinista del articulo (con lectura de irradiancia) | No disponible | No aplica | RMSE agrupado 97,6 W m^-2 | No disponible | No publicada |
| Otros modelos de prediccion solar probabilisticos | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo de investigacion entrenado y evaluado en un unico emplazamiento (SIRTA, Francia) con datos de 2023; no ha sido validado en otras ubicaciones, otros anos ni para uso operativo.
- Exactitud puntual competitiva pero no mejor que una red determinista que ademas lee irradiancia medida (104,1 frente a 97,6 W m^-2 de RMSE agrupado).
- Los intervalos de prediccion tienden a cubrir por debajo de lo esperado durante eventos de rampa.
- Sesgos: no se documentan sesgos especificos en la informacion proporcionada, aunque el entrenamiento en un unico emplazamiento limita la generalizacion climatologica.
- Riesgo de alucinacion: al tratarse de un modelo generativo, las imagenes de cielo generadas son realizaciones sinteticas que no deben interpretarse como observaciones reales; no se documenta una garantia de realismo fisico de cada muestra.
- Restricciones de licencia: los pesos se distribuyen bajo CreativeML Open RAIL-M y las restricciones de uso del Anexo A (Attachment A) se aplican a cualquier uso o redistribucion y deben transmitirse con los pesos. El codigo de GitHub es Apache 2.0.
- Los datos de entrenamiento (SIRTA) no se redistribuyen y requieren solicitarlos al observatorio siguiendo su politica de datos.
- Los checkpoints son de la fase 2 del esquema de entrenamiento en cinco etapas; el codigo de carga y las configuraciones estan fuera de este repositorio (en GitHub).
- Al ser un espejo, la version de referencia y las comprobaciones SHA-256 estan en el repositorio de GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/GenAI-CUEE/single-stage-joint-diffusion
- Articulo arXiv: https://arxiv.org/abs/2610.21795
- Repositorio de codigo: https://github.com/GenAI-CUEE/Single-stage-joint-diffusion
- Imagen grafica (graphical abstract): https://raw.githubusercontent.com/GenAI-CUEE/Single-stage-joint-diffusion/main/docs/graphical_abstract.png
- Repositorio base (Stable Diffusion v1-5): https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Referencia del observatorio SIRTA: Haeffelin, M., et al. (2005), *SIRTA, a ground-based atmospheric observatory for cloud and aerosol research*, Annales Geophysicae, 23(2), 253-275, https://doi.org/10.5194/angeo-23-253-2005
