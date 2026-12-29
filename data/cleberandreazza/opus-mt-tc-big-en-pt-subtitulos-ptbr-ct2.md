# cleberandreazza/opus-mt-tc-big-en-pt-subtitulos-ptbr-ct2

## Resumen

`cleberandreazza/opus-mt-tc-big-en-pt-subtitulos-ptbr-ct2` es un modelo de traducción automática neuronal especializado en inglés → portugués de Brasil, orientado a la traducción de subtítulos. Deriva de la arquitectura OPUS-MT de Helsinki-NLP (`Helsinki-NLP/opus-mt-tc-big-en-pt`), sobre la que el autor aplicó un ajuste fino con LoRA (r=16, alpha=32) y posterior conversión a CTranslate2 en int8 para su uso en el traductor local de la aplicación "Telinha do Botecão".

El problema que resuelve es la traducción de diálogo informal y jergas propias de subtítulos al portugués brasileño, un registro que los modelos multilingües genéricos suelen neutralizar hacia portugués europeo o un registro más formal. El ajuste se realizó con la división `dev` de `Helsinki-NLP/OpenSubtitles2024` (inglés → pt-BR), filtrada, complementada con un pequeño conjunto de pares de jerga creado para el ajuste.

Su relevancia práctica reside en el formato empaquetado: un repositorio de 0,2 GB con cuantización int8 para CTranslate2, pensado para inferencia CPU o GPU de gama baja con baja latencia en entornos de traducción en tiempo real. El modelo es reciente (creado y actualizado el 29 de diciembre de 2026) y no cuenta todavía con descargas ni "likes" registrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer secuencia a secuencia (OPUS-MT, familia tc-big) con ajuste LoRA y conversión a CTranslate2 |
| Parametros totales | no disponible (el repo empaquetado ocupa 0,2 GB en int8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | en (inglés), pt (portugués); el destino del ajuste es portugués de Brasil mediante el token `>>pob<<` |
| Licencia | apache-2.0 |
| Formato de pesos | CTranslate2 (`model.bin`), más `source.spm`, `target.spm`, `shared_vocabulary.json` y `config.json` |

## Arquitectura y entrenamiento

La arquitectura base es un modelo transformer encoder-decoder de traducción neuronal de la familia OPUS-MT "tc-big", entrenado originalmente por Helsinki-NLP y publicado con licencia Apache-2.0 (código) y CC-BY 4.0 (pesos del modelo base). Sobre ese modelo, el autor aplicó un ajuste LoRA con rango r=16 y alpha=32, lo que permite adaptar el modelo al dominio de subtítulos sin reentrenar todos los parámetros.

Los datos de ajuste provienen de la división `dev` de `Helsinki-NLP/OpenSubtitles2024`, en pares inglés → portugués de Brasil, tras un proceso de filtrado, y se añadió un pequeño conjunto de pares de gírias (jergas) escrito específicamente para el ajuste. No se redistribuyen subtítulos en bruto en el repositorio. El token de idioma de destino es `>>pob<<`, que fuerza la variante brasileña del portugués. Tras el ajuste, el modelo se convirtió al formato CTranslate2 con cuantización int8. No consta el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Traducción automática de inglés a portugués de Brasil, orientada a lenguaje de subtítulos y registro informal.
- Manejo de jergas y expresiones coloquiales mediante el pequeño conjunto de pares de jerga usado en el ajuste.
- Selección explícita de variante dialectal con el token `>>pob<<` (portugués brasileño).
- Inferencia optimizada con CTranslate2 en int8, apta para CPU o GPU modesta.
- Tokenización SentencePiece con vocabulario compartido (`source.spm`, `target.spm`, `shared_vocabulary.json`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción automática de subtítulos en tiempo real: integrado en un traductor local como el "Telinha do Botecão" del autor, el modelo traduce líneas en inglés a pt-BR con una cuantización int8 que reduce la huella a unos 0,2 GB y permite inferencia en CPU o GPU consciente.
- Localización de contenido audiovisual en streaming: las líneas de diálogo de series o películas en inglés se traducen conservando registro coloquial, algo para lo que el ajuste con OpenSubtitles2024 y jergas es directamente adecuado.
- Generación de subtítulos para plataformas de vídeo en Brasil: pipeline de transcripción (ASR) seguido de traducción inglés → pt-BR y empaquetado en archivos SRT o VTT.
- Procesamiento por lotes de catálogos de subtítulos: el bajo peso del modelo (0,2 GB en int8) permite desplegar múltiples instancias en un solo servidor para traducir corpus completos.
- Traducción en dispositivos de borde: CTranslate2 con int8 permite ejecutar el modelo en hardware sin GPU dedicada, por ejemplo en aplicaciones de escritorio o servidores pequeños.
- Investigación sobre adaptación de dominio con LoRA: el repositorio documenta la receta LoRA (r=16, alpha=32) sobre un modelo OPUS-MT, útil como referencia reproducible para ajustar traductores a dominios específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio empaquetado en int8 ocupa 0,2 GB, por lo que la huella en memoria es del orden de unos cientos de megabytes, más el overhead del motor CTranslate2.
- GPU recomendadas: no disponible; por el tamaño reducido, cabe en cualquier GPU consumer, incluidas RTX 3060, RTX 4060 o RTX 4090, y también en Apple Silicon mediante conversiones de CTranslate2.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con más de 1 GB de VRAM, aunque el autor no publica requisitos mínimos.
- Opciones de despliegue: CTranslate2 (formato nativo del repositorio), con posible uso desde el traductor local del autor; no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `cleberandreazza/opus-mt-tc-big-en-pt-subtitulos-ptbr-ct2` | no disponible (repo 0,2 GB int8) | no disponible | apache-2.0 | Hugging Face, CTranslate2 | Ajuste LoRA para subtítulos y pt-BR |
| `Helsinki-NLP/opus-mt-tc-big-en-pt` | no disponible | no disponible | Apache-2.0 / CC-BY 4.0 | Hugging Face | Modelo base generalista EN→PT |
| Otros OPUS-MT EN→PT | no disponible | no disponible | Apache-2.0 / CC-BY 4.0 | Hugging Face | No disponibles en la información proporcionada |

La única comparación documentada es con el modelo base `Helsinki-NLP/opus-mt-tc-big-en-pt`, del que deriva mediante LoRA y conversión a CTranslate2. No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo reciente y sin tracción: 0 descargas y 0 "likes" en el momento de la consulta, sin validación externa documentada.
- La model card está en portugués y no documenta métricas de calidad (BLEU, COMET u otras), por lo que el rendimiento real del ajuste LoRA no está verificado.
- El ajuste se hizo con la división `dev` de OpenSubtitles2024, lo que puede limitar la generalización fuera del dominio de subtítulos y diálogo informal.
- Riesgo de alucinación y de traducciones inexactas en textos técnicos, literales o formales, dado el sesgo del dataset de ajuste hacia lenguaje coloquial.
- La variante de destino es portugués de Brasil mediante `>>pob<<`; no se documenta el comportamiento con portugués europeo.
- La licencia apache-2.0 del repositorio no exime de respetar las condiciones del modelo base (Apache-2.0 / CC-BY 4.0) ni de los datos de OpenSubtitles2024, cuyos términos de uso deben verificarse antes de un despliegue comercial.
- No se documentan límites de longitud de contexto ni de longitud de secuencia; el uso con líneas de subtítulo muy largas no está garantizado.
- No hay soporte documentado para tool calling, agentes ni otras capacidades más allá de la traducción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cleberandreazza/opus-mt-tc-big-en-pt-subtitulos-ptbr-ct2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-pt
- Dataset de ajuste: https://huggingface.co/datasets/Helsinki-NLP/OpenSubtitles2024
