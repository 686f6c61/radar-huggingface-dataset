# bonsaiai/moge-2-vitl

## Resumen

MoGe-2 ViT-L es un modelo de estimación de profundidad métrica y reconstrucción geométrica a partir de una sola imagen, desarrollado originalmente por Ruicheng (Microsoft Research) y empaquetado aquí por bonsaiai para su ejecución en unidades de procesamiento neuronal (NPU). El modelo base, `Ruicheng/moge-2-vitl-normal`, predice mapas de profundidad métrica sin necesidad de conocer la distancia focal, además de nubes de puntos 3D, normales de superficie y máscaras de validez. Esta conversión concreta no es un modelo de transformers, llama.cpp ni ONNX: son artefactos compilados específicamente para el runtime bonsaiai.

La relevancia de esta ficha radica en que permite ejecutar un modelo de visión de gran tamaño (ViT-L, 14,5 GB de repositorio) en hardware de consumo con NPU integrada, como los AMD Ryzen AI con XDNA2 (Strix Point y posteriores) y los Apple Silicon con Neural Engine. El modelo está cuantizado y compilado por chip, lo que reduce el peso de descarga a 6,73 GB en Mac y 8,21 GB en AMD, con un consumo en ejecución de 1,4 GB y 2,6 GB respectivamente.

La licencia es MIT, heredada del modelo original de Microsoft, lo que facilita su uso comercial. No obstante, el formato propietario del runtime bonsaiai limita la portabilidad: estos pesos solo funcionan con la herramienta `bonsaiai`, no con ecosistemas estándar de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L) para estimación de profundidad y geometría 3D |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | Cuantización propietaria del runtime bonsaiai (no se especifica el esquema exacto) |
| Idiomas soportados | no disponible (modelo de visión, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | Artefactos compilados para NPU: IRON (AMD XDNA2) y Core AI (Apple Neural Engine) |
| Modelo base | Ruicheng/moge-2-vitl-normal (commit cb0e8bbd6b1e243589717c78e750b1ba4c093acf) |
| Runtime | bonsaiai (exclusivo, no compatible con transformers, llama.cpp ni ONNX) |
| Resoluciones de entrada (Core AI) | 532x938, 560x882, 574x854, 602x812, 700x700, 812x602, 854x574, 882x560, 938x532 |
| Tamano del repositorio | 14,5 GB |

## Arquitectura y entrenamiento

El modelo base es MoGe-2 ViT-L, un transformer de visión de tipo ViT-Large entrenado para estimación de profundidad métrica a partir de una sola imagen. La innovación principal del modelo original es que resuelve la profundidad métrica sin requerir la distancia focal de la cámara como entrada, lo que elimina una dependencia habitual en modelos de profundidad monoculares. Además de profundidad, produce nubes de puntos 3D, normales de superficie y una máscara de validez por píxel.

Esta conversión concreta no aporta información sobre el entrenamiento original: no se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste por RLHF o DPO (procesos propios de modelos de lenguaje, no aplicables aquí). Lo que sí documenta el autor es el proceso de conversión: exportación a IRON para AMD XDNA2 y a Core AI para Apple Neural Engine, con compilación anticipada por chip (`coreai-h13g` para M1, `h14g` para M2, `h15g` para M3, `h16g` para M4, `h17g` para M5, y sus variantes c/s/d). En Mac, si no existe carpeta para el chip concreto, el runtime compila la versión genérica `coreai` en el primer arranque.

## Capacidades

- Estimación de profundidad métrica a partir de una sola imagen RGB, sin necesidad de distancia focal.
- Generación de nubes de puntos 3D con coordenadas métricas.
- Predicción de normales de superficie por píxel.
- Producción de máscara de validez para descartar regiones no fiables.
- Ejecución en NPU de AMD (XDNA2, Ryzen AI Strix Point y posteriores) y Apple Neural Engine.
- Soporte de múltiples resoluciones de entrada cuadradas y rectangulares (desde 532x938 hasta 938x532, pasando por 700x700).
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo thinking, visión adicional, audio ni generación de texto.

## Casos de uso

- **Reconstrucción 3D en dispositivos de borde**: el modelo permite generar nubes de puntos métricas directamente en un portátil con NPU AMD o un Mac, sin enviar imágenes a la nube. Es adecuado porque consume solo 1,4-2,6 GB en ejecución y no requiere GPU dedicada.
- **Realidad aumentada en movil y escritorio**: la predicción de normales de superficie y profundidad métrica sirve para anclar objetos virtuales sobre superficies reales con escala correcta, algo que la profundidad relativa no permite.
- **Robótica de bajo coste**: un robot con cámara monocular y un mini-PC con Ryzen AI puede estimar distancias métricas a obstáculos en tiempo real, usando la máscara de validez para ignorar píxeles poco fiables.
- **Digitalización de interiores**: a partir de fotos de una habitación, el modelo genera nubes de puntos que pueden alimentar herramientas de modelado 3D para planificación de reformas o inventario de espacios.
- **Escaneo de objetos para impresión 3D**: con varias vistas de un objeto, las nubes de puntos y normales permiten reconstruir su geometría sin hardware de escaneo dedicado.
- **Navegación asistida para personas con discapacidad visual**: la profundidad métrica por píxel puede traducirse en avisos de proximidad de obstáculos, ejecutándose localmente en un dispositivo portátil con NPU.
- **Preprocesado para pipelines de visión artificial**: la máscara de validez y las normales pueden usarse como entradas auxiliares en modelos de segmentación o detección que se beneficien de información geométrica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **AMD Ryzen AI NPU (XDNA2, Strix Point y posteriores)**: requiere Linux (probado) o Windows mediante XRT (no probado aún). Memoria mínima de máquina: 24 GB. Memoria en ejecución: 2,6 GB. Descarga: 8,21 GB (carpeta `amd-xdna2`).
- **Apple Neural Engine (cualquier Mac con Core AI)**: requiere macOS 27 o posterior. Memoria mínima de máquina: 24 GB. Memoria en ejecución: 1,4 GB. Descarga: 6,73 GB (carpetas `coreai` y `coreai-<chip>`).
- **GPU dedicadas**: no aplica; el modelo está compilado exclusivamente para NPU, no para CUDA ni ROCm.
- **Consumer GPU**: no es compatible con GPU de consumo convencionales; solo con las NPU integradas mencionadas.
- **Opciones de despliegue**: únicamente el runtime bonsaiai (`bonsaiai-image depth -m moge-2-vitl`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Formato | Despliegue |
|---|---|---|---|---|---|
| bonsaiai/moge-2-vitl (esta ficha) | ViT-L (no disponible el conteo exacto) | Imagen única, múltiples resoluciones | MIT | IRON (AMD NPU), Core AI (Apple ANE) | Solo runtime bonsaiai |
| Ruicheng/moge-2-vitl-normal (original) | ViT-L | Imagen única | MIT | PyTorch (safetensors) | transformers / PyTorch |
| Depth Anything V2 (ViT-L) | ViT-L | Imagen única | Apache 2.0 (según versión) | PyTorch, ONNX | transformers, ONNX Runtime |
| MiDaS / DPT (ViT-L) | ViT-L | Imagen única | MIT | PyTorch | PyTorch |

La diferencia clave frente a los originales es que esta versión está cuantizada y compilada para NPU, lo que sacrifica portabilidad y potencialmente algo de precisión numérica a cambio de ejecución local eficiente en hardware de consumo. Los modelos comparables de la tabla no ofrecen exportaciones NPU equivalentes en la información disponible.

## Limitaciones y advertencias

- **Formato propietario**: los pesos solo funcionan con el runtime bonsaiai; no se pueden cargar con transformers, llama.cpp, ONNX ni otras herramientas estándar.
- **Sin benchmarks publicados**: no hay datos de precisión tras la cuantización, por lo que se desconoce la degradación respecto al modelo original.
- **Requisito de memoria de máquina**: se exigen al menos 24 GB de RAM en el sistema, lo que excluye muchos portátiles de gama media.
- **Compatibilidad de sistema limitada**: en AMD, Windows solo está probado mediante XRT (no verificado); en Apple, se requiere macOS 27 o posterior.
- **Sesgos del modelo base**: al ser un modelo de visión entrenado con datasets desconocidos, puede heredar sesgos de los datos originales (por ejemplo, en escenas con poca luz, superficies reflectantes o texturas repetitivas).
- **Riesgo de alucinación geométrica**: en regiones ambiguas o sin textura, la profundidad y las normales pueden ser incorrectas; la máscara de validez mitiga pero no elimina este riesgo.
- **Licencia MIT**: permite uso comercial, pero el autor de la conversión no ofrece garantías sobre el comportamiento del modelo cuantizado.
- **Sin soporte de texto ni multilingüe**: no es adecuado para tareas de lenguaje, agentes ni razonamiento simbólico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/moge-2-vitl
- Modelo base original: https://huggingface.co/Ruicheng/moge-2-vitl-normal
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
- Repositorio oficial de MoGe (Microsoft): https://github.com/microsoft/MoGe
- Licencia del modelo original: https://github.com/microsoft/MoGe/blob/main/LICENSE
