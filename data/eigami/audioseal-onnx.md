# eigami/audioseal-onnx

## Resumen

AudioSeal (ONNX) es una exportación a formato ONNX del generador y detector de marcas de agua de audio AudioSeal, desarrollado originalmente por Meta Platforms (Meta AI) y publicado en el repositorio oficial `facebookresearch/audioseal`. Esta versión concreta la mantiene el usuario eigami y empaqueta los pesos base de 16 bits de la revisión `3c19eba53390776cf2cc9ed5f6c9ac67ce72ecba` en dos grafos ONNX: `generator.onnx` y `detector.onnx`. No es un modelo generativo de audio, sino una herramienta de marcado y verificación pensada para acreditar que un audio ha sido sintetizado por IA.

El modelo resuelve un problema regulatorio y de trazabilidad: incrustar una señal inaudible (watermark) en una pista de audio y poder detectarla después con una probabilidad por trama y la recuperación de los bits del mensaje. Eigami lo usa en su editor de vídeo para marcar cada voz que lee en voz alta como generada por IA, en línea con el artículo 50(2) del Reglamento Europeo de IA (EU AI Act). La exportación se validó comparando los resultados de ONNX Runtime con los de PyTorch con una tolerancia de 5e-6.

La relevancia actual es doble: por un lado, ofrece una vía práctica y ligera (unos 95 MB en total) para cumplir requisitos de transparencia sobre contenido sintético; por otro, al estar en ONNX puede ejecutarse en entornos sin PyTorch, lo que facilita su integración en pipelines de producción y aplicaciones de escritorio. El repo ocupa 0,1 GB y la licencia es MIT, la misma que la del proyecto original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de watermarking de audio (generador y detector) exportada a ONNX; arquitectura interna no detallada en la información disponible |
| Parámetros totales | No disponible (pesos: generador 59.631.410 bytes, detector 35.217.782 bytes) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; entrada de audio a 16 kHz, muestras variables por lotes de 1 canal |
| Tipos de cuantización | Pesos base de 16 bits (según la model card); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (el watermarking es independiente del idioma del audio) |
| Licencia | MIT (copyright Meta Platforms, Inc. and affiliates) |
| Formato de pesos | ONNX (`generator.onnx`, `detector.onnx`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red. Se sabe que AudioSeal consta de dos componentes: un generador que recibe audio mono a 16 kHz con forma `(1, 1, samples)` y un mensaje de 16 bits en formato int64 con forma `(1, 16)`, y devuelve una marca de agua ligeramente más larga que el audio de entrada (en múltiplos de 320 muestras); y un detector que recibe el audio y devuelve una probabilidad por trama de estar marcado, junto con las probabilidades de los 16 bits del mensaje. La exportación a ONNX se realizó con el paquete oficial `audioseal` y PyTorch mediante el script `export.py` incluido en el repositorio.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO, ya que la model card no los menciona y esta ficha se limita a los datos proporcionados. La innovación técnica destacable es la propia exportación verificada: los resultados de ONNX Runtime se compararon con los de PyTorch con una tolerancia de 5e-6, lo que garantiza equivalencia funcional con el modelo original. Los hashes SHA-256 de ambos ficheros están publicados para verificación de integridad.

## Capacidades

- Generación de marcas de agua de audio: incrusta un mensaje de 16 bits en una señal de audio mono a 16 kHz.
- Detección de marcas de agua: devuelve una probabilidad por trama de que el audio esté marcado y las probabilidades de cada uno de los 16 bits del mensaje.
- Verificación de contenido sintético: permite comprobar si una voz ha sido generada por IA, según el criterio descrito en la model card (proporción de tramas con probabilidad superior a 0,5 muy por encima de unas centésimas y coincidencia de bits).
- Ejecución sin PyTorch: al estar en ONNX, puede desplegarse con ONNX Runtime en entornos ligeros.
- Integración en pipelines de edición de vídeo y audio: es el uso previsto por el autor en el editor Eigami.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües en el sentido de un LLM.

## Casos de uso

- Marcado de voces sintéticas en editores de vídeo: el generador incrusta el mensaje `1011001011100101` en cada pista de voz leída en voz alta por IA, de modo que el contenido queda etiquetado de forma verificable y cumple con el artículo 50(2) del EU AI Act.
- Verificación de procedencia de audio en plataformas de contenido: un servicio puede pasar el audio por el detector (remuestreado a 16 kHz mono) y decidir si lo etiqueta como generado por IA antes de publicarlo.
- Moderación y detección de deepfakes de voz: el detector aporta una señal objetiva (probabilidad por trama) que puede combinarse con clasificadores para priorizar revisiones manuales.
- Trazabilidad en cadenas de producción de podcast y audiolibros: cada fragmento narrado por TTS se marca al generarse y se verifica al ensamblarse, detectando sustituciones o ediciones no autorizadas.
- Investigación en robustez de watermarking: al ser una exportación ONNX verificada, permite reproducir experimentos sin depender de PyTorch y comparar resultados entre runtimes.
- Integración en aplicaciones de escritorio y móviles: el tamaño reducido de los grafos (unos 95 MB en total) y la compatibilidad con ONNX Runtime facilitan el despliegue local sin GPU dedicada.
- Auditoría de archivos de audio recibidos de terceros: el detector puede ejecutarse por lotes sobre un repositorio para identificar qué ficheros portan la marca de Eigami.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica aportada es la validación de la exportación: ONNX Runtime reproduce los resultados de PyTorch con una diferencia máxima de 5e-6.

## Requisitos de hardware

- VRAM estimada: no disponible; los grafos suman aproximadamente 95 MB, por lo que la inferencia cabe holgadamente en memoria de CPU.
- GPU recomendadas: no se especifican; al tratarse de una exportación ONNX, puede ejecutarse en CPU con ONNX Runtime y, opcionalmente, en GPU compatibles con los execution providers de ONNX Runtime.
- GPU de consumo: no hay requisitos documentados; por tamaño, cualquier GPU con suficiente memoria para los grafos (muy por debajo de 1 GB) sería suficiente, aunque no se confirma compatibilidad explícita.
- Opciones de despliegue: ONNX Runtime (principal), con posibilidad de usar execution providers de CPU o GPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AudioSeal (ONNX, eigami) | No disponible (95 MB de pesos) | No aplica (audio a 16 kHz) | ONNX | MIT | Hugging Face |
| AudioSeal original (Meta) | No disponible en la información | No aplica | PyTorch | MIT | GitHub `facebookresearch/audioseal`, Hugging Face `facebook/audioseal` |
| Otros sistemas de watermarking de audio | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación principal es con el AudioSeal original de Meta, del que esta versión es una exportación sin cambios funcionales según la model card. No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo ni un LLM: no produce texto, código ni respuestas; solo incrusta y detecta marcas de agua.
- La entrada debe ser audio mono a 16 kHz; es necesario remuestrear y convertir a mono antes de usar el detector.
- El generador devuelve una marca de agua más larga que el audio de entrada (en múltiplos de 320 muestras); hay que recortar las primeras `samples` muestras antes de sumarla.
- La detección se basa en umbrales empíricos (proporción de tramas con probabilidad superior a 0,5 y coincidencia de bits); no se documentan tasas de falsos positivos o negativos.
- No se detalla la robustez frente a compresión con pérdida, remuestreo adicional, filtrado o recorte; son riesgos habituales del watermarking de audio que la model card no cuantifica.
- La licencia MIT permite uso comercial, pero se mantiene el copyright de Meta Platforms, Inc. and affiliates; conviene conservar el aviso de licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en noviembre de 2026; no hay evidencia de uso en producción más allá del editor Eigami.
- No se documentan sesgos conocidos ni riesgos de alucinación en el sentido de los LLM, pero sí existe el riesgo de que un audio marcado pierda la marca tras procesamientos agresivos.

## Enlaces

- Hugging Face: https://huggingface.co/eigami/audioseal-onnx
- Repositorio original de AudioSeal: https://github.com/facebookresearch/audioseal
- Pesos originales: https://huggingface.co/facebook/audioseal (revisión `3c19eba53390776cf2cc9ed5f6c9ac67ce72ecba`)
- Script de exportación: `export.py` incluido en el repositorio de Hugging Face
