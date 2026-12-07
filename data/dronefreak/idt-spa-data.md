# dronefreak/idt-spa-data

## Resumen

IDT (Image De-raining Transformer) es un modelo de restauracion de imagen especializado en la eliminacion de lluvia (single image deraining). Lo desarrollan los autores del paper "Image De-raining Transformer" publicado en IEEE TPAMI en 2022, y este repositorio concreto es un espejo no oficial creado por el usuario dronefreak que redistribuye los pesos originales sin modificarlos, anadiendo un `model.safetensors` limpio, un `config.json` y una evaluacion independiente. El modelo resuelve el problema de recuperar una imagen limpia a partir de una imagen con lluvia real, un caso de uso relevante en vision por computador para vigilancia, conduccion autonoma y fotografia computacional.

Arquitectura transformer en forma de U (U-shaped Transformer) con 16,42 millones de parametros, pensada para funcionar sin preentrenamiento. Combina en cada etapa un transformer de ventana que modela estructura local en ventanas de 8x8 con un transformer espacial que atiende sobre todo el mapa de caracteristicas para capturar patrones de lluvia de largo alcance. Trabaja sobre entradas fijas de 128x128, por lo que las imagenes mayores se procesan por teselas solapadas.

Este checkpoint esta entrenado sobre el conjunto SPA-Data (lluvia real, con imagenes limpias estimadas a partir de videos de lluvia) y alcanza 47,34 dB de PSNR y 0,9930 de SSIM en el conjunto de test de SPA-Data, cifras que coinciden con las publicadas por los autores. Es relevante ahora porque ofrece un espejo verificado y facil de cargar de unos pesos que de otro modo solo estarian disponibles como checkpoint PyTorch con prefijo `module.`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDT (Image De-raining Transformer), transformer en U con atencion de ventana y atencion espacial |
| Parametros totales | 16.416.463 (16,42 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de 128x128 pixeles; imagenes mayores por teselado) |
| Tipos de cuantizacion | no disponible (pesos en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de imagen, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`net_spa.pth`) |

## Arquitectura y entrenamiento

IDT es un transformer en forma de U para deraining de imagen unica que no requiere preentrenamiento. Cada etapa del encoder y del decoder empareja un transformer basado en ventanas, que modela la estructura local dentro de ventanas de 8x8, con un transformer espacial que atiende sobre todo el mapa de caracteristicas para capturar patrones de lluvia de largo alcance. La autoatencion se hace consciente de la posicion mediante multi-head self-attention con posicion relativa mejorada, que modela las relaciones posicionales en un espacio de representacion separado. La configuracion concreta usa `embed_dim=32`, profundidades `[3, 3, 2, 2, 1, 1, 2, 2, 3]`, cabezas `[1, 2, 4, 8, 16, 16, 8, 4, 2]`, `win_size=8` y `mlp_ratio=4.0`.

El entrenamiento se realizo sobre el conjunto de entrenamiento de SPA-Data, que contiene lluvia real con imagenes limpias estimadas a partir de videos de lluvia. La red trabaja sobre entradas fijas de 128x128, de modo que las imagenes de mayor tamano se procesan como teselas solapadas de 128x128 con 20 pixeles de solape y se fusionan con pesos que favorecen el centro de cada tesela. No se documentan en la informacion disponible detalles sobre numero de tokens de entrenamiento, composicion exacta del dataset ni uso de RLHF o DPO (no aplicables a una tarea de regresion de imagen).

## Capacidades

- Eliminacion de lluvia en imagenes individuales (single image deraining) sobre lluvia real.
- Restauracion de imagen de extremo a extremo en formato RGB, con salida de la misma resolucion que la entrada tras el teselado.
- Procesamiento de imagenes de cualquier tamano mayor o igual a 128 px mediante teselado con solape y fusion ponderada por centro.
- Inferencia sin preentrenamiento: los pesos se cargan directamente y el modelo funciona en modo evaluacion.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingues (no procesa texto).
- Sin modo thinking, vision general, audio ni otras capacidades especiales.

## Casos de uso

- Vigilancia con camaras exteriores: aplicar el modelo a fotogramas capturados bajo lluvia para mejorar la visibilidad antes de un pipeline de deteccion de objetos o seguimiento, ya que elimina patrones de lluvia real sobre los que fue entrenado.
- Conduccion autonoma y ADAS: preprocesar imagenes de camaras de vehiculo en condiciones de lluvia para reducir falsos negativos en la percepcion, aprovechando que el modelo trabaja con lluvia real de SPA-Data.
- Fotografia computacional: limpiar fotografias tomadas bajo lluvia en aplicaciones de edicion o revelado movil, procesando la imagen por teselas de 128x128 con solape de 20 px.
- Preprocesado en pipelines de vision industrial: restaurar imagenes de camaras de inspeccion instaladas en entornos exteriores donde la lluvia degrada la calidad de la imagen.
- Datos de entrenamiento sinteticos: usar el modelo para generar pares lluvia/imagen limpia y aumentar datasets de otras tareas de vision, dado su PSNR de 47,34 dB en SPA-Data.
- Investigacion en restauracion de imagen: servir como baseline reproducible para comparar nuevos metodos de deraining, ya que el espejo incluye evaluacion independiente y pesos bit-exactos.
- Analisis forense o de video: mejorar fotogramas individuales extraidos de grabaciones con lluvia antes de un analisis manual o automatico.

## Benchmarks y rendimiento

Resultados en el conjunto de test de SPA-Data (1.000 pares reales lluvia/limpio), medidos con el procedimiento oficial (`test_full_size.py`: teselas de 128x128 con 20 px de solape, fusion ponderada por centro, clamp, salida de 8 bits) y evaluados con `evaluaterain.m` reimplementado en Python (PSNR y SSIM sobre el canal Y de `rgb2ycbcr` de MATLAB, SSIM con ventana gaussiana 11x11 y sigma 1.5):

| Metrica | Reportado en el README oficial | Medido para este espejo |
|---|---|---|
| PSNR (dB) | 47,34 | 47,34 |
| SSIM | 0,9929 | 0,9930 |

Comparativa entre los distintos espejos de IDT publicados por el mismo autor, con el mismo procedimiento de evaluacion:

| Repositorio | Entrenado en | Test | Medido | Reportado |
|---|---|---|---|---|
| idt-ddn-data | DDN-Data | DDN-Data test | 33,81 / 0,9417 | 33,80 / 0,9407 |
| idt-spa-data (este) | SPA-Data | SPA-Data test | 47,34 / 0,9930 | 47,34 / 0,9929 |
| idt-raindrop | RainDrop | RainDrop test_a | 31,58 / 0,9358 | no disponible en la informacion |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no son aplicables a un modelo de restauracion de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, en torno a 1-2 GB en FP32 dado el tamano de 16,42 M de parametros y la entrada fija de 128x128; el consumo depende sobre todo del numero de teselas procesadas y del tamano de la imagen de entrada.
- GPU recomendadas: cualquier GPU moderna es suficiente; A100, H100, RTX 4090, RTX 3090 o incluso GPUs de gama media como RTX 3060 funcionan sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo con al menos 2 GB de VRAM, e incluso en CPU para imagenes pequenas.
- Opciones de despliegue: el modelo requiere el codigo oficial del repositorio `jiexiaou/IDT` (que incluye las piezas de `timm` y `einops` necesarias); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo. La carga se hace con `safetensors.torch.load_file` o `torch.load`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros modelos de deraining comparables (parametros, contexto, rendimiento, licencia y disponibilidad). La unica comparativa disponible es entre los distintos checkpoints de IDT entrenados sobre distintos datasets (DDN-Data, SPA-Data y RainDrop), recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en deraining: no realiza otras tareas de restauracion ni procesa texto.
- Entrada fija de 128x128: las imagenes deben procesarse por teselado, lo que puede introducir artefactos en las uniones si no se respeta el solape de 20 px y la fusion ponderada por centro.
- Tamano minimo de imagen de 128 px; imagenes menores no son compatibles con el procedimiento oficial.
- Entrenado sobre SPA-Data (lluvia real): su rendimiento puede degradarse en otros tipos de lluvia, gotas sobre lente o condiciones no representadas en el dataset.
- Riesgo de alucinacion: como todo modelo generativo de imagen, puede reconstruir detalles inexistentes o suavizar texturas en zonas donde la lluvia oculta informacion.
- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado con un dataset concreto, puede presentar sesgos hacia las condiciones de captura de SPA-Data.
- Licencia MIT: permite uso comercial, pero conviene verificar la procedencia de los pesos originales y citar el paper y el repositorio oficial.
- Es un espejo no oficial: aunque los pesos son bit-exactos y la evaluacion coincide con la publicada, la responsabilidad del mantenimiento recae en el autor del espejo, no en los autores originales.
- No se documentan variantes cuantizadas ni soporte para despliegue en frameworks de servido de alta concurrencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dronefreak/idt-spa-data
- Dataset SPA-Data (espejo): https://huggingface.co/datasets/dronefreak/SPA-Data
- Paper (IEEE TPAMI 2022): https://ieeexplore.ieee.org/document/9798773
- Codigo oficial: https://github.com/jiexiaou/IDT
- Espejo idt-ddn-data: https://huggingface.co/dronefreak/idt-ddn-data
- Espejo idt-raindrop: https://huggingface.co/dronefreak/idt-raindrop
