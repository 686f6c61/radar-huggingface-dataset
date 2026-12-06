# dkXKwPKhQc50W/Confucius4-TTS

## Resumen

Confucius4-TTS es un sistema de síntesis de voz (text-to-speech) zero-shot, multilingüe y cross-lingual desarrollado por NetEase Youdao. Su propuesta central es "una voz, cualquier idioma": a partir de un audio de referencia corto, el modelo clona la identidad vocal del hablante y genera habla natural en cualquiera de los 14 idiomas soportados sin necesidad de transcripción de referencia ni de reentrenamiento. Esto lo sitúa en la categoría de TTS zero-shot con transferencia de hablante, emoción y acento entre idiomas.

La arquitectura sigue el paradigma "codificador de voz + LLM", dividida en dos módulos: un modelo Text2Semantic (T2S) que genera secuencias de tokens semánticos a partir del texto y la condición del hablante, y un modelo Semantic2Acoustic (S2A) basado en flow matching que convierte esos tokens en espectrogramas mel. El repo ocupa 3,1 GB y se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Los pesos se publican en safetensors (T2S) y PyTorch (S2A), junto con utilidades de tokenizador y estadísticas de normalización. La ficha oficial referencia un paper en arXiv (2608.11650) y demos en Hugging Face Spaces, ModelScope y una página GitHub.io. En el momento de redactar esta ficha el modelo no acumula descargas ni likes, lo que sugiere una publicación muy reciente o poco difundida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador de voz + LLM; T2S (LLM generador de tokens semánticos) + S2A (flow matching a mel) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | zh, en, ja, ko, de, fr, id, vi, th, es, pt, it, ru, ms (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (T2S), .pt (S2A), tokenizador SentencePiece/JSON |
| Tamaño del repo | 3,1 GB |
| Dependencias externas | Wav2Vec2-BERT (facebook/w2v-bert-2.0), Amphion MaskGCT, CAMPPlus |
| Entorno de referencia | Python 3.10, CUDA 12.6 |

## Arquitectura y entrenamiento

El sistema se compone de dos etapas. La primera, Text2Semantic (T2S), es un LLM que recibe el texto normalizado y una condición de hablante derivada de Wav2Vec2-BERT y genera una secuencia de tokens semánticos. La segunda, Semantic2Acoustic (S2A), es un modelo de flow matching que transforma esos tokens semánticos en espectrogramas mel, que después se convierten en audio. El códec semántico se apoya en la implementación MaskGCT de Amphion, y la codificación de hablante utiliza CAMPPlus (campplus_cn_common.bin) junto con Wav2Vec2-BERT.

El pipeline de entrenamiento documentado trabaja con ficheros TSV de cinco columnas (idioma, ruta del audio, texto normalizado, ruta de tokens semánticos preextraídos y rutas de audio de referencia), lo que indica un entrenamiento supervisado sobre datos multilingües con tokens semánticos precalculados. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. Las innovaciones destacadas por el autor son la clonación de voz sin transcripción de referencia (unconstrained voice cloning), la transferencia cross-lingual sin acento y la transferencia de emoción junto con la identidad vocal.

## Capacidades

- Síntesis de voz zero-shot: clona una voz a partir de un audio de referencia sin entrenamiento adicional.
- Clonación sin transcripción: no requiere el texto transcrito del audio de referencia.
- Transferencia cross-lingual: mantiene la identidad del hablante al cambiar de idioma, con salida sin acento según el autor.
- Transferencia de emoción: replica el tono emocional del audio de referencia, no solo el timbre.
- Multilingüe: 14 idiomas (chino, inglés, japonés, coreano, alemán, francés, indonesio, vietnamita, tailandés, español, portugués, italiano, ruso y malayo).
- Generación de habla natural y expresiva orientada a escenarios multilingües reales.
- API Python (`ConfuciusTTS`) y CLI (`example.py`) para inferencia.
- Pipeline de fine-tuning documentado para ambos módulos (T2S y S2A).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá de la referencia de voz.

## Casos de uso

- Doblaje multilingüe con una sola voz: se toma el audio de un actor y se genera la misma voz en los 14 idiomas soportados, útil para localización de vídeo y audiolibros sin contratar voces por idioma.
- Asistentes de voz personalizados: clonar la voz de un usuario o de una marca a partir de una muestra corta y usarla en interfaces conversacionales, aprovechando la clonación sin transcripción.
- Audiolibros y contenido editorial: generar narraciones largas con una voz consistente y cambio de idioma por capítulo, manteniendo la emoción del narrador de referencia.
- Accesibilidad y lectura en voz alta: convertir texto a voz con la voz del propio usuario para personas con pérdida de habla, usando una muestra de referencia pregrabada.
- Localización de e-learning y formación corporativa: producir cursos en varios idiomas con la voz del instructor original, reduciendo coste de regrabación y manteniendo coherencia de marca.
- Prototipado de videojuegos y animación: generar líneas de diálogo para personajes con voces clonadas y expresividad emocional transferida desde una interpretación de referencia.
- Investigación en TTS: base para experimentos de transferencia de hablante, emoción y acento, con pipeline de fine-tuning reproducible y licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repo pesa 3,1 GB y requiere además cargar Wav2Vec2-BERT y el códec MaskGCT, por lo que conviene reservar varios GB adicionales.
- GPU recomendadas: no especificadas; el entorno de referencia usa CUDA 12.6, compatible con A100, H100, L40S y RTX 4090.
- GPU de consumo: probablemente viable en RTX 4090 y GPUs con 16-24 GB, aunque el dato no está confirmado por el autor.
- Despliegue: inferencia vía Python (`confuciustts.cli.inference.ConfuciusTTS`) o CLI `example.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Clonación zero-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Confucius4-TTS | no disponible | 14 | Sí, sin transcripción | Apache 2.0 | Hugging Face, ModelScope, GitHub |
| XTTS-v2 (Coqui) | no disponible | 17 | Sí, con referencia | Coqui Public Model License (no comercial) | Hugging Face |
| CosyVoice 2 (Alibaba) | no disponible | varios (principalmente zh/en) | Sí | Apache 2.0 (según versión) | GitHub, ModelScope |
| F5-TTS | no disponible | zh/en principalmente | Sí | MIT/CC-BY según variante | GitHub, Hugging Face |

La comparativa se basa en características públicas generales; no se dispone de métricas de rendimiento comparables en la información proporcionada. La ventaja diferencial de Confucius4-TTS es la combinación de 14 idiomas, clonación sin transcripción y licencia Apache 2.0, frente a licencias más restrictivas como la de XTTS-v2.

## Limitaciones y advertencias

- No se documentan sesgos conocidos; al ser un modelo de voz, puede reproducir sesgos de acento, género o edad presentes en los datos de entrenamiento.
- Riesgo de alucinación acústica: en TTS, puede producir artefactos, prosodia incorrecta o pronunciaciones erróneas en textos fuera de distribución.
- El rendimiento cross-lingual sin acento es una afirmación del autor; no hay benchmarks públicos que la cuantifiquen.
- No se especifican la longitud de contexto ni los límites de duración del audio de referencia o del texto de entrada.
- Licencia Apache 2.0 permite uso comercial, pero la clonación de voz conlleva riesgos legales y éticos (suplantación, consentimiento del hablante) que el usuario debe gestionar.
- Depende de modelos externos (Wav2Vec2-BERT, Amphion MaskGCT, CAMPPlus) cuyas licencias deben verificarse por separado para uso comercial.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: poca validación comunitaria y ecosistema de herramientas aún limitado.
- No hay soporte documentado para cuantización ni para servidores de inferencia de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/dkXKwPKhQc50W/Confucius4-TTS
- Hugging Face oficial (NetEase Youdao): https://huggingface.co/netease-youdao/Confucius4-TTS
- Paper arXiv: https://arxiv.org/abs/2608.11650
- GitHub: https://github.com/netease-youdao/Confucius4-TTS
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/CharlesW/Confucius4-TTS
- Página de demo: https://2901733926.github.io/Confucius4-TTS/
- ModelScope: https://modelscope.cn/models/netease-youdao/Confucius4-TTS
- Wav2Vec2-BERT: https://huggingface.co/facebook/w2v-bert-2.0
- Amphion (MaskGCT): https://github.com/open-mmlab/Amphion
