# lazylabo/quill-morph-standard

## Resumen

Quill Morph Standard es un modelo de analisis morfologico multilingue desarrollado por lazylabo para el proyecto Quill (magicalquill.net). Se trata de un modelo discriminativo basado en XLM-RoBERTa Large (597.760.574 parametros) que en una sola pasada emite segmentacion de frases, tokenizacion, expansion de palabras multipalabra (MWT), etiquetado POS (UPOS y XPOS), rasgos morfologicos (UFeats) y lematizacion en formato CoNLL-U/CoNLL-18, cubriendo 74 idiomas con soporte zero-shot.

Su relevancia practica radica en que sustituye decenas de pipelines especificos por idioma con un unico modelo condicionado por idioma, y en que puede ejecutarse en CPU sin PyTorch mediante un paquete ONNX INT8 (638,2 MB) con `numpy` + `onnxruntime` + `sentencepiece`. El modelo se distribuye tambien en FP32 `safetensors` (2.280,3 MB) para inferencia en GPU con PyTorch.

La version publicada es la v2.2 de la familia Quill Morph, cuyo nivel superior ("Standard") prioriza precision frente a la variante Lite basada en mMiniLMv2-L12. El repo ocupa 12,2 GB y fue actualizado el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa Large, H=1024) con cabezas multietiqueta de analisis morfologico |
| Parametros totales | 597.760.574 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del maximo posicional de XLM-R, 512 tokens en el backbone) |
| Tipos de cuantizacion | ONNX INT8 y FP32 (`safetensors`) |
| Idiomas soportados | 74 (af, as, be, ca, ckb, cs, cy, da, de, el, en, es, fa, fi, fo, fr, ga, gd, gv, he, hr, ht, hy, hyw, id, is, it, ja, ka, kk, kmr, ko, koi, kpv, ky, lij, lt, lv, mdf, mr, mt, myv, nb, nds, nl, nn, olo, pa, pcm, pl, pt, ro, ru, sd, sdh, sk, sl, sme, sms, sq, sr, sv, te, th, tr, ug, uk, uz, vi, wo, wuu, yi, zh, zza) |
| Licencia | CC BY-SA 4.0 (pesos); codigo Apache 2.0 |
| Formato de pesos | safetensors (FP32) y ONNX INT8 (`onnx/` + `lexicon.zip`) |

## Arquitectura y entrenamiento

El modelo emplea como backbone XLM-RoBERTa Large de FacebookAI (encoder transformer con representaciones ocultas de 1024 dimensiones) sobre el que se anaden cabezas de prediccion para las tareas CoNLL-18 de morfologia. Es un modelo discriminativo de un solo pase: tokenizacion, limites de frase, expansion MWT, UPOS, XPOS, UFeats y lemas se generan simultaneamente, con banderas opcionales (v2.1) para omitir etapas concretas (`run_xpos=False`, `mwt_decoder_fallback=False`, `lemma_decoder_fallback=False`) cuando no se necesitan.

La lematizacion es hibrida: combina busqueda en lexico estatico, heuristica de compuestos con guion, prediccion de scripts de edicion y un decodificador neuronal de caracteres como respaldo, con proteccion para URLs, simbolos y cambios de alfabeto. Segun la model card, el entrenamiento usa исключительно corpus permisivos (sin datos NC, GPL ni LGPL) sobre backbones MIT; no se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO (no disponible).

## Capacidades

- Segmentacion de frases y tokenizacion multilingue.
- Expansion de palabras multipalabra (MWT) en idiomas como aleman, turco o hindi.
- Etiquetado morfologico UPOS y XPOS segun convenciones Universal Dependencies (UD 2.19).
- Prediccion de rasgos morfologicos UFeats (caso, genero, numero, tiempo, etc.).
- Lematizacion con lookup lexico, heuristicas y decodificador neuronal de respaldo.
- Salida directa en formato CoNLL-U mediante `to_conllu()`.
- Inferencia en lote con empaquetado de elementos cortos (`pack_max_chars=900`, `pack_max_items=10`), aproximadamente 1,77 veces mas rapido que llamadas por frase.
- Ejecucion sin PyTorch en CPU usando `onnxruntime` (backend `onnx`) o con PyTorch/GPU (backend `torch`).
- Soporte de 74 idiomas condicionado por parametro `lang`, con soporte zero-shot.
- No es un modelo generativo: no incluye generacion de texto, tool calling, vision ni razonamiento multi-paso.

## Casos de uso

- Indexacion y busqueda lexica multilingue: procesar corpus en 74 idiomas con un unico modelo para obtener lemas y categorias gramaticales que alimenten indices invertidos con normalizacion morfologica.
- Preprocesamiento para PLN de bajo presupuesto: sustituir pipelines por idioma (spaCy, Stanza, TreeTagger) por un modelo unico que se ejecuta en CPU sin PyTorch y con 667 tokens/s con 4 hilos en ONNX INT8.
- Analisis linguistico de corpus academicos: convertir textos de Universal Dependencies a CoNLL-U con `to_conllu()` para estudios comparativos de rasgos morfologicos entre 74 lenguas.
- Sistemas de ensenanza de idiomas: identificar la categoria gramatical y el lema de cada palabra en tiempo real para explicar construcciones al estudiante.
- Normalizacion previa a modelos de recuperacion (RAG): lematizar y segmentar documentos multilingues antes de generar embeddings, mejorando agrupaciones semanticas en idiomas con alta flexion.
- Analisis de contenido generado por usuarios: extraer UPOS y lemas de comentarios en varios idiomas para clasificacion, moderacion o extraccion de palabras clave con reglas gramaticales.
- Generacion de anotaciones doradas para entrenar modelos mas pequenos: usar Quill Morph Standard para etiquetar grandes volumenes en un idioma y destilar esa senal en un modelo especifico.
- Procesamiento en servidor de bajos recursos: el paquete ONNX INT8 de 638,2 MB con `enable_cpu_mem_arena=False` (ahorro de unos 280 MB de RSS) cabe en contenedores ajustados de memoria.

## Benchmarks y rendimiento

| Metrica | quill-morph-standard | quill-morph-lite |
|---|---|---|
| Backbone | XLM-R-Large (H=1024) | mMiniLMv2-L12 (H=384) |
| ONNX Bundle / FP32 | 638,2 MB / 2.280,3 MB | 233,7 MB / 610,0 MB |
| Velocidad CPU 4 hilos (`pack`) | 667 tok/s | 3.641 tok/s |
| UPOS / Lemma (All-82 ONNX, UD 2.19 gold corregido) | 92,29 / 91,24 | 90,19 / 90,40 |

Los resultados se midieron sobre las particiones de test de UD 2.19 con anotaciones doradas corregidas; la velocidad se midio sobre una muestra de test de 6 idiomas UD 2.19 (200 frases por idioma) con `analyze_batch`. No se publican resultados de benchmarks especificos por idioma ni comparaciones con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia FP32 en GPU: unos 3-4 GB (modelo de 598 M de parametros; el FP32 `safetensors` ocupa 2.280,3 MB, mas activaciones y buffers).
- En CPU: paquete ONNX INT8 de 638,2 MB; funciona sin GPU con `numpy`, `onnxruntime` y `sentencepiece`.
- GPU recomendadas: adecuado para GPU consumer como RTX 4090, RTX 3090, A10 o L4; tambien puede ejecutarse en A100/H100 para batching de alto volumen, aunque en la configuracion documentada el caso de uso principal es CPU.
- Cabe en GPU consumer: si; incluso cabe en CPU sin GPU.
- Despliegue: `onnxruntime` (recomendado para CPU) y PyTorch/Transformers con `backend="torch"` y `device="auto"` para GPU. La model card no menciona soporte de vLLM, TGI, llama.cpp ni Ollama (son modelos generativos, no aplicables).
- Latencia y throughput: 667 tok/s en CPU con 4 hilos y `pack` en el modelo Standard; 3.641 tok/s en el modelo Lite. La aceleracion con `analyze_batch` es de aproximadamente 1,77 veces frente a llamadas individuales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | UPOS / Lemma (UD 2.19 teste) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| quill-morph-standard | 597,76 M (XLM-R-Large) | no disponible | 74 | 92,29 / 91,24 | CC BY-SA 4.0 (pesos), Apache 2.0 (codigo) | ONNX INT8 + `safetensors` FP32 |
| quill-morph-lite | no disponible (mMiniLMv2-L12, H=384) | no disponible | 74 | 90,19 / 90,40 | CC BY-SA 4.0 | ONNX INT8 + FP32 |
| Stanza (modelos especificos por idioma) | no comparable (uno por idioma) | no disponible | cubre decenas de UD | no disponible en la informacion | MIT en codigo, distintas en datos | PyTorch |
| spaCy (modelos por idioma) | no comparable | no disponible | cubre varios idiomas | no disponible en la informacion | MIT en codigo, distintas en datos | Python |

El diferenciador de Quill Morph es la cobertura de 74 idiomas con un solo modelo, la ejecucion CPU sin PyTorch y la licencia de datos permisiva (sin datos NC, GPL o LGPL). La model card no incluye comparativas con Stanza o spaCy.

## Limitaciones y advertencias

- Modelo discriminativo: no genera texto, no soporta tool calling ni agentes.
- Cobertura de idiomas: los 74 idiomas estan declarados, pero el rendimiento por idioma no se publica desglosado en la informacion disponible.
- Longitud de contexto maxima: no se declara explicitamente; hereda la del backbone XLM-R, con riesgo de truncamiento en documentos largos.
- El paquete predeterminado (ONNX) omite `model.safetensors` en la descarga; la rama FP32 necesita descargar el `safetensors` completo (2.280,3 MB).
- Licencia CC BY-SA 4.0 en pesos: exige atribucion y compartir bajo la misma licencia cualquier obra derivada; revisar implicaciones para uso comercial cerrado.
- Dependencia de `lexicon.zip` y de cabezas de decodificacion neuronal para algunos lemas: desactivarlas puede degradar la calidad de la lematizacion.
- Sin datos en la model card sobre sesgos, alucinacion o evaluacion fuera de UD 2.19; no disponible.
- Repositorio con 0 descargas y 0 me gusta en el momento de la consulta; no cuenta con ecosistema de terceros ni informes independientes.

## Enlaces

- Hugging Face: https://huggingface.co/lazylabo/quill-morph-standard
- Modelo Lite de la familia: https://huggingface.co/lazylabo/quill-morph-lite
- Sitio web del proyecto Quill: https://www.magicalquill.net
- Backbone base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Universal Dependencies 2.19: https://universaldependencies.org (referenciado en la model card como corpus de evaluacion)
