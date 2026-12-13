# bonsaiai/siglip2-base-patch16-224

## Resumen

SigLIP 2 Base (patch16-224) es un modelo de visión-lenguaje desarrollado originalmente por Google, publicado bajo licencia Apache 2.0. Combina un codificador de imágenes y un codificador de texto que proyectan ambos modalidades a un espacio compartido, lo que permite realizar clasificación de imágenes zero-shot, recuperación imagen-texto y generación de embeddings multimodales. Esta ficha cubre la conversión publicada por bonsaiai, que adapta los pesos originales para ejecutarse en unidades de procesamiento neuronal (NPU) de AMD, Apple y Qualcomm.

El repositorio de bonsaiai no contiene los pesos en formato transformers, GGUF ni ONNX, sino exportaciones específicas para las NPU soportadas: AMD XDNA2 (Ryzen AI, Strix Point y posteriores), Apple Neural Engine (vía Core AI) y Qualcomm Hexagon (qnn-v73 y qnn-v81, para Snapdragon X y X2). Esto lo hace relevante para despliegues en el borde (edge) donde se busca inferencia de bajo consumo sin depender de GPU dedicada.

El modelo base es un transformer de tipo dual-encoder con parches de 16x16 píxeles y resolución de entrada de 224x224. La conversión cuantizada ocupa entre 0,5 y 0,8 GB según la plataforma, y requiere un mínimo de 8 GB de memoria en la máquina destino. No se trata de un modelo generativo de texto: su función principal es la clasificación zero-shot y la obtención de embeddings.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Dual-encoder (ViT para imagen + transformer de texto), SigLIP 2 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación, no generativo) |
| Tipos de cuantización | Cuantización para NPU (exportaciones IRON, Core AI, QNN); no se especifica el esquema exacto |
| Idiomas soportados | no disponible (el modelo base soporta etiquetas zero-shot en cualquier idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | Exportaciones propietarias de bonsaiai: `amd-xdna2` (IRON), `coreai` (Core AI), `qnn-v73` y `qnn-v81` (Qualcomm Hexagon); no es safetensors, GGUF ni ONNX |

## Arquitectura y entrenamiento

El modelo base google/siglip2-base-patch16-224 es un dual-encoder de la familia SigLIP 2. El codificador de imagen es un Vision Transformer con parches de 16x16 y resolución de 224x224; el codificador de texto procesa las etiquetas o descripciones. Ambos se proyectan a un espacio latente común mediante una función de pérdida sigmoidea (de ahí "SigLIP"), lo que permite calcular similitudes imagen-texto de forma eficiente. La conversión de bonsaiai no reentrena el modelo: parte del commit `75de2d55ec2d0b4efc50b3e9ad70dba96a7b2fa2` del repositorio original y genera exportaciones cuantizadas para cada NPU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la model card de bonsaiai remite a la card original de Google para esos detalles. La innovación técnica de esta conversión es la compilación ahead-of-time para cada arquitectura de NPU: los paquetes QNN incluyen los contextos compilados por el driver del HTP, las tablas y el tokenizador, de modo que la máquina destino no necesita compilar ni descargar el checkpoint original. En Apple, el export `coreai` se compila en el Mac la primera vez, mientras que los folders `coreai-<chip>` están precompilados para cada Neural Engine (M1 a M5 y variantes).

## Capacidades

- Clasificación de imágenes zero-shot: asigna etiquetas arbitrarias a una imagen sin entrenamiento específico.
- Generación de embeddings de imagen y de texto en un espacio compartido, útiles para búsqueda y recuperación multimodal.
- Etiquetado zero-shot en cualquier idioma (según la card del modelo base).
- Similitud imagen-texto para filtrado y ranking.
- No es un modelo generativo: no produce texto libre, código ni razonamiento multi-paso.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-step.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades generativas.
- Ejecución exclusiva mediante la librería bonsaiai; no funciona con transformers, llama.cpp ni ONNX Runtime.

## Casos de uso

- Etiquetado automático de imágenes en el borde: el modelo permite clasificar fotos con etiquetas definidas por el usuario directamente en la NPU de un portátil o dispositivo Snapdragon, sin enviar datos a la nube. Es adecuado por su bajo consumo y su tamaño reducido (0,5-0,8 GB).
- Búsqueda visual en aplicaciones de escritorio: generar embeddings de imágenes y de consultas de texto para recuperar fotos por descripción semántica, aprovechando el espacio compartido imagen-texto.
- Moderación de contenido en dispositivos: clasificar imágenes entrantes contra un conjunto de etiquetas predefinidas (por ejemplo, categorías de riesgo) en tiempo real sobre la NPU local.
- Organización de bibliotecas fotográficas: agrupar y filtrar imágenes por categorías zero-shot sin necesidad de un modelo específico entrenado para cada taxonomía.
- Accesibilidad: describir o clasificar el contenido de imágenes para aplicaciones de asistencia en dispositivos con NPU, con latencia baja y sin conexión.
- Filtrado en pipelines de datos: preetiquetar grandes lotes de imágenes en máquinas con Ryzen AI o Apple Silicon para reducir el coste de anotación manual antes de un entrenamiento supervisado.
- Verificación de identidad visual o control de calidad industrial: comparar imágenes de productos contra descripciones textuales mediante similitud de embeddings en entornos de fabricación con hardware Snapdragon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de bonsaiai remite explícitamente a la card del modelo original de Google para conocer su rendimiento.

## Requisitos de hardware

- VRAM/memoria estimada: 0,5 GB en Apple Neural Engine; 0,8 GB en AMD XDNA2 y Qualcomm Hexagon (en ejecución). El mínimo de memoria de la máquina es de 8 GB en todas las plataformas.
- GPU recomendadas: no aplica; el modelo está diseñado para NPU, no para GPU. Las plataformas soportadas son AMD Ryzen AI (XDNA2, Strix Point y posteriores), Apple Neural Engine (cualquier Mac con Core AI, macOS 27 o posterior) y Qualcomm Hexagon (qnn-v73 en Snapdragon X, qnn-v81 en Snapdragon X2, Windows on Arm).
- ¿Cabe en GPU de consumo? No es su objetivo; requiere NPU compatible. No se ejecuta en RTX 4090 ni similares a través de esta conversión.
- Opciones de despliegue: exclusivamente la librería bonsaiai (comando `bonsaiai-image label -m siglip2-base-patch16-224`). No compatible con vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bonsaiai/siglip2-base-patch16-224 | no disponible | no aplica | Clasificación zero-shot en NPU | Apache 2.0 | Hugging Face (bonsaiai) |
| google/siglip2-base-patch16-224 | no disponible | no aplica | Clasificación zero-shot (transformers) | Apache 2.0 | Hugging Face (Google) |
| CLIP ViT-B/16 (OpenAI) | ~150 M (estimado, no confirmado en esta ficha) | no aplica | Clasificación zero-shot | MIT (según versión) | Hugging Face |

La comparación directa con CLIP u otros modelos de la misma categoría no está respaldada por datos de rendimiento en la información disponible. La diferencia principal de la versión de bonsaiai frente al modelo original de Google es el formato: exportaciones cuantizadas para NPU en lugar de pesos transformers, lo que limita su portabilidad pero elimina la necesidad de conversión previa en hardware compatible.

## Limitaciones y advertencias

- El modelo solo funciona con la librería bonsaiai; no es un modelo transformers, llama.cpp ni ONNX, y su `config.json` no es un config de transformers.
- No es un modelo generativo: no produce texto, código ni respuestas conversacionales.
- Riesgo de alucinación en el sentido de etiquetas incorrectas o similitudes engañosas, especialmente con etiquetas ambiguas o imágenes fuera de la distribución de entrenamiento.
- Sesgos conocidos del modelo base (SigLIP 2) no documentados en esta conversión; se remite a la card original de Google.
- Idiomas soportados no especificados en la información disponible; la card del modelo base afirma etiquetas zero-shot en cualquier idioma, pero no se detalla la cobertura real.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la conversión deriva de los pesos originales y queda sujeta a la misma licencia; conviene revisar la card de Google para condiciones adicionales.
- La cuantización para NPU puede degradar ligeramente la precisión respecto al modelo original en fp32/fp16; no se han publicado métricas de esa degradación.
- Compatibilidad limitada: AMD XDNA2 verificado en Linux (Windows vía XRT no verificado); Apple requiere macOS 27 o posterior; Qualcomm requiere Windows on Arm con los drivers HTP correspondientes.
- El repositorio ocupa 2,3 GB, pero la descarga efectiva por máquina es de 0,77-0,8 GB según la plataforma.

## Enlaces

- Hugging Face (conversión bonsaiai): https://huggingface.co/bonsaiai/siglip2-base-patch16-224
- Modelo base en Hugging Face: https://huggingface.co/google/siglip2-base-patch16-224
- Repositorio de la librería bonsaiai: https://github.com/shibukawa/bonsaiai
