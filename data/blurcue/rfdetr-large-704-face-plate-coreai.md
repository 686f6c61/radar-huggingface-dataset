# BlurCue/rfdetr-large-704-face-plate-coreai

## Resumen

RF-DETR Large 704 es un detector de objetos basado en la arquitectura RF-DETR (Real-Time Detection Transformer) en su variante Large, con resolución de entrada de 704 × 704 píxeles. Lo desarrolla el proyecto BlurCue, una aplicación para iPhone centrada en privacidad, y se distribuye como un artefacto exportado a Apple Core AI en formato `.aimodel` con precisión fp16. El modelo parte de los mismos pesos que el paquete de escritorio, procedentes de la ejecución de entrenamiento `rfdetr-large-v5-704-box-phase2`.

El modelo resuelve la detección de cinco canales concretos: caras, matrículas de vehículos, bicicletas, personas y vehículos. BlurCue emplea los canales de cara y matrícula para aplicar redacción (difuminado) sobre imágenes antes de compartirlas, mientras que el resto de canales aportan contexto adicional. Es relevante porque ejemplifica el despliegue de detectores transformer en el dispositivo (on-device) sobre el stack de Apple, con un grafo autocontenido que incluye la normalización ImageNet internamente.

El repositorio es de pequeño tamaño (0,1 GB) y no registra descargas ni interacciones en el momento de la consulta. La licencia es Apache 2.0, lo que facilita su reutilización, aunque el formato de salida está atado al ecosistema Core AI de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer), variante Large |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de 704 × 704 px) |
| Tipos de cuantizacion | fp16 (exportación Core AI); otras no disponibles |
| Idiomas soportados | no disponible (modelo de visión, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aimodel` (Apple Core AI); pesos originales RF-DETR no incluidos en el repo |

## Arquitectura y entrenamiento

RF-DETR es un detector de objetos de tipo transformer (DETR-like) optimizado para inferencia en tiempo real. La variante Large emplea un backbone de mayor capacidad que las versiones Small y Medium, y aquí se entrena específicamente para predicción de cajas (box-only), sin máscaras de segmentación. La entrada es una única imagen RGB de 704 × 704 píxeles reescalada (estirada) al rango [0, 1]; la normalización ImageNet está incorporada dentro del grafo, de modo que el consumidor no necesita preprocesar los píxeles más allá del reescalado.

Las salidas son dos tensores: `dets`, con cajas normalizadas en formato cxcywh, y `labels`, con logits crudos por canal aplicando sigmoide de forma independiente. El canal 5 corresponde a la clase "sin objeto". El modelo se entrenó en la ejecución `rfdetr-large-v5-704-box-phase2` sobre cinco canales (cara, matrícula, bicicleta, persona, vehículo). No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en detección). La exportación a Core AI requiere iOS 27 o macOS 27.

## Capacidades

- Detección de objetos en imágenes RGB con cinco canales entrenados: cara, matrícula, bicicleta, persona y vehículo.
- Predicción de cajas delimitadoras normalizadas (cxcywh) con logits por canal y clase "sin objeto" explícita.
- Redacción de rostros y matrículas: los canales de cara y matrícula están pensados para difuminar regiones sensibles antes de compartir imágenes.
- Inferencia on-device en el ecosistema Apple mediante Core AI (`.aimodel`), sin dependencia de servidores externos.
- Preprocesado integrado: normalización ImageNet dentro del grafo, entrada directa en [0, 1].
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un detector visual puro).
- No incluye modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Redacción automática de caras en fotos: la app BlurCue detecta rostros con el canal de cara y aplica difuminado antes de exportar o compartir la imagen, protegiendo la privacidad de terceros sin intervención manual.
- Anonimización de matrículas en imágenes de tráfico o aparcamientos: el canal de matrícula permite localizar y difuminar placas de vehículos en fotos tomadas con el iPhone, útil para publicar imágenes de calle sin exponer datos identificativos.
- Moderación de contenido en aplicaciones de compartición de fotos: el detector filtra personas y vehículos para decidir qué regiones requieren revisión o redacción antes de subir contenido.
- Procesamiento por lotes en el dispositivo: al ejecutarse en Core AI sobre iOS/macOS 27, permite redactar galerías completas sin enviar imágenes a la nube, lo que reduce riesgos de fuga de datos y cumple con requisitos de privacidad estrictos.
- Análisis de escenas urbanas: los canales de bicicleta, persona y vehículo permiten inventariar elementos de una escena (por ejemplo, conteo de viandantes o vehículos) como subproducto del mismo modelo que redacta.
- Integración en pipelines de captura de documentos: detección de caras en fotos de DNI o carnés para aplicar redacción automática antes de archivar o enviar por correo.
- Prototipado de apps de privacidad en Apple: sirve como referencia para desarrolladores que quieran desplegar un detector DETR en Core AI con entrada fija de 704 × 704 y salida de cajas normalizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Entorno de ejecución: Apple Core AI, requiere iOS 27 o macOS 27; no está pensado para GPU NVIDIA ni para servidores Linux convencionales.
- VRAM estimada: no disponible; al ser un modelo on-device de tipo detector Large a 704 px en fp16, el consumo se mide en memoria unificada del dispositivo Apple, no en VRAM de GPU dedicada.
- GPU recomendadas: no disponibles para el formato `.aimodel`; el despliegue objetivo son chips Apple (A-series/M-series) compatibles con Core AI.
- Cabe en hardware de consumo: sí, en dispositivos Apple que soporten iOS 27/macOS 27, aunque no se especifican los modelos mínimos ni la memoria requerida.
- Opciones de despliegue: Core AI (`.aimodel`); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector visual de este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RF-DETR Large 704 (este) | no disponible | 704 × 704 px | Detección de cajas, 5 canales | Apache 2.0 | Core AI (.aimodel) |
| RF-DETR Large (pesos originales) | no disponible | variable | Detección de objetos | Apache 2.0 (según proyecto RF-DETR) | PyTorch / Hugging Face |
| YOLOv8/YOLO11 Large | no disponible | 640 px típico | Detección de objetos | AGPL-3.0 / licencia comercial | Múltiples runtimes (ONNX, TensorRT, Core ML) |
| DETR / Deformable DETR | no disponible | variable | Detección de objetos | Apache 2.0 | PyTorch |

La comparación cuantitativa de precisión (mAP) y latencia no está disponible en la información proporcionada. La diferencia principal frente a alternativas es el empaquetado específico para Core AI y el conjunto cerrado de cinco canales orientado a privacidad.

## Limitaciones y advertencias

- Modelo de visión sin capacidades de texto, razonamiento ni agentes; no debe evaluarse como un LLM.
- Solo detecta las cinco clases entrenadas (cara, matrícula, bicicleta, persona, vehículo); cualquier otro objeto se mapea a "sin objeto".
- Entrada fija de 704 × 704 px con estiramiento (no preserva relación de aspecto), lo que puede degradar la detección en imágenes muy alargadas.
- Formato `.aimodel` atado a Core AI y a iOS 27 / macOS 27; no es portable a otros runtimes sin reconversión.
- No se documentan sesgos del dataset de entrenamiento ni tasas de falsos positivos/negativos; en producción conviene validar el recall en rostros pequeños, ocluidos o con poca luz.
- Riesgo de fallos en la redacción: un falso negativo en cara o matrícula implica exposición de datos personales, por lo que se recomienda un paso de verificación o umbral conservador.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye como artefacto de proyecto (BlurCue) sin garantías del autor.
- No hay información sobre el dataset, por lo que no puede evaluarse la representatividad demográfica ni geográfica.

## Enlaces

- Hugging Face: https://huggingface.co/BlurCue/rfdetr-large-704-face-plate-coreai
- Manifiesto del paquete: `pack/manifest.json` (referenciado en la model card, dentro del repositorio)
- Proyecto RF-DETR: no disponible en la información proporcionada
- Paper de RF-DETR: no disponible en la información proporcionada
- Blog o demo de BlurCue: no disponible en la información proporcionada
