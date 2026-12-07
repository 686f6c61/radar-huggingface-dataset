# aurelia-research/insulation-surrogate

## Resumen

Insulation-surrogate es un modelo de regresión tabular publicado por aurelia-research que predice la resistencia térmica de paneles de aislamiento porosos hipotéticos a partir de una relacion fisica simplificada. No es un modelo de lenguaje ni un transformer: se trata de un arbol de decision supervisado entrenado sobre 640 ejemplos generados sinteticamente con semilla fija 1729, y cuyos parametros se serializan como JSON portable. La inferencia requiere unicamente Python 3, sin dependencias de terceros ni acceso a red.

El modelo es relevante como prototipo ligero para demostrar flujos de trabajo de datos sinteticos y sustitutos (surrogates) de simulaciones fisicas en dominios de ingenieria de materiales. Su interes no reside en capacidades generales, sino en la simplicidad de despliegue y en la trazabilidad del proceso de generacion de datos, documentado en el repositorio asociado aurelia-research/insulation-surrogate-data.

Conviene subrayar que las metricas publicadas (MAE 0,0768 y RMSE 0,1241 sobre 160 ejemplos de test) proceden del mismo dominio ilustrativo sintetico y no constituyen evidencia de generalizacion a mediciones reales. El modelo se publica bajo licencia Apache-2.0 y solo declara soporte para ingles en su etiquetado, aunque al ser un regresor tabular el concepto de idioma es practicamente irrelevante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Arbol de decision supervisado (parametros serializados en JSON) |
| Parametros totales | no disponible (no es una red neuronal; estructura de arbol) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (entrada tabular de dos variables) |
| Tipos de cuantizacion | no disponible (no aplica a un arbol serializado en JSON) |
| Idiomas soportados | en (segun etiquetado del autor) |
| Licencia | Apache-2.0 |
| Formato de pesos | JSON portable (no safetensors, no GGUF) |

## Arquitectura y entrenamiento

El modelo es un arbol de decision entrenado de forma supervisada sobre 640 ejemplos generados mediante muestreo aleatorio con semilla fija 1729 dentro de rangos de entrada documentados. Las variables de entrada son el grosor del panel en metros (thickness_m) y la conductividad termica en W/(m·K) (conductivity_w_mk); la salida es la resistencia termica estimada. Los ejemplos se producen aplicando reglas fisicas simplificadas del dominio, no mediciones reales, lo que convierte al modelo en un surrogate de una relacion analitica aproximada.

No se documenta uso de RLHF, DPO ni tecnicas de ajuste fino propias de modelos neuronales. La innovacion tecnica destacable es la portabilidad: los parametros del arbol se serializan como JSON y la inferencia se ejecuta con Python 3 puro, sin dependencias de terceros ni acceso a red. El modelo no es compatible con pipelines automaticos de Transformers, lo que lo excluye de ecosistemas como vLLM, TGI o llama.cpp.

## Capacidades

- Regresion tabular: predice un valor continuo de resistencia termica a partir de dos entradas numericas (grosor y conductividad).
- Inferencia sin dependencias: requiere solo Python 3, sin librerias externas ni conexion de red.
- Despliegue reproducible: los parametros en JSON permiten versionar y auditar el modelo con facilidad.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Prototipado de surrogates fisicos: usar el modelo como sustituto rapido de una relacion analitica de resistencia termica en fases tempranas de diseno, evitando calculos costosos cuando solo se necesita una estimacion aproximada.
- Validacion de pipelines de datos sinteticos: emplear el repositorio de datos y el modelo como caso de prueba reproducible (semilla 1729) para verificar flujos de generacion, entrenamiento y evaluacion en equipos de ciencia de datos.
- Docencia y demostracion: ilustrar el ciclo completo de un modelo de regresion tabular ligero, desde la generacion de datos hasta la serializacion en JSON y la inferencia en Python puro, en cursos de machine learning aplicado.
- Pruebas de integracion sin red: integrar el modelo en entornos aislados o air-gapped donde no se permite instalar dependencias, aprovechando que solo necesita Python 3.
- Benchmarking de herramientas de serializacion: comparar el rendimiento y la portabilidad de un arbol serializado en JSON frente a formatos binarios en tareas de regresion tabular.
- Exploracion de sensibilidad de parametros: analizar como varia la prediccion de resistencia termica al modificar grosor y conductividad dentro de los rangos documentados, como paso previo a campanas experimentales reales.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| MAE (test) | 0,07682765 |
| RMSE (test) | 0,12408936 |
| Ejemplos de test | 160 |
| Ejemplo de prediccion | 2,38620275 |

Los datos proceden de ejemplos de test del mismo dominio ilustrativo, excluidos del entrenamiento. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo es un arbol serializado en JSON y no requiere GPU.
- GPU recomendadas: ninguna; la inferencia se ejecuta en CPU.
- Cabe en cualquier equipo con Python 3, incluidos sistemas embebidos y entornos sin aceleracion.
- Opciones de despliegue: script Python propio (from inference import Model); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al tratarse de un arbol pequeno se espera latencia de microsegundos a milisegundos por prediccion en CPU, aunque el autor no publica mediciones.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (surrogates tabulares sinteticos) con parametros, contexto o licencia equiparables.

## Limitaciones y advertencias

- Los datos de entrenamiento son sinteticos, generados por muestreo aleatorio con semilla fija y reglas fisicas simplificadas; no son mediciones reales.
- Las metricas publicadas no constituyen evidencia de generalizacion al mundo real.
- Entradas fuera de los rangos o tematicas documentadas pueden producir predicciones poco fiables.
- No debe usarse para decisiones consecuenciales sin validacion independiente.
- No es compatible con pipelines automaticos de Transformers, lo que limita su integracion en ecosistemas neuronales estandar.
- El etiquetado declara solo ingles, aunque al ser un regresor tabular el impacto practico del idioma es minimo.
- Licencia Apache-2.0: permite uso comercial, pero el autor advierte explicitamente contra su uso en decisiones de consecuencias sin validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aurelia-research/insulation-surrogate
- Dataset de entrenamiento: https://huggingface.co/aurelia-research/insulation-surrogate-data
- Repositorio del autor: https://huggingface.co/aurelia-research
