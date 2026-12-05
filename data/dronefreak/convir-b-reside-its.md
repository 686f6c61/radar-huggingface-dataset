# dronefreak/convir-b-reside-its

## Resumen

ConvIR-B es un modelo convolucional puro para restauración de imágenes, en este caso especializado en eliminación de niebla (dehazing) sobre imágenes individuales. Lo desarrolla Yuning Cui (repositorio oficial c-yn/ConvIR) y esta ficha corresponde a un espejo no oficial publicado por el usuario dronefreak, que replica los pesos originales sin modificarlos y anade una copia en safetensors, un config.json y una evaluacion independiente. El modelo resuelve el problema de recuperar una imagen limpia a partir de una entrada con niebla sintetica o real.

La arquitectura es una U-Net convolucional de tres escalas con entradas y salidas multiples: la imagen entra a resolucion completa, a 1/2 y a 1/4, y la red predice un residual en cada escala, devolviendo tres salidas (la ultima es la de resolucion completa). Con 8,63 millones de parametros, es un modelo muy ligero comparado con los transformers de restauracion actuales, lo que lo hace atractivo para despliegue en produccion con requisitos de hardware modestos.

Es relevante ahora porque demuestra que una red puramente convolucional, bien disenada, sigue compitiendo en tareas de restauracion de imagen frente a enfoques basados en attention global, y porque el ecosistema de espejos comunitarios facilita la reproducibilidad y la integracion en pipelines de PyTorch sin depender de checkpoints opacos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvIR-B (U-Net convolucional de tres escalas, multi-input multi-output) |
| Parametros totales | 8.633.257 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) y checkpoint original PyTorch (its-base.pkl) |

## Arquitectura y entrenamiento

ConvIR-B es una red totalmente convolucional con estructura de U-Net a tres escalas. La imagen se procesa simultaneamente a resolucion completa, a 1/2 y a 1/4, y cada escala produce una prediccion residual, de modo que el modelo devuelve tres salidas y la de resolucion completa es la que se conserva. El ultimo bloque residual de cada etapa incorpora una capa de pooling profundo: las caracteristicas se agrupan con factores 8, 4 y 2 y pasan por kernels de forma multiple (filtros cuadrados dependientes de la entrada mas atencion en franjas horizontales y verticales) que separan contenido de baja y alta frecuencia. Las variantes S, B y L usan 4, 8 y 16 bloques residuales por etapa respectivamente.

El entrenamiento se realizo sobre el conjunto ITS de RESIDE-Standard, con 13.990 pares de imagenes con niebla y limpias procedentes de 1.399 escenas de interior. No se documentan en la informacion disponible detalles sobre el numero total de tokens, composicion exacta del dataset mas alla de ITS, ni el uso de tecnicas de RLHF o DPO (no aplicables a un modelo de restauracion de imagen). La innovacion tecnica destacable es el diseno de pooling multi-forma que captura informacion de frecuencia sin recurrir a mecanismos de attention global, manteniendo un coste computacional bajo.

## Capacidades

- Restauracion de imagen: eliminacion de niebla en imagenes individuales, devolviendo una version limpia a resolucion completa.
- Prediccion multi-escala: genera tres salidas (1/4, 1/2 y resolucion completa), lo que permite inspeccionar resultados intermedios.
- Procesamiento de imagenes RGB de cualquier tamano, con padding reflectante a multiplos de 32 en los lados.
- Inferencia determinista y ligera: 8,63M de parametros, apta para CPU y GPU de gama baja.
- No soporta tool calling ni function calling (no es un modelo linguistico).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de texto.
- No dispone de modo thinking, vision adicional, audio ni otras modalidades.

## Casos de uso

- Preprocesado en pipelines de vision por computador: eliminar niebla de imagenes de camaras de trafico o vigilancia antes de pasarlas a un detector de objetos, mejorando la tasa de deteccion en condiciones de baja visibilidad.
- Restauracion de fotografia aerea y de dron: el modelo procesa imagenes de resolucion arbitraria con padding a multiplos de 32, adecuado para fotogrametria y mapas en condiciones de niebla.
- Limpieza de datasets de entrenamiento: aplicar dehazing a imagenes con niebla sintetica para generar pares limpios y aumentar la diversidad de datasets de vision.
- Despliegue en dispositivos de borde: con 8,63M de parametros y pesos FP32, cabe en GPUs de consumo y en CPU, util para camaras inteligentes o sistemas embebidos con restricciones de memoria.
- Restauracion de imagenes medicas o de satelite afectadas por dispersion atmosferica, como paso previo a la segmentacion o al analisis.
- Investigacion en restauracion de imagen: servir como baseline convolucional ligero para comparar con arquitecturas basadas en transformers en tareas de dehazing.
- Generacion de contenido: mejorar imagenes de entrada para modelos generativos o de superresolucion que se degradan con niebla.

## Benchmarks y rendimiento

Resultados medidos en SOTS indoor (500 pares), segun la model card:

| Metrica | Valor reportado oficial | Valor medido en este espejo |
|---|---|---|
| PSNR (dB) | 42,72 | 42,72 |
| SSIM | 0,997 | 0,997 |

La evaluacion se realizo con el codigo oficial: padding reflectante a multiplos de 32, recorte de la salida a resolucion completa, PSNR calculado como 10 * log10(1 / MSE) sobre la salida clampada y SSIM con pytorch-msssim sobre imagenes con average pooling de round(min(H, W) / 256). No se han publicado en la informacion disponible resultados de otros benchmarks como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos FP32 para una imagen de tamano moderado; el modelo pesa aproximadamente 0,1 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100 y H100 sin problemas, aunque el modelo es tan pequeno que la GPU no es imprescindible.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: PyTorch nativo (repositorio oficial c-yn/ConvIR); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de imagen.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia baja en GPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

Comparativa con otras variantes de la misma familia y con alternativas de restauracion, segun los datos de la model card:

| Modelo | Parametros | Entrenado en | Tarea | Test set | PSNR / SSIM | Licencia |
|---|---|---|---|---|---|---|
| ConvIR-B (este) | 8,63M | RESIDE-ITS | dehazing | SOTS indoor | 42,72 / 0,997 | MIT |
| ConvIR-S | 5,53M | RESIDE-ITS | dehazing | SOTS indoor | 41,53 / 0,996 | MIT |
| ConvIR-S | 5,53M | Dense-Haze | dehazing | Dense-Haze | 17,45 / 0,648 | MIT |
| ConvIR-S | 5,53M | NH-Haze | dehazing | NH-Haze | 20,65 / 0,806 | MIT |

No se dispone en la informacion proporcionada de comparativas con modelos de otras familias (por ejemplo, basados en transformers de restauracion) ni de datos de rendimiento frente a ellos.

## Limitaciones y advertencias

- Entrenado con datos sinteticos (ITS de RESIDE): puede no transferir bien a fotografias reales con niebla, como advierte la propia model card.
- Riesgo de artefactos y alucinacion visual: al ser un modelo de restauracion, puede inventar texturas o detalles que no estaban en la imagen original.
- Sin datos sobre sesgos: no se documentan sesgos conocidos, pero el dataset de entrenamiento (escenas de interior sinteticas) puede limitar la generalizacion a otros dominios.
- Limitaciones de contexto o idioma: no aplica, es un modelo de imagen sin capacidades linguisticas.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion; conviene revisar los terminos del repositorio oficial para confirmar.
- Es un espejo no oficial: aunque los pesos son identicos y la evaluacion reproduce los numeros oficiales, la procedencia debe verificarse contra el repositorio original.
- Requiere el codigo del repositorio oficial para cargar el modelo; no es un checkpoint autocontenido en transformers.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/convir-b-reside-its
- Dataset RESIDE-ITS en el Hub: https://huggingface.co/datasets/dronefreak/RESIDE-ITS
- Repositorio oficial de codigo: https://github.com/c-yn/ConvIR
- Paper: https://ieeexplore.ieee.org/abstract/document/10571568
- Espejo ConvIR-S RESIDE-ITS: https://huggingface.co/dronefreak/convir-s-reside-its
- Espejo ConvIR-S CSD: https://huggingface.co/dronefreak/convir-s-csd
- Espejo ConvIR-S Dense-Haze: https://huggingface.co/dronefreak/convir-s-dense-haze
- Espejo ConvIR-S NH-Haze: https://huggingface.co/dronefreak/convir-s-nh-haze
- Espejo ConvIR-S I-Haze: https://huggingface.co/dronefreak/convir-s-i-haze
- Espejo ConvIR-S O-Haze: https://huggingface.co/dronefreak/convir-s-o-haze
- Libreria de metricas SSIM: https://github.com/VainF/pytorch-msssim
