# adriandj3/Liquid-Fusion-VL-2B-LiteRT

## Resumen

Liquid Fusion VL 2B LiteRT es la versión empaquetada para Android del modelo multimodal Liquid Fusion VL 2B, desarrollado por Adrian Ciprian Iancu (adriandj3). Se trata de una fusión de dos modelos de Liquid AI: LFM3-1.7B (texto) y LFM3-VL-2B (visión), combinados en un único modelo de aproximadamente 2B parámetros que ha sido reparado tomando ambos modelos parentales como profesores. El resultado es un modelo vision-lenguaje capaz de leer pantallas, hacer grounding de elementos de interfaz, invocar herramientas y razonar, todo ello ejecutándose de forma local en un teléfono.

La relevancia de esta versión concreta radica en su formato: archivos LiteRT-LM (`.litertlm`) de unos 2,08 GB cada uno, listos para Google AI Edge Gallery y para cualquier aplicación construida sobre LiteRT-LM. El decodificador está cuantizado a 4 bits y el codificador visual se mantiene en float32, con una ventana de contexto de 8192 tokens. Se ofrecen tres variantes según la resolución de lectura de imagen (1024, 768 y 512 píxeles), con distinto equilibrio entre precisión de grounding y velocidad.

El modelo cubre 16 idiomas (incluido el español) y está pensado para casos de uso de agente de interfaz gráfica y computer-use en dispositivos móviles, un nicho donde los modelos de 2B parámetros rara vez ofrecen capacidades multimodales completas. La licencia es lfm1.0 (marcada como "other" en Hugging Face).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de lenguaje + codificador visual), fusion de LFM3-1.7B y LFM3-VL-2B |
| Parametros totales | Aproximadamente 2B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (Gallery limita a 4096 en modelos importados) |
| Tipos de cuantizacion | Decodificador int4 blockwise-32, embedding y proyeccion de salida int8, codificador visual float32 |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | LiteRT-LM (`.litertlm`), tres variantes: quality 1024, everyday 768, fast 512; tamano aproximado 2,08 GB por archivo |

## Arquitectura y entrenamiento

El modelo es una fusión de dos modelos de Liquid AI: LFM3-1.7B para texto y LFM3-VL-2B para visión. La fusión se reparó utilizando ambos modelos parentales como profesores, de modo que el modelo resultante hereda capacidades de ambos. La arquitectura combina un decodificador de lenguaje transformer con un codificador visual; el decodificador se cuantiza a 4 bits (int4 blockwise-32, con tabla de embedding y proyección de salida en int8) mientras que el codificador visual se mantiene en float32 para preservar la precisión en los tokens de imagen.

El proceso de empaquetado para LiteRT siguió la receta oficial de Google para LFM3-VL-2B (litert-samples), con tres modificaciones: lectura de imágenes a resolución nativa en tres tamaños (1024, 768 y 512) en lugar de un único 512×512; contexto ampliado a 8192 tokens en lugar de 4096; y uso de jax 0.12.0.1, ya que la versión 0.12.1 rompe la exportación. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la fusión.

## Capacidades

- Generación de texto y razonamiento multi-paso, con soporte de modo thinking (etiquetas think).
- Comprensión de imágenes y grounding de elementos de interfaz (GUI grounding) sobre capturas de pantalla.
- Agente de interfaz gráfica y computer-use: identificación y localización de elementos para interacción.
- Tool calling / function calling.
- Capacidades multimodales de image-text-to-text.
- Soporte multilingüe en 16 idiomas, incluido el español.
- Ejecución totalmente offline en dispositivo.
- Tres perfiles de resolución de imagen para equilibrar precisión y velocidad.

## Casos de uso

- Agente de interfaz en Android: el modelo puede interpretar capturas de pantalla y localizar botones, iconos y campos de texto para automatizar tareas de navegación en el teléfono, gracias a su capacidad de GUI grounding y a la variante de 1024 píxeles que mejora la lectura de iconos pequeños.
- Automatización de computer-use en movilidad: con tool calling y razonamiento multi-paso, puede encadenar acciones sobre aplicaciones para completar flujos como rellenar formularios o navegar menús, ejecutándose offline.
- Asistencia visual accesible: descripción de imágenes y lectura de pantallas en tiempo real en el dispositivo, útil para usuarios con discapacidad visual, sin enviar datos a la nube.
- Procesamiento de documentos y capturas densas: la variante quality 1024 está pensada para pantallas densas y documentos donde los iconos pequeños importan, con contexto de 8192 tokens para trazas largas.
- Respuestas rápidas en movilidad: la variante fast 512 ofrece el doble de velocidad para casos donde el texto y los botones son grandes, como consultas rápidas o asistentes de voz con imagen.
- Atención al cliente en dispositivo: conversaciones multi-turno con soporte de imagen y contexto de hasta 8192 tokens (4096 en Gallery), sin depender de conectividad.
- Integración en aplicaciones LiteRT-LM: cualquier app construida sobre LiteRT-LM puede incrustar el modelo para tareas de visión y texto local, por ejemplo en asistentes de campo o herramientas de inspección.

## Benchmarks y rendimiento

Resultados de ScreenSpot-v2 mobile reportados por el autor:

| Variante | Imagenes | ScreenSpot-v2 mobile | Texto | Iconos | Velocidad relativa |
|---|---|---|---|---|---|
| quality_1024 | 1024×1024 | 93.6 | 98.3 | 87.2 | 1.0× |
| everyday_768 | 768×768 | 91.4 | 97.9 | 82.5 | 1.5× |
| fast_512 | 512×512 | 83.2 | 91.4 | 72.0 | 2.2× |

Comparativa de referencia en las mismas 501 capturas de pantalla: UI-TARS-7B reporta 96.9 en texto y 89.1 en iconos; UI-TARS-2B reporta 95.2 y 79.1.

Rendimiento medido en Gallery 1.0.23 sobre un POCO X7 Pro:

| Variante | Acelerador | Velocidad de escritura | Primer token | RAM en uso |
|---|---|---|---|---|
| Quality | GPU | 12.9 tok/s | 1.96 s | 5.7 GB |
| Quality | CPU | 9.7 tok/s | 3.12 s | 5.0 GB |
| Everyday | GPU | 12.6 tok/s | 1.94 s | 4.4 GB |
| Everyday | CPU | 11.3 tok/s | 3.21 s | 3.6 GB |
| Fast | GPU | 11.6 tok/s | 1.98 s | 3.6 GB |
| Fast | CPU | 12.0 tok/s | 3.10 s | 3.0 GB |

El autor indica que el modelo es el único de 2B con visión en el podio de los 10 benchmarks comparados, pero los resultados completos están en la página del modelo principal y no se detallan aquí.

## Requisitos de hardware

- VRAM/RAM estimada: entre 3,0 y 5,7 GB de RAM en uso según variante y acelerador (GPU o CPU).
- GPU recomendadas: no se especifican modelos de GPU de escritorio; el modelo está orientado a GPU móviles (medido en POCO X7 Pro).
- Cabe en consumer GPU: no está pensado para GPU de escritorio, sino para ejecución en teléfonos Android mediante LiteRT-LM.
- Opciones de despliegue: Google AI Edge Gallery, LiteRT-LM, aplicaciones Android que integren LiteRT-LM.
- Latencia y throughput: primer token entre 1,94 y 3,21 s; velocidad de escritura entre 9,7 y 12,9 tok/s en el dispositivo medido. La GPU adelanta el primer token aproximadamente 1,6 veces respecto a la CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-v2 texto | ScreenSpot-v2 iconos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Liquid Fusion VL 2B LiteRT (quality) | ~2B | 8192 | 98.3 | 87.2 | lfm1.0 | LiteRT-LM, Android |
| UI-TARS-2B | 2B | no disponible | 95.2 | 79.1 | no disponible | no disponible |
| UI-TARS-7B | 7B | no disponible | 96.9 | 89.1 | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es una fusión de dos modelos parentales; no se detallan en la información disponible los sesgos heredados ni la composición del dataset de reparación.
- Riesgo de alucinación inherente a modelos de 2B parámetros, especialmente en razonamiento largo y en descripciones de imágenes densas.
- Gallery limita los modelos importados a 4096 tokens pese a que los archivos soportan 8192; solo las apps que llaman directamente a LiteRT-LM aprovechan el contexto completo.
- En GPU con poca memoria libre (calidad necesita unos 5,7 GB) el dispositivo puede empezar a hacer swap y ralentizarse mucho; en ese caso conviene usar CPU o la variante everyday.
- La variante fast 512 pierde precisión notable en iconos (72,0 frente a 87,2 de quality), por lo que no es adecuada para pantallas densas.
- En GPUs con el runtime antiguo de Gallery 1.0.23 (0.18.1) la visión puede corromper imágenes en fp16; se recomiendan los archivos `_fp32flag` si aparecen problemas.
- La licencia lfm1.0 puede imponer restricciones para uso comercial; conviene revisar el archivo LICENSE antes de desplegar en producción.
- No se han publicado en la información disponible datos sobre sesgos, evaluación de seguridad ni rendimiento fuera del dominio de GUI grounding.

## Enlaces

- Hugging Face: https://huggingface.co/adriandj3/Liquid-Fusion-VL-2B-LiteRT
- Modelo principal: https://huggingface.co/adriandj3/Liquid-Fusion-VL-2B
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Google AI Edge Gallery: https://github.com/google-ai-edge/gallery
- Receta oficial LFM3-VL-2B: https://github.com/google-ai-edge/litert-samples/tree/main/models/lfm/lfm3_vl_2b
- LinkedIn del autor: https://www.linkedin.com/in/adrian-ciprian-iancu-a2a477391
- GitHub del autor: https://github.com/ArtyomITA
- Hugging Face del autor: https://huggingface.co/adriandj3
