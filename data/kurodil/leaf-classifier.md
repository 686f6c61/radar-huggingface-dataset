# kurodil/leaf-classifier

## Resumen

`kurodil/leaf-classifier` es un clasificador de imagenes de hojas de judia (bean leaf) desarrollado por el usuario kurodil y publicado en Hugging Face. Se trata de un modelo basado en MobileNetV2, una arquitectura convolucional ligera y ampliamente conocida, reentrenado en su version v2 con aumento de datos orientado a condiciones de poca luz despues de que la precision cayese en fotografias mas oscuras (de otono).

El modelo resuelve una tarea concreta de clasificacion de imagenes dentro del ambito agricola, con un enfoque declarado de uso docente ("teaching model"). El autor advierte explicitamente de que no debe emplearse para tomar decisiones reales sobre cultivos. Con 2.261.827 parametros, es un modelo muy pequeno, adecuado para ejecucion en dispositivos con recursos limitados.

Su relevancia actual es limitada: se trata de un experimento docente con 0 descargas y 0 likes en el momento de la consulta, sin datos publicados de idiomas ni benchmarks formales mas alla de las cifras de precision que reporta el propio autor en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (red neuronal convolucional) |
| Parametros totales | 2.261.827 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y safetensors) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX, safetensors |

## Arquitectura y entrenamiento

El modelo emplea MobileNetV2, una arquitectura convolucional disenada para inferencia eficiente en dispositivos moviles y entornos con poca capacidad de computo, basada en bloques residuales invertidos y convoluciones separables en profundidad. Con 2.261.827 parametros, el modelo es extremadamente compacto.

La model card indica que la version v2 se reentreno con aumento de datos para condiciones de poca luz ("poor-light augmentation") despues de observar una caida de precision en fotografias mas oscuras de otono. El autor reporta una precision en fotos de prueba de 0,914 en condiciones de verano y 0,945 en condiciones de poca luz. No se detallan el numero de imagenes de entrenamiento, la composicion del dataset, el numero de clases ni si se aplicaron tecnicas de regularizacion o ajuste fino adicionales. Existe una version anterior (v1) mencionada en la model card, sin mas detalles tecnicos.

## Capacidades

- Clasificacion de imagenes de hojas de judia (tarea `image-classification`).
- Inferencia en formato ONNX, lo que facilita su despliegue en entornos de produccion ligeros y en dispositivos edge.
- Pesos tambien en safetensors, compatible con el ecosistema de Hugging Face y librerias como `transformers` o `timm`.
- Modelo de muy baja huella computacional (2,26 M de parametros), apto para ejecucion en CPU.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni soporte multilingue, al no ser un modelo linguistico.
- No se documentan capacidades especiales como vision multimodal, audio o modo de razonamiento.

## Casos de uso

- Docencia y formacion en vision por computador: el propio autor lo etiqueta como "teaching model", por lo que resulta adecuado para ilustrar el flujo completo de entrenamiento, aumento de datos y evaluacion de un clasificador de imagenes en un curso o taller.
- Prototipado rapido de clasificadores agricolas: sirve como punto de partida para experimentar con aumento de datos especifico (poca luz, otono) y medir su impacto en la precision antes de escalar a un modelo mayor.
- Despliegue en dispositivos edge o moviles: con 2,26 M de parametros y exportacion ONNX, puede ejecutarse en Raspberry Pi, moviles o microcontroladores con aceleracion, en escenarios de demostracion o laboratorio.
- Pruebas de pipelines de inferencia ONNX: util como modelo de juguete para validar integraciones con `onnxruntime`, servicios de inferencia o procesos de CI que verifican la carga y ejecucion de modelos.
- Comparacion de tecnicas de aumento de datos: el contraste reportado entre condiciones de verano (0,914) y poca luz (0,945) permite estudiar como el data augmentation afecta a la robustez frente a cambios de iluminacion.
- Educacion sobre riesgos de modelos de bajo rendimiento en produccion: por la advertencia explicita del autor, puede emplearse como caso de estudio sobre por que no desplegar un modelo docente en decisiones reales de cultivo.

## Benchmarks y rendimiento

Los unicos datos de rendimiento disponibles son los reportados por el autor en la model card:

| Conjunto de prueba | Precision |
|---|---|
| Fotos de verano | 0,914 |
| Poca luz | 0,945 |

No se han publicado resultados de benchmarks estandar (ImageNet, PlantVillage u otros) en la informacion disponible. No se detalla el tamano de los conjuntos de prueba ni el numero de clases, por lo que estas cifras deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 (2,26 M de parametros, aproximadamente 9 MB de pesos); aun menor en ONNX o cuantizado.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU moderna es mas que suficiente. Tambien es viable en aceleradores edge (Coral, Jetson Nano) y en Raspberry Pi.
- Cabe holgadamente en cualquier GPU consumer y en dispositivos moviles.
- Opciones de despliegue: `onnxruntime` (formato ONNX), `transformers` o `timm` (safetensors), y frameworks de vision como PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera latencia de milisegundos en CPU y sub-milisegundo en GPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kurodil/leaf-classifier | 2,26 M | no aplica | 0,914 (verano) / 0,945 (poca luz) | MIT | Hugging Face |
| MobileNetV2 (ImageNet) | ~3,5 M | no aplica | ~71,8 % top-1 en ImageNet | Apache 2.0 | Amplia (timm, torchvision) |
| EfficientNet-B0 | ~5,3 M | no aplica | ~77,1 % top-1 en ImageNet | Apache 2.0 | Amplia (timm, torchvision) |
| ResNet-18 | ~11,7 M | no aplica | ~69,8 % top-1 en ImageNet | BSD-3 | Amplia (torchvision) |

Nota: los modelos de referencia son clasificadores genericos de ImageNet; no se dispone de comparativas especificas de clasificadores de hojas de judia en la informacion proporcionada. Las cifras de ImageNet no son directamente comparables con las del modelo evaluado, que se miden sobre un conjunto de prueba propio no documentado.

## Limitaciones y advertencias

- El autor advierte explicitamente de que es un "teaching model" y no debe usarse para decisiones reales sobre cultivos.
- Precision reportada de 0,914 y 0,945 sin detallar tamano de test, numero de clases ni metodologia de evaluacion; riesgo de sobreestimacion.
- Sesgos conocidos: el reentrenamiento se hizo especificamente para condiciones de poca luz y otono; el comportamiento en otras condiciones (interior, laboratorio, otras especies, otras camaras) no esta documentado.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de clasificacion erronea con confianza alta en imagenes fuera de distribucion.
- Limitaciones de idioma: no aplica (modelo de vision); no se documentan etiquetas de clase ni idiomas de las mismas.
- Licencia MIT: permisiva para uso comercial, pero el autor desaconseja explicitamente el uso en produccion agricola real.
- Caveat importante para produccion: 0 descargas y 0 likes en el momento de la consulta, sin comunidad ni mantenimiento documentado; no hay garantia de soporte ni de actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/kurodil/leaf-classifier
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
