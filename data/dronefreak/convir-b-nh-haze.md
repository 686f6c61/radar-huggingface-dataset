# dronefreak/convir-b-nh-haze

## Resumen

ConvIR-B (nh-haze) es un modelo convolucional para la restauracion de imagenes, concretamente para la eliminacion de niebla (dehazing) en una sola imagen. Lo desarrolla Yuning Cui y su equipo, y este repositorio es un espejo no oficial creado por el usuario dronefreak que reproduce de forma fiel los pesos oficiales del modelo ConvIR-B entrenado sobre el conjunto de datos NH-Haze del desafio NTIRE 2020. El modelo resuelve el problema de recuperar una escena limpia a partir de una imagen degradada por niebla real, un escenario habitual en vision por computador aplicada a drones, vigilancia y conduccion autonoma.

La arquitectura es puramente convolucional: una U-Net de tres escalas con entradas y salidas multiples, con 8,63 millones de parametros. No es un transformer ni un modelo de lenguaje; es un modelo de imagen a imagen que opera a resolucion completa y devuelve tres salidas (a 1/4, 1/2 y resolucion completa), siendo la ultima el resultado final. Su relevancia actual radica en que demuestra que las redes convolucionales bien disenadas siguen siendo competitivas en restauracion de imagenes frente a arquitecturas basadas en atencion, con un coste computacional muy contenido.

El checkpoint esta entrenado especificamente sobre NH-Haze, un conjunto de solo 55 pares de imagenes reales con y sin niebla capturadas con una maquina de niebla, lo que limita su generalizacion a otros tipos de niebla. El repositorio anade un `model.safetensors` identico en bits a los pesos originales, un `config.json` con procedencia y metadatos, y una evaluacion independiente que reproduce las cifras publicadas por los autores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvIR-B, U-Net convolucional de tres escalas con multi-entrada y multi-salida |
| Parametros totales | 8.633.257 (8,63 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a imagen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y pkl original) |
| Idiomas soportados | no aplica (procesa imagenes, no texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y checkpoint original PyTorch (`nhhaze-base.pkl`) |

## Arquitectura y entrenamiento

ConvIR-B es una red totalmente convolucional con estructura de U-Net de tres escalas. La imagen de entrada se procesa simultaneamente a resolucion completa, a 1/2 y a 1/4, y la red predice un residuo en cada escala, devolviendo tres salidas; la ultima corresponde al resultado a resolucion completa. El ultimo bloque residual de cada etapa incorpora una capa de pooling profundo: las caracteristicas se agrupan por factores de 8, 4 y 2 y pasan por kernels multi-forma (filtros cuadrados dependientes de la entrada mas atencion en tiras horizontales y verticales) que separan contenido de baja y alta frecuencia. La variante base emplea 8 bloques residuales por etapa (frente a 4 en la pequena y 16 en la grande).

El entrenamiento se realizo sobre NH-Haze (NTIRE 2020), un conjunto de 55 pares de imagenes reales con y sin niebla generadas con una maquina de niebla, dejando las imagenes 51-55 como conjunto de prueba. No se dispone de informacion sobre el numero exacto de tokens, composicion detallada del dataset ni sobre el uso de RLHF o DPO, ya que no es un modelo generativo de texto. La innovacion tecnica destacable es el diseno de kernels multi-forma con atencion en tiras, que permite capturar patrones de niebla de distinta orientacion y escala con un coste computacional muy bajo.

## Capacidades

- Restauracion de imagenes con niebla real (dehazing) en una sola pasada.
- Salida a resolucion completa a partir de una unica imagen de entrada.
- Procesamiento de imagenes de cualquier tamano (con padding reflectante a multiplos de 32).
- Generacion de tres salidas a distintas escalas (1/4, 1/2 y completa).
- Inferencia en CPU y GPU con un coste muy bajo (8,63 M de parametros).
- No soporta tool calling, function calling ni agentes.
- No soporta razonamiento multi-paso ni modo thinking.
- No tiene capacidades multilingues ni de texto.
- No procesa audio ni video de forma nativa (solo imagenes individuales).

## Casos de uso

- Limpieza de imagenes de drones en condiciones de niebla: el modelo puede aplicarse fotograma a fotograma a capturas aereas para mejorar la visibilidad antes de tareas de deteccion o segmentacion, gracias a su bajo coste y a su entrenamiento sobre niebla real.
- Preprocesado en pipelines de vigilancia: se puede insertar como etapa previa a un detector de objetos para reducir falsos negativos en escenas con niebla densa, usando la salida a resolucion completa.
- Restauracion de imagenes para conduccion autonoma: en sistemas de asistencia a la conduccion, el modelo puede limpiar la entrada de la camara antes de la percepcion, con inferencia en tiempo real en GPU de gama media por su reducido tamano.
- Mejora de imagenes para fotografia de paisaje: un fotografo puede usar el modelo para recuperar contraste y color en imagenes tomadas con niebla, ejecutandolo localmente en CPU o en una GPU consumer.
- Investigacion en restauracion de imagenes: sirve como linea base reproducible para comparar nuevas arquitecturas de dehazing, ya que el repositorio incluye evaluacion independiente y cifras verificadas.
- Generacion de datasets sinteticos aumentados: se puede usar para emparejar imagenes con y sin niebla en la creacion de conjuntos de entrenamiento para otros modelos de vision.
- Despliegue en dispositivos de borde: por sus 8,63 M de parametros y su naturaleza convolucional, cabe en sistemas embebidos con GPU integrada para limpieza de imagen en tiempo real.

## Benchmarks y rendimiento

Evaluacion sobre las imagenes 51-55 de NH-Haze (5 pares, resolucion completa):

| Metrica | Valor reportado en el README oficial | Valor medido en este espejo |
|---|---|---|
| PSNR (dB) | 20,66 | 20,66 |
| SSIM | 0,802 | 0,802 |

Las cifras medidas coinciden con las publicadas. La evaluacion se realizo con el codigo oficial, padding reflectante a multiplos de 32, PSNR calculado como `10 * log10(1 / MSE)` sobre la salida recortada y SSIM con pytorch-msssim sobre imagenes promediadas por pooling.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB para imagenes de tamano moderado; depende de la resolucion de entrada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en RTX 3060, RTX 4090, A100 y H100, aunque el modelo es tan pequeno que no aprovecha GPUs de gama alta.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en GPU integradas.
- Tambien funciona en CPU: el modelo es lo suficientemente pequeno para inferencia en CPU con latencias aceptables para imagenes individuales.
- Opciones de despliegue: PyTorch nativo (codigo oficial de ConvIR), exportacion a ONNX o TensorRT no documentada en la informacion disponible; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de imagen).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PSNR / SSIM en NH-Haze | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvIR-B (este) | 8,63 M | no aplica | 20,66 / 0,802 | MIT | Hugging Face (espejo) |
| ConvIR-S (nh-haze) | 5,53 M | no aplica | 20,65 / 0,806 | MIT | Hugging Face (espejo) |
| ConvIR-S (dense-haze) | 5,53 M | no aplica | 17,45 / 0,648 (Dense-Haze) | MIT | Hugging Face (espejo) |
| ConvIR-S (i-haze) | 5,53 M | no aplica | 21,95 / 0,888 (I-Haze) | MIT | Hugging Face (espejo) |

La comparativa se limita a las variantes del mismo autor disponibles en los espejos de dronefreak. No se dispone de datos de otros modelos de dehazing en la informacion proporcionada para establecer una comparacion mas amplia.

## Limitaciones y advertencias

- Entrenado solo con 55 pares de imagenes de NH-Haze, capturadas con una unica configuracion de maquina de niebla; se espera una generalizacion limitada a otros tipos de niebla.
- Riesgo de artefactos o alucinacion de texturas en zonas muy degradadas, comun en modelos de restauracion.
- No es un modelo de texto ni multilingue; no admite prompts ni instrucciones.
- La licencia MIT permite uso comercial, pero el autor original no ofrece garantias sobre el rendimiento en dominios distintos al de entrenamiento.
- El repositorio es un espejo no oficial; para uso en produccion conviene verificar la procedencia de los pesos (el `config.json` incluye el SHA-256 del archivo original).
- Requiere clonar el repositorio oficial de ConvIR para cargar el modelo, ya que el codigo de arquitectura no esta incluido en el espejo.
- No se han documentado sesgos especificos, pero al ser un modelo de imagen puede amplificar ciertos patrones de color o contraste presentes en el conjunto de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/convir-b-nh-haze
- Dataset NH-Haze (espejo): https://huggingface.co/datasets/dronefreak/NTIRE-Haze
- Codigo oficial ConvIR: https://github.com/c-yn/ConvIR
- Paper (IEEE TPAMI 2024): https://ieeexplore.ieee.org/abstract/document/10571568
- Espejo ConvIR-S nh-haze: https://huggingface.co/dronefreak/convir-s-nh-haze
- Espejo ConvIR-S reside-its: https://huggingface.co/dronefreak/convir-s-reside-its
- Espejo ConvIR-S csd: https://huggingface.co/dronefreak/convir-s-csd
- Espejo ConvIR-S dense-haze: https://huggingface.co/dronefreak/convir-s-dense-haze
- Espejo ConvIR-S i-haze: https://huggingface.co/dronefreak/convir-s-i-haze
- Espejo ConvIR-S o-haze: https://huggingface.co/dronefreak/convir-s-o-haze
