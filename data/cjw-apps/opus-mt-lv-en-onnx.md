# cjw-apps/opus-mt-lv-en-onnx

## Resumen

`cjw-apps/opus-mt-lv-en-onnx` es una exportación a formato ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-lv-en`, desarrollado originalmente por el Language Technology Research Group de la Universidad de Helsinki dentro del proyecto OPUS-MT. El modelo traduce texto de letón (lv) a inglés (en) y se distribuye empaquetado para su uso con transformers.js, lo que permite ejecutar la traducción de forma totalmente local y sin conexión en aplicaciones de escritorio y web.

La relevancia de esta ficha radica en que se trata de una conversión de formato, no de un modelo nuevo: los pesos son los originales de OPUS-MT y el autor de la exportación solo ha cambiado el contenedor (de PyTorch a ONNX) para integrarlo en su aplicación TTS Voice Studio para Windows. Esto lo convierte en una opción práctica para desarrolladores que necesiten traducción letón-inglés embebida en un cliente ligero, sin depender de una API externa ni de un backend con GPU.

Arquitectura Marian (transformer encoder-decoder), modelo de traducción unidireccional con licencia CC BY 4.0 y un tamaño de repositorio de 0,4 GB en precisión completa (sin cuantizar). No hay datos publicados sobre número de parámetros ni longitud de contexto en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder, text2text-generation) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportacion en precision completa, sin cuantizar) |
| Idiomas soportados | leton (lv) a ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`encoder_model.onnx`, `decoder_model_merged.onnx` con past key values), ONNX IR 9 |

## Arquitectura y entrenamiento

El modelo subyacente es un Marian NMT, la arquitectura de traducción neuronal desarrollada por el grupo de Helsinki y descrita en el paper de OPUS-MT presentado en EAMT 2020 (Tiedemann y Thottingal). Se trata de un transformer encoder-decoder estándar orientado a traducción automática, con vocabulario y tokenizador propios del par lv-en copiados sin cambios desde el modelo original.

La exportación a ONNX se realizó con Hugging Face Optimum bajo la tarea `text2text-generation-with-past`, lo que incluye la gestión de past key values para decodificación autorregresiva eficiente. El autor declara haber verificado la equivalencia con el modelo PyTorch original: los mismos token ids y las mismas traducciones greedy en frases de prueba. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus ni si hubo etapas de RLHF o ajuste fino posteriores, más allá de lo que documenta el proyecto OPUS-MT original.

## Capacidades

- Traducción automática unidireccional de letón a inglés.
- Generación de texto secuencia a secuencia (pipeline `translation`).
- Decodificación autorregresiva con past key values (modelo `decoder_model_merged.onnx`).
- Ejecución local y offline mediante transformers.js y ONNX Runtime.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al par lv-en; no traduce otros idiomas.

## Casos de uso

- Traducción integrada en aplicaciones de escritorio: el modelo se puede empaquetar dentro de una app Windows (como hace TTS Voice Studio) para traducir texto letón a inglés sin conexión, usando transformers.js y ONNX Runtime en el cliente.
- Procesamiento por lotes de documentos en letón: útil para convertir corpus, artículos o informes en letón a inglés en pipelines ETL locales, dado que el modelo es pequeño (0,4 GB) y no requiere GPU.
- Subtitulado y localización de contenido: traducción de subtítulos o guiones en letón a inglés en herramientas de edición, con la ventaja de que todo el procesamiento ocurre en la máquina del usuario.
- Preprocesamiento para pipelines de NLP: traducción de texto letón a inglés antes de pasarlo a modelos de análisis de sentimiento, clasificación o extracción de información que solo funcionan bien en inglés.
- Traducción en entornos con restricciones de privacidad: al ejecutarse offline, es adecuado para textos sensibles que no pueden enviarse a servicios en la nube.
- Prototipado rápido en navegador: gracias al formato ONNX y transformers.js, se puede desplegar una demo de traducción lv-en en una página web sin backend.
- Asistencia a la lectura: integración en lectores o extensiones que traduzcan al vuelo contenido letón a inglés para usuarios que no dominan el idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del repositorio (0,4 GB en precisión completa), la huella en memoria es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria libre debería ser suficiente; también funciona en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en iGPU.
- Opciones de despliegue: transformers.js con ONNX Runtime (Web/Node), ONNX Runtime nativo; no se documenta soporte directo para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje generativo general sino un NMT Marian.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cjw-apps/opus-mt-lv-en-onnx | no disponible | no disponible | lv a en | CC BY 4.0 | ONNX |
| Helsinki-NLP/opus-mt-lv-en | no disponible | no disponible | lv a en | CC BY 4.0 | PyTorch (safetensors/bin) |
| Helsinki-NLP/opus-mt-en-lv | no disponible | no disponible | en a lv | CC BY 4.0 | PyTorch (safetensors/bin) |

La diferencia principal frente al modelo original de Helsinki-NLP es el formato (ONNX frente a PyTorch) y el ecosistema de ejecución (transformers.js frente a transformers). El modelo en-lv es la dirección inversa y no es un sustituto directo. No se dispone de datos comparativos de calidad de traducción entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo unidireccional: solo traduce de letón a inglés; no sirve para la dirección inversa.
- Sesgos conocidos: no documentados en la información disponible, pero al ser un NMT entrenado con corpus OPUS puede heredar sesgos de dominio y de género presentes en los datos.
- Riesgo de alucinación: en traducción automática, puede producir traducciones fluidas pero incorrectas en frases ambiguas, terminología especializada o texto fuera de dominio.
- Limitaciones de contexto e idioma: no se documenta la longitud máxima de secuencia; textos largos pueden requerir segmentación.
- Restricciones de licencia: CC BY 4.0 permite uso comercial siempre que se atribuya a los autores originales (Universidad de Helsinki, proyecto OPUS-MT) según el bibtex incluido en la model card.
- Caveat para producción: el autor solo declara equivalencia con el modelo PyTorch en frases de prueba con decodificación greedy; no hay evaluación a gran escala publicada de esta exportación concreta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de su fiabilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cjw-apps/opus-mt-lv-en-onnx
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-lv-en
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Paper OPUS-MT (EAMT 2020): https://aclanthology.org/2020.eamt-1.21/
- Hugging Face Optimum (exportación ONNX): https://huggingface.co/docs/optimum
- transformers.js: https://huggingface.co/docs/transformers.js
- Proyecto OPUS: https://opus.nlpl.eu/
