# kammakamma/KammaCrater

## Resumen

KammaCrater (identificador interno `KAMMA-CRA-01`) es un clasificador de imagenes basado en redes convolucionales que busca estructuras de impacto (crateres) en datos de elevacion digital. Lo desarrolla el usuario kammakamma y se publica en Hugging Face bajo licencia CC BY 4.0. El modelo resuelve el problema de filtrar candidatos a crateres en cartografia de elevacion: dado un recorte de 64 x 64 pixeles centrado en una supuesta estructura y el radio sospechado, devuelve una probabilidad de que sea un crater.

Se trata de un conjunto de cinco redes convolucionales de unos 2,8 millones de parametros cada una, una por pliegue de validacion cruzada; la funcion `predict` promedia las cinco. El modelo es experimental, no maneja contexto en el sentido de LLM (es un clasificador de imagen con entrada fija de 64 x 64 pixeles) y esta entrenado para radios de 1 a 16 km sobre datos de 90 m de resolucion.

Su relevancia actual es limitada pero concreta: ofrece una linea base reproducible y abierta para la deteccion automatica de crateres en DEM (modelos digitales de elevacion), con una mejora marginal sobre una regla morfologica sencilla de anillos. Es util como componente de cribado en pipelines de analisis planetario o geologico, no como descubridor autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (redes convolucionales), 5 modelos, uno por pliegue de validacion cruzada |
| Parametros totales | ~2,8 millones por red (~14 millones en el conjunto de 5) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 64 x 64 pixeles |
| Tipos de cuantizacion | no disponible (pesos en safetensors, ejecutable en CPU) |
| Idiomas soportados | en (documentacion y etiquetas; la tarea es de imagen) |
| Licencia | CC BY 4.0 (pesos y textos); codigo MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una red convolucional de aproximadamente 2,8 millones de parametros por instancia, con cinco instancias entrenadas en validacion cruzada de cinco pliegues. La inferencia promedia las salidas de las cinco redes. La entrada es un recorte de elevacion de 64 x 64 pixeles sin huecos, con un ancho equivalente a cuatro veces el radio sospechado y centrado en la estructura candidata; la salida es una probabilidad de crater.

El entrenamiento combina crateres sinteticos, parcialmente erosionados, insertados en terreno real aleman, junto con crateres reales. Cada crater real se evaluo con la red que no lo habia visto. La fuente de elevacion es Copernicus DEM GLO-90 (© DLR y Airbus, proporcionado por la Union Europea y ESA). El modelo esta disenado para radios de 1 a 16 km sobre datos de 90 m. No se documenta en la informacion disponible el numero de tokens o muestras, la composicion exacta del dataset ni el uso de RLHF o DPO (no aplica a un clasificador de imagen).

## Capacidades

- Clasificacion binaria de recortes de elevacion como crater de impacto o no crater.
- Modo busqueda: evaluacion sobre la mejor combinacion de 3 radios y 9 posiciones.
- Modo posicion conocida: evaluacion sobre un unico recorte centrado en la estructura.
- Robustez parcial a erosion: el rendimiento es mayor en crateres que conservan forma superficial.
- Ejecucion en CPU, sin necesidad de GPU ni archivos pickle.
- Entrada restringida a recortes de 64 x 64 pixeles sin huecos, con radios de 1 a 16 km sobre datos de 90 m.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; no es un modelo de lenguaje.

## Casos de uso

- Cribado inicial de candidatos a crater en cartografia DEM: se generan recortes de 64 x 64 pixeles en zonas candidatas y el modelo devuelve probabilidades para priorizar la revision humana.
- Integracion en pipelines de analisis geologico: como etapa de filtrado previa a metodos mas costosos de ajuste morfologico, dado que corre en CPU y no requiere GPU.
- Investigacion sobre deteccion automatica de crateres: linea base reproducible con licencia abierta para comparar con nuevos metodos.
- Analisis de terreno aleman y europeo: el modelo se entreno con terreno real aleman y crateres reales, por lo que es mas adecuado para esa region que para superficies sin datos de entrenamiento.
- Educacion y demostraciones: ejemplo practico de clasificacion de imagenes cientificas con safetensors y PyTorch en CPU.
- Generacion de etiquetas preliminares para datasets de crateres: las probabilidades del modelo pueden usarse como preetiquetado sujeto a validacion posterior.

## Benchmarks y rendimiento

Los datos publicados en la model card son los siguientes:

| Escenario | Metrica | KammaCrater | Regla de anillo simple |
|---|---|---|---|
| Modo busqueda (mejor de 3 radios y 9 posiciones), 41 crateres confirmados frente a 4.379 lugares aleatorios en el este de Alemania | AUC | 0,81 | 0,72 |
| Modo busqueda, limite de 1 % de falsas alarmas | Crateres detectados de 41 | 15 | 14 |
| Modo busqueda, limite de 0,1 % de falsas alarmas | Crateres detectados de 41 | 10 | 9 |
| Solo los 28 crateres que conservan forma superficial | AUC | 0,91 | 0,77 |
| Recorte unico en la posicion conocida | AUC | 0,65 | 0,71 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en detalle; con ~2,8 millones de parametros por red el modelo es muy pequeno y cabe en memoria de CPU.
- GPU recomendadas: no disponible; el modelo esta pensado para ejecutarse en CPU.
- Cabe en GPU de consumo: si, cualquier GPU con soporte PyTorch, aunque no es necesario.
- Opciones de despliegue: ejecucion directa con PyTorch, numpy, safetensors y huggingface_hub mediante `snapshot_download` y la funcion `load` del modulo `kamma_models`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. La unica referencia interna es la regla de anillo simple, incluida en la tabla de benchmarks anterior.

## Limitaciones y advertencias

- Modelo experimental: en limites estrictos de falsas alarmas la mejora sobre la regla simple es de un crater, dentro del margen de azar.
- En modo de recorte unico en la posicion conocida la regla de anillo rinde mejor (AUC 0,71 frente a 0,65); debe usarse el modo busqueda.
- No se ha encontrado ningun crater nuevo con el modelo; el promedio de las cinco redes no se evaluo por separado.
- Entrada muy restringida: recortes de 64 x 64 pixeles sin huecos, radios de 1 a 16 km, datos de 90 m de resolucion. No es valido para otras escalas o resoluciones.
- Entrenado con terreno aleman y crateres reales; el rendimiento fuera de esa distribucion no esta documentado.
- Sesgos conocidos: no disponibles; el sesgo geografico del entrenamiento (terreno aleman) es el caveat mas evidente.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero pueden aparecer falsos positivos por estructuras circulares no relacionadas con impactos.
- Licencia: pesos y textos CC BY 4.0, codigo MIT. El uso comercial esta permitido con atribucion; la model card pide citar el credito indicado.
- Fuente de datos: Copernicus DEM GLO-90, © DLR y Airbus, proporcionado por la Union Europea y ESA; revisar sus condiciones de uso en productos derivados.
- El modelo se creo con ayuda de IA (Claude), segun indica la model card.

## Enlaces

- Hugging Face: https://huggingface.co/kammakamma/KammaCrater
- Repositorio GitHub: https://github.com/KammaKamma/kamma-models
