# CristianRojaas/opus-mt-tc-big-en-es-ct2-int8

## Resumen

`opus-mt-tc-big-en-es-ct2-int8` es una conversión a CTranslate2 con cuantización int8 del modelo de traducción automática neuronal OPUS-MT *tc-big* de inglés a español, desarrollado originalmente por Helsinki-NLP dentro del Tatoeba Translation Challenge. El modelo base es `Helsinki-NLP/opus-mt-tc-big-en-es`, un transformer Marian entrenado para traducción unidireccional en→es. Esta versión, publicada por CristianRojaas, no reentrena ni modifica los pesos: solo cambia el formato a CTranslate2 y aplica cuantización int8 para reducir el tamaño del repositorio a unos 0,2 GB y acelerar la inferencia en CPU.

El modelo resuelve la traducción automática de inglés a español en entornos con recursos limitados, ya que CTranslate2 con int8 permite ejecución eficiente sin GPU. Está pensado para integrarse en aplicaciones de voz y traducción en tiempo real, en concreto en el proyecto AI-Voice-InterConnector del mismo autor. Su relevancia radica en ofrecer un pipeline de traducción ligero, reproducible y con licencia permisiva (CC-BY 4.0) para despliegues en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Marian (encoder-decoder) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 |
| Idiomas soportados | inglés (en) y español (es); traducción unidireccional en→es |
| Licencia | CC-BY 4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), con tokenizador SentencePiece (`source.spm`, `target.spm`) y `shared_vocabulary.json` |

## Arquitectura y entrenamiento

El modelo original es un transformer Marian de tipo encoder-decoder, entrenado por Helsinki-NLP para el par inglés-español dentro del Tatoeba Translation Challenge (checkpoint `opusTCv20210807+bt_transformer-big_2022-03-13`). Utiliza vocabulario compartido SentencePiece de 32k tokens (`spm32k-spm32k`). El número exacto de parámetros, tokens de entrenamiento y composición del dataset no está disponible en la información proporcionada.

Esta versión concreta se obtuvo con CTranslate2 4.9.4 mediante el conversor de Marian (`ct2-marian-converter`), aplicando cuantización int8 y copiando los modelos SentencePiece de origen y destino al directorio de salida. La conversión es reproducible byte a byte con la misma versión de CTranslate2. Al tener un único idioma de destino, la entrada no requiere token de idioma. No hubo reentrenamiento ni ajuste fino posterior.

## Capacidades

- Traducción automática unidireccional de inglés a español.
- Inferencia optimizada para CPU gracias a CTranslate2 con cuantización int8.
- Compatible con el pipeline `translation` de Hugging Face y con el ecosistema CTranslate2.
- Tokenización SentencePiece integrada en el repositorio (`source.spm`, `target.spm`).
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso.
- No es multilingüe más allá del par en→es.

## Casos de uso

- Traducción en tiempo real en aplicaciones de voz: el modelo puede integrarse en pipelines de reconocimiento de voz y síntesis para traducir transcripciones en inglés a español con baja latencia, aprovechando la cuantización int8 para ejecución en CPU.
- Subtitulado automático de vídeo: traducción de subtítulos en inglés a español en lotes, con un modelo de 0,2 GB que cabe en servidores modestos.
- Atención al cliente multilingüe: traducción de mensajes entrantes en inglés a español antes de pasarlos a un sistema de gestión de tickets, sin necesidad de GPU.
- Localización de documentación técnica: traducción por lotes de manuales y guías en inglés a español en pipelines de CI/CD.
- Traducción integrada en aplicaciones de escritorio o móviles: el tamaño reducido y la inferencia en CPU permiten desplegarlo en dispositivos sin GPU.
- Preprocesamiento en pipelines de NLP: traducción de corpus en inglés a español para alimentar modelos posteriores de análisis o clasificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo cuantizado int8 ocupa aproximadamente 0,2 GB en disco y puede ejecutarse en CPU.
- GPU recomendadas: no disponible; el modelo está optimizado para CPU con CTranslate2.
- Cabe en cualquier GPU consumer, aunque no es necesario usarla.
- Opciones de despliegue: CTranslate2 (nativo), integración con el pipeline `translation` de Hugging Face, y potencialmente servidores compatibles con CTranslate2.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `CristianRojaas/opus-mt-tc-big-en-es-ct2-int8` | no disponible | no disponible | CC-BY 4.0 | CTranslate2 int8 | Conversión cuantizada del modelo OPUS-MT tc-big |
| `Helsinki-NLP/opus-mt-tc-big-en-es` | no disponible | no disponible | CC-BY 4.0 | PyTorch/safetensors | Modelo original sin cuantizar |
| `Helsinki-NLP/opus-mt-en-es` | no disponible | no disponible | CC-BY 4.0 | PyTorch/safetensors | Variante OPUS-MT estándar, presumiblemente más pequeña |

## Limitaciones y advertencias

- Solo traduce de inglés a español; no soporta la dirección inversa ni otros pares de idiomas.
- La cuantización int8 puede introducir una ligera pérdida de calidad frente al modelo original en fp32, aunque no se han publicado métricas que lo cuantifiquen.
- Riesgo de alucinación y errores en frases ambiguas, nombres propios o terminología especializada, inherente a los modelos de traducción neuronal.
- La licencia CC-BY 4.0 exige atribución al modelo original (Helsinki-NLP, OPUS-MT y Tatoeba Translation Challenge) en usos derivados.
- La compatibilidad del formato CTranslate2 depende de la versión; si una versión futura rompe el formato, habrá que reconvertir el modelo original.
- No se han publicado benchmarks ni evaluaciones de calidad en la información disponible.

## Enlaces

- [Hugging Face: CristianRojaas/opus-mt-tc-big-en-es-ct2-int8](https://huggingface.co/CristianRojaas/opus-mt-tc-big-en-es-ct2-int8)
- [Modelo base: Helsinki-NLP/opus-mt-tc-big-en-es](https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-es)
- [Repositorio CTranslate2](https://github.com/OpenNMT/CTranslate2)
- [Tatoeba Translation Challenge](https://github.com/Helsinki-NLP/Tatoeba-Challenge)
- [OPUS-MT](https://github.com/Helsinki-NLP/Opus-MT)
- [Proyecto AI-Voice-InterConnector](https://github.com/CristianRojas-SoftwareEngineer/AI-Voice-InterConnector)
- [Checkpoint original en Tatoeba-MT](https://object.pouta.csc.fi/Tatoeba-MT-models/eng-spa/opusTCv20210807+bt_transformer-big_2022-03-13.zip)
- [Licencia CC-BY 4.0](https://creativecommons.org/licenses/by/4.0/)
