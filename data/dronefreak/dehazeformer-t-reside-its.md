# dronefreak/dehazeformer-t-reside-its

## Resumen

DehazeFormer-T es un modelo de vision transformer disenado especificamente para la eliminacion de niebla (dehazing) en imagenes individuales. Lo desarrolla el equipo de IDKiro y se publico en el paper "Vision Transformers for Single Image Dehazing" (IEEE TIP 2023). Esta ficha corresponde a un espejo no oficial (community mirror) alojado en Hugging Face por el usuario dronefreak, que reproduce de forma bit-exacta los pesos originales del checkpoint entrenado sobre el conjunto RESIDE-ITS.

El modelo resuelve el problema de restaurar imagenes afectadas por dispersion atmosferica, estimando por pixel los coeficientes K y B de una forma aprendida del modelo de dispersion atmosferica. Con solo 736.556 parametros (0,69 M), es la variante mas pequena de la familia DehazeFormer, lo que lo hace extremadamente ligero para despliegue en entornos con recursos limitados.

Su relevancia actual radica en que demuestra que una arquitectura transformer adaptada al dominio (con RescaleNorm, ReLU y convoluciones en paralelo a la atencion por ventanas) puede igualar el rendimiento reportado en el paper con un coste computacional minimo. El espejo anade un archivo safetensors, un config.json con procedencia verificable y una evaluacion independiente que reproduce exactamente las metricas oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DehazeFormer-T (Swin-style U-shaped Transformer adaptado para dehazing) |
| Parametros totales | 736.556 (0,69 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto; acepta cualquier resolucion de imagen con padding interno) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y pth; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) y PyTorch (dehazeformer-t.pth) |

## Arquitectura y entrenamiento

DehazeFormer es un transformer con forma de U al estilo Swin, adaptado al problema del dehazing. Introduce varias modificaciones respecto al transformer estandar: sustituye LayerNorm por RescaleNorm (RLN en el codigo), usa ReLU en lugar de GELU, anade una convolucion en paralelo a la atencion por ventanas y fusiona las conexiones skip mediante selective-kernel (SK) fusion. La red predice un K y un B por pixel y genera la salida como K * I - B + I, una forma aprendida del modelo de dispersion atmosferica clasico.

El checkpoint se entreno sobre el conjunto ITS de RESIDE-Standard, que contiene 13.990 pares imagen con niebla / imagen limpia procedentes de 1.399 escenas de interior, durante 300 epocas. No se documentan en la informacion disponible detalles sobre el dataset de entrenamiento mas alla de su procedencia, ni sobre el uso de RLHF/DPO (no aplicable a un modelo de restauracion de imagen). El espejo incluye el SHA-256 del archivo original para verificar la integridad de los pesos.

## Capacidades

- Eliminacion de niebla en imagenes individuales (single image dehazing) con salida RGB a resolucion completa.
- Restauracion de imagen en el dominio de interiores sinteticos (RESIDE-ITS).
- Acepta imagenes de cualquier tamano; la red aplica padding interno.
- Inferencia en el rango [-1, 1] con salida clampeada a ese mismo rango.
- Modelo puramente de vision: no soporta texto, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento (thinking mode), vision adicional, audio ni funciones especiales mas alla del dehazing.

## Casos de uso

- Restauracion de fotografias de interiores: el modelo elimina la niebla en imagenes de escenas indoor capturadas en condiciones de baja visibilidad, usando el checkpoint entrenado especificamente sobre RESIDE-ITS para maximizar la fidelidad en ese dominio.
- Preprocesado en pipelines de vision por computador: como paso previo a tareas de deteccion, segmentacion o reconocimiento, el modelo limpia la imagen y mejora la calidad de entrada a otros sistemas, con un coste de solo 0,69 M de parametros.
- Prototipado rapido en investigacion: su tamano minimo permite iterar y validar hipotesis sobre dehazing en una sola GPU consumer sin cuellos de botella de memoria.
- Despliegue en dispositivos con recursos limitados: al ser la variante tiny, cabe en entornos embebidos o GPUs de gama baja, aunque la informacion disponible no detalla latencias concretas.
- Generacion de datasets aumentados: se puede aplicar para crear pares limpio/con niebla sintetica o para normalizar imagenes en la construccion de datasets de restauracion.
- Comparacion de referencia en benchmarks de dehazing: sirve como baseline reproducible (PSNR 35,15 / SSIM 0,989 en SOTS indoor) frente a variantes mayores de la misma familia o a otros metodos.

## Benchmarks y rendimiento

Evaluacion en SOTS indoor (500 pares), segun la model card del espejo:

| Metrica | Reportado en el paper (Tabla IV) | Medido en este espejo |
|---|---|---|
| PSNR (dB) | 35,15 | 35,15 |
| SSIM | 0,989 | 0,989 |

Comparativa dentro de la familia DehazeFormer (mediciones del mismo espejo):

| Repositorio | Variante | Entrenado en | Parametros | PSNR / SSIM |
|---|---|---|---|---|
| dehazeformer-t-reside-its (este) | DehazeFormer-T | RESIDE-ITS | 0,69 M | 35,15 / 0,989 |
| dehazeformer-s-reside-its | DehazeFormer-S | RESIDE-ITS | 1,28 M | 36,79 / 0,992 |
| dehazeformer-b-reside-its | DehazeFormer-B | RESIDE-ITS | 2,52 M | 37,84 / 0,994 |
| dehazeformer-m-reside-its | DehazeFormer-M | RESIDE-ITS | 4,64 M | 38,46 / 0,994 |
| dehazeformer-w-reside-its | DehazeFormer-W | RESIDE-ITS | 9,69 M | 39,19 / 0,995 |
| dehazeformer-l-reside-its | DehazeFormer-L | RESIDE-ITS | 25,45 M | 40,05 / 0,996 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 0,69 M de parametros los pesos ocupan unos pocos MB, por lo que la memoria dominante es la de las activaciones, que depende de la resolucion de la imagen de entrada.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso GPUs de gama de entrada pueden ejecutar el modelo.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer actual e incluso en CPU para imagenes de tamano moderado.
- Opciones de despliegue: el modelo se ejecuta con el codigo oficial de DehazeFormer (un unico archivo sin dependencias de framework) y PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | PSNR / SSIM (SOTS indoor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DehazeFormer-T (este) | 0,69 M | cualquier resolucion de imagen | 35,15 / 0,989 | MIT | Hugging Face (espejo) |
| DehazeFormer-S | 1,28 M | cualquier resolucion de imagen | 36,79 / 0,992 | MIT | Hugging Face (espejo) |
| DehazeFormer-B | 2,52 M | cualquier resolucion de imagen | 37,84 / 0,994 | MIT | Hugging Face (espejo) |
| DehazeFormer-L | 25,45 M | cualquier resolucion de imagen | 40,05 / 0,996 | MIT | Hugging Face (espejo) |

No se dispone en la informacion proporcionada de datos sobre otros metodos de dehazing externos a la familia DehazeFormer para una comparativa mas amplia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse sobre escenas de interior sinteticas, el modelo puede estar sesgado hacia ese dominio.
- Riesgo de alucinacion: como todo modelo de restauracion, puede generar texturas o detalles no presentes en la imagen original, especialmente en regiones con niebla densa.
- Limitaciones de contexto o idioma: no aplica procesamiento de lenguaje; el modelo esta especializado en imagenes de interiores y puede no transferir bien a fotografias reales con niebla, tal como advierten los autores.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion; no obstante, se trata de un espejo no oficial y conviene verificar la procedencia de los pesos originales.
- Caveats para produccion: el modelo se entreno sobre niebla sintetica (RESIDE-ITS) y su generalizacion a niebla real no esta garantizada; el repo del espejo tiene 0 descargas y 0 likes, por lo que su adopcion en produccion es practicamente nula y conviene validar el checkpoint en el caso de uso concreto.
- El espejo no incluye cuantizaciones ni formatos optimizados para inferencia; el despliegue requiere el codigo oficial de DehazeFormer y PyTorch.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/dehazeformer-t-reside-its
- Dataset RESIDE-ITS (espejo): https://huggingface.co/datasets/dronefreak/RESIDE-ITS
- Paper: https://doi.org/10.1109/TIP.2023.3256763
- Codigo oficial: https://github.com/IDKiro/DehazeFormer
- Espejo DehazeFormer-S: https://huggingface.co/dronefreak/dehazeformer-s-reside-its
- Espejo DehazeFormer-B: https://huggingface.co/dronefreak/dehazeformer-b-reside-its
- Espejo DehazeFormer-M: https://huggingface.co/dronefreak/dehazeformer-m-reside-its
- Espejo DehazeFormer-W: https://huggingface.co/dronefreak/dehazeformer-w-reside-its
- Espejo DehazeFormer-L: https://huggingface.co/dronefreak/dehazeformer-l-reside-its
- Libreria pytorch-msssim: https://github.com/VainF/pytorch-msssim
