# mlboydaisuke/EfficientAD-CoreML

## Resumen

EfficientAD-CoreML es una conversión a Core ML del detector de anomalías industriales EfficientAD (WACV 2024), publicada por el usuario mlboydaisuke a partir de los pesos de MSherbinii/efficientad-bottle. El modelo recibe una imagen de 256x256 píxeles y devuelve un mapa de calor de anomalías por píxel junto con una puntuación escalar, de modo que localiza el defecto en lugar de limitarse a indicar si la pieza es defectuosa.

La arquitectura combina un par profesor-estudiante de tipo PDN-Small con un autoencoder; el mapa de anomalías se obtiene de la discrepancia entre estudiante-profesor y estudiante-autoencoder. El checkpoint está entrenado únicamente sobre la categoría *bottle* del conjunto MVTec AD, por lo que debe reentrenarse para otras categorías de objeto.

Su relevancia radica en que permite ejecutar inspección visual de defectos completamente en dispositivo en iPhone, iPad y Mac (mínimo iOS 17.0), sin enviar imágenes a un servidor. El paquete ocupa 14 MB y se distribuye como `.mlpackage` sin estado: toda la secuenciación y el búfer residen en el código Swift del usuario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EfficientAD: par profesor-estudiante PDN-Small más autoencoder, con mapa de anomalías por discrepancia |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 256x256 píxeles) |
| Tipos de cuantización | no disponible (conversión Core ML verificada con `compute_units = all`, precisión FP16) |
| Idiomas soportados | no aplica (modelo de visión, sin componente de texto) |
| Licencia | apache-2.0-and-mit (pesos MIT, código Apache 2.0) |
| Formato de pesos | Core ML `.mlpackage` (comprimido en `.mlpackage.zip`) |

## Arquitectura y entrenamiento

EfficientAD es un método de detección de anomalías visuales presentado en WACV 2024 (arXiv:2303.14535). Su diseño emplea un profesor y un estudiante de tipo PDN-Small junto con un autoencoder; la anomalía se define como el desacuerdo entre la salida estudiante-profesor y la salida estudiante-autoencoder, lo que produce un mapa por píxel además de una puntuación global. El modelo no es un transformer ni un MoE, sino una red convolucional ligera orientada a inspección industrial.

El checkpoint convertido está entrenado sobre la categoría *bottle* de MVTec AD. No se dispone de datos sobre número de tokens, composición del dataset ni uso de RLHF/DPO (no aplica). La conversión a Core ML se realizó con `coremltools` a partir de los pesos de MSherbinii/efficientad-bottle; el cálculo del mapa de anomalías se adaptó de nelson1425/EfficientAD. La model card advierte de problemas de conversión encontrados (desbordamiento en atención FP16, límites de búfer del ANE, manejo de *stride*), documentados en `docs/coreml_conversion_notes.md`.

## Capacidades

- Detección de anomalías visuales por píxel (segmentación de defectos) sobre imágenes de 256x256.
- Salida de mapa de calor de anomalías más puntuación escalar global.
- Inspección industrial en dispositivo (iPhone, iPad, Mac) con Core ML.
- Inferencia sin conexión y sin enviar imágenes a servidores externos.
- Ejecución sobre CPU, GPU y Neural Engine según la configuración `compute_units = all` verificada.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye modo de visión general, audio ni generación de texto.

## Casos de uso

- Control de calidad en línea de embotellado: el modelo clasifica y localiza defectos en botellas (grietas, manchas, roturas) con el mapa por píxel, lo que permite descartar piezas y señalar la zona afectada sin infraestructura de servidor.
- Inspección en planta con iPhone o iPad: una app Swift puede compilar el `.mlpackage` en tiempo de build y ejecutar la inferencia en el dispositivo, útil en líneas donde no hay conectividad o no se permite enviar imágenes fuera.
- Verificación visual en Mac para prototipado: integrar el paquete en un flujo de escritorio para validar umbrales de puntuación y ajustar el pipeline antes de desplegar en móvil.
- Automatización de auditorías de inventario: procesar lotes de imágenes de botellas almacenadas y generar informes de defectos con localización por píxel.
- Base para reentrenamiento en nuevas categorías: al ser un pipeline reproducible con script de conversión, sirve de plantilla para adaptar EfficientAD a otros objetos de MVTec AD y reconvertir a Core ML.
- Investigación en detección de anomalías en dispositivo: comparar el comportamiento de EfficientAD en Core ML frente a implementaciones en PyTorch para estudiar latencia y precisión en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el paquete pesa 14 MB y está pensado para inferencia en dispositivo, no para GPU de servidor.
- GPU recomendadas: no aplica en el sentido habitual; el destino es Apple Silicon (Neural Engine, GPU y CPU de iPhone, iPad y Mac).
- Compatibilidad: iOS 17.0 o superior; ejecutable en iPhone, iPad y Mac con Core ML.
- Configuración de cómputo: `compute_units = all` es la configuración verificada; cambiarla puede alterar la numerística (desbordamiento FP16) o provocar fallos en GPU.
- Opciones de despliegue: Core ML en Swift (compilación en build time o `MLModel.compileModel` en runtime); no se indican opciones vLLM, llama.cpp, Ollama ni TGI porque no aplican a este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| EfficientAD-CoreML (este) | EfficientAD convertido a Core ML | 256x256 | apache-2.0-and-mit | Hugging Face, paquete de 14 MB |
| EfficientAD original (nelson1425) | Implementación en PyTorch | 256x256 | Apache 2.0 | GitHub |
| MSherbinii/efficientad-bottle | Pesos EfficientAD categoría bottle | 256x256 | MIT | Hugging Face |
| Otros detectores de anomalías MVTec AD (p. ej. PatchCore, PaDiM) | Métodos de referencia | variable | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Entrenado solo para la categoría *bottle* de MVTec AD; para otras categorías hay que reentrenar.
- No es un modelo de propósito general: no genera texto, no razona y no soporta herramientas ni agentes.
- El paquete es sin estado; el usuario debe gestionar secuenciación y búfer en Swift.
- Cambiar `compute_units` respecto a `all` puede modificar los resultados numéricos o provocar cierres en GPU.
- Riesgo de falsos positivos/negativos ligado al umbral de puntuación, que debe calibrarse por escenario.
- Licencia compuesta: pesos MIT y código Apache 2.0; revisar condiciones antes de uso comercial en producto.
- No se han publicado métricas de precisión ni latencia para esta conversión concreta.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/EfficientAD-CoreML
- Pesos upstream: https://huggingface.co/MSherbinii/efficientad-bottle
- Código upstream EfficientAD: https://github.com/nelson1425/EfficientAD
- Aplicación de ejemplo SwiftUI: https://github.com/john-rocky/CoreML-Models/tree/master/sample_apps/EfficientADDemo
- Script de conversión: https://github.com/john-rocky/CoreML-Models/blob/master/conversion_scripts/convert_efficientad.py
- Notas de conversión Core ML: https://github.com/john-rocky/CoreML-Models/blob/master/docs/coreml_conversion_notes.md
- Índice de modelos Core ML: https://github.com/john-rocky/CoreML-Models
- Colección Core ML Model Zoo: https://huggingface.co/collections/mlboydaisuke/core-ml-model-zoo-6a7078dc888e7b13efd35631
- Solicitudes de modelos on-device: https://github.com/john-rocky/on-device-requests
- Paper: https://arxiv.org/abs/2303.14535
