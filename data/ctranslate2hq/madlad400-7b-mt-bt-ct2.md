# CTranslate2HQ/madlad400-7b-mt-bt-ct2

## Resumen

MADLAD-400 7B MT (back-translation) en formato CTranslate2 es una conversion optimizada del modelo de traduccion automatica multilingue `google/madlad400-7b-mt-bt`, desarrollado originalmente por Google. Se trata de un modelo T5 de 7.000 millones de parametros entrenado para traduccion entre cientos de idiomas, con la particularidad de que esta variante "bt" (back-translation) incorpora datos sinteticos generados mediante traduccion inversa para mejorar la cobertura de idiomas con pocos recursos.

Esta version concreta, publicada por CTranslate2HQ, es una conversion al formato de CTranslate2 cuantizada en bfloat16, pensada para inferencia eficiente en CPU y GPU con la libreria CTranslate2 (OpenNMT). El modelo base sigue la arquitectura encoder-decoder de T5 y utiliza tokens de prefijo del tipo `<2xx>` para indicar el idioma destino.

Su relevancia practica radica en que permite desplegar un sistema de traduccion masiva multilingue (mas de 400 idiomas) con un runtime ligero y bien optimizado, sin necesidad de infraestructura de GPU de gran escala, gracias a la cuantizacion bfloat16 y al soporte nativo de CTranslate2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia T5) |
| Parametros totales | 7B (segun nombre del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat16 (cuantizacion de la conversion) |
| Idiomas soportados | Multilingue (MADLAD-400, cientos de idiomas; prefijo `<2xx>` para idioma destino) |
| Licencia | Apache-2.0 |
| Formato de pesos | CTranslate2 (repo de 16.6 GB) |

## Arquitectura y entrenamiento

El modelo base `google/madlad400-7b-mt-bt` es un T5 encoder-decoder de 7.000 millones de parametros entrenado por Google sobre el corpus MADLAD-400, un conjunto de datos multilingue de gran escala orientado a traduccion automatica. La variante "bt" incorpora back-translation, es decir, datos sinteticos generados traduciendo texto monolingue de vuelta al idioma origen, una tecnica clasica para mejorar el rendimiento en idiomas de bajos recursos.

La conversion a CTranslate2 se realizo con `ct2-transformers-converter` (CTranslate2 4.9.4, transformers 5.27.1) usando cuantizacion `bfloat16`, copiando los archivos de tokenizacion (`spiece.model`, `tokenizer.json`, `added_tokens.json`, etc.). No se dispone de informacion detallada sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o ajuste fino posterior, mas alla de lo indicado en la model card original.

## Capacidades

- Traduccion automatica multilingue entre cientos de idiomas, con el idioma destino especificado mediante un prefijo `<2xx>` en la entrada.
- Traduccion bidireccional: cualquier idioma soportado a cualquier otro idioma soportado.
- Inferencia eficiente con CTranslate2 en CPU y GPU (device="auto", compute_type="auto").
- Decodificacion con beam search configurable (beam_size, max_decoding_length).
- No se documentan capacidades de generacion de texto general, razonamiento, codigo, matematicas, vision, tool calling ni agentes; el modelo esta especializado en traduccion.

## Casos de uso

- Traduccion de documentacion tecnica multilingue: el modelo puede traducir manuales y guias entre cientos de idiomas usando el prefijo de idioma destino, lo que permite mantener documentacion localizada sin pipelines separados por idioma.
- Localizacion de contenido web a gran escala: con CTranslate2 y bfloat16, se puede desplegar en servidores CPU para traducir paginas o articulos en lotes, reduciendo costes frente a APIs comerciales.
- Traduccion en tiempo real de mensajes de usuario en plataformas de atencion al cliente: la inferencia con beam_size=1 y max_decoding_length limitado ofrece baja latencia para frases cortas.
- Generacion de datos sinteticos para entrenamiento (back-translation): util para crear corpus paralelos en idiomas de bajos recursos, aprovechando la naturaleza multilingue del modelo.
- Traduccion de subtitulos y transcripciones: el modelo maneja frases cortas y medianas, adecuado para procesar segmentos de audio transcritos en pipelines de video.
- Investigacion en traduccion automatica de bajos recursos: como checkpoint de referencia multilingue para comparar tecnicas de back-translation y evaluar en benchmarks como FLORES-200.
- Procesamiento por lotes en entornos sin GPU: la conversion CTranslate2 con bfloat16 permite ejecutar traduccion masiva en CPU con throughput razonable.

## Benchmarks y rendimiento

Evaluacion reportada en la model card sobre FLORES-200 devtest, direccion en-uk (ingles a ucraniano), primeras 400 frases, decodificacion greedy, en CPU (auto):

| Metrica | Valor |
|---|---|
| BLEU | 29.13 |
| chrF | 57.85 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14-16 GB en bfloat16 (7B parametros x 2 bytes, mas overhead de activaciones y cache). El repo ocupa 16.6 GB.
- GPU recomendadas: A100 40GB, H100, L40S, RTX 4090 (24 GB) para bfloat16; GPUs con 16 GB como RTX 4080 o A4000 pueden ser justas y requerir ajustes de batch.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con bfloat16; en GPUs de 16 GB puede requerir cuantizacion adicional o batch reducido.
- Opciones de despliegue: CTranslate2 (runtime nativo del repo), con soporte de CPU y GPU; tambien puede convertirse o usarse con servidores compatibles con CTranslate2. No se documenta soporte directo de vLLM, llama.cpp u Ollama para este formato.
- Latencia y throughput estimados: no disponibles de forma numerica; la model card indica evaluacion en CPU con decodificacion greedy y beam_size=1 para minimizar latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CTranslate2HQ/madlad400-7b-mt-bt-ct2 | 7B | No disponible | Traduccion multilingue (T5, back-translation) | Apache-2.0 | Hugging Face (CTranslate2) |
| google/madlad400-7b-mt-bt | 7B | No disponible | Traduccion multilingue (modelo base original) | Apache-2.0 | Hugging Face (transformers) |
| google/madlad400-3b-mt | 3B | No disponible | Traduccion multilingue | Apache-2.0 | Hugging Face |
| NLLB-200 (Meta, 600M-54B) | 600M-54B | No disponible | Traduccion multilingue (200 idiomas) | CC-BY-NC (uso no comercial en varias versiones) | Hugging Face |

La principal diferencia frente al modelo base es el formato y la cuantizacion (CTranslate2 bfloat16), que prioriza eficiencia de inferencia. Frente a NLLB-200, MADLAD-400 cubre mas idiomas y usa licencia Apache-2.0, mas permisiva para uso comercial.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo multilingue entrenado con datos web, puede heredar sesgos de los corpus de origen.
- Riesgo de alucinacion: en traduccion, puede producir traducciones fluidas pero incorrectas en idiomas de bajos recursos o dominios especializados.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el rendimiento varia segun el par de idiomas y la calidad de los datos disponibles para cada uno.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base original y las condiciones de los datos de entrenamiento.
- Caveats para produccion: la conversion esta cuantizada en bfloat16; para GPUs sin soporte nativo de bfloat16 puede ser necesario usar otro tipo de computo. El repo tiene 0 descargas y 0 likes, lo que indica que es una conversion reciente y poco validada por la comunidad. Verificar la calidad de la tokenizacion y el manejo de prefijos `<2xx>` en el pipeline de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CTranslate2HQ/madlad400-7b-mt-bt-ct2
- Modelo base original: https://huggingface.co/google/madlad400-7b-mt-bt
- CTranslate2 (GitHub): https://github.com/OpenNMT/CTranslate2
