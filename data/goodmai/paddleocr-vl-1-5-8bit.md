# goodmai/PaddleOCR-VL-1.5-8bit

## Resumen
PaddleOCR-VL-1.5-8bit es una versión cuantizada a 8 bits en formato MLX del modelo PaddleOCR-VL-1.5, un modelo de visión-lenguaje especializado en OCR y análisis de documentos. Lo publica el usuario goodmai en Hugging Face, y se deriva del modelo base baidu/ERNIE-4.5-0.3B-Paddle, sobre el que la model card también indica un modelo base PaddlePaddle/PaddleOCR-VL-1.5. El problema que resuelve es la extracción estructurada de información a partir de imágenes de documentos: texto, disposición, tablas, fórmulas, gráficos y sellos.

Es relevante para desarrolladores que trabajan en Apple Silicon, porque la cuantización a 8 bits en MLX permite ejecutar un modelo de OCR y document parsing de forma local en macOS sin depender de servicios en la nube. El repositorio ocupa 1,1 GB y la licencia es Apache 2.0, lo que facilita su integración en productos comerciales. La model card no detalla la arquitectura interna ni los datos de entrenamiento del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de visión-lenguaje basado en ERNIE-4.5-0.3B-Paddle según el campo base_model) |
| Parámetros totales | No disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño del repo) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bits (formato MLX) |
| Idiomas soportados | Inglés, chino, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (conversión MLX) |

## Arquitectura y entrenamiento
La información disponible no describe la arquitectura interna del modelo más allá de su condición de modelo de visión-lenguaje para image-to-text. La model card indica que se trata de una conversión a formato MLX realizada con mlx-vlm versión 0.3.10 a partir de PaddlePaddle/PaddleOCR-VL-1.5, y que el modelo base declarado es baidu/ERNIE-4.5-0.3B-Paddle. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de esta publicación concreta es la cuantización a 8 bits en MLX, orientada a la ejecución local en Apple Silicon mediante la librería mlx-vlm y la herramienta Basalt. No se han publicado detalles sobre mecanismos de atención, decodificación especulativa u otras optimizaciones del modelo original.

## Capacidades
- Generación de texto a partir de imágenes (image-to-text) con pipeline image-text-to-text.
- OCR y extracción de texto en documentos.
- Análisis de disposición (layout) de documentos.
- Extracción de tablas.
- Reconocimiento de fórmulas.
- Interpretación de gráficos.
- Detección de sellos.
- Tareas de spotting (localización de texto en la imagen).
- Soporte multilingüe, con inglés y chino declarados explícitamente.
- Conversación multi-turno (etiqueta conversational).
- Ejecución local en Apple Silicon mediante MLX.
- Integración con servidores compatibles con OpenAI, Anthropic y MCP a través de Basalt.

## Casos de uso
- Digitalización de facturas y recibos: el modelo puede extraer texto, tablas y sellos de imágenes de documentos financieros, lo que permite alimentar sistemas de contabilidad con datos estructurados sin servicios externos.
- Procesamiento de documentos académicos: la capacidad de reconocer fórmulas y gráficos lo hace adecuado para convertir artículos en PDF o imágenes a texto estructurado para bases de conocimiento.
- Automatización de archivos administrativos: el análisis de layout y la detección de sellos permiten clasificar y validar documentos oficiales en flujos de gestión documental.
- Extracción de tablas para análisis de datos: el modelo puede convertir tablas impresas o escaneadas en representaciones estructuradas que se integren en pipelines de datos.
- OCR local en macOS para privacidad: al ejecutarse con MLX en Apple Silicon, permite procesar documentos sensibles sin enviar imágenes a la nube, usando mlx-vlm o Basalt.
- Integración en agentes y asistentes: gracias a las etiquetas conversational y al soporte de MCP en Basalt, el modelo puede actuar como herramienta de lectura de documentos dentro de un agente más amplio.
- Soporte a la accesibilidad: conversión de imágenes de documentos en texto legible para lectores de pantalla o sistemas de síntesis de voz.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,1 GB en cuantización de 8 bits, lo que da una referencia del espacio en disco, no de memoria en ejecución.
- GPU recomendadas: no disponible; el modelo está orientado a Apple Silicon mediante MLX.
- Cabe en GPU de consumo: no hay datos para GPUs NVIDIA; para Apple Silicon, la model card indica ejecución local en macOS con MLX.
- Opciones de despliegue: mlx-vlm (Python), Basalt (macOS, Swift 6.4, Apple Silicon), y servidores compatibles con OpenAI, Anthropic y MCP a través de Basalt.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se dispone de datos de rendimiento del modelo ni de especificaciones detalladas de alternativas en la información proporcionada. Se indica a continuación lo que se conoce de cada uno:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| goodmai/PaddleOCR-VL-1.5-8bit | No disponible | No disponible | Apache 2.0 | Hugging Face, formato MLX 8 bits |
| PaddlePaddle/PaddleOCR-VL-1.5 | No disponible | No disponible | No disponible | Modelo original referenciado en la model card |
| mlx-community/PaddleOCR-VL-1.5-8bit | No disponible | No disponible | No disponible | Upstream de la conversión MLX |

No se han encontrado en la información disponible otros modelos comparables de OCR o document parsing con datos verificables.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; al ser un modelo de extracción de texto, conviene validar las salidas en documentos críticos.
- Limitaciones de contexto o idioma: los idiomas declarados son inglés, chino y multilingüe, pero no se detalla la cobertura real por idioma ni la longitud de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card advierte de que cada repositorio de modelo tiene su propia licencia de pesos.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño del repositorio.
- El modelo está orientado a Apple Silicon y MLX; no se documenta soporte para GPUs NVIDIA ni para otros backends.
- La model card está parcialmente en ruso y contiene enlaces a herramientas de terceros (Basalt) cuya fiabilidad no se ha verificado.
- No se han publicado benchmarks, por lo que el rendimiento real frente a alternativas es desconocido.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/goodmai/PaddleOCR-VL-1.5-8bit
- Modelo original referenciado: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.5
- Upstream MLX: https://huggingface.co/mlx-community/PaddleOCR-VL-1.5-8bit
- Modelo base declarado: https://huggingface.co/baidu/ERNIE-4.5-0.3B-Paddle
- Basalt v0.11.0: https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Basalt v0.23.0: https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Web de Basalt: https://bas-alt.vercel.app
- Agent Index (llms.txt): https://bas-alt.vercel.app/llms.txt
- ModelScope Index: https://www.modelscope.ai/models/goodmai/Basalt
- Lanzador de Basalt: https://goodmai-run-with-basalt.static.hf.space/
