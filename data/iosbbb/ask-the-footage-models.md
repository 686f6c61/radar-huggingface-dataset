# iosbbb/ask-the-footage-models

## Resumen

Ask the Footage es un conjunto de modelos ONNX comprimidos que forman el motor de búsqueda de vídeo de una aplicación de escritorio offline del mismo nombre, desarrollada por el usuario iosbbb. No se trata de un modelo único entrenable, sino de un paquete de componentes especializados que se descargan en el primer arranque de la aplicación: un codificador visión-texto basado en SigLIP2, dos traductores Marian (árabe-inglés y kurdo-inglés), un modelo de reconocimiento de voz Whisper-small, un sistema OCR PaddleOCR y un detector de actividad de voz Silero VAD. El repositorio ocupa 0,9 GB y todos los pesos están cuantizados a int8.

El propósito del conjunto es permitir búsquedas en lenguaje natural sobre el contenido de archivos de vídeo sin conexión a internet: el sistema transcribe el audio, lee el texto en pantalla, detecta la voz y alinea las imágenes con descripciones textuales para que el usuario pueda localizar momentos concretos. Los idiomas cubiertos son inglés, árabe, sorani y badini (kurdo), con traducción al inglés como paso intermedio hacia la consulta.

La relevancia de esta ficha es limitada para quien busque un modelo de propósito general: los archivos no están pensados para cargarse de forma independiente y no existe una API de inferencia documentada. Resulta útil, en cambio, como referencia de arquitectura para pipelines multimodales de búsqueda de vídeo en local y como ejemplo de integración de modelos pequeños cuantizados en una aplicación de escritorio con .NET y ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de modelos: SigLIP2-base (visión-texto), Marian (traducción), Whisper-small (ASR), PaddleOCR PP-OCRv3/v5, Silero VAD v5 |
| Parametros totales | No disponible (suma de varios modelos; el mayor, Whisper-small, ~244 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del componente; Whisper-small procesa ventanas de 30 s) |
| Tipos de cuantizacion | int8 (pesos comprimidos, sufijo `w8` en los archivos) |
| Idiomas soportados | Inglés, árabe, sorani (ckb), badini (kmr) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (comprimido en archivos ZIP) |

## Arquitectura y entrenamiento

El paquete combina cinco familias de modelos con funciones complementarias. SigLIP2-base-patch16-224 actúa como codificador visión-texto y fue ajustado finamente y fusionado por el autor para alinear imágenes de vídeo con frases de búsqueda; se usó SigLIP2-so400m-patch16-384 como profesor durante el entrenamiento del modelo de imagen denominado rb1 (no distribuido). Los traductores son Marian de Helsinki-NLP: opus-mt-ar-en solo se comprimió, mientras que opus-mt-mul-en se ajustó finamente para kurdo sorani y badini. Whisper-small se ajustó sobre Common Voice 22 (CC0) y, en una segunda ronda, sobre FLEURS (CC BY 4.0). PaddleOCR y Silero VAD se usan tal cual se publican, sin modificación.

Los datos de entrenamiento auxiliares se generaron con Qwen3-VL 2B y 4B Instruct (para redactar frases de búsqueda sobre imágenes) y con tencent/Hy-MT3-1.8B (para traducir oraciones). Todo el material de entrenamiento declara licencias CC0, CC BY, BSD, MIT o Apache-2.0. No hay información sobre el número de tokens, la composición exacta del dataset ni sobre si se aplicaron RLHF o DPO. La innovación principal no es algorítmica sino de empaquetado: cuantización int8, verificación SHA-256 de cada archivo y ejecución local mediante ONNX Runtime con Intel OpenVINO sobre .NET 10.

## Capacidades

- Búsqueda de vídeo por lenguaje natural: alinea fotogramas con frases de consulta mediante el codificador SigLIP2 ajustado.
- Transcripción de voz a texto en árabe, kurdo (sorani y badini) e inglés con Whisper-small ajustado.
- Traducción automática de árabe a inglés y de kurdo a inglés para normalizar las consultas.
- Detección de actividad de voz con Silero VAD v5 para omitir segmentos silenciosos o ruidosos antes de la transcripción.
- Reconocimiento óptico de caracteres sobre texto en pantalla (rótulos, nombres de comercio, matrículas) con PaddleOCR en escritura árabe e inglesa.
- Procesamiento completamente offline: no requiere conexión una vez descargados los modelos.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido.
- No se documenta soporte de audio generativo ni de visión generativa; la visión es solo de codificación para búsqueda.

## Casos de uso

- Búsqueda de momentos concretos en archivos de vídeo personales: el usuario escribe una frase y el sistema localiza fotogramas coincidentes mediante SigLIP2, sin subir el material a la nube.
- Indexación de archivo audiovisual en árabe o kurdo: la combinación de Whisper-small ajustado y los traductores Marian permite transcribir y normalizar al inglés para consultas posteriores.
- Análisis de material de vigilancia o periodismo de investigación: el OCR extrae matrículas y rótulos, y el VAD filtra segmentos sin habla para reducir coste de transcripción.
- Digitalización de archivos etnográficos o lingüísticos en sorani y badini: el ajuste fino de opus-mt-mul-en cubre variedades poco representadas en modelos comerciales.
- Herramienta de accesibilidad para revisar vídeos largos: la transcripción con marcas temporales y la búsqueda por texto permiten saltar a fragmentos relevantes sin visionado completo.
- Despliegue en entornos sin conectividad (aulas, organismos públicos, zonas rurales): al ejecutarse con ONNX Runtime en local, no depende de servicios externos ni de claves de API.
- Prototipado de pipelines multimodales en .NET: sirve como ejemplo de integración de SigLIP2, Whisper y Marian con Microsoft.ML.Tokenizers y System.Numerics.Tensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 0,9 GB; tras descomprimir, el espacio en disco será mayor, aunque no se especifica.
- VRAM estimada: no disponible. Al ser modelos pequeños cuantizados a int8, es plausible su ejecución en CPU, pero el autor no publica cifras.
- GPU recomendadas: no disponible. La mención a Intel OpenVINO sugiere optimización para CPU Intel y posibles iGPU; no se documentan requisitos de GPU dedicada.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño de los componentes (SigLIP2-base, Whisper-small, Marian) cabrían en GPUs de consumo, pero no hay datos oficiales.
- Opciones de despliegue: ONNX Runtime con Intel OpenVINO, integrado en la aplicación de escritorio .NET 10. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ask the Footage (este paquete) | Conjunto multimodal de búsqueda de vídeo | No disponible | No disponible | Apache-2.0 | Hugging Face, 0 descargas |
| google/siglip2-base-patch16-224 | Visión-texto | ~375 M | No disponible | Apache-2.0 | Hugging Face |
| openai/whisper-small | ASR | ~244 M | Ventanas de 30 s | Apache-2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-ar-en | Traducción | ~77 M | No disponible | Apache-2.0 | Hugging Face |

La comparación directa con un único modelo alternativo no es posible porque Ask the Footage es un agregado de componentes. Frente a soluciones cerradas de búsqueda de vídeo (como las APIs de transcripción e indexación en la nube), su ventaja es la ejecución offline y la licencia permisiva; su desventaja es la ausencia de benchmarks y de documentación de uso independiente.

## Limitaciones y advertencias

- Los archivos no están pensados para cargarse por separado; el autor indica explícitamente que no deben usarse de forma aislada.
- No hay benchmarks publicados, por lo que el rendimiento real de la búsqueda, la transcripción y la traducción es desconocido.
- El ajuste fino de Whisper-small se limita a árabe, kurdo e inglés; otros idiomas no están cubiertos.
- La cobertura de kurdo se apoya en opus-mt-mul-en ajustado, pero no se documenta la calidad de la traducción para sorani frente a badini.
- Riesgo de alucinación en la transcripción y en la traducción, especialmente en audio con ruido o en variedades dialectales no representadas.
- El OCR se limita a escritura árabe e inglesa; no cubre otras escrituras.
- La aplicación depende de FFmpeg instalado por el usuario, que no forma parte del proyecto ni de la descarga; esto puede afectar a la distribución y al cumplimiento de licencias.
- No se realiza reconocimiento facial ni identificación de personas, según declara el autor.
- La licencia Apache-2.0 permite uso comercial, pero la aplicación en sí y su código no se distribuyen en este repositorio, por lo que las condiciones de uso del software completo no están cubiertas por esta ficha.
- El repositorio no tiene descargas ni likes en el momento de la consulta, lo que sugiere ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iosbbb/ask-the-footage-models
- SigLIP2-base-patch16-224: https://huggingface.co/google/siglip2-base-patch16-224
- SigLIP2-so400m-patch16-384: https://huggingface.co/google/siglip2-so400m-patch16-384
- opus-mt-ar-en: https://huggingface.co/Helsinki-NLP/opus-mt-ar-en
- opus-mt-mul-en: https://huggingface.co/Helsinki-NLP/opus-mt-mul-en
- whisper-small: https://huggingface.co/openai/whisper-small
- PaddleOCR ONNX: https://huggingface.co/monkt/paddleocr-onnx
- Silero VAD: https://github.com/snakers4/silero-vad
- Qwen3-VL-2B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Hy-MT3-1.8B: https://huggingface.co/tencent/Hy-MT3-1.8B
- Fuente Vazirmatn: https://github.com/rastikerdar/vazirmatn
- Fuente Kalam: https://github.com/google/fonts/tree/main/ofl/kalam
