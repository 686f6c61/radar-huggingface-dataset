# krotreaksmey/khmerAndEnglishTranslate

## Resumen
`khmerAndEnglishTranslate` es un modelo de traduccion automatica neuronal jemer-ingles desarrollado por el usuario de Hugging Face krotreaksmey como proyecto academico de la asignatura M2 Deep Learning. Se trata de un transformer encoder-decoder clasico (post-LN, sin mecanismos MoE ni atencion lineal) de 62,58 millones de parametros, entrenado desde cero en PyTorch puro con tokenizacion SentencePiece BPE de 12.000 tokens por idioma.

El modelo resuelve el problema de la traduccion de jemer (km) a ingles (en), un par de idiomas con escasos recursos y pocas alternativas abiertas de calidad. Su relevancia radica en que ofrece pesos, tokenizadores, script de inferencia y evaluacion reproducible en un unico repositorio de 0,3 GB, entrenado en una Tesla T4 de Google Colab en menos de 70 minutos, lo que lo hace facil de reproducir y desplegar en hardware modesto.

El autor reporta un BLEU-4 de 24,00 en modo raw y 25,73 con normalizador formal sobre un benchmark conversacional fuera de distribucion de 60 pares, y de 12,46 sobre 150 muestras de noticias humanas del Asian Language Treebank. No obstante, la licencia CC-BY-4.0 permite uso comercial con atribucion y el modelo solo cubre la direccion jemer a ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq encoder-decoder post-LN (`norm_first=False`) |
| Parametros totales | 62.584.544 (62,58M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no especificada en la model card) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch fp16/AMP; pesos en fp32/fp16) |
| Idiomas soportados | jemer (km) y ingles (en), solo direccion km -> en |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch `.pt` (bundle con `model_state_dict`, `config` y metadatos); tokenizadores SentencePiece `.model`/`.vocab` |
| Dimension del modelo (`d_model`) | 512 |
| Cabezas de atencion (`nhead`) | 8 (`d_k = 64`) |
| Capas encoder / decoder | 6 + 6 |
| Feed-forward (`dim_feedforward`) | 2048 (activacion ReLU) |
| Tokenizacion | SentencePiece BPE, 12.000 tokens por idioma |
| Codificacion posicional | Sinusoidal |
| Decodificacion | Beam search (`beam_size=4`, `length_penalty=0.6`) + normalizador formal de jemer |

## Arquitectura y entrenamiento
El modelo es un transformer sequence-to-sequence estandar con 6 capas de encoder y 6 de decoder, `d_model=512`, 8 cabezas de atencion y una capa feed-forward de 2048 neuronas con ReLU. Usa normalizacion post-LN, embeddings posicionales sinusoidales y dropout de 0,1. No incorpora innovaciones como decodificacion especulativa, atencion lineal ni mezcla de expertos: su interes esta en la calidad del pipeline de datos y en la reproducibilidad.

El entrenamiento se realizo desde cero sobre el dataset propio `krotreaksmey/khmer-translate-English` (`Balanced Super v4`), con 85.880 pares de entrenamiento equilibrados al 25% en cuatro tramos de longitud (short, medium, long, very_long), 6.314 de validacion y 6.275 de test. Las fuentes incluyen `daily_casual`, `paracrawl_v2_clean` (top 3,55% de 1,5M filas), `alt_human_news`, `dict_modern_common`, `seyhalite_all`, `register_aug` y `everyday_curated` (1.009 pares dorados unicos). Se entrenaron 40 epocas con Adam (lr=3e-4), warmup lineal del 8% y decaimiento coseno, `label_smoothing=0.1`, fp16 AMP en una Tesla T4 de Google Colab durante 69,5 minutos. El mejor checkpoint se guardo en la epoca 31 con `best_val_loss = 1.9608`. No se menciona uso de RLHF ni DPO.

## Capacidades
- Traduccion automatica jemer a ingles en dominios cotidianos, conversacionales y noticias.
- Tokenizacion especifica para jemer y para ingles mediante dos modelos SentencePiece BPE de 12.000 tokens.
- Decodificacion con beam search (`beam_size=4`) y normalizacion formal de jemer que mejora la puntuacion BLEU en +1,73 puntos frente al modo raw.
- Gestion de frases de distintas longitudes gracias al entrenamiento balanceado en cuatro tramos (short, medium, long, very_long).
- Inferencia autocontenida en Python con el script `inference.py` incluido en el repositorio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking: es exclusivamente un modelo de traduccion.

## Casos de uso
- **Localizacion de contenido digital jemer**: editoriales y medios pueden traducir articulos, publicaciones de blogs o fichas de producto del jemer al ingles usando beam search con normalizador formal, aprovechando que el modelo fue entrenado con `alt_human_news` para el registro periodistico.
- **Atencion al cliente en mercados de Camboya**: un sistema de soporte puede preprocesar consultas de usuarios escritas en jemer y mostrar al agente una traduccion al ingles antes de responder, dado el entrenamiento en el dominio `daily_casual` y en pares conversacionales.
- **Traduccion en aplicaciones de mensajeria**: integracion del modelo via `inference.py` en un backend ligero (0,3 GB de checkpoint) para traducir mensajes de chat jemer a ingles en tiempo casi real con beam search de 4.
- **Investigacion academica en MT de bajos recursos**: el modelo sirve como linea base reproducible para comparar tecnicas de traduccion jemer-ingles, dado que publica arquitectura, hiperparametros, dataset y metricas verificables en el repo.
- **Procesamiento de documentos administrativos**: extraccion y traduccion de textos cortos en jemer (formularios, correos, notificaciones) hacia ingles para flujos documentales internos, aprovechando la inclusion del diccionario moderno y pares curados.
- **Evaluacion de distribucion fuera de dominio**: investigadores pueden usar el modelo para medir degradacion de BLEU entre dominio conversacional (25,73) y periodistico (12,46), lo que ayuda a dimensionar la brecha de dominio al desplegar soluciones reales.
- **Pipeline de datos multilingues**: uso como paso previo para enriquecer datasets en jemer con su equivalente en ingles antes de alimentar modelos mayores.

## Benchmarks y rendimiento

Los valores siguientes son los declarados oficialmente por el autor en el `model-index` de la model card, todos marcados como no verificados externamente (`verified: false`).

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Traduccion jemer-ingles (conversacional OOD) | OOD Conversational Benchmark (60 pares no vistos) | BLEU-4 (beam=4, con normalizador formal) | 25,73 |
| Traduccion jemer-ingles (conversacional OOD) | OOD Conversational Benchmark (60 pares no vistos) | BLEU-4 (beam=4, raw) | 24,00 |
| Traduccion jemer-ingles (noticias) | Asian Language Treebank (ALT) Test (150 muestras) | BLEU-4 (beam=4) | 12,46 |

Progresion interna reportada por el autor entre versiones del mismo proyecto:

| Version | Datos de entrenamiento | Parametros / Vocab | OOD Greedy BLEU-4 (60) | OOD Beam(4) BLEU-4 (60) | ALT Human News (150) |
|---|---|---|---|---|---|
| v1 Baseline | 50k raw | 56,4M / 8k | — | — | — |
| v2 Balanced | 50k + 8x curados | 56,4M / 8k | 1,75 | 2,40 | — |
| v3 Anti-Mem | 57k con diccionario | 13,5M / 8k | 3,32 | 3,29 | — |
| v4 (este modelo) | 85,9k Balanced v4 | 62,6M / 12k | 21,23 | 24,00 raw / 25,73 con normalizador | 12,46 |

No hay comparaciones con modelos externos como NLLB, M2M-100, Google Translate o PhoMT en la informacion disponible.

## Requisitos de hardware
- **VRAM para inferencia**: con 62,58M de parametros en fp16 el checkpoint ocupa aproximadamente 125 MB de pesos (0,3 GB de repo completo con tokenizadores y scripts); en fp32 serian unos 250 MB. Con activaciones de beam search de tamano 4 la VRAM total esperada se manteniene por debajo de 2 GB, por lo que cabe en cualquier GPU con 4 GB o mas. No disponible un dato medido de VRAM pico.
- **GPU recomendadas**: el autor lo entreno en una Tesla T4 (Google Colab), lo que indica que funciona sin problemas en GPU de gama media como T4, RTX 3060, RTX 4070 o superiores; tambien en A100/H100 para lotes grandes.
- **Consumer GPU**: si, cabe en cualquier GPU consumer con >=4 GB de VRAM, e incluso en CPU para lotes pequenos (la latencia en CPU no esta documentada).
- **Despliegue**: al ser un checkpoint PyTorch nativo (`nn.TransformerEncoder`/`Decoder`), se carga con PyTorch y el script `inference.py`. No se declara soporte en vLLM, llama.cpp, Ollama ni TGI (no es un formato GGUF ni un modelo generativo autoregresivo general).
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| `krotreaksmey/khmerAndEnglishTranslate` (este modelo) | 62,58M | no disponible | CC-BY-4.0 | Encoder-decoder transformer entrenado desde cero, solo km -> en | Hugging Face, 0 descargas, 0 likes |
| No disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria (traduccion jemer-ingles) en los datos proporcionados. Como referencia de categoria, sistemas como NLLB-200 o M2M-100 cubren el par km-en pero sus parametros, contexto y licencias no estan documentados en esta ficha por no aparecer en las fuentes consultadas.

## Limitaciones y advertencias
- **Direccion unica**: la model card describe el modelo como "Khmer -> English Transformer"; no se documenta soporte para traduccion ingles -> jemer pese al nombre del identificador.
- **Fuera de dominio**: el BLEU-4 cae de 25,73 en conversacional OOD a 12,46 en noticias humanas (ALT), lo que indica una degradacion notable en registro periodistico.
- **Benchmarks no verificados**: todas las metricas del `model-index` estan marcadas con `verified: false`, declaradas por el autor, y no hay evaluaciones independientes.
- **Alucinacion y fidelidad**: al ser un modelo seq2seq pequeno entrenado sobre datos parcialmente sinteticos (`register_aug`, `paracrawl_v2_clean`), existe riesgo de omisiones, repeticiones o traducciones plausibles pero incorrectas en frases largas.
- **Sesgos**: el dataset incluye fuentes web y conversacionales; no se documentan analisis de sesgo por genero, religion o regionalismo.
- **Longitud de contexto**: no especificada; el entrenamiento con cuatro tramos de longitud sugiere soporte limitado a frases o parrafos cortos, no a documentos largos.
- **Licencia**: CC-BY-4.0 permite uso comercial siempre que se atribuya al autor y se indique la licencia; cualquier deriva debe mantener la misma licencia.
- **Madurez del proyecto**: 0 descargas y 0 likes en Hugging Face; es un proyecto academico sin mantenimiento declarado. Se recomienda validar en produccion con un conjunto propio antes de desplegar.
- **Formato no estandar**: al no existir conversiones a GGUF ni integraciones con servidores de inferencia populares, el despliegue requiere cargar el script de PyTorch incluido.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/krotreaksmey/khmerAndEnglishTranslate
- Dataset de entrenamiento: https://huggingface.co/datasets/krotreaksmey/khmer-translate-English
- Dataset ALT (evaluacion noticias): https://huggingface.co/datasets/mutiyama/alt
- Archivos del repo: `kh_en_transformer_v2.pt`, `tokenizers/sp_kh.{model,vocab}`, `tokenizers/sp_en.{model,vocab}`, `inference.py`, `config.json`, `eval_results.json`
- Otros enlaces (papers, blogs, demos): no disponibles en la informacion proporcionada.
