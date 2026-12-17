# melser/es-en-translate-small-en-es-v67

## Resumen

`melser/es-en-translate-small-en-es-v67` es un modelo de traduccion automatica ingles→espanol basado en la arquitectura Marian (encoder-decoder transformer) de OPUS-MT. Lo desarrolla el usuario melser como fine-tuning de `Helsinki-NLP/opus-mt-en-es`, con 77,9 millones de parametros y una ventana de contexto limitada por el diseno original de Marian (no se especifica en la informacion disponible; la evaluacion usa `max_len=256`).

El modelo forma parte de la familia "es-en-translate student" y corresponde a la release v67. Su entrenamiento combina una fase de "lengthmix" (20.000 pares originales mas 5.000 pares concatenados de 3 a 5 frases, 300 pasos) con una adaptacion al dominio social: texto social monolingue traducido por `hy-mt3-1.8b`, filtrado con `comet-qe` permisivo y mezclado con los datos de lengthmix (800 pasos totales de adaptacion social para la base). Segun la model card, este checkpoint es identico al v66 porque la continuacion social escalada no aporto una mejora clara y se descarto.

Su relevancia practica reside en el equilibrio calidad/velocidad para inferencia en CPU: con exportacion CTranslate2 int8 alcanza 83,54 frases/s en una Tesla T4 y 14,16 frases/s en un Xeon, con 39,73 BLEU en WMT24++ es-MX y 40,19 BLEU en OPUS test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (encoder-decoder transformer) |
| Parametros totales | 77.484.009 (77,9 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluacion con `max_len=256`) |
| Tipos de cuantizacion | int8 (exportacion CTranslate2 incluida en `ctranslate2/small-en-es-int8`) |
| Idiomas soportados | ingles (en) y espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y CTranslate2 int8 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Marian de OPUS-MT, un transformer encoder-decoder disenado especificamente para traduccion automatica neuronal. Parte de los pesos de `Helsinki-NLP/opus-mt-en-es` y se afina en dos fases segun la model card: primero una fase "lengthmix" con 20.000 pares originales mas 5.000 pares concatenados de 3 a 5 frases durante 300 pasos; despues, una adaptacion al dominio social con texto social monolingue traducido por `hy-mt3-1.8b`, filtrado mediante `comet-qe` con criterio permisivo y mezclado con los datos de lengthmix (800 pasos totales de adaptacion social para la base).

La seleccion de este checkpoint (v67) mantiene los pesos del v66: la continuacion social escalada no produjo una mejora clara y fue rechazada. No se documentan tecnicas de RLHF, DPO ni innovaciones de decodificacion especulativa en la informacion disponible. La exportacion a CTranslate2 int8 se incluye en el repositorio para despliegue en produccion.

## Capacidades

- Traduccion automatica de texto de ingles a espanol (direccion en→es).
- Generacion de texto condicionada a la tarea de traduccion (pipeline `translation`, `text2text-generation`).
- Manejo de lotes (`batch`) con padding y decodificacion por beams (`num_beams=2` recomendado).
- Compatible con el ecosistema `transformers` mediante `MarianMTModel` y `MarianTokenizer`.
- Exportacion lista para CTranslate2 con cuantizacion int8 para inferencia en CPU y GPU.
- No dispone de tool calling, function calling, modo de razonamiento, vision, audio ni capacidades de agente segun la informacion disponible.
- Soporte multilingue limitado estrictamente a ingles y espanol.

## Casos de uso

- Traduccion de documentacion tecnica en pipelines de CI/CD: el modelo puede traducir ficheros Markdown o cadenas de recursos de forma por lotes en CPU (14,16 frases/s en Xeon con batch 32), integrándose como paso previo a la publicacion de documentacion en espanol.
- Localizacion de interfaces y catalogos de producto: con 40,19 BLEU en OPUS test y 39,73 BLEU en WMT24++ es-MX, es adecuado para traducir cadenas cortas y medias de aplicaciones donde se requiere baja latencia y coste minimo.
- Traduccion de contenido de redes sociales y foros: la adaptacion al dominio social con datos filtrados por `comet-qe` lo hace apropiado para traducir publicaciones y comentarios de usuarios en tiempo real.
- Procesamiento de resenas y feedback de clientes: permite traducir grandes volumenes de opiniones en ingles a espanol para analisis de sentimiento o agregacion de metricas, aprovechando el rendimiento de 83,54 frases/s en T4.
- Traduccion de correos y comunicaciones de atencion al cliente: su tamano reducido (77,9 M) permite desplegarlo en infraestructura modesta con CTranslate2 int8 y responder con latencia baja en entornos de soporte.
- Generacion de subtitulos o transcripciones traducidas: con `max_new_tokens=128` y beam 2 puede traducir segmentos de subtitulos por lotes, aunque la longitud de contexto no esta documentada y conviene validar frases largas.
- Traduccion de articulos y noticias para agregadores: el checkpoint es util en flujos de ingestion donde se traduce contenido en ingles antes de indexarlo o publicarlo en espanol.

## Benchmarks y rendimiento

Resultados de BLEU publicados en la model card con la exportacion CTranslate2 int8 y beam 2 (en→es):

| Benchmark | Frases | BLEU |
|---|---|---|
| WMT24++ es-MX (`max_len=256`) | 959 | 39,73 |
| FLORES-200 devtest | 1.012 | 27,47 |
| OPUS test | 300 | 40,19 |

Rendimiento medido (en→es):

| Entorno | Configuracion | Throughput |
|---|---|---|
| Tesla T4 | CTranslate2 int8, batch 96 | 83,54 frases/s |
| Xeon CPU | batch 32, intra_threads 4 | 14,16 frases/s |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 77,9 M de parametros, en fp32 ocupa aproximadamente 0,31 GB de pesos; en int8 con CTranslate2, alrededor de 0,08 GB. La VRAM total depende del tamano de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU moderna es suficiente; los benchmarks se realizaron en una Tesla T4. Tambien es viable en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, con margen amplio, incluidas GPUs con 4 GB o menos de VRAM.
- Opciones de despliegue: `transformers` (MarianMTModel), CTranslate2 (exportacion int8 incluida en `ctranslate2/small-en-es-int8`), y servidores compatibles con el pipeline de traduccion. No se mencionan vLLM, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput estimados: 83,54 frases/s en Tesla T4 (int8, batch 96) y 14,16 frases/s en Xeon CPU (batch 32, intra_threads 4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| `melser/es-en-translate-small-en-es-v67` | 77,9 M | no disponible | en, es | Apache 2.0 | 39,73 BLEU WMT24++ es-MX; 27,47 BLEU FLORES-200; 40,19 BLEU OPUS test |
| `Helsinki-NLP/opus-mt-en-es` (modelo base) | no disponible en la informacion | no disponible | en, es | no disponible en la informacion | no disponible en la informacion |
| Otros modelos de traduccion en→es de la familia OPUS-MT | no disponible | no disponible | en, es | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo traduce en la direccion en→es; no soporta es→en ni otros pares de idiomas.
- La longitud de contexto no esta documentada; la evaluacion emplea `max_len=256`, por lo que secuencias mas largas pueden degradar la calidad o truncarse.
- La model card advierte de que deben revisarse las licencias de los corpus de entrenamiento OPUS subyacentes antes de redistribuir el modelo, pese a que la licencia declarada sea Apache 2.0.
- Riesgo de alucinacion y errores de traduccion en dominios especializados (juridico, medico, tecnico muy especifico) no evaluados en los benchmarks publicados.
- El checkpoint v67 es identico al v66; no incorpora las mejoras de la continuacion social escalada, que fue descartada por falta de mejora clara.
- El BLEU en FLORES-200 (27,47) es notablemente inferior al de WMT24++ es-MX y OPUS test, lo que sugiere variabilidad segun el dominio y la variedad del espanol.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.
- Para produccion se recomienda usar beam 2 en CTranslate2; beam 1 es mas rapido pero de menor calidad segun la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/melser/es-en-translate-small-en-es-v67
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-es
- Scripts de entrenamiento y resultados de evaluacion: https://github.com/nglmercer/es-en-translate
- Notas de release y metricas completas: https://github.com/nglmercer/es-en-translate/blob/main/release/README.md
