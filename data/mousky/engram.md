# Mousky/ENGRAM

## Resumen

ENGRAM es un framework de memoria espacial latente para modelos del mundo de vídeo condicionados por cámara, desarrollado por un equipo académico (Universidad de la Academia China de Ciencias, Universidad de Pekín, Universidad de Jilin, UNSW, Fullive-AI y Universidad de Wuhan) y publicado bajo el identificador de autor Mousky en Hugging Face. Se construye como un fine-tuning del generador de vídeo Wan2.2-TI2V-5B-Diffusers y resuelve dos problemas concretos de los world models actuales: la falta de consolidación de observaciones repetidas en la memoria espacial y la limitación de leer únicamente la superficie más cercana al generar nuevas vistas.

La propuesta técnica combina fusión latente ponderada por fiabilidad y una lectura por capas consciente de oclusiones, de modo que el generador puede acceder a información de varias superficies a medida que cambia la visibilidad. El modelo se adapta con solo 256 escenas de entrenamiento y 2.304 ventanas, lo que lo convierte en un caso interesante de adaptación eficiente de un generador de vídeo preentrenado.

Es relevante ahora porque los world models condicionados por cámara son la base de aplicaciones de exploración 3D, robótica y generación de vídeo consistente, y ENGRAM reporta mejoras medibles de PSNR en síntesis de vistas noveles y en revisitas en bucle cerrado frente a Spatia, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo del mundo de vídeo basado en difusión latente, derivado de Wan2.2-TI2V-5B-Diffusers, con rama lateral de acondicionamiento de memoria espacial latente |
| Parametros totales | No disponible (el repositorio ocupa 18,4 GB; el checkpoint final pesa 12,81 GB) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible; la evaluación usa bloques de 33 fotogramas con stride de 32 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (el modelo genera vídeo; el condicionamiento textual es en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints PyTorch (`.pt`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

ENGRAM parte del transformer de difusión de Wan2.2-TI2V-5B y le añade una rama lateral de acondicionamiento de memoria espacial latente que se entrena en dos etapas. La primera etapa entrena esa rama lateral durante 4.000 actualizaciones; la segunda congela la rama y adapta el transformer completo de vídeo durante 8.000 actualizaciones. El conjunto de adaptación es reducido: 256 escenas de entrenamiento y 2.304 ventanas.

Las innovaciones centrales son dos. Por un lado, la fusión latente ponderada por fiabilidad integra de forma recursiva observaciones geométrica y visualmente compatibles en un espacio latente normalizado por canal, consolidando evidencia repetida en una representación compartida de la escena. Por otro, la lectura por capas consciente de oclusiones expone varias candidatas latentes ordenadas por profundidad, junto con su fiabilidad y disponibilidad en cada celda objetivo, de modo que el generador accede a información de múltiples superficies cuando la visibilidad cambia. Los rayos de cámara explícitos aportan información de punto de vista independiente de la cobertura de memoria, y restricciones de consistencia geométrica guían las actualizaciones. La recuperación de memoria usa una única proyección a resolución latente, evitando el renderizado RGB intermedio y la recodificación con VAE.

## Capacidades

- Generación de vídeo condicionada por cámara a partir de una sola imagen (image-to-video) siguiendo trayectorias de cámara especificadas.
- Mantenimiento de memoria espacial latente persistente para exploración y revisitas de una escena.
- Control de cámara explícito mediante rayos de cámara, independiente de la cobertura de la memoria.
- Síntesis de vistas noveles con consistencia geométrica y visual.
- Generación en bucle cerrado con revisitas, gracias a la consolidación de observaciones repetidas.
- Manejo de oclusiones mediante lectura por capas de múltiples superficies ordenadas por profundidad.
- Condicionamiento textual en inglés (se incluye un paquete de embedding de texto vacío para inferencia sin prompt).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general ni audio.

## Casos de uso

- Reconstrucción y exploración de interiores para inmobiliaria: a partir de una foto de una habitación, el modelo genera recorridos de cámara controlados y revisitas consistentes, útil para visores de vivienda; el paper evalúa precisamente sobre RealEstate10K.
- Generación de vídeo con cámara virtual para cine y publicidad: permite especificar trayectorias de cámara sobre una imagen fija y obtener clips con consistencia 3D, reduciendo la necesidad de rodaje adicional.
- Simulación de entornos para robótica y conducción: el world model puede generar observaciones novedosas de una escena al mover la cámara, como datos sintéticos para entrenar políticas de navegación.
- Prototipado de gemelos digitales de espacios: la memoria latente persistente permite recorrer una escena y volver a puntos ya visitados sin deriva visual, gracias a la fusión ponderada por fiabilidad.
- Evaluación de modelos del mundo: el repositorio incluye receta de evaluación sobre RealEstate10K y WorldScore, por lo que sirve como referencia reproducible para comparar métodos de memoria espacial.
- Creación de contenido para entornos de realidad aumentada o virtual: generar transiciones de cámara consistentes alrededor de un objeto o escena a partir de una única imagen de referencia.
- Investigación en memoria espacial latente: la liberación de checkpoints de ambas etapas (rama lateral y transformer adaptado) permite estudiar el efecto de la fusión y la lectura por capas de forma aislada.

## Benchmarks y rendimiento

| Benchmark | Metrica | ENGRAM | Spatia | Diferencia |
|---|---|---|---|---|
| RealEstate10K (100 escenas de test) | PSNR en síntesis de vistas noveles | No disponible el valor absoluto | No disponible el valor absoluto | +0,82 dB |
| RealEstate10K (100 escenas de test) | PSNR en bucle cerrado | No disponible el valor absoluto | No disponible el valor absoluto | +4,48 dB |
| WorldScore (subconjunto de 200 casos) | Puntuación media | 67,78 | 64,47 (implícito) | +3,31 puntos |

Los valores absolutos de PSNR no se publican en la información disponible; solo se reportan las diferencias frente a Spatia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El checkpoint final pesa 12,81 GB y la rama lateral 5,58 GB, por lo que en precisión nativa se requiere previsiblemente más de 24 GB de VRAM; con cuantización no documentada no puede estimarse con rigor.
- GPU recomendadas: no disponible. Por el tamaño del transformer base (5B) y los checkpoints, se espera que requiera GPUs de clase数据中心 como A100 o H100 para inferencia cómoda; no se confirma compatibilidad con RTX 4090.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: inferencia mediante el script `run.py` del repositorio GitHub de ENGRAM, con dependencias de Wan2.2-TI2V-5B Diffusers, MapAnything y caché de Torch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM, no aplicables directamente a un modelo de difusión de vídeo).
- Latencia y throughput: no disponibles. La receta de evaluación usa bloques de 33 fotogramas, stride de 32, 40 pasos de muestreo y CFG 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / memoria | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ENGRAM | No disponible (base 5B) | Memoria espacial latente persistente con lectura por capas | 67,78 en WorldScore; +0,82 dB PSNR NVS y +4,48 dB en bucle cerrado frente a Spatia | Apache 2.0 | Pesos en Hugging Face, código en GitHub |
| Spatia | No disponible | Memoria espacial con actualizaciones de unión de conjuntos y lectura solo de la superficie más cercana | Referencia de comparación en el paper | No disponible | No disponible en la información proporcionada |
| Wan2.2-TI2V-5B-Diffusers | 5B (modelo base) | Sin memoria espacial persistente documentada | No disponible | No disponible | Hugging Face (Wan-AI) |

## Limitaciones y advertencias

- El modelo solo está documentado para inglés en el condicionamiento textual; no hay evidencia de soporte multilingüe.
- Riesgo de alucinación visual y deriva geométrica en trayectorias de cámara largas o fuera de la distribución de entrenamiento; la adaptación se hizo con solo 256 escenas, lo que limita la generalización a dominios muy distintos.
- La memoria espacial está pensada para escenas estáticas o con cambios limitados; no se documenta manejo de objetos en movimiento.
- Requiere descargar el modelo base Wan2.2-TI2V-5B, MapAnything y una caché de Torch adicional, además de configurar rutas externas en `assets.local.json`; el despliegue no es autocontenido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria ni soporte contrastado.
- Aunque la licencia es Apache 2.0, el modelo base Wan2.2 y MapAnything tienen sus propias licencias que deben verificarse antes de uso comercial.
- No se documentan tipos de cuantización ni formatos GGUF/safetensors, lo que dificulta el despliegue en hardware limitado.
- La evaluación se limita a RealEstate10K y a un subconjunto de 200 casos de WorldScore; no hay benchmarks generales de calidad de vídeo.

## Enlaces

- Hugging Face: https://huggingface.co/Mousky/ENGRAM
- Paper (arXiv): https://arxiv.org/abs/2611.28136
- Página del proyecto: https://wchkoutian.github.io/engram-website
- Código en GitHub: https://github.com/wchkoutian/Engram-release
- Pesos en Hugging Face: https://huggingface.co/Mousky/ENGRAM/tree/main
- Modelo base Wan2.2-TI2V-5B Diffusers: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- MapAnything (Facebook Research): https://github.com/facebookresearch/map-anything
