# CaptchaKraken/CaptchaKrakenV2-CNN-lite

## Resumen

CaptchaKrakenV2-CNN-lite es un detector de elementos de captcha basado en Mask R-CNN con backbone MobileNetV3-Large y FPN, distribuido como modelo ONNX listo para inferencia en CPU. Lo desarrolla el proyecto CaptchaKraken y forma parte de la familia V2 de detectores de elementos, cuya funcion es localizar y marcar los componentes interactivos de un tablero de captcha (rejillas, celdas, elementos arrastrables, deslizadores, campos de texto, botones, casillas, etc.) para que los modelos puntero de la misma familia interpreten esas marcas y resuelvan el desafio.

Se trata de la variante ligera de la familia: frente al detector estandar (`detector.onnx`, basado en ResNet-18), esta version reduce el coste computacional a 80-107 ms por tablero en un solo nucleo, aproximadamente seis veces mas rapido, a cambio de un backbone mas pequeno. Esta pensada explicitamente para maquinas con una o dos vCPU, y el cliente la selecciona automaticamente cuando detecta pocos nucleos disponibles.

El modelo no resuelve captchas por si mismo: es una pieza de percepcion visual dentro de un pipeline mayor. Su relevancia practica esta en que permite ejecutar deteccion de elementos en entornos sin GPU, como contenedores de bajo coste o servicios en el borde, manteniendo una precision alta en validacion (mask mAP@0.5 de 0.926).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mask R-CNN con backbone MobileNetV3-Large + FPN (128 canales, GroupNorm, cabeza de cajas de 1024) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX float; entrada float (3, H, W) en rango 0-1) |
| Idiomas soportados | no disponible (modelo visual, sin procesamiento de lenguaje) |
| Licencia | LGPL-3.0 |
| Formato de pesos | ONNX (opset 17); checkpoint de entrenamiento en PyTorch (.pt) solo en la variante large |

## Arquitectura y entrenamiento

El modelo es un detector de instancias Mask R-CNN cuya red troncal es MobileNetV3-Large con una FPN de 128 canales, normalizacion GroupNorm y una cabeza de regresion de cajas de 1024 unidades. Detecta 11 clases de elementos de interfaz: `grid`, `cell`, `item`, `draggable`, `drop_target`, `slider`, `text_input`, `button`, `click_area`, `fill` y `checkbox`. La interfaz ONNX (opset 17) recibe una imagen `image` en formato float (3, H, W) normalizada a 0-1 y devuelve cajas, etiquetas, puntuaciones y mascaras; los nombres de clase se incluyen en los metadatos del modelo bajo la clave `classes` y el campo `arch` vale `lite`.

El entrenamiento partio de pesos de ImageNet y se realizo en dos fases: 17.274 pasos sobre los 46.065 tableros generados sinteticamente (149 generadores mas widgets de casilla) que ya se usaron para entrenar el detector estandar, con lado corto entre 384 y 512 pixeles, seguidos de 4.000 pasos sobre los mismos tableros dibujando los widgets de casilla proveedor a proveedor. Los ajustes de ambas fases y las metricas por clase se publican en `detector-lite.onnx.metrics.json`. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa, al no ser un modelo generativo.

## Capacidades

- Deteccion de instancias con segmentacion de mascaras sobre 11 clases de elementos interactivos de captcha.
- Localizacion de rejillas, celdas, elementos arrastrables, zonas de destino, deslizadores, campos de texto, botones, areas de clic, rellenos y casillas.
- Generacion de marcas numeradas sobre el tablero que los modelos puntero de la familia V2 (SunlightV2-0.8B, TwilightV2-2B, MidnightV2-4B) leen para resolver el desafio.
- Inferencia en CPU pura: 80-107 ms por tablero en un solo nucleo.
- Compatibilidad de interfaz con `detector.onnx` de la variante large, lo que permite intercambiarlos sin cambios en el codigo cliente.
- Seleccion automatica por parte del cliente mediante `detector: "lite"` en `captchakraken.config.json`, o bajo el modo `auto` en maquinas con dos CPU utilizables o menos.
- Deteccion fiable de casillas de verificacion en capturas reales: 132 de 132 casillas encontradas y 42 de 42 widgets ya marcados respetados en el conjunto de retencion.

## Casos de uso

- Automatizacion de pruebas de extremo a extremo: el detector localiza los elementos del tablero de captcha en entornos de CI sin GPU, permitiendo que los tests de integracion de flujos con captcha se ejecuten en contenedores de un solo nucleo con latencias por debajo de 110 ms.
- Despliegue en el borde o en dispositivos de bajo consumo: al requerir solo una o dos vCPU y no necesitar GPU, encaja en Raspberry Pi, instancias t2.micro o funciones serverless con CPU limitada.
- Servicio de resolucion de captchas con restricciones de coste: combinado con un modelo puntero de 0.8B cuantizado, el pipeline completo puede operar en hardware minimo, usando el detector lite como primera etapa de percepcion.
- Procesamiento por lotes de tableros en servidores sin acelerador: la latencia de 80-107 ms por tablero permite procesar del orden de 9 a 12 tableros por segundo y nucleo, adecuado para colas de trabajo moderadas.
- Extraccion de estructura de interfaces web con captcha: las mascaras y cajas permiten reconstruir la geometria del tablero (posicion de celdas, deslizadores, zonas de destino) para analisis o para alimentar heuristicas de resolucion.
- Fallback automatico en despliegues heterogeneos: el modo `auto` del cliente elige esta variante cuando el host tiene dos CPU o menos, garantizando que el mismo binario funcione tanto en portatiles modestos como en servidores grandes.
- Deteccion de casillas de verificacion en formularios: la clase `checkbox` alcanza AP50 de 1.000 en validacion, lo que permite localizar y clasificar casillas de verificacion en capturas reales de reCAPTCHA, hCaptcha, Prosopo y GeeTest.

## Benchmarks y rendimiento

Resultados de validacion sobre 4.606 tableros sinteticos:

| Metrica | Valor |
|---|---|
| mask mAP@0.5 (global) | 0.926 |
| box mAP@0.5 (global) | 0.930 |
| `checkbox` mask AP50 | 1.000 |
| `draggable` mask AP50 | 1.000 |
| `grid` mask AP50 | 1.000 |
| `cell` mask AP50 | 0.970 |

Rendimiento en capturas reales: todos los tableros de rejilla de reCAPTCHA, hCaptcha, Prosopo y GeeTest se leyeron igual que con `detector.onnx`; 132 de 132 casillas de verificacion retenidas fueron encontradas y 42 de 42 widgets ya marcados se dejaron intactos.

Latencia por tablero en CPU:

| Modelo | Latencia (1 nucleo) |
|---|---|
| `detector-lite.onnx` (este modelo) | 80-107 ms |
| `detector.onnx` (ResNet-18) | 520-606 ms |

La model card incluye ademas una tabla comparativa de los modelos puntero de la familia (0.8B, 2B y 4B, en bf16 y q4) sobre 1.067 tableros reales etiquetados a mano, servidos con vLLM 0.25.1 en una RTX 5080, que mide porcentaje de tableros resueltos y no el rendimiento de este detector. Los totales en tableros sin marcar van del 53,5% del 0.8B al 75,4% del 4B; en tableros marcados, del 50,2% al 71,6%. La cuantizacion a 4 bits mueve los totales menos de un punto porcentual.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo se ejecuta en CPU.
- CPU: disenado para una o dos vCPU; 80-107 ms por tablero en un solo nucleo.
- GPU recomendadas: no aplica para este modelo; los modelos puntero de la familia se sirven con vLLM en GPUs como la RTX 5080.
- Cabe en cualquier GPU consumer, aunque no es su objetivo; tambien en CPU de portatil, contenedores y dispositivos de borde.
- Opciones de despliegue: ONNX Runtime (formato nativo); el cliente CaptchaKraken lo carga directamente. No se documentan otros runtimes.
- Latencia y throughput estimados: aproximadamente 9-12 tableros por segundo y nucleo a partir de la latencia publicada, sin contar el resto del pipeline.

## Comparativa con modelos similares

| Modelo | Backbone | Latencia CPU (1 nucleo) | mask mAP@0.5 | Licencia | Formato |
|---|---|---|---|---|---|
| CaptchaKrakenV2-CNN-lite | MobileNetV3-Large + FPN | 80-107 ms | 0.926 | LGPL-3.0 | ONNX |
| CaptchaKrakenV2-CNN-large (`detector.onnx`) | ResNet-18 + FPN | 520-606 ms | no disponible en la informacion | LGPL-3.0 | ONNX + checkpoint .pt |

No se dispone de informacion sobre otros detectores de elementos de captcha comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Una caja que ocupa toda la imagen no se detecta. Es el caso de la barra "click to verify" de GeeTest v4; el cliente la resuelve mediante su selector DOM y no consulta al detector.
- El modelo solo detecta y segmenta elementos; no resuelve captchas por si mismo. Necesita un modelo puntero de la familia V2 para completar la tarea.
- La precision se ha validado principalmente sobre tableros generados sinteticamente (4.606 tableros) y sobre un conjunto limitado de capturas reales; el comportamiento en proveedores de captcha no cubiertos no esta documentado.
- No se publican datos sobre sesgos, ya que no procesa lenguaje ni datos personales, pero al ser un modelo visual puede verse afectado por variaciones de resolucion, estilo grafico o renderizado de los tableros.
- Licencia LGPL-3.0: permite uso comercial, pero impone obligaciones de copyleft sobre la biblioteca modificada y requisitos de enlace dinamico; conviene revisar el cumplimiento antes de integrarlo en productos propietarios.
- No se han publicado resultados de benchmarks estandar (COCO u otros) en la informacion disponible, solo metricas internas de validacion.
- El repositorio figura con 0 descargas y 0 likes, y un tamano de 0.0 GB, lo que sugiere que los pesos pueden no estar accesibles o que las metricas del repositorio no reflejan el contenido real; conviene verificar la disponibilidad de `detector-lite.onnx` antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CaptchaKraken/CaptchaKrakenV2-CNN-lite
- Variante large: https://huggingface.co/CaptchaKraken/CaptchaKrakenV2-CNN-large
- Modelo puntero SunlightV2-0.8B: https://huggingface.co/CaptchaKraken/SunlightV2-0.8B
- Modelo puntero TwilightV2-2B: https://huggingface.co/CaptchaKraken/TwilightV2-2B
- Modelo puntero MidnightV2-4B: https://huggingface.co/CaptchaKraken/MidnightV2-4B
- Resultados por tablero del 0.8B: https://huggingface.co/CaptchaKraken/SunlightV2-0.8B/blob/main/eval/serve_1030_0.8b.jsonl
- Resultados por tablero del 0.8B q4: https://huggingface.co/CaptchaKraken/SunlightV2-0.8B-q4/blob/main/eval/serve_1030_0.8b.w4a16-gptq.jsonl
- Resultados por tablero del 2B: https://huggingface.co/CaptchaKraken/TwilightV2-2B/blob/main/eval/serve_1102_2b.jsonl
- Resultados por tablero del 4B: https://huggingface.co/CaptchaKraken/MidnightV2-4B-q4/blob/main/eval/served_bf16.jsonl
- Resultados por tablero del 4B q4: https://huggingface.co/CaptchaKraken/MidnightV2-4B-q4/blob/main/eval/served_q4.jsonl
