# dronefreak/convir-b-reside-its

## Resumen

ConvIR-B es un modelo convolucional puro para restauracion de imagenes, concretamente para la tarea de *dehazing* (eliminacion de niebla) en imagenes individuales. Lo desarrolla Yuning Cui y su equipo, y este repositorio es un espejo no oficial creado por el usuario dronefreak que reproduce bit a bit los pesos originales del checkpoint oficial, anadiendo un fichero `model.safetensors`, un `config.json` con procedencia y ejemplos renderizados. El modelo resuelve el problema de recuperar una imagen limpia a partir de una entrada con dispersion atmosferica, un caso clasico en vision por computador con aplicaciones en conduccion autonoma, vigilancia y fotografia.

La arquitectura es una U-Net convolucional de tres escalas con estilo multi-entrada y multi-salida: la imagen entra a resolucion completa, 1/2 y 1/4, y la red predice un residuo en cada escala, devolviendo tres salidas (la ultima es la de resolucion completa). El bloque final de cada etapa incorpora una capa de *deep pooling* con kernels de multiples formas (filtros cuadrados dependientes de la entrada y atencion en franjas horizontal y vertical) que separan contenido de baja y alta frecuencia. La variante B (base) usa 8 bloques residuales por etapa y suma 8,63 millones de parametros.

El checkpoint esta entrenado sobre RESIDE-ITS (13.990 pares con y sin niebla de 1.399 escenas interiores) y alcanza 42,72 dB de PSNR y 0,997 de SSIM en SOTS indoor, cifras que el espejo ha reproducido de forma independiente con el codigo oficial. Es relevante porque ofrece un modelo de restauracion ligero (8,6 M de parametros, ~0,1 GB de repo) con licencia MIT, facil de integrar en pipelines de procesado de imagen, y porque la verificacion independiente de las metricas anade confianza frente a checkpoints sin validar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvIR-B, U-Net convolucional de tres escalas (multi-entrada, multi-salida) |
| Parametros totales | 8.633.257 (8,63 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y checkpoint original PyTorch (`its-base.pkl`) |

## Arquitectura y entrenamiento

ConvIR es una red puramente convolucional, sin atencion global tipo transformer ni componentes SSM. Su diseno es una U-Net de tres escalas en la que la imagen se introduce simultaneamente a resolucion completa, 1/2 y 1/4, y la red produce una prediccion residual en cada escala; la salida final a resolucion completa es la tercera de las tres salidas. El ultimo bloque residual de cada etapa contiene una capa de *deep pooling*: las caracteristicas se agrupan con factores 8, 4 y 2 y pasan por kernels de multiples formas (filtros cuadrados dependientes de la entrada, mas atencion en franjas horizontal y vertical) que separan contenido de baja y alta frecuencia. La variante base emplea 8 bloques residuales por etapa, frente a 4 de la small y 16 de la large.

El entrenamiento se realizo sobre RESIDE-ITS (RESIDE-Standard), compuesto por 13.990 pares con y sin niebla generados a partir de 1.399 escenas interiores. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset, ni si hubo etapas de refinamiento tipo RLHF/DPO (no aplicables a un modelo de restauracion de imagen). La innovacion tecnica destacable es el uso de kernels de multiples formas dependientes de la entrada para separar frecuencias, y la estructura multi-escala que permite predecir residuos a varias resoluciones y combinar sus salidas. El modelo se evalua con reflect-padding a multiplos de 32 y recorte de la salida de resolucion completa.

## Capacidades

- Restauracion de imagenes con niebla (*dehazing*): recupera una imagen limpia a partir de una entrada con dispersion atmosferica.
- Salida multi-escala: devuelve tres imagenes (1/4, 1/2 y resolucion completa); la de resolucion completa es la recomendada.
- Procesamiento de imagenes individuales en color RGB a resolucion arbitraria (con padding a multiplos de 32).
- Inferencia puramente convolucional, sin tokenizador ni ventana de contexto; adecuada para lotes de imagenes.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No tiene capacidades multilingues, vision general, audio ni *thinking mode*.
- Integracion sencilla con PyTorch y `safetensors`; el codigo de modelo reside en el repositorio oficial `c-yn/ConvIR`.

## Casos de uso

- Preprocesado en pipelines de vision para conduccion autonoma: eliminar la niebla de las camaras antes de pasar las imagenes a detectores o segmentadores, mejorando la robustez en condiciones meteorologicas adversas gracias a la restauracion a resolucion completa.
- Vigilancia y videovigilancia: limpiar fotogramas con niebla o calima antes de la deteccion de objetos o el reconocimiento facial, usando el modelo como etapa de preprocesado en tiempo casi real por su bajo coste computacional (8,6 M de parametros).
- Fotografia computacional y edicion: mejorar fotos tomadas en condiciones de baja visibilidad en moviles o aplicaciones de escritorio, ya que el modelo cabe en memoria y puede ejecutarse en CPU o GPU de gama baja.
- Drones y robotica aerea: restauracion de imagenes en vuelo para navegacion o mapeo en entornos con niebla, donde el bajo peso del modelo permite desplegarlo en hardware embebido.
- Datos satelitales y teledeteccion: preprocesar imagenes aereas afectadas por dispersion atmosferica antes de tareas de clasificacion o segmentacion, aprovechando que el modelo esta entrenado en escenas interiores y puede servir como punto de partida con *fine-tuning*.
- Investigacion en restauracion de imagenes: servir como *baseline* reproducible y verificado (metricas reproducidas de forma independiente) para comparar nuevos metodos de dehazing sobre RESIDE-ITS y SOTS indoor.
- Generacion de datasets sinteticos limpios: usar el modelo para limpiar pares con niebla y ampliar conjuntos de entrenamiento en tareas posteriores de vision.

## Benchmarks y rendimiento

Resultados en SOTS indoor (500 pares), segun la model card del espejo:

| Metrica | Valor reportado (README oficial) | Valor medido en este espejo |
|---|---|---|
| PSNR (dB) | 42,72 | 42,72 |
| SSIM | 0,997 | 0,997 |

Comparativa con otros checkpoints del mismo autor (medidos con el codigo de evaluacion oficial):

| Repositorio | Modelo | Entrenado en | Tarea | Parametros | Test set | PSNR / SSIM |
|---|---|---|---|---|---|---|
| convir-s-reside-its | ConvIR-S | RESIDE-ITS | dehazing | 5,53 M | SOTS indoor | 41,53 / 0,996 |
| convir-s-csd | ConvIR-S | CSD | desnowing | 5,53 M | CSD test | 38,43 / 0,988 |
| convir-s-dense-haze | ConvIR-S | Dense-Haze | dehazing | 5,53 M | Dense-Haze | 17,45 / 0,648 |
| convir-s-nh-haze | ConvIR-S | NH-Haze | dehazing | 5,53 M | NH-Haze | 20,65 / 0,806 |
| convir-s-i-haze | ConvIR-S | I-Haze | dehazing | 5,53 M | I-Haze | 21,95 / 0,888 |
| convir-s-o-haze | ConvIR-S | O-Haze | dehazing | 5,53 M | O-Haze | 25,25 / 0,937 |
| convir-b-reside-its | ConvIR-B | RESIDE-ITS | dehazing | 8,63 M | SOTS indoor | 42,72 / 0,997 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 8,63 M de parametros en FP32 el modelo ocupa aproximadamente 35 MB de pesos, y la memoria adicional depende del tamano de la imagen de entrada y del *batch*.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 4090, A100 o H100 lo ejecutan con holgura y permiten lotes grandes. Tambien funciona en GPUs de gama baja e incluso en CPU para imagenes de tamano moderado.
- Cabe en cualquier GPU de consumo (GTX 1060, RTX 3060, RTX 4090, etc.) y en hardware embebido tipo Jetson.
- Opciones de despliegue: PyTorch nativo (recomendado, con el codigo oficial de `c-yn/ConvIR`), exportacion a TorchScript u ONNX para produccion, y `safetensors` para carga directa. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia de milisegundos por imagen en GPU moderna, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | PSNR SOTS indoor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvIR-B (este) | 8,63 M | imagen RGB a resolucion arbitraria | 42,72 dB | MIT | Hugging Face (espejo) y repo oficial |
| ConvIR-S | 5,53 M | imagen RGB a resolucion arbitraria | 41,53 dB | MIT | Hugging Face (espejo) y repo oficial |
| ConvIR-L | no disponible en la informacion | imagen RGB a resolucion arbitraria | no disponible | MIT | repo oficial |
| Otros metodos de dehazing (p. ej. FFA-Net, DehazeFormer) | no disponible en la informacion | imagen RGB | no disponible en la informacion | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado con datos sinteticos (RESIDE-ITS); la propia model card advierte de que los modelos entrenados con datos sinteticos pueden no transferir bien a fotografias reales.
- El entrenamiento se limita a escenas interiores; el rendimiento en escenas exteriores o con tipos de niebla distintos puede degradarse notablemente (los resultados en Dense-Haze, NH-Haze, I-Haze y O-Haze del mismo autor caen a 17-25 dB de PSNR).
- Riesgo de artefactos y alucinacion visual: al ser un modelo generativo de restauracion, puede introducir detalles inexistentes o suavizar texturas en zonas muy degradadas.
- Requiere padding a multiplos de 32 y recorte de la salida; un uso incorrecto produce bordes defectuosos.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni razonamiento; no debe evaluarse con benchmarks de NLP.
- Licencia MIT: permite uso comercial y modificacion, pero conviene conservar el aviso de copyright y verificar la procedencia de los pesos originales (el espejo incluye el SHA-256 del fichero original en `config.json`).
- Es un espejo no oficial: aunque los pesos son identicos bit a bit, la responsabilidad de mantenimiento recae en el autor del espejo, no en los autores originales.
- No se documentan sesgos demograficos ni de otro tipo; al ser un modelo de imagen, los sesgos relevantes serian los del dataset RESIDE-ITS (escenas interiores sinteticas).

## Enlaces

- Hugging Face (este espejo): https://huggingface.co/dronefreak/convir-b-reside-its
- Dataset RESIDE-ITS (espejo): https://huggingface.co/datasets/dronefreak/RESIDE-ITS
- Codigo oficial: https://github.com/c-yn/ConvIR
- Paper (IEEE TPAMI 2024): https://ieeexplore.ieee.org/abstract/document/10571568
- Espejo ConvIR-S en RESIDE-ITS: https://huggingface.co/dronefreak/convir-s-reside-its
- Espejo ConvIR-S en CSD: https://huggingface.co/dronefreak/convir-s-csd
- Espejo ConvIR-S en Dense-Haze: https://huggingface.co/dronefreak/convir-s-dense-haze
- Espejo ConvIR-S en NH-Haze: https://huggingface.co/dronefreak/convir-s-nh-haze
- Espejo ConvIR-S en I-Haze: https://huggingface.co/dronefreak/convir-s-i-haze
- Espejo ConvIR-S en O-Haze: https://huggingface.co/dronefreak/convir-s-o-haze
- pytorch-msssim (metrica SSIM): https://github.com/VainF/pytorch-msssim
