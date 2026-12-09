# 17slever17/translate-plamo-3-sub-0.8b-GGUF

## Resumen

Translate PLaMo 3 Sub 0.8B es un modelo de traduccion especializado en subtitulos, retransmisiones en directo y habla conversacional, publicado por el usuario 17slever17 como fine-tune de PLaMo 3 Translate 0.8B (desarrollado originalmente por Preferred Networks). El modelo parte de la arquitectura PLaMo 3, un transformer causal de 890 millones de parametros, y se ha ajustado combinando datos de subtitulos conversacionales con datos generales de traduccion para mejorar la naturalidad del fraseo en contextos de dialogo.

La relevancia de esta ficha radica en su enfoque vertical: frente a modelos de traduccion genericos, incorpora un formato de prompt nativo (PFML3) que acepta segmentos previos de origen y traduccion, informacion de genero del hablante y estilo, lo que permite mantener coherencia en conversaciones multi-turno. Cubre 53 idiomas, aunque el fine-tuning se centro en ingles, ruso, espanol, aleman y japones.

Se distribuye en formato GGUF (Q4_K_M, 573 MB) para su uso con llama.cpp, lo que facilita el despliegue en hardware modesto, y en formato Transformers con bfloat16. La licencia es la PLaMo Community License, que impone restricciones que deben revisarse antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (PLaMo 3) |
| Parametros totales | 890.344.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (573 MB); pesos originales en bfloat16 |
| Idiomas soportados | 53 idiomas (ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh) |
| Licencia | PLaMo Community License (license: other) |
| Formato de pesos | safetensors (Transformers) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de 890 millones de parametros, heredado de PLaMo 3 Translate 0.8B. El fine-tune combina datos de subtitulos conversacionales con datos generales de traduccion, segun indica la model card. El objetivo declarado es adaptar el estilo al habla conversacional y al fraseo natural de subtitulos, con una mejora modesta en calidad global pero perceptible en revision cualitativa. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal no esta en la arquitectura sino en el formato de prompt nativo PFML3, que estructura la peticion con etiquetas como dataset, context, input y output, y permite pasar segmentos previos alternando mensajes de usuario y asistente. Tambien admite metadatos de contexto como genero y estilo del hablante, lo que condiciona el registro de la traduccion. El modelo se evalua con decodificacion greedy y se distribuye cuantizado en Q4_K_M para llama.cpp.

## Capacidades

- Traduccion de texto entre 53 idiomas, con foco en en, ru, es, de y ja.
- Traduccion de subtitulos con contexto conversacional: acepta segmentos previos de origen y traduccion para mantener coherencia.
- Condicionamiento por genero y estilo del hablante mediante el campo de contexto.
- Traduccion multi-turno en formato chat (mensajes user/assistant alternados).
- Integracion con llama.cpp mediante servidor HTTP y con Transformers mediante `trust_remote_code`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Subtitulacion de series y peliculas: el modelo recibe los subtitulos previos como contexto y traduce el segmento actual manteniendo coherencia de registro y terminologia entre lineas.
- Retransmisiones en directo: con latencia baja gracias a sus 0.8B parametros y cuantizacion Q4_K_M, puede traducir segmentos cortos de habla conversacional en tiempo casi real.
- Localizacion de contenido conversacional en redes sociales: el condicionamiento por estilo (por ejemplo, "friendly") permite adaptar el tono a la audiencia.
- Traduccion de transcripciones de reuniones o podcasts: el contexto multi-turno ayuda a resolver referencias y elipsis propias del habla.
- Pre-traduccion asistida para revisores humanos: la salida en espanol, ruso, aleman o japones sirve como borrador que un editor pule.
- Despliegue en entornos con recursos limitados: al caber en CPU o GPU de gama baja con llama.cpp, es apto para servicios embebidos o edge.
- Traduccion de dialogos en videojuegos: el formato de contexto con genero y estilo del personaje permite diferenciar voces.

## Benchmarks y rendimiento

Resultados sobre 573 ejemplos reservados de traduccion de subtitulos, decodificacion greedy, GGUF Q4_K_M. Los datos de Gemma 4 E2B proceden del benchmark previo del mismo autor.

| Modelo | chrF++ ↑ | BERTScore ↑ | COMET-DA ↑ | COMETKiwi ↑ | MetricX-24 Ref ↓ | MetricX-24 QE ↓ |
|---|---:|---:|---:|---:|---:|---:|
| PLaMo 3 Translate 0.8B Q4_K_M | 43.8223 | 0.835905 | 0.784057 | 0.744521 | 3.7963 | 3.0578 |
| Translate PLaMo 3 Sub 0.8B Q4_K_M | 43.9376 | 0.839780 | 0.790166 | 0.743799 | 3.5782 | 2.9569 |
| Gemma 4 E2B Q4_K_XL | 45.0172 | 0.836204 | 0.782135 | 0.732084 | 3.8652 | 3.3755 |

MetricX-24 Ref por idioma destino:

| Modelo | Ruso ↓ | Ingles ↓ | Japones ↓ | Espanol ↓ | Aleman ↓ |
|---|---:|---:|---:|---:|---:|
| PLaMo 3 Translate 0.8B Q4_K_M | 4.858 | 3.884 | 2.012 | 4.157 | 2.386 |
| Translate PLaMo 3 Sub 0.8B Q4_K_M | 4.509 | 3.887 | 2.006 | 3.758 | 2.168 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 0.6-1 GB en Q4_K_M; unos 1.8-2 GB en bfloat16.
- Cabe en cualquier GPU consumer reciente (RTX 3060 12 GB, RTX 4060, RTX 4090) y en muchas integradas; tambien funciona en CPU.
- Despliegue recomendado con llama.cpp (`llama-server`) o Ollama; para Transformers se requiere `trust_remote_code=True` y bfloat16.
- Tambien es compatible con vLLM y TGI si se convierte o se sirve desde safetensors, aunque no se documentan configuraciones especificas.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano y cuantizacion se espera decodificacion en decenas de tokens por segundo en GPU consumer y en el orden de unidades a decenas en CPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Translate PLaMo 3 Sub 0.8B | 0.89B | no disponible | Traduccion de subtitulos conversacionales | PLaMo Community License | safetensors, GGUF |
| PLaMo 3 Translate 0.8B | 0.8B | no disponible | Traduccion general multilingue | PLaMo Community License | safetensors |
| Gemma 4 E2B | no disponible en la informacion | no disponible | Traduccion general (referencia del benchmark) | no disponible en la informacion | GGUF Q4_K_XL |

En el benchmark de subtitulos, Translate PLaMo 3 Sub supera a su base en chrF++, BERTScore, COMET-DA, MetricX-24 Ref y MetricX-24 QE, y queda por debajo de Gemma 4 E2B en chrF++ y BERTScore pero por encima en COMET-DA, COMETKiwi y ambas MetricX-24.

## Limitaciones y advertencias

- La mejora sobre el modelo base es modesta en calidad global; la ventaja principal es estilistica en contextos conversacionales.
- El fine-tuning se concentro en en, ru, es, de y ja; el rendimiento en los otros 48 idiomas puede ser inferior.
- Riesgo de alucinacion y de omitir o inventar informacion en segmentos ambiguos o muy cortos.
- La licencia PLaMo Community License impone condiciones especificas; debe revisarse antes de uso comercial o redistribucion.
- No se documentan sesgos especificos, pero al ser un fine-tune sobre datos conversacionales puede heredar sesgos de genero o registro del corpus.
- Longitud de contexto no disponible; el uso con muchos segmentos previos puede degradar la calidad o exceder la ventana.
- El modelo esta pensado para traduccion; no debe usarse como asistente general ni para tareas de razonamiento abierto.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/17slever17/translate-plamo-3-sub-0.8b-GGUF
- Hugging Face (Transformers): https://huggingface.co/17slever17/translate-plamo-3-sub-0.8b
- Modelo base: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- Benchmark previo de subtitulos (Gemma 4 E2B): https://huggingface.co/17slever17/translate-gemma-4-sub-e2b#benchmark-results
- Licencia PLaMo Community: https://plamo.preferredai.jp/info/plamo-community-license-en
