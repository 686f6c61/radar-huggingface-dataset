# Ashluu/us-vitb-busbra-supervised

## Resumen

`us-vitb-busbra-supervised` es un clasificador de imagenes de ecografia mamaria basado en un Vision Transformer ViT-B/16, publicado por el usuario Ashluu como parte de un proyecto de curso (DSAI 582). El modelo parte del checkpoint preentrenado `vit_base_patch16_224.augreg_in21k_ft_in1k` de la libreria timm y se ajusta de forma supervisada sobre el split de entrenamiento del dataset publico BUS-BRA, con particion agrupada por paciente y semilla 0.

El artefacto distribuido no incluye cabeza de clasificacion: contiene unicamente el state dict del backbone (150 tensores) junto con la configuracion y metricas de validacion. El consumidor debe ajustar una regresion logistica sobre los class tokens de 768 dimensiones extraidos del split de entrenamiento. Con esa cabeza, el autor reporta un AUROC de test de 0,919 sobre 376 fotogramas de BUS-BRA.

Su relevancia es acotada: se trata de un modelo de investigacion para un flujo de "segunda opinion" en un agente de diagnostico asistido, no de una herramienta clinica. El repositorio ocupa 0,3 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-B/16 (timm `vit_base_patch16_224.augreg_in21k_ft_in1k`) |
| Parametros totales | No disponible de forma explicita; el backbone ViT-B/16 ronda los 86 M (sin cabeza de clasificacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision); entrada de imagen 224 x 224 |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en float32 |
| Idiomas soportados | No disponible (modelo de clasificacion de imagen, sin componente de texto) |
| Licencia | other (la del dataset BUS-BRA exige citar el paper en cualquier trabajo que lo use) |
| Formato de pesos | PyTorch `.pt` (`us_sup_vitb_busbra_seed0.pt`, 343 MB, float32) |

## Arquitectura y entrenamiento

El modelo es un ViT-B/16 estandar con parches de 16 x 16 sobre entradas de 224 x 224 pixeles. La imagen de ecografia se convierte a escala de grises y se replica en tres canales para alimentar el backbone. La salida utilizada es el class token de 768 dimensiones; no hay cabeza de clasificacion en el fichero publicado.

El ajuste fino se realizo sobre el split de entrenamiento de BUS-BRA (Gomez-Flores et al., Medical Physics, 2023) durante 20 epocas, con todas las capas entrenables, learning rate de 3e-5 y seleccion de la mejor epoca (epoca 9) por AUROC de validacion. La particion es agrupada por paciente, lo que evita fuga de datos entre splits. No se documenta uso de RLHF, DPO ni tecnicas de aumento adicionales mas alla del preprocesado descrito. El autor reporta un AUROC de test de 0,919 con la cabeza logistica ajustada por el agente consumidor, y 0,927 para la ejecucion original registrada en el campo `val`.

## Capacidades

- Clasificacion binaria de imagenes de ecografia mamaria (lesion benigna frente a maligna) a partir de fotogramas en escala de grises de 224 x 224.
- Extraccion de representaciones: class token de 768 dimensiones utilizable como embedding para ajustar cabezas lineales o clasificadores posteriores.
- Integracion como "segundo clasificador" en un flujo de segunda opinion dentro de un agente (`second_opinion` en el repositorio `breast-us-agent`).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo de razonamiento ni de procesamiento de audio o video.

## Casos de uso

- Segunda opinion en un agente de diagnostico asistido: el modelo actua como clasificador independiente que contrasta la prediccion de un primer modelo o de un radiologo, aportando un AUROC de referencia de 0,919 sobre BUS-BRA.
- Investigacion en clasificacion de ecografia mamaria: sirve como baseline supervisado con particion agrupada por paciente, util para comparar tecnicas de aumento, cabezas de clasificacion o estrategias de congelacion de capas.
- Extraccion de caracteristicas para modelos ligeros: los class tokens de 768 dimensiones permiten entrenar regresiones logisticas o SVM sobre pocos cientos de imagenes sin reentrenar el backbone.
- Prototipado de pipelines de imagen medica: el checkpoint en float32 de 343 MB se carga en una GPU consumer para experimentos rapidos de clasificacion binaria.
- Evaluacion de tecnicas de explicabilidad: al ser un ViT estandar, se pueden aplicar metodos de atencion o Grad-CAM sobre los mapas de parches para inspeccionar que regiones de la ecografia influyen en la prediccion.
- Docencia y proyectos academicos: el modelo ilustra un flujo completo de ajuste fino supervisado con seleccion de epoca por AUROC y evaluacion agrupada por paciente, replicable en un curso de aprendizaje profundo.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| AUROC de test (con cabeza logistica del agente) | 0,919 | BUS-BRA, n = 376 fotogramas |
| AUROC de test (ejecucion original en `val`) | 0,927 | BUS-BRA |

No se han publicado resultados de benchmarks adicionales (exactitud, sensibilidad, especificidad, F1) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: en torno a 0,4-0,6 GB para el backbone de 86 M de parametros mas activaciones de una imagen de 224 x 224; el fichero pesa 343 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se puede ejecutar en RTX 3060, RTX 4090, A100 o H100 sin problemas.
- Cabe holgadamente en GPU consumer, incluidas GPU integradas con soporte CUDA o incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: carga directa con PyTorch y timm; exportacion a ONNX o TorchScript para servir con Triton o FastAPI. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| us-vitb-busbra-supervised | ~86 M (backbone ViT-B/16) | Imagen 224 x 224 | AUROC 0,919 en BUS-BRA | other (dataset BUS-BRA) | Hugging Face, 0 descargas |
| ViT-B/16 preentrenado en ImageNet-21k (timm) | ~86 M | Imagen 224 x 224 | No especifico para ecografia mamaria | Apache 2.0 en timm | Ampliamente disponible |
| ResNet-50 preentrenado en ImageNet | ~25 M | Imagen 224 x 224 | No especifico para ecografia mamaria | BSD / Apache 2.0 | Ampliamente disponible |

No se dispone de resultados de benchmarks de los modelos comparables sobre BUS-BRA en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- Modelo de investigacion: el propio autor indica explicitamente que no es una herramienta clinica y que su uso es solo para investigacion.
- El fichero publicado no contiene cabeza de clasificacion; el consumidor debe ajustar una regresion logistica sobre los class tokens, lo que introduce variabilidad segun los datos y el procedimiento de ajuste.
- Entrenado exclusivamente sobre BUS-BRA con una unica semilla (seed 0) y una unica particion agrupada por paciente; no hay evidencia de generalizacion a otros equipos, protocolos de adquisicion o poblaciones.
- Sesgos conocidos: no documentados en la informacion disponible, aunque al entrenarse solo con BUS-BRA hereda los sesgos de dicho dataset.
- Riesgo de alucinacion no aplica al ser un clasificador, pero si existe riesgo de falsos positivos y falsos negativos en la prediccion binaria.
- Restricciones de licencia: la licencia del dataset BUS-BRA exige citar el paper de Gomez-Flores et al. (Medical Physics, 2023) en cualquier trabajo que lo utilice; la licencia "other" del modelo no detalla condiciones adicionales.
- El repositorio del agente que lo consume (`breast-us-agent`) estaba en estado privado durante la evaluacion, lo que limita la reproducibilidad del flujo completo.
- No se documentan metricas de calibracion, sensibilidad ni especificidad, imprescindibles para cualquier evaluacion clinica.

## Enlaces

- Hugging Face: https://huggingface.co/Ashluu/us-vitb-busbra-supervised
- Repositorio del agente consumidor: https://github.com/Ashluu/breast-us-agent
- Paper de BUS-BRA: W. Gomez-Flores et al., Medical Physics, 2023 (referencia citada en la model card; no se proporciona URL directa)
