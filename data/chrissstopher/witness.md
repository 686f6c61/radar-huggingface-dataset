# Chrissstopher/witness

## Resumen
Witness es un paquete de modelos de síntesis de voz (text-to-speech) publicado por el usuario Chrissstopher, que reempaqueta los pesos de la familia Chatterbox de Resemble AI en un formato propietario denominado `.cbw`, pensado para ser consumido por la aplicación Witness. No es un modelo entrenado desde cero: el autor indica explícitamente que "no se entrenó ningún modelo para esta página", sino que se han convertido, reordenado y cuantizado pesos de Chatterbox (v2, v3), Chatterbox Turbo, Chatterbox Nano y los modelos multilingües específicos de idioma (zh-cmn, pt-br, hi, es-es, es-mx-latam, pt-pt).

El repositorio ocupa 28,1 GB e incluye componentes separados: modelos de lenguaje (`t3*.cbw`), modelos de flujo (`flow*.cbw`), vocoders (`vocoder*.cbw`), codificador de voz (`voice*.cbw`), watermarking Perth (`watermark.cbw`, `detector.cbw`) y utilidades de tokenización para chino (`zh.cbw`). Su relevancia práctica reside en la portabilidad del stack completo de Chatterbox a Vulkan y Metal con el watermark Perth siempre activo, aunque el formato no es compatible con las librerías estándar de Hugging Face.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en Chatterbox (modelo de lenguaje T3 + modelo de flujo + vocoder); detalles internos no disponibles |
| Parametros totales | no disponible (repo total 28,1 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Formato propietario `.cbw`; se mencionan pesos en 16 bits y descomposición de números en "partes" (split) para algunos modelos; no disponible la lista de niveles de cuantización |
| Idiomas soportados | ar, da, de, el, en, es, fi, fr, he, hi, it, ja, ko, ms, nl, no, pl, pt, ru, sv, sw, tr, zh (23 idiomas, con variantes es-es, es-mx-latam, pt-br, pt-pt, zh-cmn) |
| Licencia | MIT y otros (mit-and-others); vocabulario con Modified MIT; componentes BSD/ISC; detalles en LICENSES.txt |
| Formato de pesos | `.cbw` (propietario de Witness); procede de safetensors de ResembleAI |

## Arquitectura y entrenamiento
La arquitectura corresponde a la familia Chatterbox de Resemble AI: un modelo de lenguaje autorregresivo T3 que genera tokens de habla a partir de texto, seguido de un modelo de flujo que convierte tokens en espectrograma y un vocoder que lo transforma en audio muestra a muestra. El repo incluye variantes `t3-v2`, `t3-v3`, `t3` (inglés), `t3-zh-cmn`, `t3-pt-br`, `t3-hi`, `t3-es-es`, `t3-es-mx-latam`, `t3-pt-pt`, `turbo` (con vocabulario propio) y `nano`. Los "flow" son `flow.cbw` (basado en `s3gen.safetensors`) y `flow_turbo.cbw` (dos pasos, `s3gen_meanflow.safetensors`).

No hubo entrenamiento en este repositorio: las transformaciones documentadas incluyen reordenación de tensores, mezcla de pesos y normas (vocoder), conversión a 16 bits (`t3.cbw`), descomposición de números en partes equivalentes (`t3-v3-split.cbw` y versión Metal), y tablas auxiliares para la transformada de Fourier, remuestreo y codificación del watermark Perth. La voz se obtiene de una grabación mediante un tokenizador de habla, speaker encoder y voice encoder (`voice.cbw`), con una ventana de 400 números para Turbo y Nano (`voice_turbo.cbw`).

## Capacidades
- Síntesis de voz (TTS) multilingüe en 23 idiomas, incluyendo variantes regionales de español (es-es, es-mx-latam) y portugués (pt-br, pt-pt).
- Clonación de voz a partir de un audio de referencia (`voice.cbw`).
- Modelos específicos por idioma para mandarín, hindi y portugués, además de los modelos multilingües generados para 23 lenguas.
- Variantes de eficiencia: Turbo (flujo en dos pasos) y Nano (presumiblemente pensados para menor huella de cómputo; tamaños exactos no disponibles).
- Watermarking obligatorio con Perth: `watermark.cbw` inserta la marca y `detector.cbw` la detecta.
- Tokenización de chino mediante `zh.cbw` (spacy-pkuseg, tablas de caracteres Cangjie).
- Gestión automática de componentes: el comando `witness get v3` descarga lo necesario; salida en WAV (`-o archivo.wav`).
- Aceleración por Vulkan (tarjetas gráficas) y Metal (GPU de Mac) mediante archivos `-split`.

## Casos de uso
- Audiolibros y narración en español peninsular: usar `t3-es-es.cbw` junto con `flow_turbo.cbw` y `vocoder-v3.cbw` para sintetizar capítulos largos desde texto, aprovechando la variante regional específica para una prosodia más natural.
- Atención al cliente con voz personalizada: clonación de voz mediante `voice.cbw` a partir de locuciones de marca para mantener consistencia en respuestas automáticas, con watermark Perth que permite auditar el contenido generado.
- Localización de vídeos y podcasts: un mismo texto puede renderizarse en 23 idiomas con `t3-v3.cbw` o con modelos por idioma, reduciendo coste frente a doblaje humano.
- Accesibilidad y lectura de pantalla: integración en aplicaciones de lectura que conviertan texto de documentos, noticias o correos en audio con voces clonadas del propio usuario.
- Generación de voz para personajes de videojuego: combinar múltiples referencias de voz y las variantes Turbo/Nano para diálogos dinámicos en tiempo de ejecución en GPUs de consumo.
- Prototipado en macOS con Metal: usar los archivos de `metal/` para experimentar con TTS clonado en ordenadores Apple sin infraestructura CUDA.
- Comprobación de procedencia de audio: usar `detector.cbw` para verificar si una grabación sintetizada contiene la marca Perth, útil en flujos de moderación de contenido.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible numéricamente; el repo completo ocupa 28,1 GB, pero cada inferencia carga solo los componentes necesarios (`witness get v3`), por lo que la huella es fraccionaria.
- GPU recomendadas: no disponibles datos concretos; se mencionan soporte explícito para Vulkan (tarjetas gráficas discreta) y Metal (Mac), lo que implica compatibilidad con GPUs de consumo y Apple Silicon.
- Cabe en GPU de consumo: presumiblemente sí para modelos Nano y Turbo, aunque no se especifican modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: exclusivamente la aplicación Witness (`witness get v3`, `witness "texto" -o salida.wav`). La model card indica que Chatterbox y otras herramientas no pueden leer los archivos `.cbw`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Witness (Chrissstopher) | Paquete TTS Chatterbox reconvertido | 23 | `.cbw` propietario | MIT y otros | Hugging Face (repo `Chrissstopher/witness`) |
| Chatterbox (ResembleAI) | TTS original con clonación de voz | inglés y familia multilingüe | safetensors | MIT u otras según variante | Hugging Face (oficial ResembleAI) |
| Chatterbox Turbo / Nano | Variantes de eficiencia de Chatterbox | según variante | safetensors | MIT | Hugging Face (oficial ResembleAI) |
| Chatterbox Multilingual (es-es, es-mx-latam, etc.) | Variantes regionales | un idioma por modelo | safetensors | MIT | Hugging Face (oficial ResembleAI) |

## Limitaciones y advertencias
- No es un modelo original: es un repaquete no afiliado a Resemble AI; la calidad heredada es la de los modelos Chatterbox subyacentes.
- Los archivos `.cbw` solo los lee Witness; no son compatibles con librerías estándar de Hugging Face, vLLM, llama.cpp ni otras herramientas de inferencia TTS.
- El watermark Perth siempre se inserta en el audio generado; no es opcional dentro de Witness.
- Licencia "mit-and-others": las condiciones por componente (vocabulario Modified MIT, componentes BSD/ISC, "las redes detrás" de flow y vocoder) deben revisarse en `LICENSES.txt` antes de uso comercial.
- Riesgo de uso indebido de clonación de voz: la clonación requiere consentimiento de la persona cuya voz se replica; el watermark facilita la detección pero no impide el abuso.
- No hay datos públicos de evaluación ni de calidad subjetiva (MOS) para este paquete.
- El repo no especifica requisitos exactos de VRAM ni latencias por modelo, lo que complica el dimensionamiento de producción.
- Ausencia de descargas y likes (0/0) en el momento de la consulta; proyecto muy reciente (creado y actualizado el 26-12-2026).

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Chrissstopher/witness
- Licencias: https://huggingface.co/Chrissstopher/witness/blob/main/LICENSES.txt
- Resemble AI: https://huggingface.co/ResembleAI
- Watermark Perth: https://github.com/resemble-ai/Perth
