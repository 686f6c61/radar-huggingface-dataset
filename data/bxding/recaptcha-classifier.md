# bxding/recaptcha-classifier

## Resumen

RC1 (recaptcha-classifier) es un par de clasificadores de imagen ligeros disenados para resolver rejillas de imagenes de reCAPTCHA v2, identificando que celdas coinciden con una etiqueta objetivo (autobus, coche, semaforo, etc.). Lo desarrolla bxding y se publica bajo el identificador `bxding/recaptcha-classifier`. No es un modelo de lenguaje: es vision por computador pura, empaquetada en ONNX y pensada para ejecutarse localmente en CPU sin dependencias de GPU ni servicios externos.

El repositorio contiene dos modelos. `grid9.onnx` usa un backbone MobileNetV4 y clasifica por separado cada una de las nueve celdas de una rejilla 3x3 redimensionadas a 224x224. `grid16.onnx` usa un backbone ConvNeXt Tiny preentrenado con DINOv3 y procesa la rejilla 4x4 completa de una vez, redimensionada a 448x448. Ambos devuelven una probabilidad por celda y aplican un umbral calibrado (0,475 para grid9 y 0,45 para grid16) para seleccionar las celdas coincidentes.

La relevancia es acotada pero concreta: demuestra que una tarea de vision clasica puede resolverse con modelos de pocos millones de parametros en hardware de gama muy baja (un VPS de 2 dolares procesa unas 9 rejillas 3x3 por segundo con dos hilos de CPU). El proyecto es de caracter educativo e investigador y no esta afiliado a Google ni a reCAPTCHA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN: MobileNetV4 (grid9) y ConvNeXt Tiny con DINOv3 (grid16) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto; las etiquetas de clase estan en ingles) |
| Licencia | multiple: codigo y documentacion MIT; `grid9.onnx` MIT + Apache-2.0 (backbone MobileNetV4); `grid16.onnx` DINOv3 License |
| Formato de pesos | ONNX (`.onnx`) |

## Arquitectura y entrenamiento

`grid9.onnx` parte de `timm/mobilenetv4_conv_medium.e250_r384_in12k_ft_in1k`, una CNN MobileNetV4 preentrenada en ImageNet-12k y afinada en ImageNet-1k a 384 px. El modelo recibe las nueve celdas de una rejilla 3x3 como entradas independientes de 224x224 y clasifica cada una contra el conjunto de objetivos soportados. `grid16.onnx` parte de `timm/convnext_tiny.dinov3_lvd1689m`, un ConvNeXt Tiny con pesos inicializados mediante DINOv3 (autosupervisado sobre LVD-1689M), y procesa la rejilla 4x4 completa como una sola imagen de 448x448, lo que le permite usar contexto espacial entre celdas.

El entrenamiento se realizo sobre el dataset `bxding/recaptcha-67k`, con un pipeline reproducible en `train.py` (uv, PyTorch, exportacion a ONNX). El autor no documenta el numero de tokens ni el volumen exacto de ejemplos de entrenamiento, pero si advierte que las etiquetas son generadas por modelos (Qwen para 3x3 y SAM 3 para 4x4) y revisadas parcialmente por Claude Opus 5.5, no por humanos. No se menciona RLHF ni DPO, logicamente, al no ser un modelo generativo. La innovacion destacable es la separacion en dos estrategias (por celda vs. rejilla completa) y el empaquetado ONNX con umbral calibrado embebido en el archivo.

## Capacidades

- Clasificacion de imagenes por celda en rejillas reCAPTCHA v2 de 3x3 y 4x4.
- Deteccion de objetivos concretos: bicicleta, autobus, coche, paso de cebra, boca de incendios, motocicleta, parquimetro, escaleras y semaforo (3x3); ademas chimenea, taxi y tractor (4x4).
- Salida de probabilidad por celda y lista de celdas seleccionadas segun umbral.
- Inferencia local en CPU con ONNX Runtime, sin GPU ni red.
- Control del numero de hilos de CPU mediante `--threads`.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni modo thinking: es exclusivamente vision y clasificacion.

## Casos de uso

- Automatizacion de pruebas de integracion: verificar que un formulario web con reCAPTCHA v2 responde correctamente en entornos de staging controlados, usando `grid9.onnx` para rejillas 3x3 con un throughput de ~9 rejillas/s en un VPS de 2 dolares.
- Investigacion sobre robustez de CAPTCHA: analizar que categorias son mas dificiles de clasificar (el autor reporta peor exactitud en escaleras, semaforos y motocicletas del modelo 4x4) para estudiar el diseno de desafios.
- Generacion de datasets etiquetados: usar las predicciones como preetiquetado de grandes volumenes de capturas de rejilla, con revision posterior, dado el F1 de celda de 0,963 (3x3) y 0,946 (4x4) en el split de test.
- Despliegue en dispositivos de bajos recursos: el modelo ONNX cabe en 0,1 GB de repositorio y corre en Raspberry Pi o VPS minimos con ONNX Runtime, util para prototipos de vision embebida.
- Benchmark de backbones: comparar MobileNetV4 frente a ConvNeXt Tiny+DINOv3 en una tarea de clasificacion multietiqueta por celda, como referencia para elegir backbone en proyectos propios.
- Educacion en vision por computador: ejemplo completo y reproducible de fine-tuning con timm, exportacion a ONNX y evaluacion con metricas de precision/recall/F1 por celda.

## Benchmarks y rendimiento

Exactitud de los modelos ONNX publicados sobre el dataset `recaptcha-67k` (la metrica "exact" exige que todas las celdas coincidan con la etiqueta de referencia):

| Modelo | Split | Rejillas | Exact | Precision celda | Recall celda | F1 celda |
|---|---|---:|---:|---:|---:|---:|
| `grid9.onnx` | review | 300 | 81,0% | 0,978 | 0,948 | 0,963 |
| `grid9.onnx` | test (600 aleatorias) | 600 | 82,5% | 0,976 | 0,958 | 0,967 |
| `grid16.onnx` | review | 282 | 63,5% | 0,915 | 0,939 | 0,927 |
| `grid16.onnx` | test (600 aleatorias) | 600 | 65,7% | 0,944 | 0,948 | 0,946 |

Throughput en CPU (incluye carga y preprocesado de imagen):

| Maquina | Hilos CPU | Rejillas 3x3/s | Rejillas 4x4/s |
|---|---:|---:|---:|
| Apple M2 Pro | 4 | ~10 | ~7 |
| VPS de 2 dolares | 2 | ~9 | ~4 |

Advertencia del autor: estas cifras miden concordancia con etiquetas generadas por modelos, no tasas de exito en desafios reales. Las etiquetas de `test` provienen de los mismos etiquetadores usados en entrenamiento (Qwen para 3x3, SAM 3 para 4x4); las de `review` fueron revisadas por Claude Opus 5.5. La coincidencia entre etiqueta automatica y revision fue del 81,3% en 3x3 y del 70,6% en 4x4.

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia en CPU con ONNX Runtime.
- GPU recomendadas: no aplica para inferencia. Para reentrenamiento, el autor indica que se usa GPU si esta disponible y `--amp` en CUDA para reducir memoria, sin especificar modelo concreto.
- Cabe en cualquier CPU consumer: probado en Apple M2 Pro y en un VPS de 2 dolares con 2 hilos.
- Despliegue: ONNX Runtime (Python 3.11+), con `onnxruntime`, `numpy` y `pillow`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: ~9 rejillas 3x3/s y ~4 rejillas 4x4/s en VPS de 2 dolares con 2 hilos; ~10 y ~7 respectivamente en M2 Pro con 4 hilos.
- Almacenamiento: repositorio de 0,1 GB.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables publicados en la busqueda realizada. La comparativa interna entre los dos modelos del propio repositorio es la siguiente:

| Modelo | Backbone | Entrada | Exact (test) | F1 celda (test) | Licencia |
|---|---|---|---:|---:|---|
| `grid9.onnx` | MobileNetV4 | 9 celdas de 224x224 | 82,5% | 0,967 | MIT + Apache-2.0 |
| `grid16.onnx` | ConvNeXt Tiny + DINOv3 | rejilla 448x448 | 65,7% | 0,946 | DINOv3 License |

## Limitaciones y advertencias

- Las metricas se calculan contra etiquetas generadas por modelos (Qwen, SAM 3) y revisadas por otro modelo (Claude Opus 5.5), no por humanos; la concordancia entre etiqueta automatica y revision es solo del 81,3% (3x3) y 70,6% (4x4), lo que limita la fiabilidad de las cifras.
- El modelo 4x4 rinde claramente peor en exactitud (63,5-65,7%) y el propio autor lo reconoce en su roadmap.
- Clases raras con muy pocos ejemplos: en 3x3 hay 14 rejillas de motocicleta, 7 de semaforo, 2 de parquimetro y 1 de escaleras; en 4x4, 7 de parquimetro, 13 de chimenea y 108 de taxi. El rendimiento en estas clases es poco fiable.
- Exactitud mas baja en escaleras (10/18), semaforos (29/48) y motocicletas (52/86) del modelo 4x4 segun la revision.
- No soporta puentes (bridge) todavia; esta en el roadmap.
- Licencia mixta: `grid16.onnx` esta bajo DINOv3 License, que no es MIT; hay que revisar `NOTICE.md` antes de uso comercial. El codigo y `grid9.onnx` son MIT (este ultimo con Apache-2.0 del backbone).
- El autor declara uso educativo e investigador y advierte que no esta afiliado a Google ni a reCAPTCHA; el uso contra servicios reales puede violar sus terminos de servicio y la legislacion aplicable.
- Riesgo de alucinacion en sentido estricto no aplica (no genera texto), pero si hay riesgo de falsos positivos y negativos por celda, con umbrales fijados empiricamente que pueden no generalizar a dominios visuales distintos.
- No hay soporte multilingue ni de texto: las etiquetas de objetivo estan en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bxding/recaptcha-classifier
- Dataset: https://huggingface.co/datasets/bxding/recaptcha-67k
- Aviso de licencias (NOTICE.md): https://huggingface.co/bxding/RC1/blob/main/NOTICE.md
- Backbone MobileNetV4: https://huggingface.co/timm/mobilenetv4_conv_medium.e250_r384_in12k_ft_in1k
- Backbone ConvNeXt Tiny DINOv3: https://huggingface.co/timm/convnext_tiny.dinov3_lvd1689m
- Licencia DINOv3 (referenciada en el repo): LICENSE-DINOv3.md
- Licencia Apache-2.0 (referenciada en el repo): LICENSE-APACHE-2.0.txt
