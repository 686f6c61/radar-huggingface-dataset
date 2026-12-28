# Helsinki-NLP/opus-mt-ber-en

## Resumen

OPUS-MT es un modelo de traducción automática neuronal desarrollado por el grupo Helsinki-NLP de la Universidad de Helsinki, orientado a cubrir pares de idiomas con recursos limitados. En concreto, `opus-mt-ber-en` traduce de bereber (código `ber`) a inglés (`en`).

Ilustra la familia de modelos OPUS-MT: arquitectura transformer estándar de tipo encoder-decoder con preprocesamiento Normalization + SentencePiece, entrenado sobre datos de OPUS. La model card no especifica dimensiones del transformer, pero el repositorio ocupa 0,8 GB y la familia usa pesos Marian, lo que sitúa estos modelos en la categoría de tamaño medio y aptos para GPU comerciales.

Su relevancia radica en que el bereber es un idioma con pocos recursos digitales, y este modelo abre la puerta a traducción automática accesible y gratuita bajo licencia Apache 2.0, tanto para prototipado académico como para flujos documentales y de acceso a contenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian, tipo transformer-align) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en PyTorch/TensorFlow) |
| Idiomas soportados | Origen: bereber (`ber`); destino: inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch y TensorFlow (`pytorch`, `tf`) |

## Arquitectura y entrenamiento

Modelo de traducción automática neuronal de arquitectura transformer encoder-decoder, con preprocesado SentencePiece y normalización de texto, entrenado sobre el corpus OPUS. La model card indica el tipo `transformer-align`, habitual en la familia OPUS-MT, diseñada para cubrir pares de idiomas con pocos datos.

Los datos de entrenamiento concretos (volumen de tokens, composición del corpus) no están publicados en la model card. No hay información sobre técnicas de alineamiento adicionales, DP (data parallelism), RLHF ni aprendizaje por refuerzo.

## Capacidades

- Traducción de texto de bereber a inglés.
- Generación de texto de forma supervisada mediante tarea `translation` en `transformers`.
- Compatible con la infraestructura Marian/Marian NMT.
- No dispone de tool calling ni de capacidades multimodales.
- No es un modelo de razonamiento ni de agente; el uso es estrictamente traductor.
- Contexto, número de idiomas fuente y cobertura dialectal del bereber: no disponibles.

## Casos de uso

- Traducción documental y académica desde bereber: útil para investigadores y ONG que trabajan con textos en tifinagh/latino hacia inglés.
- Acceso a información multilingüe: integración en tuberías de digitalización de contenidos en bereber para crear catálogos en inglés.
- Traducción en comunicación de servicios públicos: asistencia a administraciones que atienden a poblaciones bereberófonas.
- Investigación en NLP para idiomas de bajos recursos: punto de partida para evaluación y ajuste fino de traducción en `ber`.
- Pipelines ETL: integración con `transformers` en flujos batch para traducir documentos históricos y artículos.
- Prototipado rápido: su licencia Apache 2.0 y su tamaño moderado permiten desplegarlo en entornos de investigación sin coste de licencia.
- Generación de conjuntos de datos: usado para crear corpus paralelos en inglés a partir de fuentes bereberes.

## Benchmarks y rendimiento

| Test set | BLEU | chr-F |
|---|---|---|
| Tatoeba.ber.en | 37,3 | 0,566 |

Datos tomados de la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un modelo Marian de este tamaño suele ejecutarse con alrededor de 2-4 GB de VRAM en GPU.
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM (RTX 3060, RTX 4070, A100, H100).
- Uso en CPU: viable para traducción en batch, aunque sensiblemente más lento.
- Opciones de despliegue: `transformers` (PyTorch/TensorFlow), Marian NMT, Hugging Face Inference Endpoints (etiqueta `endpoints_compatible`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Par. | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Helsinki-NLP/opus-mt-ber-en` | No disponible | No disponible | BLEU 37,3 (Tatoeba.ber.en) | Apache 2.0 | Hugging Face / Marian |
| Otros modelos de la familia OPUS-MT (`*-ber`, `ber-*`) | No disponible en la información | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Modelos NMT de idiomas de bajos recursos (p. ej. modelos de Meta NLLB) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone en la información proporcionada de datos de modelos comparables alternativos para este par idiomático.

## Limitaciones y advertencias

- Idiomas soportados: solo pares `ber` → `en`; no traduce en sentido inverso ni a otros idiomas.
- No hay información publicada sobre sesgos o dominios de entrenamiento concretos.
- Riesgo de alucinación o de generación incorrecta en textos fuera del dominio OPUS/Tatoeba.
- Cobertura dialectal del bereber: no disponible; puede afectar a la calidad con variantes no representadas.
- La calidad se ha medido únicamente sobre Tatoeba, lo que no garantiza comportamiento en dominios técnicos.
- Para uso comercial: permitido según licencia Apache 2.0, con atribución al proyecto OPUS-MT.
- El modelo no incorpora mecanismos de control de sesgo ni filtro de contenido.

## Enlaces

- Modelo Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-ber-en
- README de entrenamiento OPUS-MT: https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/ber-en/README.md
- Pesos originales: https://object.pouta.csc.fi/OPUS-MT-models/ber-en/opus-2019-12-18.zip
- Traducciones de test: https://object.pouta.csc.fi/OPUS-MT-models/ber-en/opus-2019-12-18.test.txt
- Scores de test: https://object.pouta.csc.fi/OPUS-MT-models/ber-en/opus-2019-12-18.eval.txt
- Artículo (Democratizing neural machine translation with OPUS-MT): https://doi.org/10.1007/s10579-023-09704-w
- Repositorio OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
