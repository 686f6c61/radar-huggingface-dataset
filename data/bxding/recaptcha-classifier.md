# bxding/recaptcha-classifier

## Resumen

RC1 (recaptcha-classifier) es un par de modelos de visión por computador desarrollados por bxding para resolver rejillas de imágenes de reCAPTCHA v2. El primero, `grid9.onnx`, clasifica por separado cada una de las nueve celdas de una rejilla 3×3 usando un backbone MobileNetV4; el segundo, `grid16.onnx`, procesa la rejilla 4×4 completa en una sola pasada con un backbone ConvNeXt Tiny preentrenado con DINOv3. Ambos se distribuyen en formato ONNX y están pensados para ejecutarse localmente sobre CPU con ONNX Runtime, sin necesidad de GPU.

El modelo resuelve un problema muy concreto: dada una imagen de desafío y una etiqueta objetivo (autobús, coche, semáforo, etc.), devuelve una probabilidad por celda y selecciona aquellas que superan un umbral calibrado (0,475 para 3×3 y 0,45 para 4×4). Está entrenado sobre el dataset `bxding/recaptcha-67k` y su relevancia actual radica en que ofrece inferencia ligera y rápida en hardware muy modesto: aproximadamente 9 rejillas 3×3 por segundo en un VPS de 2 dólares con dos hilos de CPU.

Se trata de un modelo pequeño de clasificación de imágenes, no de un modelo de lenguaje: no genera texto ni razona de forma general. Su tamaño de repositorio es de 0,1 GB y su licencia es mixta, con MIT para el modelo 3×3 y la licencia DINOv3 para el modelo 4×4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN: MobileNetV4 (`mobilenetv4_conv_medium.e250_r384_in12k_ft_in1k`) para `grid9.onnx`; ConvNeXt Tiny (`convnext_tiny.dinov3_lvd1689m`) para `grid16.onnx` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 224×224 por celda en 3×3 y 448×448 para la rejilla completa en 4×4) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto; las etiquetas de destino están en inglés: bicycle, bus, car, etc.) |
| Licencia | MIT para `grid9.onnx`; DINOv3 License para `grid16.onnx` (conjunto denominado mit-apache-2.0-dinov3) |
| Formato de pesos | ONNX (`weights/grid9.onnx`, `weights/grid16.onnx`) y `config.json` |

## Arquitectura y entrenamiento

`grid9.onnx` emplea MobileNetV4 en su variante conv medium, preentrenada en ImageNet-12k y afinada en ImageNet-1k, y recibe las nueve celdas de una rejilla 3×3 redimensionadas individualmente a 224×224. `grid16.onnx` utiliza ConvNeXt Tiny con pesos DINOv3 y procesa la rejilla 4×4 completa redimensionada a 448×448, lo que le permite aprovechar contexto espacial global entre celdas. Ambos modelos devuelven una probabilidad por celda y aplican un umbral almacenado en el propio archivo del modelo.

El entrenamiento se realizó sobre el dataset `bxding/recaptcha-67k`, conservando sus splits originales y excluyendo el split `excluded`. Las etiquetas de entrenamiento y de test son generadas por modelos: Qwen para las rejillas 3×3 y SAM 3 para las 4×4. El proceso de entrenamiento está documentado con scripts (`train.py prepare`, `train.py train`, `train.py export`) basados en `uv`, con soporte de GPU y AMP en CUDA. No se documenta el número de tokens ni de imágenes de entrenamiento, ni el uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Clasificación de celdas en rejillas de reCAPTCHA v2 de 3×3 y 4×4.
- Predicción de una probabilidad independiente por celda y selección automática mediante umbral calibrado.
- Detección de objetivos como bicicleta, autobús, coche, paso de peatones, boca de incendios, motocicleta, parquímetro, escaleras, semáforo, chimenea, taxi y tractor, según el modelo.
- Inferencia local en CPU con ONNX Runtime, sin dependencia de servicios en la nube.
- Ejecución con control del número de hilos de CPU mediante el parámetro `--threads`.
- Salida en JSON con probabilidades por celda y lista `selected_cells`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general, audio ni generación de texto.

## Casos de uso

- Automatización de pruebas de integración: simular la resolución de desafíos reCAPTCHA en entornos de test controlados para validar flujos de registro o login sin intervención manual.
- Investigación en seguridad y accesibilidad: estudiar la robustez de los desafíos de imagen de reCAPTCHA v2 y analizar qué categorías resultan más difíciles de clasificar (el propio autor reporta peor exactitud en escaleras, semáforos y motocicletas).
- Evaluación de modelos de visión: usar RC1 como referencia ligera para comparar backbones (MobileNetV4 frente a ConvNeXt Tiny con DINOv3) en una tarea de clasificación multietiqueta por celdas.
- Despliegue en hardware de bajo coste: ejecutar la inferencia en un VPS de 2 dólares o en una Raspberry Pi con ONNX Runtime, gracias a su reducido tamaño y a su rendimiento de unas 9 rejillas 3×3 por segundo con dos hilos.
- Generación de datasets sintéticos etiquetados: emplear las predicciones del modelo como etiquetador automático preliminar para ampliar corpus de imágenes de rejillas, con revisión posterior.
- Docencia y demostraciones de visión por computador: ilustrar pipelines completos de preprocesado, inferencia ONNX, calibración de umbrales y evaluación por celda en un caso realista y de pequeño tamaño.

## Benchmarks y rendimiento

Exactitud de los modelos ONNX publicados sobre el dataset `recaptcha-67k`. "Exact" significa que todas las predicciones de celdas coinciden con la etiqueta de referencia.

| Modelo | Split | Rejillas | Exact | Precisión por celda | Recuperación por celda | F1 por celda |
|---|---|---:|---:|---:|---:|---:|
| `grid9.onnx` | `review` | 300 | 81,0% | 0,978 | 0,948 | 0,963 |
| `grid9.onnx` | `test` (600 aleatorias) | 600 | 82,5% | 0,976 | 0,958 | 0,967 |
| `grid16.onnx` | `review` | 282 | 63,5% | 0,915 | 0,939 | 0,927 |
| `grid16.onnx` | `test` (600 aleatorias) | 600 | 65,7% | 0,944 | 0,948 | 0,946 |

Rendimiento aproximado en CPU una vez cargado el modelo, incluyendo carga y preprocesado de imagen:

| Máquina | Hilos de CPU | Rejillas 3×3/s | Rejillas 4×4/s |
|---|---:|---:|---:|
| Apple M2 Pro | 4 | ~10 | ~7 |
| VPS de 2 dólares | 2 | ~9 | ~4 |

Estas cifras miden la concordancia con etiquetas generadas por modelos, no la tasa de superación de desafíos reales. Las etiquetas de `test` provienen de los mismos etiquetadores usados en entrenamiento (Qwen para 3×3 y SAM 3 para 4×4), y las de `review` fueron revisadas por Claude Opus 5.5, no por humanos. Las etiquetas automáticas originales coincidieron con la revisión de Claude en el 81,3% de las rejillas 3×3 y en el 70,6% de las 4×4.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU mediante ONNX Runtime.
- GPU recomendadas: no son necesarias. Para entrenamiento se recomienda una GPU con CUDA (el autor menciona `--amp` para reducir memoria), pero no se especifican modelos concretos.
- Cabe en cualquier GPU de consumo e incluso en CPU: el repositorio completo ocupa 0,1 GB.
- Opciones de despliegue: ONNX Runtime con Python 3.11 o superior, junto con `numpy` y `pillow`. El script `predict_onnx.py` gestiona la inferencia y el parámetro `--threads` limita los hilos de CPU.
- Latencia y throughput: aproximadamente 9 rejillas 3×3 por segundo y 4 rejillas 4×4 por segundo en un VPS de 2 dólares con dos hilos; unas 10 y 7 rejillas por segundo respectivamente en un Apple M2 Pro con cuatro hilos.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia interna, los dos modelos del propio repositorio pueden compararse entre sí:

| Modelo | Backbone | Entrada | Exact (test) | Licencia |
|---|---|---|---|---|
| `grid9.onnx` | MobileNetV4 conv medium | 9 celdas de 224×224 | 82,5% | MIT |
| `grid16.onnx` | ConvNeXt Tiny (DINOv3) | Rejilla completa de 448×448 | 65,7% | DINOv3 License |

No se han publicado comparaciones con otros clasificadores de reCAPTCHA en la información disponible.

## Limitaciones y advertencias

- Las métricas miden concordancia con etiquetas generadas por modelos, no la tasa real de superación de desafíos en producción.
- El modelo 4×4 tiene una exactitud notablemente inferior (63,5% en `review` y 65,7% en `test`) y el autor reconoce que va por detrás de las etiquetas SAM 3 con las que se entrenó.
- Varias categorías son muy raras en el dataset: en 3×3 hay 14 rejillas de motocicleta, 7 de semáforo, 2 de parquímetro y 1 de escaleras; en 4×4 hay 7 de parquímetro, 13 de chimenea y 108 de taxi. El rendimiento en estas clases es poco fiable.
- Entre los objetivos 4×4 con al menos 10 rejillas revisadas, la concordancia exacta más baja se da en escaleras (10/18), semáforos (29/48) y motocicletas (52/86).
- El modelo solo reconoce el conjunto cerrado de etiquetas documentado; no generaliza a categorías nuevas como puentes, que figuran en la hoja de ruta.
- Licencia mixta: `grid9.onnx` es MIT, pero `grid16.onnx` se distribuye bajo la DINOv3 License, con posibles restricciones adicionales para uso comercial. Es necesario revisar `NOTICE.md` y `LICENSE-DINOv3.md`.
- El autor declara que RC1 se creó con fines educativos y de investigación, no está afiliado a Google ni a reCAPTCHA, y el usuario es responsable de cumplir la legislación aplicable.
- No se documentan sesgos específicos ni riesgos de alucinación en el sentido habitual de los modelos generativos, pero sí existe riesgo de falsos positivos y negativos en la selección de celdas por umbral.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bxding/recaptcha-classifier
- Dataset: https://huggingface.co/datasets/bxding/recaptcha-67k
- Aviso de licencia: https://huggingface.co/bxding/RC1/blob/main/NOTICE.md
- Backbone MobileNetV4: https://huggingface.co/timm/mobilenetv4_conv_medium.e250_r384_in12k_ft_in1k
- Backbone ConvNeXt Tiny DINOv3: https://huggingface.co/timm/convnext_tiny.dinov3_lvd1689m
