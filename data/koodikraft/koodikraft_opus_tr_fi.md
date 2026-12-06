# koodikraft/koodikraft_opus_tr_fi

## Resumen

koodikraft_opus_tr_fi es un modelo de traduccion automatica neuronal turco→finlandes desarrollado por koodikraft. Se trata de un fine-tuning del modelo OPUS-MT tr-fi de Helsinki-NLP (Jörg Tiedemann), publicado originalmente en el paquete `opus-2020-04-12.zip` bajo licencia CC BY 4.0. La arquitectura subyacente es MarianMT, un transformer encoder-decoder seq2seq optimizado para traduccion, con 105.994.171 parametros totales.

El modelo esta especializado en dialogo hablado y subtitulos de television y cine, y sustituye a un modelo anterior basado en NLLB (`koodikraft/koodikraft_nllb_tr_fi`) que fue retirado por sus restricciones de licencia no comercial. El objetivo es ofrecer una alternativa con licencia CC BY 4.0 que permita uso comercial, manteniendo calidad en registros conversacionales e informales.

Es relevante para equipos que necesitan traduccion turco-finlandes en produccion (localizacion de subtitulos, doblaje, moderacion de contenido multilingue) sin las ataduras de licencias NC. El modelo es pequeno (0,4 GB en safetensors), lo que facilita su despliegue en hardware modesto, aunque su ambito de uso esta deliberadamente acotado al registro conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarianMT (transformer encoder-decoder seq2seq) |
| Parametros totales | 105.994.171 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (MarianMT estandar, tipicamente limitado por posiciones del encoder) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; compatible con cuantizacion via herramientas externas) |
| Idiomas soportados | turco (tr) → finlandes (fi) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un MarianMT, la arquitectura seq2seq de Marian NMT que usa un transformer encoder-decoder con atencion multi-cabeza estandar y embeddings compartidos entre encoder, decoder y proyeccion de salida. Esta disenado especificamente para traduccion automatica y no incorpora mecanismos de razonamiento, tool calling ni modo conversacional generativo.

El entrenamiento parte de los pesos de OPUS-MT tr-fi (`opus-2020-04-12.zip`, conversion en `koodikraft/opus-mt-tr-fi-2020-04-12`, revision `09caa585`) y aplica un fine-tuning sobre un corpus paralelo curado y filtrado por calidad. El corpus combina pares revisados de dialogo y subtitulos (corpus propietario revisado, filtrado para eliminar alucinaciones, desajustes de polaridad/negacion y ruido) con corpus ancla publicos de OPUS: Tatoeba (tr–fi, CC BY 2.0 FR), WikiMatrix (tr–fi, CC BY-SA 4.0) y OpenSubtitles v2018 (subconjunto limitado y filtrado). Se excluyen explicitamente las salidas de NLLB-200 y cualquier material CC BY-NC. No se documenta el numero de tokens de entrenamiento ni el uso de RLHF o DPO.

Una innovacion practica destacable es la recomendacion de decodificacion con beam search (`num_beams=4`) en lugar de decodificacion greedy, especialmente en inferencia de una sola linea o lotes pequenos; el autor advierte que lotes grandes con padding y decodificacion greedy degradan la calidad. Tambien se documenta una nota de compatibilidad con Transformers 5+: es necesario atar los pesos faltantes de `embed_tokens` desde `model.shared.weight`, dejando `lm_head` intacto.

## Capacidades

- Traduccion de texto turco a finlandes en registro conversacional y de subtitulos.
- Traduccion de dialogos multi-turno y lineas cortas de guion.
- Procesamiento por lotes con padding y truncacion (recomendado en lotes pequenos).
- Decodificacion con beam search (`num_beams=4`) para mejorar la calidad frente a greedy.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Cobertura multilingue limitada exclusivamente al par tr→fi; no traduce otros idiomas.

## Casos de uso

- Localizacion de subtitulos para plataformas de streaming: el modelo traduce lineas de dialogo turcas a finlandes con un registro adaptado a subtitulos, gracias al fine-tuning sobre OpenSubtitles y pares revisados; se integraria en un pipeline que segmenta el SRT, traduce linea a linea con `num_beams=4` y reconstruye el archivo.
- Doblaje y postproduccion audiovisual: para generar borradores de guion traducido antes de la revision humana, aprovechando que el corpus de entrenamiento incluye dialogo hablado y no prosa formal.
- Moderacion de contenido en comunidades turco-finlandesas: traduccion de mensajes de usuario a finlandes para que moderadores finlandeses revisen conversaciones en turco, con un modelo pequeno que puede ejecutarse en CPU o GPU modesta.
- Atencion al cliente en chat: traduccion en tiempo real de mensajes de soporte entre agentes turcos y clientes finlandeses, en un dominio conversacional donde el modelo rinde mejor que en prosa tecnica.
- Investigacion en traduccion de bajo recursos: el par tr–fi tiene pocos recursos; este modelo sirve como linea base reproducible con licencia permisiva para experimentos academicos y comparativas.
- Generacion de subtitulos para archivos de video personales o educativos: transcripcion turca seguida de traduccion automatica a finlandes con un modelo de 0,4 GB desplegable en local sin dependencias de API.
- Pre-traduccion en flujos de localizacion profesional: generar una primera version traducida que los revisores humanos corrigen, reduciendo el coste frente a traducir desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (105,99 M de parametros, ~0,42 GB de pesos); con cuantizacion a int8 o fp16 se reduce aun mas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe holgadamente en GTX 1650, RTX 3060, RTX 4090, A100 y H100, aunque estas ultimas estan sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (`AutoModelForSeq2SeqLM`), vLLM (soporte seq2seq limitado), TGI, y conversion a ONNX o CTranslate2 para inferencia optimizada en CPU; llama.cpp y Ollama no estan orientados a modelos Marian seq2seq.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el tamano reducido sugiere latencias de milisegundos por linea en GPU y decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| koodikraft_opus_tr_fi | 105,99 M | no disponible | tr→fi | CC BY 4.0 | Fine-tuning sobre OPUS-MT para dialogo y subtitulos |
| Helsinki-NLP/opus-mt-tr-fi (base) | ~77 M (Marian estandar) | no disponible | tr→fi | CC BY 4.0 | Modelo original sin fine-tuning conversacional |
| koodikraft_nllb_tr_fi (retirado) | no disponible (NLLB) | no disponible | tr→fi | CC BY-NC (retirado) | Predecesor no comercial, sustituido por este modelo |
| NLLB-200 (Meta) | 600 M–54 B segun variante | no disponible | 200 idiomas | CC BY-NC 4.0 | Cobertura multilingue amplia pero licencia no comercial |

## Limitaciones y advertencias

- Optimizado para turco conversacional y subtitulos de TV/cine; la prosa formal, legal, medica o tecnica puede rendir peor que el dialogo.
- La decodificacion greedy con lotes grandes y padding puede degradar la calidad; se recomienda `num_beams=4` y lotes pequenos o inferencia linea a linea.
- Riesgo de alucinacion en traducciones de lineas muy cortas o ambiguas, aunque el corpus de entrenamiento fue filtrado para reducir alucinaciones y desajustes de polaridad/negacion.
- Cobertura limitada exclusivamente al par tr→fi; no traduce otros pares ni realiza deteccion de idioma.
- Longitud de contexto no documentada; MarianMT tiene limitaciones practicas en secuencias largas, por lo que conviene segmentar textos extensos.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es necesario citar al autor y respetar las atribuciones de los corpus de OPUS (Tatoeba CC BY 2.0 FR, WikiMatrix CC BY-SA 4.0, OpenSubtitles).
- En Transformers 5+ es necesario atar manualmente los pesos de `embed_tokens` desde `model.shared.weight` para evitar errores de carga.
- No dispone de soporte para tool calling, agentes ni modo thinking; no es adecuado para tareas generativas fuera de traduccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/koodikraft/koodikraft_opus_tr_fi
- Modelo base (conversion): https://huggingface.co/koodikraft/opus-mt-tr-fi-2020-04-12
- Modelo predecesor retirado: https://huggingface.co/koodikraft/koodikraft_nllb_tr_fi
- OPUS-MT (Helsinki-NLP): https://github.com/Helsinki-NLP/OPUS-MT
- Corpus OPUS: https://opus.nlpl.eu/
- Paper de Marian NMT: https://arxiv.org/abs/1804.00344
