# DimQ1/sam2.1-hiera-tiny-onnx

## Resumen

`DimQ1/sam2.1-hiera-tiny-onnx` es una conversión a ONNX del modelo SAM 2.1 (Segment Anything Model 2.1) en su variante Hiera Tiny, desarrollado originalmente por Meta AI y reempaquetado por el usuario DimQ1. Se trata de una copia sin modificaciones de exportaciones ONNX existentes, distribuida como dos ficheros separados: un codificador de imagen (`encoder.onnx`, 109,47 MB) y un decodificador de prompts (`decoder.onnx`, 16,52 MB).

El modelo resuelve tareas de segmentación de imágenes y vídeo (mask generation) a partir de prompts visuales como puntos, cajas o máscaras. Su relevancia radica en que permite ejecutar SAM 2.1 en aplicaciones de escritorio locales sin necesidad de PyTorch ni GPU dedicada, facilitando la integración en herramientas de usuario final que procesan imágenes en el propio dispositivo.

La arquitectura subyacente es un transformer de visión Hiera (jerárquico) combinado con un módulo de memoria para seguimiento temporal en vídeo, heredado del modelo base `facebook/sam2.1-hiera-tiny`. El repositorio ocupa 0,1 GB y se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vision Hiera (jerarquico) con modulo de memoria de SAM 2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | ONNX (exportacion estandar; no se especifican niveles de cuantizacion) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`) |
| Tamano del repositorio | 0,1 GB |
| Pipeline | mask-generation |
| Modelo base | facebook/sam2.1-hiera-tiny |

## Arquitectura y entrenamiento

El modelo deriva de SAM 2.1 de Meta AI, presentado en el articulo arXiv:2408.00714. SAM 2 utiliza un codificador de imagen basado en Hiera, un transformer jerárquico de visión que procesa la imagen en múltiples resoluciones, junto con un decodificador de prompts que genera máscaras de segmentación a partir de puntos, cajas o máscaras de entrada. Para vídeo, incorpora un módulo de memoria que propaga información entre fotogramas.

Esta distribución concreta no incluye información sobre el entrenamiento: no se detallan el número de tokens de imagen, la composición del dataset ni si se aplicaron técnicas de ajuste fino o RLHF. Se trata de una exportación a ONNX de los pesos del modelo base `facebook/sam2.1-hiera-tiny`, sin cambios en los pesos según indica la model card. Los ficheros se publican con hashes SHA-256 verificables y versionado por tags inmutables (v1.0.0), lo que permite fijar una versión concreta y comprobar la integridad de los bytes.

## Capacidades

- Segmentación de imágenes a partir de prompts: puntos positivos y negativos, cajas delimitadoras y máscaras previas.
- Generación automática de máscaras (mask generation) sin prompts explícitos, mediante muestreo de puntos.
- Seguimiento de objetos en vídeo gracias al módulo de memoria heredado de SAM 2.
- Segmentación interactiva multi-turno: el decodificador acepta refinamientos sucesivos del prompt.
- Ejecución en local mediante ONNX Runtime, sin dependencia de PyTorch.
- No dispone de capacidades de generación de texto, razonamiento, código ni tool calling.
- No dispone de capacidades multilingües (es un modelo exclusivamente visual).

## Casos de uso

- **Edición fotográfica en escritorio**: una aplicación de escritorio descarga `encoder.onnx` y `decoder.onnx` y segmenta objetos en la imagen del usuario en local, sin enviar datos a la nube. Es el caso de uso declarado por el autor en la model card.
- **Recorte y eliminación de fondos**: el decodificador acepta un punto o una caja sobre el objeto de interés y devuelve la máscara, que se usa para recortar o aplicar transparencia en herramientas de diseño.
- **Anotación asistida de datasets**: en pipelines de etiquetado, el modelo genera máscaras preliminares que un anotador humano revisa y corrige, reduciendo el tiempo de etiquetado por imagen.
- **Seguimiento de objetos en vídeo**: el módulo de memoria de SAM 2 permite propagar una máscara inicial a lo largo de los fotogramas, útil en herramientas de postproducción o análisis de vídeo.
- **Aplicaciones móviles o web offline**: al ser ONNX y ocupar 0,1 GB en total, el modelo puede empaquetarse en aplicaciones que requieren inferencia sin conexión y sin GPU dedicada.
- **Segmentación interactiva en asistentes de imagen**: integrado en un editor, el usuario hace clic sobre una región y el modelo refina la máscara en sucesivas iteraciones con prompts adicionales.
- **Preprocesado para visión por computador**: las máscaras generadas sirven como entrada para modelos posteriores de clasificación, detección o análisis de imágenes médicas o de satélite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de segmentación (como mIoU o J&F en los conjuntos de SA-V o MOSE) ni comparativas con el modelo base en formato PyTorch.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita. El codificador pesa 109,47 MB y el decodificador 16,52 MB en disco; en memoria, la inferencia en ONNX Runtime suele requerir entre 1 y 3 GB de RAM/VRAM según la resolución de entrada, aunque este dato no está confirmado en la información proporcionada.
- **GPU recomendadas**: no disponible. Al ser un modelo ONNX de tamaño reducido (variante Tiny), es apto para ejecución en CPU mediante ONNX Runtime.
- **Compatibilidad con GPU de consumo**: previsiblemente sí, dado el tamaño de los ficheros, pero no se especifican modelos concretos (RTX 4090, etc.) en la información disponible.
- **Opciones de despliegue**: ONNX Runtime (CPU o GPU), integración en aplicaciones de escritorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de segmentación.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| DimQ1/sam2.1-hiera-tiny-onnx | no disponible (variante Tiny) | no aplica | Segmentacion de imagen y video | Apache-2.0 | ONNX |
| facebook/sam2.1-hiera-tiny | no disponible (variante Tiny) | no aplica | Segmentacion de imagen y video | Apache-2.0 | PyTorch (safetensors/checkpoint) |
| SAM 2 (variantes mayores, p. ej. Hiera Large) | no disponible en esta ficha | no aplica | Segmentacion de imagen y video | Apache-2.0 | PyTorch |
| SAM (v1) original de Meta | no disponible en esta ficha | no aplica | Segmentacion de imagen | Apache-2.0 | PyTorch |

La diferencia principal frente al modelo base `facebook/sam2.1-hiera-tiny` es el formato: esta distribución ofrece ficheros ONNX listos para ONNX Runtime, mientras que el original se distribuye en formato PyTorch. No se dispone de datos de rendimiento comparativo entre ambos formatos en la información proporcionada.

## Limitaciones y advertencias

- **No es una release oficial**: la model card indica explícitamente que se trata de una copia sin cambios de exportaciones existentes y no de una publicación oficial del proyecto SAM 2 de Meta.
- **Riesgo de alucinación en máscaras**: como todo modelo de segmentación, puede producir máscaras imprecisas o fragmentadas en objetos ambiguos, oclusión parcial o imágenes de baja calidad; no se han publicado métricas que cuantifiquen este riesgo.
- **Sin datos de entrenamiento ni evaluación**: no se detalla el dataset de entrenamiento ni resultados de benchmarks, lo que dificulta evaluar su comportamiento en dominios específicos (médico, satelital, etc.).
- **Limitaciones de resolución y dominio**: no se especifica la resolución máxima de entrada ni el comportamiento en dominios fuera de distribución.
- **Licencia Apache-2.0**: permite uso comercial, pero se recomienda citar el artículo de SAM 2 (arXiv:2408.00714) según indica la model card.
- **Integridad de los ficheros**: se recomienda fijar una versión con tag o hash de commit y verificar los SHA-256 publicados antes de su uso en producción.
- **Sin soporte de texto ni idiomas**: no es aplicable a tareas de NLP; cualquier expectativa de generación de texto o razonamiento queda fuera de su alcance.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DimQ1/sam2.1-hiera-tiny-onnx
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-tiny
- Articulo SAM 2 (arXiv): https://arxiv.org/abs/2408.00714
- Fichero encoder (tag v1.0.0): https://huggingface.co/DimQ1/sam2.1-hiera-tiny-onnx/resolve/v1.0.0/encoder.onnx
