# Helsinki-NLP/opus-mt_tiny_kor-eng

## Resumen

`Helsinki-NLP/opus-mt_tiny_kor-eng` es un modelo de traduccion automatica neuronal (NMT) para el par de idiomas coreano-ingles, desarrollado por el grupo Language Technology de la Universidad de Helsinki (Helsinki-NLP). Se trata de un modelo destilado (*distilled*) entrenado con la herramienta OpusDistillery a partir de un modelo profesor de mayor tamano (`Tatoeba-MT-models/kor-eng/opusTCv20210807-sepvoc_transformer-big_2022-07-28`), que a su vez fue entrenado sobre el conjunto de datos Tatoeba.

El modelo emplea la arquitectura Marian (transformer encoder-decoder con vocabulario compartido basado en sentencepiece) en su variante "tiny", con 25.363.201 parametros en total y un repositorio de apenas 0.1 GB. Su proposito es ofrecer traduccion coreano-ingles de bajo coste computacional, adecuada para entornos con recursos limitados o para despliegue en dispositivos. Esta publicado bajo licencia Apache 2.0 y se integra en la libreria `transformers` mediante `MarianMTModel` y `MarianTokenizer`, ademas de incluir pesos en formato TFLite y safetensors.

Su relevancia radica en ser un ejemplo de destilacion de modelos NMT de produccion: reduce drasticamente el coste de inferencia manteniendo un rendimiento razonable (BLEU 20.3 y chr-F 50.3 en FLORES-200), lo que lo hace apto para traduccion en tiempo real o pipelines de bajo presupuesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian), variante "tiny" |
| Parametros totales | 25.363.201 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (soporte TFLite via conversion; sin cuantizaciones pre-cuantizadas documentadas) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, TFLite (el repo incluye tambien pesos Marian en formato npz) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder con atencion de producto escalar escalada y vocabulario compartido entre origen y destino (sentencepiece). En concreto, esta variante "tiny" es un estudiante entrenado con OpusDistillery, que aplica destilacion de conocimiento (*knowledge distillation*) de un modelo profesor mas grande (`opusTCv20210807-sepvoc_transformer-big_2022-07-28`). El estudiante utiliza un decodificador transformer regular, segun indica la model card.

Los datos de entrenamiento provienen del conjunto Tatoeba (disponible en el repositorio Tatoeba-Challenge de Helsinki-NLP), un corpus de frases paralelas de dominio general. La configuracion exacta empleada en OpusDistillery esta publicada en el repositorio del proyecto (`configs/hplt/config.hplt.kor-eng.yml`). No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de tecnicas como RLHF o DPO (poco habituales en modelos NMT). La evaluacion se realiza con las metricas BLEU y chr-F sobre el conjunto de test FLORES-200.

## Capacidades

- Traduccion automatica directa del coreano al ingles en una unica pasada (modelo encoder-decoder).
- Generacion de texto en formato text2text-generation, con soporte nativo en `transformers` mediante `MarianMTModel`.
- Capacidad multilingue limitada estrictamente al par ko-en (no soporta otros idiomas).
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- Pesos disponibles tambien en TFLite, lo que permite inferencia en dispositivos moviles o entornos sin GPU.
- Compatibilidad con el ecosistema Marian (`marian-decoder`), ademas de `transformers`.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de vision o audio.

## Casos de uso

- Traduccion de frases coreanas de dominio general en aplicaciones de mensajeria o chat: el modelo traduce frases individuales o cortas con un coste de inferencia muy bajo, adecuado para clientes con recursos limitados gracias a sus 25M de parametros.
- Subtitulado o traduccion de contenido en tiempo real en el par ko-en: su tamano reducido permite latencias bajas, aunque el rendimiento BLEU 20.3 lo hace mas apto para borradores que para traduccion editorial final.
- Despliegue en dispositivos moviles o edge: los pesos TFLite publicados permiten ejecutar la inferencia en movil o entornos embebidos sin GPU, algo improbable con modelos de destilacion de mayor tamano.
- Pipelines de preprocesamiento o aumento de datos: uso del modelo para generar traducciones aproximadas de corpus coreanos de cara a entrenar otros sistemas o clasificadores en ingles.
- Prototipado e investigacion en destilacion de NMT: el modelo sirve como referencia reproducible (config publicada en OpusDistillery) para experimentos sobre destilacion de modelos transformer.
- Busqueda y recuperacion de informacion multilingue: traduccion de consultas o documentos coreanos a ingles para alimentar indices y motores de busqueda en ingles.
- Evaluacion comparativa de modelos de traduccion de bajo coste: su resultado en FLORES-200 (BLEU 20.3, chr-F 50.3) sirve como linea base frente a modelos mayores.

## Benchmarks y rendimiento

| Testset | BLEU | chr-F |
|---|---|---|
| FLORES-200 | 20.3 | 50.3 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 25,3M de parametros; en precision completa (fp32) ocupa aproximadamente 100 MB, y en fp16 unos 50 MB, por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU, en cualquier GPU consumer (p. ej. RTX 3060 o superior) o en TPU/edge.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna, e incluso en CPU y dispositivos moviles (via TFLite).
- Opciones de despliegue: `transformers` (con `MarianMTModel`), `marian-decoder` (ecosistema Marian), y TFLite para movil/edge. No se documenta soporte especifico para vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dado el tamano, se espera baja latencia en CPU y muy baja en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU (FLORES-200) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt_tiny_kor-eng | 25,3M | No disponible | 20.3 | Apache 2.0 | Hugging Face (transformers, TFLite) |
| Helsinki-NLP/opusTCv20210807-sepvoc_transformer-big_2022-07-28 (profesor) | No disponible | No disponible | No disponible | No disponible | Tatoeba-MT-models (CSC) |
| Otros modelos Marian opus-mt ko-en de Helsinki-NLP | No disponible | No disponible | No disponible | Apache 2.0 (segun coleccion opus-mt) | Hugging Face |

La comparativa se limita al modelo profesor documentado en la model card; no se dispone de datos comparativos adicionales (parametros, BLEU, contexto) de otros modelos ko-en en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al entrenarse sobre Tatoeba (frases de dominio general), puede presentar sesgos de dominio y de genero propios del corpus.
- Riesgo de alucinacion: como todo modelo NMT, puede generar traducciones fluidas pero incorrectas en frases largas, ambiguas o fuera de dominio; el BLEU 20.3 en FLORES-200 indica calidad moderada, no de produccion editorial.
- Limitaciones de contexto o idioma: solo cubre el par coreano-ingles; no debe usarse con otros idiomas. No se documenta la longitud de contexto soportada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia; no se imponen restricciones adicionales conocidas.
- Caveats para produccion: la model card incluye un ejemplo de codigo con el identificador `Helsinki-NLP/opus-mt_tiny_fra-eng` (probable error de copia); el identificador correcto es `Helsinki-NLP/opus-mt_tiny_kor-eng`.
- La metrica chr-F de la model card aparece como `50.3` (sin aclarar formato); conviene verificar el valor exacto antes de usarlo como referencia.
- El repo incluye pesos Marian en formato `final.model.npz.best-perplexity.npz`, que requieren el binario `marian-decoder` compilado para su uso.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt_tiny_kor-eng
- Modelo profesor (Tatoeba-MT-models): https://object.pouta.csc.fi/Tatoeba-MT-models/kor-eng/opusTCv20210807-sepvoc_transformer-big_2022-07-28.zip
- Dataset Tatoeba (Tatoeba-Challenge): https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/data
- OpusDistillery: https://github.com/Helsinki-NLP/OpusDistillery
- Configuracion de entrenamiento: https://github.com/Helsinki-NLP/OpusDistillery/blob/main/configs/hplt/config.hplt.kor-eng.yml
- Marian NMT (quickstart): https://marian-nmt.github.io/quickstart/
