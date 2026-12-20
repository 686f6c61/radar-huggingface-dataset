# 21f3000426/dlp-w11-depth-anything-lowlight

## Resumen

`dlp-w11-depth-anything-lowlight` es un conjunto de cuatro modelos de estimacion de profundidad monoculares derivados de Depth Anything V2 (variantes Base y Large), afinados especificamente para escenas con iluminacion baja. El modelo lo publica el usuario `21f3000426` como parte de una competicion (DLP Week 11) y se distribuye en formato safetensors bajo licencia Apache 2.0, con un total de 2,5 GB en el repositorio.

El repositorio agrupa los cuatro checkpoints en subcarpetas (`base392`, `large392`, `base518`, `base448`) junto con la receta de mezcla (blend) utilizada en la entrega final. La prediccion es profundidad relativa: el pipeline procesa la imagen de entrada, aplica un preprocesado de aclarado para imagenes oscuras (normalizacion por el percentil 0,99) y devuelve un mapa de profundidad que debe normalizarse por imagen.

Es relevante porque propone una solucion concreta (fine-tuning ligero, aumentacion por flip horizontal y ensamblado ponderado con TTA) para un problema practico: la degradacion de los modelos de profundidad preentrenados cuando la escena tiene poca luz. El ensamblado reduce el RMSE de validacion de 12,10–12,26 (modelos individuales) a 11,75.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Depth Anything V2 (encoder ViT + decoder de profundidad DPT), variantes Base y Large |
| Parametros totales | no disponible (no se indica el recuento exacto por subcarpeta) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 392, 448 y 518 px segun subcarpeta) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp16/fp32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los cuatro checkpoints parten de Depth Anything V2 en sus variantes Base y Large, un modelo de estimacion de profundidad monocular con backbone ViT y cabeza de decodificacion tipo DPT. El entrenamiento se realizo sobre las 6.686 imagenes del conjunto de entrenamiento de DLP Week 11 (con split de validacion reservado), usando AdamW, scheduler de learning rate coseno, precision fp16 y aumentacion por flip horizontal, en 2 GPU T4.

La funcion de perdida combina cuatro terminos: MSE sobre la prediccion normalizada min-max, MSE sobre la prediccion cruda, L1 y una perdida de bordes basada en gradientes. Los objetivos se procesaron del mismo modo que el script de evaluacion de la competicion (redimensionado a 128x128 y normalizacion min-max por imagen a 0-255). En inferencia se aplica TTA por flip horizontal y, para el blend final, se normaliza cada salida por imagen, se promedian con pesos (0,3 / 0,3 / 0,2 / 0,2) y se vuelve a normalizar.

## Capacidades

- Estimacion de profundidad relativa monocular a partir de una imagen RGB.
- Preprocesado integrado de aclarado para escenas con poca luz: division por el percentil 0,99 de la imagen, con un minimo de 1/255 para evitar division por cero.
- Soporte de multiples resoluciones de entrada (392, 448 y 518 px) segun el checkpoint elegido.
- Salida de profundidad relativa que requiere normalizacion min-max por imagen.
- Ensamblado (blend) ponderado de los cuatro modelos con TTA por flip horizontal.
- No dispone de tool calling, generacion de texto, agentes, capacidades multilingues ni modos de razonamiento (es un modelo puramente de vision).

## Casos de uso

- Vision nocturna y vigilancia: el modelo estima profundidad en imagenes captadas con poca luz, donde los modelos Depth Anything V2 sin ajustar pierden precision; el preprocesado de aclarado por percentil permite alimentar el modelo sin reentrenar el pipeline completo.
- Robotica y navegacion en interiores con iluminacion deficiente: la profundidad relativa a 448 o 518 px sirve para evitar obstaculos en pasillos o almacenes con luz tenue, y el ensamblado de cuatro checkpoints reduce el ruido en las predicciones.
- Automocion y ADAS en condiciones de baja luminosidad: la estimacion de profundidad monocular complementa sensores LiDAR o estereo cuando la luz ambiente cae, con la ventaja de requerir solo una camara RGB.
- Reconstruccion 3D y realidad aumentada: los mapas de profundidad normalizados por imagen se usan como entrada para generar mallas o nubes de puntos en escenas nocturnas o con iluminacion artificial irregular.
- Procesado de imagen y video en postproduccion: extraer mapas de profundidad de material grabado con poca luz para aplicar desenfoque de fondo, efectos de parallax o rotoscopia asistida.
- Investigacion en vision por computador: el repositorio sirve como referencia reproducible de fine-tuning de Depth Anything V2 con una perdida compuesta (MSE normalizada + MSE cruda + L1 + bordes) y evaluacion con TTA y blend.

## Benchmarks y rendimiento

| Modelo / subcarpeta | Modelo base | Resolucion de entrada | Val RMSE | Peso en el blend |
|---|---|---|---|---|
| `base392` | Depth-Anything-V2-Base | 392 | 12,14 | 0,3 |
| `large392` | Depth-Anything-V2-Large | 392 | 12,26 | 0,3 |
| `base518` | Depth-Anything-V2-Base | 518 | 12,13 | 0,2 |
| `base448` | Depth-Anything-V2-Base | 448 | 12,10 | 0,2 |
| Blend | — | — | 11,75 | — |

El RMSE se mide tras el procesado de la competicion: redimensionado a 128x128 y normalizacion min-max por imagen a 0-255. No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros modelos de profundidad) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 2,5 GB en total para los cuatro checkpoints, por lo que cada variante Base o Large en fp16 cabe holgadamente en GPU consumer de 8–12 GB.
- GPU recomendadas: el autor entreno en 2x T4 (16 GB cada una); para inferencia son suficientes RTX 3060/4060 de 8 GB o superiores. Las variantes Large requieren algo mas de memoria que las Base.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas para una sola variante; el blend completo (cuatro modelos cargados a la vez) necesita aproximadamente 4 veces la memoria de un checkpoint.
- Opciones de despliegue: libreria `depth-anything-v2` y `transformers` (`AutoModelForDepthEstimation`), con carga por subcarpeta (`subfolder="base448"`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dlp-w11-depth-anything-lowlight` | no disponible (Base/Large V2) | 392 / 448 / 518 px | Val RMSE 11,75 (blend) | Apache 2.0 | Hugging Face |
| Depth Anything V2 (original) | no disponible | 518 px (estandar) | no disponible en esta ficha | Apache 2.0 (segun el modelo base) | Hugging Face |
| Depth Anything V1 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| MiDaS / DPT | no disponible | no disponible | no disponible | MIT / Apache 2.0 (segun variante) | Hugging Face |

La comparativa se limita a la categoria (estimacion de profundidad monocular); no se dispone de cifras de benchmarks de los modelos alternativos en la informacion proporcionada para establecer una comparacion numerica.

## Limitaciones y advertencias

- Modelo de investigacion y competicion: el autor lo publica como entrega de DLP Week 11, sin garantias de robustez en produccion ni validacion fuera del conjunto de la competicion.
- Prediccion de profundidad relativa: la salida no tiene escala metrica; requiere normalizacion min-max por imagen y no sirve directamente para medir distancias absolutas.
- Dependencia del preprocesado: el aclarado por percentil 0,99 y la normalizacion con medias/desviaciones de ImageNet son parte del pipeline; omitirlos degrada el resultado.
- Riesgo de alucinacion en profundidad: en escenas muy oscuras o con texturas repetidas, el modelo puede generar mapas de profundidad plausibles pero incorrectos, especialmente en objetos poco texturizados.
- Sesgos: no se documentan sesgos especificos, pero al estar afinado sobre un dataset de competicion concreto (6.686 imagenes), su generalizacion a dominios distintos (interiores, exteriores, camaras especificas) es incierta.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Depth Anything V2 y de los datos de entrenamiento de la competicion.
- Idiomas: no aplica; no es un modelo de lenguaje.
- Caveat de despliegue: el blend requiere cargar cuatro checkpoints y ejecutar TTA por flip horizontal, lo que multiplica el coste de inferencia respecto a un solo modelo.

## Enlaces

- Hugging Face: https://huggingface.co/21f3000426/dlp-w11-depth-anything-lowlight
- Modelo base Depth Anything V2: no se proporciona enlace en la informacion disponible
- Paper de Depth Anything V2: no se proporciona enlace en la informacion disponible
- Repositorio o demo de la competicion DLP Week 11: no se proporciona enlace en la informacion disponible
