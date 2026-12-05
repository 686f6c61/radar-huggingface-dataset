# dronefreak/convir-b-o-haze

## Resumen

ConvIR-B es un modelo convolucional para la eliminacion de niebla (dehazing) en imagenes individuales, desarrollado originalmente por Yuning Cui y publicado en el articulo "Revitalizing Convolutional Network for Image Restoration" (IEEE TPAMI 2024). Este repositorio concreto es un espejo no oficial creado por el usuario dronefreak que reproduce los pesos oficiales del checkpoint ConvIR-B entrenado sobre el conjunto O-Haze (NTIRE 2018), un dataset de 45 pares de imagenes reales con y sin niebla capturadas con una maquina de niebla.

El modelo emplea una arquitectura puramente convolucional en forma de U-Net a tres escalas con entradas y salidas multiples: la imagen se procesa a resolucion completa, 1/2 y 1/4, y la red predice un residuo en cada escala, devolviendo tres salidas. Con 8,63 millones de parametros y un peso de repositorio de apenas 0,1 GB, es un modelo ligero orientado a restauracion de imagen mas que a generacion de texto.

Su relevancia radica en que demuestra que las redes convolucionales bien disenadas siguen siendo competitivas frente a arquitecturas basadas en transformers para tareas de restauracion de imagen, con un coste computacional muy inferior. Este espejo anade un `model.safetensors` solo con pesos, un `config.json` con procedencia verificable (incluido el SHA-256 del fichero original) y una evaluacion independiente que reproduce los resultados del repositorio oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvIR-B (U-Net convolucional a tres escalas, multi-entrada multi-salida) |
| Parametros totales | 8.633.257 (8,63 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y checkpoint original PyTorch (`ohaze-base.pkl`) |

## Arquitectura y entrenamiento

ConvIR-B es una red puramente convolucional con estructura de U-Net a tres escalas. La imagen de entrada se introduce simultaneamente a resolucion completa, a 1/2 y a 1/4, y la red genera una prediccion residual en cada escala, devolviendo tres salidas (la tercera es el resultado a resolucion completa). El ultimo bloque residual de cada etapa incorpora una capa de pooling profundo: las caracteristicas se agrupan por factores de 8, 4 y 2 y pasan por kernels de forma multiple (filtros cuadrados dependientes de la entrada mas atencion en franjas horizontales y verticales) que separan contenido de baja y alta frecuencia. La variante base usa 8 bloques residuales por etapa, frente a 4 en la pequena y 16 en la grande.

El entrenamiento se realizo sobre O-Haze (NTIRE 2018), un conjunto de 45 pares de imagenes reales con y sin niebla generadas con una maquina de niebla, reservando las imagenes 41-45 como conjunto de test. No se documentan en la informacion disponible el numero de tokens ni la composicion detallada del dataset, ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un modelo de restauracion de imagen). La innovacion tecnica destacable es el uso de kernels de forma multiple con atencion en franjas para separar frecuencias, junto con la supervision multi-escala.

## Capacidades

- Eliminacion de niebla en imagenes individuales (single image dehazing) a resolucion completa.
- Restauracion de imagen mediante prediccion residual multi-escala (salidas a 1/4, 1/2 y resolucion completa).
- Procesamiento de imagenes de gran tamano (hasta aproximadamente 4.600 x 3.000 px en el conjunto de test) con relleno reflectante a multiplos de 32.
- Separacion de contenido de baja y alta frecuencia mediante kernels de forma multiple y atencion en franjas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingues (modelo de vision).
- Sin modo de razonamiento (thinking mode), vision general, audio ni otras capacidades especiales.

## Casos de uso

- Restauracion de imagenes de vigilancia o trafico: el modelo elimina la niebla de fotogramas capturados por camaras exteriores, mejorando la visibilidad de matricula y rostros para analisis posterior; su bajo coste (8,63 M de parametros) permite procesar flujos de imagen en tiempo casi real sobre GPU de gama media.
- Preprocesado para pipelines de vision por computador: aplicar dehazing antes de un detector de objetos o un modelo de segmentacion para reducir falsos negativos en escenarios con niebla; el modelo devuelve la imagen a resolucion completa, por lo que puede encadenarse con cualquier etapa posterior.
- Restauracion de fotografia aerea y de dron: las imagenes capturadas desde aeronaves sufren atenuacion atmosferica; ConvIR-B corrige la niebla manteniendo la resolucion original, adecuado para cartografia y agricultura de precision.
- Mejora de imagenes para conduccion autonoma: como modulo de preprocesado en el pipeline de percepcion de vehiculos, mejorando la calidad de entrada a los modelos de deteccion en condiciones meteorologicas adversas.
- Restauracion de archivo fotografico: recuperacion de imagenes historicas o de campo afectadas por niebla o bruma, con un modelo ligero que puede ejecutarse en CPU o en una GPU consumer.
- Investigacion en restauracion de imagen: servir como linea base reproducible (pesos verificables por SHA-256) para comparar nuevas tecnicas de dehazing sobre O-Haze con la metrica exacta del `eval.py` oficial.
- Prototipado rapido en entornos con recursos limitados: al ocupar 0,1 GB y requerir solo PyTorch, puede desplegarse en portatiles o instancias pequenas para pruebas de concepto.

## Benchmarks y rendimiento

Resultados sobre las imagenes 41-45 de O-Haze (5 pares, resolucion completa):

| Metrica | Reportado en el README oficial | Medido para este espejo |
|---|---|---|
| PSNR (dB) | 25,36 | 25,35 |
| SSIM | 0,780 | 0,934 |

El PSNR coincide con el README oficial. La discrepancia en SSIM se debe a que el `eval.py` oficial aplica average-pooling a las imagenes (de aproximadamente 4.600 x 3.000 px) antes de calcular SSIM, mientras que el valor del README parece provenir de otra configuracion de SSIM; a resolucion completa, el SSIM de ConvIR-S es de 0,79, en linea con el README. La evaluacion del espejo reproduce el `eval.py` oficial: relleno reflectante a multiplos de 32, recorte de la salida a resolucion completa, PSNR calculado como `10 * log10(1 / MSE)` sobre la salida recortada a [0,1] y SSIM con pytorch-msssim sobre imagenes con average-pooling de `round(min(H, W) / 256)`.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para una imagen de tamano moderado; las imagenes de O-Haze a resolucion completa (aproximadamente 4.600 x 3.000) requieren mas memoria por las activaciones intermedias, aunque el modelo en si ocupa unos 35 MB en fp32.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para imagenes de alta resolucion; A100, H100 o RTX 4090 sobredimensionadas para este modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU para imagenes de tamano moderado.
- Opciones de despliegue: PyTorch nativo con el codigo oficial del repositorio c-yn/ConvIR; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de imagen).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvIR-B (este) | 8,63 M | Dehazing (O-Haze) | no aplica | MIT | Hugging Face (espejo) |
| ConvIR-S | 5,53 M | Dehazing (RESIDE-ITS, Dense-Haze) | no aplica | MIT | Hugging Face (espejo) |
| ConvIR-L | 16 bloques residuales por etapa (parametros no disponibles) | Restauracion de imagen | no aplica | MIT | Repositorio oficial |

Dentro de la familia ConvIR, la variante S (5,53 M) obtiene 41,53 dB de PSNR y 0,996 de SSIM en SOTS indoor (RESIDE-ITS) y 17,45 dB / 0,648 en Dense-Haze; la variante B aqui descrita se evalua sobre O-Haze con 25,35 dB / 0,934. No se dispone de datos de benchmarks de modelos de otras familias en la informacion proporcionada para establecer una comparativa cruzada rigurosa.

## Limitaciones y advertencias

- Generalizacion limitada: O-Haze contiene solo 45 pares de imagenes capturadas con una unica configuracion de maquina de niebla, por lo que el rendimiento puede degradarse con otros tipos de niebla (nocturna, densa, industrial) no representados en el entrenamiento.
- Riesgo de artefactos: como todo modelo de restauracion, puede introducir halos, sobrecorreccion de color o perdida de detalle fino en regiones con niebla muy densa.
- Sin capacidades de texto: no procesa lenguaje natural, no soporta tool calling ni agentes; cualquier uso en pipelines de texto requiere un modelo adicional.
- Resolucion de entrada: las dimensiones deben rellenarse a multiplos de 32; el recorte posterior es responsabilidad del usuario.
- Licencia MIT: permite uso comercial, pero el autor del espejo no ofrece garantias sobre los pesos; se recomienda verificar el SHA-256 incluido en el `config.json` frente al fichero original.
- Espejo no oficial: aunque los pesos son identicos a los oficiales, el mantenimiento y las actualizaciones dependen de un tercero, no de los autores originales.
- Sin datos de sesgos: no se documentan sesgos conocidos, pero al ser un modelo de imagen entrenado en un unico dataset, su comportamiento esta acotado a ese dominio.

## Enlaces

- Hugging Face (este espejo): https://huggingface.co/dronefreak/convir-b-o-haze
- Repositorio oficial de codigo: https://github.com/c-yn/ConvIR
- Paper (IEEE TPAMI 2024): https://ieeexplore.ieee.org/abstract/document/10571568
- Dataset O-Haze (espejo): https://huggingface.co/datasets/dronefreak/NTIRE-Haze
- Espejo ConvIR-S RESIDE-ITS: https://huggingface.co/dronefreak/convir-s-reside-its
- Espejo ConvIR-S CSD: https://huggingface.co/dronefreak/convir-s-csd
- Espejo ConvIR-S Dense-Haze: https://huggingface.co/dronefreak/convir-s-dense-haze
- Libreria pytorch-msssim: https://github.com/VainF/pytorch-msssim
