# moonbox-dev/sam-3d-objects-ONNX

## Resumen

SAM 3D Objects ONNX es una conversión a formato ONNX del modelo facebook/sam-3d-objects, realizada por moonbox-dev y publicada en Hugging Face bajo la librería onnxruntime. El modelo original, desarrollado por Meta (Facebook), resuelve la tarea de reconstrucción 3D de objetos a partir de una imagen (pipeline image-to-3d): dado un objeto recortado en una fotografía, genera una malla (mesh) tridimensional, un mapa de puntos y la pose del objeto. Esta versión ONNX está pensada para inferencia on-device mediante ONNX Runtime en CPU, CUDA y DirectML, lo que la hace relevante para escenarios de despliegue local sin dependencia de PyTorch.

La arquitectura combina un codificador de imagen tipo DINO, un modelo de profundidad/pose (MoGe), un flujo de matching (flow matching) sobre latentes espaciales (slat) y un decodificador de malla basado en FlexiCubes con vóxeles dispersos (sparse voxels). El repositorio ocupa 8,0 GB y contiene los grafos ONNX en precisión fp16 junto con un `pipeline.py` que gestiona el preprocesado, el bucle de muestreo y la extracción de malla.

La relevancia actual reside en que permite ejecutar un modelo generativo 3D de última generación en hardware de consumo mediante ONNX Runtime, con una fidelidad respecto al original PyTorch muy alta (F-score de malla superior a 0,95 en la mayoría de escenarios) y un pico de memoria de aproximadamente 7 GB. La licencia es la SAM License (no comercial en los términos habituales, a revisar), lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: codificador DINO + MoGe (profundidad/pose) + flow matching sobre latentes espaciales (slat) + decodificador de malla FlexiCubes con vóxeles dispersos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; procesa una imagen por inferencia) |
| Tipos de cuantizacion | fp16 (única precisión publicada en el repo) |
| Idiomas soportados | no disponible (modelo de visión/3D, no lingüístico) |
| Licencia | SAM License (license: other, license_name: sam-license) |
| Formato de pesos | ONNX (grafos `.onnx` + `.onnx.data`), tablas `.npz`, `.npy` y scripts Python |

## Arquitectura y entrenamiento

El modelo original SAM 3D Objects es un sistema de reconstrucción 3D a partir de imagen que encadena varios componentes. Primero, un codificador de imagen basado en DINO extrae características visuales del objeto. En paralelo, un módulo MoGe estima profundidad y pose de cámara. Sobre un espacio latente de vóxeles dispersos (sparse voxels, denominado "slat") se aplica un proceso de flow matching que genera la geometría latente, que después se fusiona (slat_fuse) y se decodifica a una malla mediante FlexiCubes (mesh_dec, mesh_conv, mesh_gn, mesh_out). La conversión ONNX separa cada etapa en grafos independientes y un `pipeline.py` orquesta el muestreo y la extracción de malla.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en la información proporcionada. La model card de esta conversión no documenta el entrenamiento del modelo base; solo describe la conversión a ONNX y los benchmarks de fidelidad frente al original PyTorch. La innovación técnica destacable de esta versión es la cuantización a fp16 con verificación de fidelidad (errores relativos de mapa de puntos por debajo del 0,7 %, SNR de estructura de hasta 55,8 dB y F-score de malla de 1,000 en el caso human_object).

## Capacidades

- Reconstrucción 3D de objetos a partir de una imagen recortada (image-to-3d), generando malla, mapa de puntos y pose.
- Estimación de pose de cámara y profundidad mediante el módulo MoGe integrado.
- Generación de geometría mediante flow matching sobre latentes espaciales con vóxeles dispersos.
- Extracción de malla con FlexiCubes y decodificación de malla en varias etapas.
- Inferencia on-device mediante ONNX Runtime en CPU, CUDA y DirectML.
- Ejecución determinista con la misma semilla de ruido inicial que el modelo original (según los benchmarks de fidelidad reportados).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Digitalización de productos para comercio electrónico: a partir de una foto de catálogo recortada, generar una malla 3D del producto para visores web o configuradores, aprovechando que el modelo produce malla y pose en una sola pasada con ~7 GB de pico de memoria.
- Creación de assets para videojuegos y realidad aumentada: convertir fotos de objetos reales en mallas 3D importables en motores como Unity o Unreal, usando la salida FlexiCubes directamente.
- Escaneo 3D en dispositivos de borde (edge): desplegar el grafo ONNX con ONNX Runtime en CPU o DirectML en equipos sin GPU dedicada, gracias a que la conversión soporta ejecución on-device.
- Reconstrucción en pipelines de investigación en visión 3D: usar los grafos separados (dino, moge, slat_flow, mesh_dec) para estudiar o sustituir etapas intermedias, ya que cada componente está aislado en su propio `.onnx`.
- Generación de mallas para impresión 3D o modelado: obtener geometría de objetos fotografiados para prototipado rápido, con F-score de malla reportado de 1,000 en escenarios human_object y animal.
- Automatización de catalogación de patrimonio o inventario: procesar lotes de imágenes de objetos con el `pipeline.py` para generar representaciones 3D y poses, integrándolo en scripts de procesamiento por lotes.
- Evaluación comparativa de conversiones ONNX: servir como referencia para medir la pérdida de fidelidad de fp16 frente a fp32 en modelos generativos 3D, dado que la model card publica métricas detalladas por escenario.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la conversión fp16 frente al modelo original PyTorch, con la misma imagen y el mismo ruido inicial, en tres escenarios (human_object / animal / kidsroom):

| Metrica | human_object | animal | kidsroom |
|---|---|---|---|
| Error relativo del mapa de puntos (%) | 0,15 | 0,06 | 0,63 |
| SNR de estructura (dB) | 55,8 | 41,8 | 40,1 |
| IoU de vóxeles | 1,000 | 0,998 | 0,997 |
| Pose (grados / %) | 0,04° / 0,06 % | no disponible | no disponible |
| SNR de latente (dB) | 51,2 | 52,6 | 48,3 |
| F-score de malla @0,005 | 1,000 | 1,000 | 0,957 |
| F-score end-to-end | 1,000 | 0,996 | 0,928 |
| Tiempo por objeto | 45-50 s | 45-50 s | 84 s (30 MP) |
| Pico de memoria | ~7 GB | ~7 GB | ~7 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7 GB de pico de memoria según la model card, en la única precisión publicada (fp16).
- GPU recomendadas: no especificadas en la información disponible; la conversión soporta CUDA y DirectML, por lo que es compatible con GPUs NVIDIA y con hardware Windows vía DirectML.
- Cabe en GPU de consumo: sí, con ~7 GB de pico encaja en GPUs con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070 en adelante), aunque no se detallan modelos concretos.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML) mediante el `pipeline.py` incluido; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 45-50 s por objeto en los escenarios human_object y animal, y 84 s para una imagen de 30 MP (kidsroom), según la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAM 3D Objects ONNX (este) | Conversión ONNX de image-to-3d | no disponible | no aplica | SAM License | Hugging Face (moonbox-dev) |
| facebook/sam-3d-objects | Modelo original PyTorch | no disponible | no aplica | SAM License | Hugging Face (facebook) |
| TRELLIS | Generación 3D (referenciado en licencias del repo) | no disponible | no aplica | TRELLIS License | no disponible en la información |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la única comparación publicada es la del propio ONNX fp16 frente al PyTorch fp32 original.

## Limitaciones y advertencias

- Licencia SAM License: restricciones de uso comercial habituales en la familia SAM; es imprescindible revisar `LICENSE-SAM.txt` antes de cualquier despliegue en producción.
- El repo incluye además licencias de terceros (FlexiCubes, TRELLIS) que pueden imponer condiciones adicionales sobre componentes concretos.
- Solo se publica precisión fp16; no hay versiones int8 ni fp32 en el repositorio, lo que limita el ajuste fino de memoria/velocidad.
- El modelo procesa una imagen por inferencia y no tiene contexto conversacional ni capacidades lingüísticas; no es adecuado para tareas de texto.
- Riesgo de alucinación geométrica: como modelo generativo 3D, puede producir mallas plausibles pero incorrectas en objetos o vistas poco representadas; la model card reporta F-score end-to-end de 0,928 en el escenario kidsroom, inferior al resto.
- El tiempo de inferencia (45-84 s por objeto) es alto para aplicaciones interactivas en tiempo real.
- No se documentan sesgos del modelo base ni evaluación de robustez ante imágenes fuera de distribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de la conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/sam-3d-objects-ONNX
- Modelo base: https://huggingface.co/facebook/sam-3d-objects
- Licencia SAM: https://huggingface.co/moonbox-dev/sam-3d-objects-ONNX/blob/main/LICENSE-SAM.txt
- Paper referenciado (arXiv:2511.16624): https://arxiv.org/abs/2511.16624
