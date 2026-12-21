# CristianRojaas/opus-mt-tc-big-es-en-ct2-int8

## Resumen

`opus-mt-tc-big-es-en-ct2-int8` es una conversión a CTranslate2 con cuantización int8 del modelo Marian de traducción automática neuronal `opus-mt-tc-big-cat_oci_spa-en` de Helsinki-NLP, entrenado dentro del Tatoeba Translation Challenge. El modelo original traduce de catalán, occitano y español a inglés, y esta variante está pensada específicamente para el proyecto AI-Voice-InterConnector, que lo emplea como traductor de español a inglés ante la ausencia de un modelo *tc-big* dedicado solo de español a inglés en la familia OPUS-MT.

La ficha corresponde a una obra derivada: el autor no ha reentrenado ni modificado los pesos, únicamente ha cambiado el formato (de checkpoint Marian en `.npz` a CTranslate2) y ha aplicado cuantización int8. El repositorio ocupa aproximadamente 0,2 GB, lo que facilita su despliegue en entornos con recursos limitados y en pipelines de traducción de baja latencia.

Es relevante para desarrolladores que necesiten traducción neuronal de calidad razonable entre lenguas románicas de la península ibérica y el inglés, con licencia permisiva CC-BY 4.0 y compatibilidad directa con el ecosistema CTranslate2 (usado por herramientas como Whisper o servidores de inferencia ligeros).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian), variante *big* |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | es, ca, oc (entrada) → en (salida) |
| Licencia | CC-BY 4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), vocabulario compartido en `shared_vocabulary.json`, tokenizadores SentencePiece `source.spm` y `target.spm` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer encoder-decoder de la familia Marian, concretamente el checkpoint `opusTCv20210807+bt_transformer-big_2022-03-13` del repositorio Tatoeba-MT (`cat+oci+spa-eng`), equivalente en Hugging Face a `Helsinki-NLP/opus-mt-tc-big-cat_oci_spa-en` (revisión `bf61da0ad53492bb780ec0b2c52981b9c95332e9`). La nomenclatura `tc-big` indica que pertenece a la variante de mayor tamaño de la familia OPUS-MT del Tatoeba Translation Challenge, entrenada sobre datos de OPUS y Tatoeba con backtranslation (`bt`) y vocabulario SentencePiece de 32k tokens compartido entre origen y destino.

La conversión se realizó con CTranslate2 4.9.4 mediante el conversor de Marian (`ct2-marian-converter`), con `--quantization int8`, y es reproducible byte a byte según el autor. Al tener un único idioma de destino (inglés), la entrada no requiere token de idioma. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste fino adicionales.

## Capacidades

- Traducción automática neuronal de español, catalán y occitano a inglés.
- Modelo multilingüe de origen con un solo destino, lo que simplifica el pipeline de inferencia.
- Compatible con CTranslate2, lo que permite inferencia en CPU y GPU con baja huella de memoria.
- Tokenización SentencePiece incluida en el repositorio (`source.spm`, `target.spm`).
- No soporta tool calling, agentes, visión, audio ni modos de razonamiento extendido.
- No dispone de modo de pensamiento ni etiquetas think.

## Casos de uso

- Traducción de voz en tiempo real en AI-Voice-InterConnector: el modelo se usa para convertir transcripciones en español a inglés dentro de un pipeline de voz, aprovechando la cuantización int8 para reducir latencia y consumo de memoria.
- Subtitulado automático de contenido en español, catalán u occitano hacia inglés: el modelo puede procesar segmentos cortos de texto generados por un sistema ASR y producir subtítulos en inglés.
- Traducción de documentación técnica o artículos en español a inglés en pipelines por lotes: al ser un modelo compacto (0,2 GB), puede ejecutarse en servidores modestos o incluso en contenedores con CPU.
- Localización de interfaces y mensajes de aplicaciones: integración en flujos de CI/CD para traducir cadenas de recursos en español/catalán al inglés antes de empaquetar.
- Atención al cliente multilingüe en la península ibérica: traducción de consultas en catalán, occitano o español a inglés para agentes o sistemas que operan en inglés.
- Investigación en traducción automática de lenguas minoritarias: el modelo cubre occitano, lo que lo hace útil para estudios comparativos o prototipos con lenguas de bajos recursos.
- Traducción de correos o mensajes en entornos corporativos donde se requiere una solución ligera y con licencia permisiva sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,2 GB en disco con cuantización int8; la VRAM necesaria es del orden de unos pocos cientos de MB, aunque no se proporciona una cifra exacta.
- GPU recomendadas: cualquier GPU moderna con al menos 1-2 GB de VRAM libre (GTX 1650, RTX 3060, RTX 4090, A100, H100); el modelo es lo suficientemente pequeño para ejecutarse en GPUs de gama baja.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer, e incluso en CPU.
- Opciones de despliegue: CTranslate2 (librería nativa), servidores compatibles con CTranslate2, integración con Python vía `ctranslate2`; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| `CristianRojaas/opus-mt-tc-big-es-en-ct2-int8` | no disponible | no disponible | es, ca, oc → en | CC-BY 4.0 | CTranslate2 int8 |
| `Helsinki-NLP/opus-mt-tc-big-cat_oci_spa-en` | no disponible | no disponible | ca, oci, spa → en | CC-BY 4.0 | Marian (npz / safetensors) |
| `Helsinki-NLP/opus-mt-es-en` | no disponible | no disponible | es → en | CC-BY 4.0 | Marian |
| `Helsinki-NLP/opus-mt-en-es` | no disponible | no disponible | en → es | CC-BY 4.0 | Marian |

La principal diferencia frente a `opus-mt-es-en` es que este último es un modelo específico español-inglés de la familia OPUS-MT estándar (no *tc-big*), mientras que el presente modelo es una variante *big* multilingüe de origen convertida a CTranslate2 int8, lo que reduce el tamaño y facilita el despliegue. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Es una obra derivada: solo se ha cambiado el formato y cuantizado; cualquier sesgo o limitación del modelo original se hereda.
- La cuantización int8 puede introducir una ligera pérdida de calidad frente al modelo en precisión completa; no se han publicado métricas que cuantifiquen esa degradación.
- El modelo traduce únicamente hacia inglés; no sirve para inglés → español ni para traducción entre catalán, occitano y español.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación ni comportamiento en dominios especializados.
- La licencia CC-BY 4.0 exige atribución al modelo original (Helsinki-NLP, OPUS-MT y Tatoeba Translation Challenge) en usos derivados.
- La compatibilidad con versiones futuras de CTranslate2 no está garantizada; si el formato cambia, sería necesario reconvertir el modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se proporciona información sobre longitud máxima de secuencia soportada por el modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CristianRojaas/opus-mt-tc-big-es-en-ct2-int8
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-cat_oci_spa-en
- Proyecto AI-Voice-InterConnector: https://github.com/CristianRojas-SoftwareEngineer/AI-Voice-InterConnector
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Checkpoint original (zip): https://object.pouta.csc.fi/Tatoeba-MT-models/cat+oci+spa-eng/opusTCv20210807+bt_transformer-big_2022-03-13.zip
- Licencia CC-BY 4.0: https://creativecommons.org/licenses/by/4.0/
