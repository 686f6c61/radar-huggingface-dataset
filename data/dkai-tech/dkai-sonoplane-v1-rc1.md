# DKAI-Tech/DKAI-SonoPlane-V1-RC1

## Resumen

DKAI-SonoPlane-V1-RC1 es un clasificador de imagenes de ecografia fetal desarrollado por DKAI-Tech, disenado como "router" de planos anatomicos: recibe una imagen de ecografia y predice a que plano fetal corresponde (abdomen, cerebro, femur, torax, cervix materno u "other"). Se basa en una ConvNeXt-Tiny de torchvision con entrada letterbox a 384x384 y normalizacion ImageNet, y suma una segunda cabeza para subclasificar planos cerebrales (transtalamico, transventricular, transcerebeloso, other_brain).

El modelo se entrenó con FETAL_PLANES_DB (Burgos-Artizzu et al., 2020, CC BY 4.0) y se publica como checkpoint de investigacion con dos cabezas y calibracion de temperatura. Su relevancia radica en que expone explicitamente la brecha entre rendimiento interno y externo: 0,9482 de accuracy en el test oficial de la misma coleccion que el entrenamiento frente a 0,6978 en el conjunto externo MFUSPAC, lo que lo convierte en un caso ilustrativo de generalizacion en imagen medica.

La model card es inusualmente cautelosa: el modelo no es un dispositivo medico, no esta validado clinicamente y devuelve siempre `automatic_execution: false`, de modo que una prediccion de plano nunca dispara automaticamente un modelo de medicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (torchvision), dos cabezas de clasificacion |
| Parametros totales | 27.827.818 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificacion de imagen) |
| Licencia | other (redistribucion publica de investigacion autorizada el 17-12-2026; no es cesion de uso clinico) |
| Formato de pesos | PyTorch (`model_weights.pt`, 111.369.877 bytes) |

Datos adicionales de la model card: semilla 2026; SHA-256 de pesos `ceeff6d989344bbd027d8c6219e6402fc7122b5155e9f682377a4ebf7a7b70cf`; entrada RGB con letterbox a 384 (relleno negro, interpolacion bilineal); normalizacion media (0.485, 0.456, 0.406) y desviacion (0.229, 0.224, 0.225); batch de servicio 1; dropout desactivado en inferencia mediante `eval()`. Clases de anatomia: fetal_abdomen, fetal_brain, fetal_femur, fetal_thorax, maternal_cervix, other. Clases cerebrales: transthalamic, transventricular, transcerebellar, other_brain.

## Arquitectura y entrenamiento

El modelo es una red convolucional ConvNeXt-Tiny inicializada desde torchvision (BSD-3-Clause) y adaptada a dos cabezas: una de anatomia con seis clases y otra de subclasificacion cerebral con cuatro clases. No es un peso `ConvNextForImageClassification` de Transformers, sino un checkpoint PyTorch propio cargado con `pretrained=False`, lo que impide que los Inference Providers serverless de Hugging Face lo sirvan.

El entrenamiento usa FETAL_PLANES_DB (CC BY 4.0). La calibracion se realizo con ajuste de temperatura sobre el conjunto completo de validacion: 4,6229119300842285 para anatomia y 7,1055216789245605 para cerebro. El ECE out-of-fold de desarrollo es 0,01544, aunque la propia model card advierte de que no es independiente de la seleccion del modelo. Se definen tres politicas de abstenccion por umbral sobre la confianza calibrada de anatomia: Policy A (tau = 0, cobertura 1,000, accuracy 0,9658, 42 errores de 1227), Policy B (tau = 0,9606153846153846, cobertura 0,875, accuracy aceptada 0,984, 17 errores de 1074 aceptados) y Policy C (tau = 0,9862051282051282, cobertura 0,518, accuracy aceptada 0,994, 4 errores de 636 aceptados). Existe ademas un corte OOD por energia de 16,3176 (percentil 5 de la validacion congelada), no aplicado a las politicas A, B ni C. La ruta cerebral queda marcada como `quality_check_required`, sin modelo de calidad y sin invocar el modelo de medicion.

## Capacidades

- Clasificacion de plano anatomico fetal en seis clases (abdomen, cerebro, femur, torax, cervix materno, other).
- Subclasificacion de planos cerebrales en cuatro clases (transtalamico, transventricular, transcerebeloso, other_brain).
- Salida con etiquetas y puntuaciones calibradas por temperatura.
- Abstenccion controlada por umbral de confianza (politicas A, B y C), que permite priorizar precision frente a cobertura.
- Deteccion OOD opcional mediante puntuacion de energia (corte 16,3176).
- Inferencia por lotes de 1 y script dedicado `sonoplane_rc1.py` con `load_model` y `predict_file`.
- Punto de entrada para Inference Endpoints dedicados via `handler.py` (letterbox, normalizacion y etiquetas calibradas).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un clasificador de imagen.
- No hay capacidades multilingues ni de audio.

## Casos de uso

- **Enrutado de estudios en un pipeline de investigacion**: el modelo actua como primer eslabon que etiqueta el plano de cada fotograma y decide a que cabeza de medicion enviarlo. La salida `automatic_execution: false` obliga a que el enrutado sea supervisado, lo que encaja en flujos academicos con revision humana.
- **Cribado de calidad de conjuntos de datos**: al clasificar planos con abstenccion (Policy C, cobertura 0,518 y accuracy aceptada 0,994), permite filtrar automaticamente imagenes de alta confianza y derivar el resto a revision manual en la curacion de corpus de ecografia fetal.
- **Seleccion de fotogramas para anotacion**: en un estudio con miles de frames, las predicciones con confianza calibrada alta se usan para priorizar la anotacion de abdomen y femur, las dos clases con recall reportado (0,925 y 0,926 en el test oficial).
- **Investigacion sobre generalizacion y calibracion**: el par de resultados interno (0,9482) y externo (0,6978) lo convierte en una referencia para estudiar deriva de dominio entre centros, ya que casi todos los errores externos son planos reales predichos como `other`.
- **Prototipo de asistencia en ecografia obstetrica**: como demo local con `predict_file` sobre fotogramas extraidos de video, para verificar la viabilidad de un router de planos antes de invertir en un modelo de calidad o de medicion.
- **Evaluacion comparativa de modelos de imagen medica**: sirve como linea base ConvNeXt-Tiny de 27,8 M de parametros con pesos publicos y SHA-256 verificable, util para contrastar arquitecturas mayores en la misma tarea.
- **Prueba de integracion con Inference Endpoints**: el `handler.py` incluido permite desplegar un endpoint dedicado de pago que devuelve etiquetas y puntuaciones calibradas, util para validar latencia y formato de respuesta en un entorno de investigacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Conjunto | Accuracy | Recall abdomen | Recall femur |
|---|---:|---:|---:|
| FETAL_PLANES_DB test oficial (misma coleccion que entrenamiento) | 0,9482 | 0,925 | 0,926 |
| MFUSPAC externo (cinco centros africanos) | 0,6978 | 0,472 | 0,568 |

Metricas de desarrollo adicionales: ECE out-of-fold 0,01544; Policy A con cobertura 1,000 y accuracy 0,9658 (42 errores de 1227); Policy B con cobertura 0,875 y accuracy aceptada 0,984 (17 errores de 1074); Policy C con cobertura 0,518 y accuracy aceptada 0,994 (4 errores de 636). Latencia GPU P95 de 4,19 ms en NVIDIA L4 con batch 1, segun la tarjeta de release.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,5-1 GB en FP32 para 27,8 M de parametros mas activaciones de una imagen de 384x384 con batch 1; no se publican cifras exactas.
- GPU recomendadas: NVIDIA L4 es la unica GPU con latencia medida (P95 de 4,19 ms, batch 1). Cualquier GPU con al menos 2 GB de VRAM deberia poder ejecutar el modelo, aunque no hay mediciones publicadas en otras tarjetas.
- Cabe en GPU de consumo: si, por tamano de pesos (111 MB en disco) y numero de parametros; no se especifican modelos concretos como RTX 4090 o similares.
- Opciones de despliegue: script local `sonoplane_rc1.py`, `handler.py` para Inference Endpoints dedicados (servicio de pago). No hay soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Throughput estimado: no disponible; solo se reporta la latencia P95 de 4,19 ms en L4 con batch 1.
- Al no ser un peso `ConvNextForImageClassification` de Transformers, los Inference Providers serverless de Hugging Face no lo sirven.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia interna de la misma familia, el propio checkpoint reporta dos regimenes de rendimiento: 0,9482 de accuracy en el test oficial de FETAL_PLANES_DB y 0,6978 en el conjunto externo MFUSPAC, diferencia que refleja la brecha de dominio mas que una comparacion entre arquitecturas.

| Modelo | Parametros | Contexto | Accuracy (test oficial) | Accuracy (MFUSPAC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DKAI-SonoPlane-V1-RC1 | 27.827.818 | no disponible | 0,9482 | 0,6978 | other (investigacion) | Hugging Face, pesos PyTorch |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un dispositivo medico ni esta validado clinicamente; la model card prohibe explicitamente su uso para enrutado o medicion autonomos.
- `automatic_execution` es siempre false: una prediccion de plano nunca invoca un modelo de medicion aguas abajo.
- Brecha de generalizacion severa: la accuracy cae de 0,9482 a 0,6978 y el recall de abdomen de 0,925 a 0,472 en el conjunto externo MFUSPAC. Casi todos los errores externos son planos reales clasificados como `other`.
- Los datos de India y Estados Unidos no estaban ni en entrenamiento ni en test; la model card advierte de que no debe considerarse preciso en una clinica nueva sin una evaluacion held-out propia.
- Las cifras de las politicas A, B y C provienen del conjunto de validacion de desarrollo que tambien selecciono el modelo, por lo que no son caracteristicas operativas independientes.
- El ECE de 0,01544 no es independiente de la seleccion del modelo y las temperaturas se ajustaron sobre el conjunto completo de validacion, no sobre una cohorte independiente.
- La ruta cerebral queda marcada como `quality_check_required` y no hay modelo de calidad asociado; el modelo de medicion no se llama.
- La licencia "other" solo autoriza redistribucion publica con fines de investigacion desde el 17 de diciembre de 2026; no concede uso clinico ni comercial.
- El repositorio se creo el 17 de diciembre de 2026 y no tiene historial de descargas previo; el contador de Hugging Face permanece en 0 hasta que se descargue `config.json`.
- No hay datos publicados sobre sesgos por subpoblacion, cuantizacion, rendimiento en otros idiomas ni soporte multilingue, al tratarse de un clasificador de imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DKAI-Tech/DKAI-SonoPlane-V1-RC1
- Dataset FETAL_PLANES_DB (CC BY 4.0): https://doi.org/10.5281/zenodo.3904280
- Referencia de FETAL_PLANES_DB: Burgos-Artizzu et al., 2020
- Inicializacion ConvNeXt-Tiny: torchvision (BSD-3-Clause)
- Conjunto externo MFUSPAC: citado en la model card, sin enlace directo disponible
