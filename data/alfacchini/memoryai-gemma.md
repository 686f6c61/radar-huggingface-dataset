# alfacchini/memoryai-gemma

## Resumen

`alfacchini/memoryai-gemma` es un repositorio de empaquetado publicado por el usuario alfacchini que recopila copias sin modificar de diversos artefactos de la familia Gemma de Google en formatos LiteRT/TFLite, destinados a que la aplicación MemoryAI (Android e iPhone) pueda descargarlos sin requerir una cuenta de Hugging Face. No se trata de un modelo entrenado por el autor, sino de un espejo de ficheros publicados originalmente por `litert-community` y `google`, con hashes SHA-256 verificables para cada uno.

El repositorio agrupa tres tipos de artefactos: el modelo de embeddings `embeddinggemma-300m` en formato TFLite con precision mixta y cuatro longitudes de secuencia (256, 512, 1024 y 2048), dos variantes de `gemma-3-270m-it` y `Gemma3-1B-IT` en formato `.task` y `.litertlm`, y las variantes `gemma-3n-E2B-it-int4` y `gemma-3n-E4B-it-int4` en formato `.task`. El tamaño total del repositorio es de 10,3 GB.

Su relevancia es operativa más que técnica: sirve como distribución autocontenida de modelos on-device para una app móvil concreta, con licencia Gemma y las restricciones de uso asociadas. Cualquier evaluación del modelo subyacente debe hacerse sobre los repositorios originales de Google y litert-community, no sobre este espejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia Gemma (transformer) en artefactos LiteRT/TFLite; no se detalla por fichero en la información disponible |
| Parametros totales | Variable según artefacto: 300M (embeddinggemma), 270M (gemma-3-270m-it), 1B (Gemma3-1B-IT), 2B efectivos (gemma-3n-E2B-it), 4B efectivos (gemma-3n-E4B-it) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma general; los artefactos de embeddings cubren secuencias de 256, 512, 1024 y 2048 tokens; el artefacto `Gemma3-1B-IT_seq128_q8_ekv4096.task` sugiere ventana de 128 con caché KV de 4096 |
| Tipos de cuantizacion | Mixed precision (TFLite), q8, q4, int4 (según fichero) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Gemma Terms of Use (https://gemma.ai/resources/terms) |
| Formato de pesos | TFLite (`.tflite`), LiteRT `.task`, `.litertlm`, SentencePiece (`.model`) |

## Arquitectura y entrenamiento

El repositorio no entrena ni modifica modelos: redistribuye ficheros byte a byte idénticos a los publicados en sus fuentes originales. Los artefactos pertenecen a tres familias distintas de la línea Gemma de Google: el modelo de embeddings `embeddinggemma-300m` (300M parámetros, exportado a TFLite en precisión mixta con distintas longitudes de secuencia), los modelos de chat `gemma-3-270m-it` y `Gemma3-1B-IT` (exportados en formatos LiteRT `.task` y `.litertlm` con cuantizaciones q8 y q4), y los modelos `gemma-3n-E2B-it` y `gemma-3n-E4B-it` en cuantización int4 para LiteRT.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset, técnicas de alineación (RLHF/DPO) ni innovaciones técnicas específicas en la información proporcionada. Dichos detalles deben consultarse en las model cards de los repositorios originales de Google y litert-community.

## Capacidades

- Generación de texto conversacional en los artefactos de la familia Gemma 3 y Gemma 3n incluidos (270M, 1B, E2B, E4B).
- Generación de embeddings de texto mediante `embeddinggemma-300m`, con soporte para secuencias de hasta 2048 tokens.
- Ejecución on-device en Android e iPhone mediante LiteRT/TFLite, sin necesidad de conexión a servidores externos.
- Descarga directa desde una aplicación móvil sin requerir cuenta de Hugging Face, gracias a la exposición pública de los ficheros.
- Verificación de integridad mediante hashes SHA-256 documentados para cada artefacto.
- No se documentan en la información disponible capacidades específicas de tool calling, agentes, visión, audio o modo de razonamiento extendido para estos artefactos concretos.

## Casos de uso

- Distribución on-device para aplicaciones móviles: MemoryAI utiliza este repositorio como CDN de modelos Gemma para que los usuarios de Android e iPhone descarguen los pesos sin autenticación previa en Hugging Face.
- Búsqueda semántica local: `embeddinggemma-300m` en TFLite permite generar embeddings de hasta 2048 tokens en el dispositivo para indexar y recuperar notas o recuerdos del usuario sin enviar datos a la nube.
- Chat local de bajo consumo: `gemma-3-270m-it` en q8 (aproximadamente 304 MB) es adecuado para respuestas rápidas en dispositivos con recursos limitados.
- Asistente conversacional en el dispositivo: `Gemma3-1B-IT` en q8 o q4 permite mantener conversaciones multi-turno con una ventana gestionada mediante caché KV (hasta 1280 o 4096 posiciones según artefacto).
- Procesamiento en dispositivos de gama media-alta: `gemma-3n-E2B-it` y `gemma-3n-E4B-it` en int4 ofrecen mayor calidad de generación manteniendo el despliegue local en móviles.
- Auditoría y reproducibilidad de despliegues: los hashes SHA-256 permiten verificar que los modelos cargados en producción coinciden exactamente con los publicados por Google y litert-community.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (según tamaño de fichero): aproximadamente 180-196 MB para los artefactos de embeddings, 304 MB para `gemma3-270m-it-q8`, 694 MB para `Gemma3-1B-IT_q4` y 1,02 GB para `Gemma3-1B-IT_seq128_q8`.
- `gemma-3n-E2B-it-int4` requiere unos 3,14 GB y `gemma-3n-E4B-it-int4` unos 4,41 GB de almacenamiento y memoria de trabajo comparable.
- Diseñado para ejecución en dispositivos móviles (Android e iPhone) mediante LiteRT; no se especifican GPU recomendadas para servidor (A100, H100, RTX 4090).
- Opciones de despliegue: LiteRT/TFLite en Android e iOS; para inferencia en servidor habría que acudir a los repositorios originales de Gemma y usar vLLM, llama.cpp, Ollama o TGI con los pesos originales.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alfacchini/memoryai-gemma` (espejo LiteRT) | 270M a 4B según artefacto | Hasta 2048 en embeddings; variable en chat | Gemma Terms of Use | Hugging Face, sin autenticación para descarga |
| `litert-community/embeddinggemma-300m` | 300M | 256/512/1024/2048 | Gemma Terms of Use | Hugging Face |
| `litert-community/Gemma3-1B-IT` | 1B | No disponible | Gemma Terms of Use | Hugging Face |
| `google/gemma-3n-E2B-it-litert-preview` | 2B efectivos | No disponible | Gemma Terms of Use | Hugging Face |
| `google/gemma-3n-E4B-it-litert-preview` | 4B efectivos | No disponible | Gemma Terms of Use | Hugging Face |

La diferencia principal respecto a los originales es que este repositorio agrupa todos los artefactos en un único punto de descarga sin autenticación, pensado para la app MemoryAI. En parámetros, contexto y rendimiento los artefactos son idénticos a los de sus fuentes.

## Limitaciones y advertencias

- No es un modelo propio: cualquier uso debe atenerse a la Gemma Terms of Use y a la Gemma Prohibited Use Policy (sección 3.2).
- El repositorio no está afiliado a Google; Gemma es una marca registrada de Google LLC.
- No se documentan idiomas soportados, sesgos conocidos ni comportamiento frente a alucinaciones en la información disponible.
- El autor advierte de que los ficheros son copias sin modificar; cualquier corrección o actualización debe obtenerse de los repositorios originales.
- La verificación de integridad depende de que el usuario compruebe los SHA-256 listados; no hay firma criptográfica adicional documentada.
- Al ser artefactos LiteRT/TFLite orientados a móvil, no son directamente compatibles con pipelines de servidor estándar (vLLM, TGI) sin conversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no existe validación comunitaria extensa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alfacchini/memoryai-gemma
- Términos de uso de Gemma: https://gemma.ai/resources/terms
- Política de uso prohibido: https://gemma.ai/resources/prohibited-use/
- Fuente de embeddings: https://huggingface.co/litert-community/embeddinggemma-300m
- Fuente de gemma-3-270m-it: https://huggingface.co/litert-community/gemma-3-270m-it
- Fuente de Gemma3-1B-IT: https://huggingface.co/litert-community/Gemma3-1B-IT
- Fuente de gemma-3n-E2B-it: https://huggingface.co/google/gemma-3n-E2B-it-litert-preview
- Fuente de gemma-3n-E4B-it: https://huggingface.co/google/gemma-3n-E4B-it-litert-preview
