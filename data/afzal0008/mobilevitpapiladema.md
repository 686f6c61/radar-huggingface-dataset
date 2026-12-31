# AFZAL0008/MobileViTPapiladema

## Resumen

MobileViTPapiladema es un modelo de clasificacion de imagenes obtenido mediante fine-tuning de google/mobilenet_v2_1.0_224, un backbone convolucional ligero de 2,26 millones de pesos. Lo publica el usuario AFZAL0008 en Hugging Face y esta pensado para una tarea de clasificacion especifica sobre un dataset de tipo imagefolder, presumiblemente relacionado con la deteccion de papiladema (edema de papila), aunque la model card no lo confirma de forma explicita.

El modelo se ha entrenado con la API Trainer de Transformers durante 10 epocas, con un learning rate de 5e-5 y AdamW, alcanzando una perdida de validacion de 0,8056 en la ultima epoca y un minimo de 0,2270 en la epoca 6. Su interes practico radica en que, por su reducido tamano (2,26 M de parametros), puede ejecutarse en CPU o en GPU de gama baja, lo que lo hace candidato para prototipos de clasificacion de imagenes medicas en entornos con recursos limitados.

Se trata, sin embargo, de un artefacto experimental con cero descargas y cero likes en el momento de la consulta, con documentacion practicamente inexistente y sin resultados de evaluacion declarados mas alla de la perdida de validacion. Debe tratarse como codigo de investigacion no validado y no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (CNN convolucional), fine-tune de google/mobilenet_v2_1.0_224 |
| Parametros totales | 2.261.827 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada de imagen de 224 x 224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; clasificacion de imagenes) |
| Licencia | other |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a MobileNetV2 en su variante 1.0 de 224 px de resolucion, una red convolucional con bloques de convolucion separable en profundidad y conexiones residuales invertidas (inverted residuals) con cuellos de botella lineales. Sobre esa base, el autor ha anadido una cabeza de clasificacion adaptada al numero de clases del dataset imagefolder empleado, aunque dicho numero no se especifica en la informacion disponible. Pese al nombre "MobileViTPapiladema", el modelo base declarado es un MobileNetV2, no un MobileViT.

El fine-tuning se realizo con Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3. Hiperparametros: learning rate 5e-5, batch de entrenamiento y evaluacion de 16, semilla 42, optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-8, scheduler lineal y 10 epocas. El entrenamiento completo consta de 420 pasos (42 pasos por epoca), lo que sugiere un dataset pequeno. No se documenta el numero de imagenes, la composicion del dataset ni si hubo data augmentation.

La curva de validacion es inestable: la perdida baja hasta 0,3100 en la epoca 3, sube a 0,8113 en la epoca 4, baja a 0,2270 en la epoca 6, vuelve a subir a 0,7110 en la epoca 7 y termina en 0,8056 en la epoca 10. Ese patron indica sobreajuste o un conjunto de validacion muy pequeno, y sugiere que el checkpoint final no es el mejor de la serie.

## Capacidades

- Clasificacion de imagenes en el conjunto de clases definido por el dataset imagefolder de entrenamiento.
- Inferencia con la pipeline image-classification de Transformers.
- Entrada de imagenes RGB de 224 x 224 px (resolucion estandar del backbone MobileNetV2 1.0_224).
- Compatible con Inference Endpoints del Hub (tag endpoints_compatible).
- Sin soporte de generacion de texto, razonamiento, codigo ni matematicas.
- Sin soporte de tool calling, function calling ni comportamiento de agente.
- Sin capacidades multilingues (no aplica a un clasificador de imagenes).
- Sin modo de razonamiento ni vision multimodal mas alla de la clasificacion.

## Casos de uso

- Prototipado de cribado retiniano: el modelo puede clasificar recortes de fondo de ojo en categorias relacionadas con papiladema, sirviendo como primera aproximacion en un pipeline de investigacion antes de entrenar un modelo con datos etiquetados por oftalmologos.
- Clasificacion en dispositivos con recursos limitados: con 2,26 M de parametros, cabe en Raspberry Pi o en un movil mediante exportacion a ONNX, lo que permite demos offline en consultas o campanas de cribado.
- Etiquetado asistido de datasets: usar el modelo como preetiquetador para reducir el trabajo manual de revision de imagenes antes de un entrenamiento a mayor escala.
- Prueba de concepto de MLOps: sirve como modelo de juguete para validar pipelines de registro, versionado y despliegue con la pipeline image-classification de Transformers.
- Docencia y formacion: ejemplo minimo y reproducible de fine-tuning de una CNN con la API Trainer (10 epocas, 420 pasos) para explicar transfer learning en vision.
- Filtrado rapido de imagenes descartables: en un flujo de triaje, el modelo puede marcar imagenes candidatas para revision humana prioritaria, siempre con validacion posterior.

## Benchmarks y rendimiento

El model-index de la model card declara una entrada ("MobileViTPapiladema") con una lista de resultados vacia, por lo que no hay metricas de exactitud, F1 ni AUC publicadas. El unico dato cuantitativo es la perdida de validacion por epoca:

| Epoca | Paso | Perdida de entrenamiento | Perdida de validacion |
|---|---|---|---|
| 1 | 42 | 0,6599 | 0,7985 |
| 2 | 84 | 0,3769 | 0,4272 |
| 3 | 126 | 0,3367 | 0,3100 |
| 4 | 168 | 0,2742 | 0,8113 |
| 5 | 210 | 0,3441 | 0,7518 |
| 6 | 252 | 0,2820 | 0,2270 |
| 7 | 294 | 0,2958 | 0,7110 |
| 8 | 336 | 0,2543 | 0,6573 |
| 9 | 378 | 0,2516 | 0,2307 |
| 10 | 420 | 0,3185 | 0,8056 |

No se han publicado resultados de benchmarks estandar (ImageNet, MMLU, HumanEval, GSM8K ni equivalentes de vision) en la informacion disponible, ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precision completa (fp32) para los 2,26 M de parametros, mas el overhead de activaciones de una CNN a 224 x 224, tipicamente por debajo de 1 GB.
- GPU recomendadas: cualquier GPU consumer es sobrada; no se requiere A100, H100 ni RTX 4090. Una GTX 1650, RTX 3060 o incluso una iGPU moderna son suficientes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU.
- Opciones de despliegue: pipeline image-classification de Transformers, Inference Endpoints del Hub (tag endpoints_compatible), exportacion a ONNX Runtime y TorchScript; no se documenta soporte GGUF, Ollama, vLLM ni TGI (vLLM y TGI estan orientados a LLM, no a este tipo de CNN).
- Latencia y throughput estimados: no disponible; no se han publicado mediciones. Por el tamano del modelo se espera inferencia en milisegundos por imagen en CPU moderna y en decenas de imagenes por segundo en GPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileViTPapiladema | 2,26 M | Imagen 224 x 224 | Perdida de validacion 0,8056 (epoca 10), 0,2270 minimo (epoca 6); sin metricas de exactitud | other | Hugging Face, 0 descargas |
| google/mobilenet_v2_1.0_224 | 3,5 M aprox. (según version) | Imagen 224 x 224 | Preentrenado en ImageNet-1k; metricas concretas no disponibles en esta informacion | Apache-2.0 (segun el repositorio base, no confirmado en la informacion proporcionada) | Hugging Face, ampliamente usado |
| MobileNetV2 1.0 224 (implementacion torchvision) | 3,5 M aprox. | Imagen 224 x 224 | Preentrenado en ImageNet-1k | BSD-3-Clause | PyTorch Hub / torchvision |
| MobileViT (variantes S/XS) | 1,3 M - 5,6 M | Imagen 256 x 256 | Preentrenados en ImageNet-1k | Apache-2.0 | Repositorios oficiales y Hugging Face |

Nota: los parametros del backbone google/mobilenet_v2_1.0_224 figuran como no disponibles de forma explicita en la informacion proporcionada; la cifra de 3,5 M es la referencia habitual de MobileNetV2 1.0 y debe verificarse en el repositorio base. No se dispone de benchmarks comparativos del modelo bajo analisis frente a estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta la demografia ni el origen de las imagenes del dataset imagefolder, por lo que el modelo puede heredar sesgos del conjunto de entrenamiento y del preentrenamiento en ImageNet.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion, agravado por la ausencia de metricas de exactitud, sensibilidad o especificidad.
- Limitaciones de contexto o idioma: no hay informacion sobre el numero de clases, el equilibrio de clases ni las condiciones de captura de las imagenes; la generalizacion fuera del dominio de entrenamiento es desconocida.
- Restricciones de licencia: la licencia declarada es "other", sin texto de licencia visible en la model card; antes de cualquier uso comercial o clinico es imprescindible contactar con el autor y revisar la licencia del modelo base.
- Caveat para produccion: el checkpoint final (epoca 10, perdida 0,8056) es peor que el de la epoca 6 (0,2270), lo que sugiere sobreajuste o un conjunto de validacion demasiado pequeno; conviene reevaluar checkpoints intermedios.
- Entrenamiento minimo: 420 pasos totales y 42 pasos por epoca indican un dataset muy reducido; la robustez estadistica del resultado es baja.
- Documentacion incompleta: la model card conserva los avisos automaticos de "More information needed" en descripcion, usos previstos, datos de entrenamiento y procedimiento.
- Uso clinico: cualquier aplicacion relacionada con diagnostico de papiladema requiere validacion prospectiva con datos externos y aprobacion regulatoria; este modelo no la tiene.
- Popularidad nula: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso o revision por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/AFZAL0008/MobileViTPapiladema
- Modelo base: https://huggingface.co/google/mobilenet_v2_1.0_224
