# microsoft/moge-3-vitl

## Resumen

MoGe-3-ViTL es un modelo de estimación de profundidad monocular (monocular depth estimation) publicado por Microsoft bajo el identificador `microsoft/moge-3-vitl`. Forma parte de la familia MoGe (Monocular Geometry), cuyo objetivo es recuperar geometría 3D —profundidad, superficie de puntos y campos de desplazamiento— a partir de una única imagen RGB. La variante ViTL indica que utiliza un backbone ViT-Large (típicamente DINOv2, según se desprende de la mención a módulos DINOv2 en la licencia del código fuente).

El repositorio de Hugging Face aloja únicamente los pesos preentrenados (1.5 GB), mientras que el código, la documentación y las instrucciones de uso residen en el repositorio oficial de GitHub `microsoft/MoGe`. Es relevante porque la estimación de profundidad monocular de alta calidad es una pieza clave en pipelines de reconstrucción 3D, robótica, realidad aumentada y generación de contenido, y MoGe ha destacado por producir mapas de profundidad métricamente plausibles y consistentes en escenas complejas.

La licencia de los pesos es CC BY-NC-SA 4.0 (no comercial, con atribución y share-alike), lo que condiciona su uso en producción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ViT-Large, backbone tipo DINOv2) para estimación de profundidad monocular |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | CC BY-NC-SA 4.0 (pesos); código fuente MIT (con módulos DINOv2 bajo Apache 2.0) |
| Formato de pesos | no disponible (repo de 1.5 GB; presumiblemente safetensors o PyTorch, sin confirmar) |

## Arquitectura y entrenamiento

MoGe es un modelo de estimación de profundidad monocular basado en un backbone ViT-Large. La model card menciona explícitamente que el código fuente incluye módulos DINOv2 sujetos a Apache License 2.0, lo que sugiere que el encoder visual se apoya en DINOv2 ViT-Large. El modelo produce mapas de profundidad a partir de una sola imagen RGB; la documentación completa de la arquitectura (cabezales de decodificación, representación de superficie de puntos, etc.) está en el repositorio de GitHub y no se detalla en la model card.

El entrenamiento se realizó sobre una mezcla de datasets públicos: Waymo Open Dataset, Argoverse 2, ARKitScenes, Taskonomy, Structured3D, 3D Ken Burns, Mid-Air, SYNTHIA, ScanNet++ y Synscapes. Varios de estos datasets tienen términos no comerciales o solo de investigación, lo que se traslada a restricciones de uso de los pesos. No se especifica en la información disponible el número de tokens/imágenes de entrenamiento, la composición exacta ni si se emplearon técnicas de refinamiento como RLHF o DPO (poco habituales en modelos de visión).

## Capacidades

- Estimación de profundidad monocular a partir de una única imagen RGB.
- Recuperación de geometría 3D (superficie de puntos y campos de desplazamiento, según la descripción de la familia MoGe).
- Procesamiento de escenas complejas gracias al entrenamiento con datasets diversos (interiores, exteriores, conducción, sintéticos).
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües ni de modo de razonamiento (thinking mode).
- No se documentan capacidades de visión-lenguaje ni de audio.

## Casos de uso

- Reconstrucción 3D a partir de fotos: el modelo genera un mapa de profundidad denso por imagen que, combinado con la cámara intrínseca, permite levantar una nube de puntos o una malla de una escena; es adecuado por su entrenamiento en datasets de geometría diversa.
- Realidad aumentada y efectos de paralaje: insertar objetos virtuales coherentes con la profundidad real de la escena requiere un mapa de profundidad por fotograma; ViT-Large ofrece detalle suficiente para escenas cercanas.
- Robótica y navegación: estimar obstáculos y distancias relativas desde una cámara monocular en robots o vehículos; útil cuando no hay sensor de profundidad dedicado (LiDAR, estéreo).
- Generación de contenido y posproducción: crear mapas de profundidad para aplicar desenfoque de fondo (bokeh), reiluminación o composición multicapa en vídeo e imagen.
- Segmentación asistida por profundidad: usar el mapa de profundidad como señal auxiliar para separar primer plano y fondo en pipelines de segmentación o edición.
- Investigación en visión por computador: servir como baseline o componente de modelos de geometría 3D en experimentos académicos, ámbito compatible con la licencia no comercial.
- Digitalización de interiores: a partir de fotos de habitaciones, obtener profundidad para modelado 3D preliminar en arquitectura o inmobiliaria (uso no comercial con la licencia actual).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo de pesos ocupa 1.5 GB, por lo que la inferencia en precisión completa (fp32) requeriría del orden de 6 GB solo para pesos, y en fp16/bf16 alrededor de 3 GB, más memoria para activaciones.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del backbone ViT-Large, se espera que funcione en GPUs con al menos 8-12 GB de VRAM.
- Cabe en GPU de consumo: probablemente sí en tarjetas tipo RTX 3060/4070 o superiores, aunque no está confirmado en la documentación disponible.
- Opciones de despliegue: no disponible; el uso se realiza a través del repositorio oficial `microsoft/MoGe` (código Python/PyTorch). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoGe-3-ViTL (Microsoft) | Estimación de profundidad monocular (ViT-Large) | no disponible | no aplica | CC BY-NC-SA 4.0 | Hugging Face + GitHub |
| Depth Anything (variantes) | Estimación de profundidad monocular (ViT) | no disponible en esta ficha | no aplica | no disponible | Hugging Face |
| MiDaS / DPT | Estimación de profundidad monocular (Transformer) | no disponible en esta ficha | no aplica | no disponible | Hugging Face / GitHub |
| ZoeDepth | Estimación de profundidad métrica monocular | no disponible en esta ficha | no aplica | no disponible | GitHub |

Nota: los datos de los modelos comparables no se han verificado en la información proporcionada; se listan como alternativas conocidas de la misma categoría (estimación de profundidad monocular) sin cifras confirmadas.

## Limitaciones y advertencias

- Licencia no comercial: los pesos están bajo CC BY-NC-SA 4.0, que prohíbe el uso comercial, exige atribución y obliga a compartir bajo la misma licencia las obras derivadas.
- Restricciones de datasets upstream: el entrenamiento usó Waymo Open Dataset (licencia no comercial), Argoverse 2, ScanNet++ y otros con términos de investigación; el usuario debe revisar y cumplir dichos términos, que prevalecen sobre la licencia de los pesos.
- Riesgo de alucinación geométrica: como todo modelo de profundidad monocular, puede producir profundidades incorrectas en superficies reflectantes, transparentes, texturas repetitivas o escenas fuera de la distribución de entrenamiento.
- Sin información sobre sesgos: no se documentan sesgos conocidos en la model card.
- Sin componente lingüístico: no soporta tareas de texto, por lo que no aplican limitaciones de idioma o contexto conversacional.
- Documentación incompleta en Hugging Face: la model card remite al repositorio de GitHub para detalles de arquitectura, uso y evaluación; los parámetros exactos y formatos de pesos no están confirmados.
- Advertencia de producción: antes de desplegar en un producto, verificar la compatibilidad de la licencia CC BY-NC-SA 4.0 con el modelo de negocio y revisar los términos de los datasets de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/microsoft/moge-3-vitl
- Repositorio oficial de código: https://github.com/microsoft/MoGe
- Licencia del código fuente (MIT): https://github.com/microsoft/MoGe/blob/main/LICENSE
- Licencia de los pesos (CC BY-NC-SA 4.0): https://creativecommons.org/licenses/by-nc-sa/4.0/
- Términos del Waymo Open Dataset: https://waymo.com/open/terms
