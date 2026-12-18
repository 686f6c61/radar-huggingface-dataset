# divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx

## Resumen

Este repositorio contiene una cuantización de 8 bits en formato MLX del modelo huihui-ai/Llama-3.3-70B-Instruct-abliterated, que a su vez es una versión "abliterated" (sin las capas de rechazo habituales) del Llama-3.3-70B-Instruct de Meta. El autor de la cuantización es divinetribe, y el objetivo es permitir la ejecución local de un modelo de 70.000 millones de parámetros en hardware Apple Silicon (MacBook con chip M-series) mediante la librería mlx-lm.

El modelo original Llama-3.3-70B-Instruct es un transformer denso de 70B parámetros con una ventana de contexto de 128.000 tokens, orientado a generación de texto, razonamiento, código y conversación multilingüe. La variante abliterated elimina los mecanismos de rechazo del modelo base, lo que lo hace relevante para investigadores que necesitan evaluar el comportamiento sin censura o para aplicaciones donde las restricciones de seguridad del modelo original resultan limitantes.

La cuantización a 8 bits reduce el tamaño del repositorio a 75,0 GB, lo que permite cargar el modelo en Macs con suficiente memoria unificada (64 GB o más). Es una opción práctica para desarrollo local y prototipado en Apple Silicon, aunque no está pensada para despliegue en servidores GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.3) |
| Parametros totales | 70.000 millones (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (modelo base Llama 3.3) |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | en, fr, it, pt, hi, es, th, de |
| Licencia | llama3.3 (Llama 3.3 Community License) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo subyacente es Llama-3.3-70B-Instruct, un transformer denso de 70.000 millones de parámetros desarrollado por Meta. La arquitectura sigue el diseño estándar de Llama 3: atención con RoPE, normalización RMSNorm, activación SwiGLU y atención agrupada por consultas (GQA). El modelo original fue entrenado con datos multilingües y posteriormente ajustado mediante instrucciones y preferencias (RLHF/DPO) para comportamiento conversacional.

La variante abliterated de huihui-ai se obtiene mediante técnicas de "abliteration", que identifican y eliminan las direcciones de activación responsables del rechazo en el modelo, sin necesidad de reentrenamiento completo. Esto preserva la mayor parte de las capacidades del modelo original pero elimina las negativas sistemáticas ante ciertas solicitudes. La cuantización posterior a 8 bits en MLX reduce la precisión de los pesos para disminuir el uso de memoria, con una pérdida de calidad generalmente mínima en modelos de este tamaño.

No se dispone de información detallada sobre el número exacto de tokens de entrenamiento, la composición del dataset ni los detalles específicos del proceso de abliteration en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno en ocho idiomas (inglés, francés, italiano, portugués, hindi, español, tailandés y alemán).
- Razonamiento y resolución de problemas complejos, incluyendo matemáticas y lógica.
- Generación y comprensión de código en múltiples lenguajes de programación.
- Soporte de tool calling y function calling (heredado de Llama-3.3-Instruct).
- Capacidad para agentes y razonamiento multi-paso.
- Comportamiento sin censura (abliterated): el modelo no aplica los filtros de rechazo del modelo original, lo que permite respuestas directas ante solicitudes que el modelo base rechazaría.
- No se mencionan capacidades de visión, audio ni modo de pensamiento explícito en la información disponible.

## Casos de uso

- **Investigación sobre seguridad y alineación**: el modelo permite estudiar el comportamiento de un LLM sin los mecanismos de rechazo, útil para analizar sesgos, riesgos y eficacia de las técnicas de abliteration en entornos controlados de investigación.
- **Desarrollo local en Apple Silicon**: gracias a la cuantización MLX de 8 bits, el modelo puede ejecutarse en MacBook con 64 GB o más de memoria unificada, lo que facilita prototipado y pruebas sin depender de infraestructura cloud.
- **Generación de código en entornos locales**: el modelo hereda las capacidades de programación de Llama-3.3-70B-Instruct y puede integrarse en flujos de trabajo de desarrollo en máquinas Apple para autocompletado, revisión y generación de código.
- **Asistentes conversacionales multilingües**: con soporte para ocho idiomas y 128.000 tokens de contexto, puede gestionar conversaciones largas y documentos extensos en aplicaciones de atención al cliente o asistencia personal.
- **Análisis de documentos extensos**: la ventana de contexto de 128.000 tokens permite procesar informes, contratos o artículos completos en una sola pasada, útil para resumen y extracción de información.
- **Evaluación comparativa de cuantizaciones**: este repositorio sirve como referencia para medir el impacto de la cuantización a 8 bits en MLX frente al modelo en precisión completa u otras cuantizaciones (4 bits, GGUF, etc.).
- **Generación de contenido sin restricciones**: en aplicaciones creativas o de investigación donde las restricciones del modelo original resultan limitantes, la variante abliterated ofrece respuestas más directas, siempre bajo responsabilidad del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM/memoria unificada estimada**: el repositorio ocupa 75,0 GB, por lo que se necesita al menos 80 GB de memoria unificada para cargar el modelo completo con margen para el contexto y el runtime. En la práctica, se recomienda un Mac con 96 GB o 128 GB de memoria unificada para un funcionamiento cómodo.
- **GPU recomendadas**: Apple Silicon con memoria unificada de 64 GB o superior (M1/M2/M3/M4 Max o Ultra). No está diseñado para GPUs NVIDIA convencionales, ya que el formato MLX es específico de Apple.
- **¿Cabe en consumer GPU?**: no en GPUs de consumo con 24 GB (RTX 4090) en su formato MLX. Para GPUs NVIDIA sería necesario usar otras cuantizaciones (por ejemplo, GGUF de 4 bits) del modelo base.
- **Opciones de despliegue**: mlx-lm (librería oficial de MLX para LLM), que permite cargar y ejecutar el modelo en macOS. No se mencionan otras opciones de despliegue en la información disponible.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx | 70B | 128.000 tokens | llama3.3 | MLX safetensors 8-bit | Hugging Face |
| huihui-ai/Llama-3.3-70B-Instruct-abliterated | 70B | 128.000 tokens | llama3.3 | safetensors (precisión completa) | Hugging Face |
| Llama-3.3-70B-Instruct (Meta) | 70B | 128.000 tokens | llama3.3 | safetensors | Hugging Face |
| Llama-3.1-70B-Instruct | 70B | 128.000 tokens | llama3.1 | safetensors | Hugging Face |

La diferencia principal frente al modelo base de huihui-ai es el formato y la cuantización: este repositorio ofrece pesos MLX de 8 bits optimizados para Apple Silicon, mientras que el original está en precisión completa y requiere hardware más potente. Frente a Llama-3.3-70B-Instruct de Meta, la variante abliterated elimina los mecanismos de rechazo, lo que cambia el perfil de seguridad y las respuestas ante solicitudes sensibles.

## Limitaciones y advertencias

- **Sesgos conocidos**: al ser una variante abliterated, el modelo puede generar contenido que el modelo original rechazaría, incluyendo respuestas potencialmente dañinas, sesgadas o inapropiadas. No se han documentado sesgos específicos adicionales en la información disponible.
- **Riesgo de alucinación**: como cualquier LLM de 70B, puede inventar información factual. La cuantización a 8 bits puede introducir ligeras degradaciones en la precisión, aunque generalmente mínimas.
- **Limitaciones de contexto e idioma**: aunque soporta ocho idiomas, el rendimiento puede variar entre ellos; el inglés es el idioma principal de entrenamiento. La ventana de 128.000 tokens es amplia pero finita.
- **Restricciones de licencia**: la Llama 3.3 Community License permite uso comercial con condiciones: si el producto supera 700 millones de usuarios mensuales activos, se requiere licencia adicional de Meta. Además, se debe incluir "Built with Llama" y el aviso de atribución en redistribuciones. El uso debe cumplir la Acceptable Use Policy de Meta.
- **Caveats para producción**: el formato MLX es específico de Apple Silicon, lo que limita el despliegue a macOS. No es adecuado para servidores Linux con GPUs NVIDIA sin reconversión. La naturaleza abliterated del modelo puede plantear problemas legales o de reputación en aplicaciones comerciales sensibles; se recomienda evaluar cuidadosamente su idoneidad.
- **Hardware**: requiere Macs con memoria unificada muy alta (64 GB o más), lo que excluye la mayoría de equipos de consumo.

## Enlaces

- [Hugging Face: divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx](https://huggingface.co/divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx)
- [Modelo base: huihui-ai/Llama-3.3-70B-Instruct-abliterated](https://huggingface.co/huihui-ai/Llama-3.3-70B-Instruct-abliterated)
- [Documentación de Llama 3.3 de Meta](https://www.llama.com/docs/overview)
- [Política de uso aceptable de Llama 3.3](https://www.llama.com/llama3_3/use-policy)
- [Descargas de Llama de Meta](https://www.llama.com/llama-downloads)
