# AvrovaDonz/Pan

## Resumen

Pan es un modelo de traduccion automatica neuronal (NMT) ligero, desarrollado por el usuario AvrovaDonz, disenado especificamente para inferencia en CPU en dispositivos locales. Cubre la direccion ingles a chino simplificado (`eng_Latn` a `zho_Hans`) con una arquitectura DeepThinNMT de 10 capas de codificador y un decodificador SSRU de una sola capa con atencion cruzada y cache KV.

Con 11.541.248 parametros unicos y un vocabulario compartido SentencePiece de 16.384 tokens, el modelo es un release de pesos congelados (baseline `mix-v1`, entrenado 24.000 pasos hasta la epoca 9) pensado para despliegue en entornos con recursos muy limitados, como portatiles, dispositivos embebidos o entornos sin GPU. Incluye un shortlist lexico opcional (`shortlist_k512_v2.json`) que restringe el espacio de candidatos del decodificador para acelerar la inferencia.

Su relevancia actual radica en su huella extremadamente reducida y en su licencia WTFPLNC v1, que introduce restricciones especificas (clausula "No Claude"). No es un modelo de proposito general, sino un sistema NMT dedicado a un unico par de idiomas y direccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepThinNMT: 10 capas de codificador + 1 capa de decodificador SSRU con atencion cruzada y cache KV |
| Parametros totales | 11.541.248 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 192 tokens maximos de entrada (longitud de frase fuente) |
| Tipos de cuantizacion | FP32 (EMA); no se proporcionan artefactos cuantizados; posible conversion a INT8 mediante scripts QAT/exportacion del repositorio GitHub |
| Idiomas soportados | Ingles a chino simplificado (`eng_Latn` a `zho_Hans`) |
| Licencia | WTFPLNC v1 (incluye clausula "No Claude") |
| Formato de pesos | PyTorch (`.pt`, weights-only FP32 EMA); configuracion en `config.json`; tokenizer SentencePiece `.model`/`.vocab` |

## Arquitectura y entrenamiento

El modelo emplea una variante compacta de transformer encoder-decoder denominada `DeepThinNMT`. El codificador tiene 10 capas con dimension oculta `d_model=256`, dimension de feed-forward `d_ff=512`, 4 cabezas de atencion y normalizacion `qk_norm=true`, sin compartir pesos entre capas del codificador (`share_enc_layers=false`). El decodificador es una unica capa SSRU (Simple Recurrent Unit simplification) con atencion cruzada sobre el codificador y cache KV, lo que reduce drasticamente el coste de decodificacion autoregresiva. La capa de salida comparte los pesos con la embedding de entrada (`lm_head.weight is embed.weight`).

El entrenamiento se detuvo a los 24.000 pasos (epoca 9). No se detalla la composicion del dataset de entrenamiento (alojado como `AvrovaDonz/Pan-Pretrain` en Hugging Face) ni el numero total de tokens, la presencia de RLHF/DPO ni otras tecnicas de alineacion. El modelo se distribuye como pesos EMA congelados en precision FP32 sin estados de optimizador ni scheduler. Incluye un shortlist lexico opcional (`shortlist_k512_v2.json`, con `top_k=64` y `global_top_k=256`) que reduce el conjunto de candidatos del decodificador para acelerar la generacion en CPU.

## Capacidades

- Traduccion automatica ingles a chino simplificado en un unico sentido.
- Decodificacion greedy con soporte de shortlist lexico para acelerar la inferencia en CPU.
- Inferencia en CPU de un solo hilo con latencia baja (p50 de 21,97 ms y p95 de 35,17 ms por frase en la configuracion de benchmark).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni capacidades de agente.
- No soporta vision, audio ni modos thinking.
- No es un modelo conversacional ni generalista: no permite dialogos multi-turno.

## Casos de uso

- Traduccion local de textos en dispositivos sin GPU: el modelo puede ejecutarse en CPU de un portatil o un dispositivo embebido para traducir frases individuales de ingles a chino simplificado sin conectividad ni servicios en la nube.
- Integracion en mayores pipelines de procesamiento de documentos: traducir automaticamente segmentos de texto en ingles (articulos, correos, documentacion) a chino simplificado en entornos de servidor con CPU.
- Sistemas de traduccion en tiempo real de bajo consumo: por su latencia p50 de 21,97 ms por frase, puede usarse en aplicaciones de traduccion de subtitulos o mensajes en tiempo real en dispositivos de recursos limitados.
- Procesamiento por lotes en entornos sin GPU: traduccion masiva de ficheros TSV o corpus de frases para alimentar pipelines de analisis y busqueda en chino.
- Prototipado academico de NMT compacto: util como baseline reproducible para investigacion en traduccion automatica neuronal de bajo presupuesto computacional, gracias a la arquitectura `DeepThinNMT`, el codigo de modelado incluido y el tokenizador SentencePiece.
- Traduccion offline en plataformas con restricciones de privacidad: al ejecutarse enteramente en local, permite traducir contenido sensible sin enviar datos a terceros.
- Sistemas embebidos de traduccion de interfaz: anuncios, menus o mensajes predefinidos de ingles a chino simplificado en dispositivos de memoria reducida (el repositorio de pesos ocupa 0,0 GB segun Hugging Face).

## Benchmarks y rendimiento

Evaluacion sobre FLORES-200 dev (997 frases), direccion `eng_Latn` a `zho_Hans`, `ema.pt` (paso 24.000), `pan_16k_v2.model`, `shortlist_k512_v2.json`, `max_new_tokens=192`, CPU de un solo hilo, FP32:

| Metrica | Resultado |
|---|---|
| BLEU (sacreBLEU 2.6.0, `tok:zh`, `case:mixed`, `eff:no`) | 18,02 |
| chrF++ (sacreBLEU 2.6.0, `nc:6`, `nw:2`, `eff:yes`) | 13,07 |
| Tokens de salida medios por frase | 28,6 |
| Throughput (CPU, un hilo, batch=1, shortlist) | aprox. 1.227,6 tok/s |
| Latencia p50 / p95 | 21,97 ms / 35,17 ms |

No se han publicado resultados comparativos con otros modelos de NMT en la informacion disponible. El autor advierte que los datos son de una unica semilla y ejecucion, sin intervalos de confianza.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo esta disenado para CPU. No se proporciona requisito de VRAM para GPU.
- GPU recomendadas: no disponible (el modelo no esta disenado para GPU).
- Cabe en consumer GPU: no aplica; esta orientado exclusivamente a CPU.
- Opciones de despliegue: PyTorch nativo con `torch` y `sentencepiece` como dependencias; no se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: p50 de 21,97 ms, p95 de 35,17 ms, y aproximadamente 1.227,6 tok/s en CPU de un solo hilo con shortlist y batch=1 (medidos en el benchmark declarado).

## Comparativa con modelos similares

No se han encontrado modelos comparables en la informacion proporcionada. Como referencia de categoria, se trata de un NMT compacto (~11,5 M de parametros) para ingles a chino simplificado, una categoria donde los modelos publicados habituales suelen ser mucho mayores (cientos de millones de parametros). Se indica "no disponible" por falta de datos comparativos en la informacion facilitada.

## Limitaciones y advertencias

- Direccion limitada: entrenado y evaluado solo para ingles a chino simplificado; no garantiza calidad en chino a ingles ni en otros pares de idiomas.
- Longitud de entrada: limite de 192 tokens de fuente; entradas mas largas deben segmentarse manualmente.
- Calidad moderada: los valores de BLEU (18,02) y chrF++ (13,07) en FLORES-200 indican un rendimiento modesto que puede no ser suficiente para uso profesional en todos los dominios.
- Shortlist: usar `shortlist_k512_v2.json` restringe los candidatos del decodificador y puede alterar la calidad respecto a la decodificacion con el vocabulario completo.
- Riesgo de alucinacion y degradacion fuera de dominio: el autor advierte que el modelo es un NMT pequeno y no un LLM general; el trato de entradas fuera de la distribucion de entrenamiento puede degradarse significativamente.
- Licencia: WTFPLNC v1 incluye clausula "No Claude" y restricciones adicionales; es imprescindible revisar el fichero `LICENSE` antes de cualquier uso, especialmente comercial o en produccion.
- Precision: no se ofrecen artefactos cuantizados INT8 por defecto; las conversiones deben realizarse con los scripts del repositorio GitHub.
- Reproducibilidad: los benchmarks corresponden a una unica semilla y ejecucion, sin intervalos de confianza.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AvrovaDonz/Pan
- Repositorio fuente en GitHub: https://github.com/AvrovaDonz2026/pan
- Dataset de preentrenamiento: https://huggingface.co/datasets/AvrovaDonz/Pan-Pretrain
- Licencia WTFPLNC v1: https://github.com/AvrovaDonz2026/WTFPLNC/blob/main/LICENSE
