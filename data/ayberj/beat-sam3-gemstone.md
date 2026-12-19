# ayberj/beat-sam3-gemstone

## Resumen

BEAT Göz es un derivado comprimido y compilado de SAM3, el modelo de segmentación y detección de Meta, adaptado por el equipo "beat" para el acelerador C7x del SoC TI AM67A dentro de la placa T3 Gemstone O1. No se ha reentrenado: se ha reducido y compilado para TIDL 11.0.0.0, de modo que el modelo resultante solo funciona en el entorno TIDL 11.0.0 (t3-gem-o1-edgeai 11.0) y no se distribuye en ONNX ni en PyTorch.

Su propósito es la detección de dos clases concretas, persona y vehículo, sobre imágenes de 336×336 píxeles, con el objetivo de ejecutar detección de objetos en hardware edge de bajo consumo. En 100 fotografías de COCO con objetos cercanos alcanza un mAP@0.5 de 0,785 a 1,20 s por imagen, frente a 0,900 del SAM3 original a 1008×1008 sobre GPU.

El interés del modelo es acotado pero claro: es una referencia práctica de despliegue de un modelo fundacional de segmentación en un DSP/acelerador edge, con licencia SAM y uso restringido a fines no militares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivado de SAM3 (facebook/sam3), comprimido y compilado para TIDL 11.0.0.0 (44 particiones) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de 336×336 píxeles) |
| Tipos de cuantizacion | no disponible (artefacto TIDL precompilado; no se ofrecen variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | tr (turco); el modelo es de visión, el idioma aplica a etiquetas y documentación |
| Licencia | SAM License (license: other, license_name: sam-license) |
| Formato de pesos | TIDL 11_00_00_00 (archivo `sam3-336-tidl-11_00_00_00.tar.gz`); no incluye ONNX ni PyTorch |

## Arquitectura y entrenamiento

El modelo parte de facebook/sam3 y se ha sometido a un proceso de compresión y compilación con TIDL 11.0.0.0 para ejecutarse en los aceleradores C7x del TI AM67A. La model card indica explícitamente que no ha habido reentrenamiento: se trata de un derivado de los pesos de SAM3 adaptado al formato de despliegue de TIDL, con entrada fija de 336×336 píxeles y salida restringida a dos clases (persona y vehículo).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, ya que el autor no aporta esos datos y el proceso descrito es de compresión y compilación, no de entrenamiento. El artefacto se distribuye como un archivo tar.gz con 44 particiones, constantes y archivos de asignación de memoria (placement files) para el entorno t3-gem-o1-edgeai 11.0.

## Capacidades

- Detección de objetos en imágenes de 336×336 píxeles para dos clases: persona y vehículo.
- Inferencia en hardware edge mediante el acelerador C7x del TI AM67A, con entorno TIDL 11.0.0.
- Ejecución sin GPU y sin framework de Python en tiempo de inferencia (artefacto precompilado).
- No incluye generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni capacidades de agente.
- No dispone de modo de razonamiento ni de etiquetas think.
- Capacidades multilingües: no aplica; el modelo es puramente de visión.

## Casos de uso

- Vigilancia perimetral en dispositivos edge: el modelo detecta personas y vehículos en imágenes de 336×336 a 1,20 s por fotograma, adecuado para cámaras con frecuencia de captura baja en placas TI AM67A sin GPU.
- Control de accesos en aparcamientos: la detección de la clase vehículo permite contar y localizar coches en cámaras fijas, con la ventaja de ejecutarse íntegramente en el SoC.
- Monitorización de aforo en interiores: la clase persona y el tamaño reducido de entrada permiten estimar ocupación en pasillos o salas con un único dispositivo edge.
- Sistemas de seguridad en obra o industria: detección de presencia de personas en zonas restringidas, con inferencia local que evita enviar vídeo a la nube.
- Prototipado de pipelines de detección en TIDL: el artefacto sirve como referencia para compilar y desplegar otros derivados de SAM3 en el mismo entorno TIDL 11.0.0.
- Investigación en compresión de modelos fundacionales: permite comparar el rendimiento de SAM3 a 1008×1008 en GPU (mAP@0.5 0,900) frente a la versión comprimida a 336×336 en edge (0,785) sobre el mismo conjunto de 100 imágenes de COCO.
- Docencia y evaluación de edge AI: el repositorio del equipo beat incluye código, documentación y conjunto de test, útil para reproducir el flujo completo de compilación y medida.

## Benchmarks y rendimiento

Datos publicados en la model card sobre 100 fotografías de COCO con objetos cercanos:

| Modelo | Entrada | Entorno | mAP@0.5 | Tiempo por imagen |
|---|---|---|---|---|
| BEAT Göz (SAM3 TIDL) | 336×336 | T3 Gemstone O1 (TI AM67A, C7x, TIDL 11.0.0) | 0,785 | 1,20 s |
| SAM3 original | 1008×1008 | GPU | 0,900 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en el acelerador C7x del TI AM67A, no en GPU.
- GPU recomendadas: no aplica para el artefacto distribuido; el SAM3 original requiere GPU (no se especifica modelo en la información disponible).
- Cabe en consumer GPU: no, el artefacto es específico de TIDL 11.0.0 y no incluye pesos en formato ONNX ni PyTorch.
- Opciones de despliegue: exclusivamente el entorno TIDL 11.0.0 (t3-gem-o1-edgeai 11.0) sobre la placa T3 Gemstone O1. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,20 s por imagen de 336×336 en la placa T3 Gemstone O1 (medido sobre 100 imágenes de COCO).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BEAT Göz (este modelo) | no disponible | 336×336 píxeles | mAP@0.5 0,785; 1,20 s/imagen en edge | SAM License | Hugging Face (ayberj/beat-sam3-gemstone) |
| facebook/sam3 | no disponible | 1008×1008 píxeles | mAP@0.5 0,900 en GPU | SAM License | Hugging Face (facebook/sam3) |
| Otros derivados de SAM3 para edge | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es frente al SAM3 original. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El artefacto solo funciona en TIDL 11.0.0 (t3-gem-o1-edgeai 11.0) sobre la placa T3 Gemstone O1; no es portable a otros entornos ni frameworks.
- No incluye archivos ONNX ni PyTorch, por lo que no puede cargarse en pipelines estándar de inferencia.
- La entrada está fija a 336×336 píxeles, lo que limita la detección de objetos pequeños o lejanos; la caída de mAP@0.5 respecto al SAM3 original (0,785 frente a 0,900) refleja esa pérdida de resolución.
- Solo detecta dos clases (persona y vehículo); no cubre el resto de categorías de SAM3.
- La licencia SAM prohíbe usos militares y otros usos prohibidos recogidos en el texto de la licencia; es necesario revisar `SAM_LICENSE.txt` antes de cualquier uso comercial.
- El modelo no ha sido reentrenado, por lo que hereda los sesgos y limitaciones del SAM3 original.
- Riesgo de alucinación en detección: no se han publicado métricas de falsos positivos ni de precisión/recall por clase.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación independiente.
- El idioma declarado es turco (tr), lo que afecta a etiquetas y documentación, no al funcionamiento del modelo de visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayberj/beat-sam3-gemstone
- Modelo base SAM3: https://huggingface.co/facebook/sam3
- Licencia SAM: https://huggingface.co/ayberj/beat-sam3-gemstone/blob/main/SAM_LICENSE.txt
- Código, documentación y conjunto de test del equipo beat: https://github.com/klashain/challenge-01/tree/main/takimlar/beat
