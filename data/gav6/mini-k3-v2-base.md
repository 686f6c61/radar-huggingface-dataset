# gav6/Mini-K3-v2-Base

## Resumen
Mini-K3-v2-Base es un modelo de lenguaje base de 158,7 millones de parametros (138,2M sin embeddings) entrenado desde cero por el autor independiente gav6. Se trata de una arquitectura hibrida inspirada en Kimi que combina atencion lineal KDA (Kimi Delta Attention) con MLA (Multi-head Latent Attention) con compuerta, un diseno poco habitual en modelos de este tamano y que busca reducir el coste computacional frente a la atencion cuadratica estandar.

El modelo se entreno en una unica RTX 3090 (24 GB) durante 82 horas y 43 minutos sobre 25.000 millones de tokens brutos, de los cuales aproximadamente 10.000 millones corresponden a posiciones de modelo efectivas gracias al uso de Token-Superposition Training en el 30 % inicial del entrenamiento. El mix de datos combina FineWeb-Edu (70 %), Cosmopedia-v2 (15 %) y Stack-Edu Python (15 %), con una ventana de contexto de 2.048 tokens y un tokenizador BPE byte-level de 32.000 entradas.

Es relevante por varias razones: demuestra que se pueden entrenar arquitecturas hibridas tipo Kimi a escala pequena con hardware de consumo, aplica tecnicas de optimizacion novedosas (Token-Superposition Training, optimizador CustomMuon) y publica benchmarks comparativos frente a GPT-2, SmolLM-135M y OLMicron-275M con licencia MIT. Es un modelo base, no ajustado para instrucciones, y solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida lineal: 20 pares mixer+FFN · 5 bloques de (3 KDA + 1 gated MLA), SwiGLU denso |
| Parametros totales | 158.678.390 (~158,7M); ~138,2M sin embeddings |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32; no se documenta cuantizacion oficial) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state_dict FP32), `config.json`, `tokenizer.json` |

Detalles adicionales de arquitectura: anchura de modelo 640, anchura FFN 2.560, 10 cabezas de atencion de dimension 64, anchura latente MLA de 160 (NoPE, QK RMSNorm por cabeza, salida con compuerta y bias), Pre-RMSNorm, residuales aditivos y RMSNorm final. Vocabulario de 32.000 entradas BPE byte-level con division de digitos individuales y embeddings atados. Toda la informacion posicional llega a las capas MLA (NoPE) a traves de las capas KDA, que usan `ShortConvolution` de kernel 4 y recurrencia delta con compuerta.

## Arquitectura y entrenamiento
La arquitectura D150_C sustituye la atencion estandar por una mezcla de atencion lineal KDA (basada en recurrencia delta con compuerta y convolucion corta) y MLA con atencion latente y sin codificacion posicional explicita (NoPE). Cada bloque contiene tres capas KDA seguidas de una capa MLA con compuerta; el FFN es SwiGLU denso con bias en `FFN.down`. El modelo se implementa en PyTorch sobre la libreria `flash-linear-attention` (FLA 0.5.2) y no usa `AutoModel` de `transformers`. La model card indica que, al usar NoPE en las capas MLA, la informacion posicional se propaga unicamente a traves de las capas KDA.

El entrenamiento duro 82 horas 43 minutos en una RTX 3090 nativa Windows con BF16, `torch.compile` y 40.670 actualizaciones. El mix de datos por filas fue 70 % FineWeb-Edu (`sample-100BT`), 15 % Cosmopedia-v2 y 15 % Stack-Edu Python, con ventanas secuenciales no solapadas y aislamiento de documentos empaquetados. Durante las primeras 12.201 actualizaciones (30 %) se aplico Token-Superposition Training con bolsas de 6 tokens de entrada/objetivo; el resto uso next-token prediction estandar. El optimizador combino CustomMuon (LR 0,01, momentum 0,95, weight decay 0,005) para matrices ocultas 2D con AdamW (LR 0,001, betas (0,9; 0,95), weight decay 0,1) sobre el embedding atado, con schedule WSD (1.000 actualizaciones de warmup lineal y 8.134 de cooldown `1 - sqrt(progress)`), recorte de gradiente global 1,0 y cross-entropy lineal fusionada con z-loss 1e-4. No se documenta RLHF ni DPO: es un modelo base preentrenado. La perdida final de validacion held-out en el mix 70/15/15 fue 2,3803 nats/token (perplejidad 10,81; 0,7827 bits/byte).

## Capacidades
- Generacion de texto en ingles en modo continuacion (modelo base, sin ajuste de instrucciones).
- Razonamiento de contexto corto (2.048 tokens) mediante recuperacion de contexto en tareas de continuacion.
- Generacion de codigo en Python, entrenado especificamente con Stack-Edu Python (15 % del mix).
- Aritmetica basica: tokenizador con division de digitos individuales y benchmark ArithMark-3 incluido.
- No dispone de tool calling ni function calling (modelo base sin fine-tuning).
- No soporta modo agente ni razonamiento multi-paso con herramientas.
- Capacidades multilingues limitadas al ingles.
- Sin capacidades de vision ni audio.
- Sin modo de razonamiento explicito (no hay etiquetas think).

## Casos de uso
- Investigacion de arquitecturas hibriles: el modelo sirve como banco de pruebas reproducible para estudiar combinaciones de KDA y MLA frente a atencion estandar, dado que todo el codigo esta en el repositorio `gavmc/Mini-K3` (`v4/`) con licencia MIT.
- Completado de codigo local en Python: su entrenamiento con Stack-Edu Python y su huella (~0,6 GB en FP32) lo hacen adecuado para autocompletado de linea sencillo en entornos sin GPU dedicada, integrado en un IDE o script de linters.
- Generacion de texto de bajo coste en produccion: por su tamano reducido y su esquema de atencion lineal puede servir para tareas de continuacion, plantillas y generacion corta en CPUs o GPUs de gama baja con latencia predecible.
- Fine-tuning para dominios especificos en ingles: al ser un modelo base de 159M con licencia MIT, es un punto de partida economico para ajuste supervisado sobre preguntas-respuestas, resumen o clasificacion cuando el presupuesto de GPU es escaso.
- Ensenanza y formacion: permite ilustrar en aula o tutoriales el entrenamiento de modelos desde cero con tecnicas modernas (Token-Superposition Training, CustomMuon, schedules WSD) con hardware de consumo.
- Evaluacion de tecnicas de decodificacion y cuantizacion: util para experimentar con cuantizacion posterior al entrenamiento y compare de estrategias de decodificacion en un modelo pequeno y bien documentado.
- Prototipado de pipelines de evaluacion `lm-eval`: su configuracion de evaluacion (harness 0.4.13, BF16, FP32 log-softmax) esta documentada, lo que facilita reproducir comparativas frente a GPT-2 o SmolLM.

## Benchmarks y rendimiento

Evaluacion zero-shot continuation con `lm-eval` 0.4.13 (BF16 autocast, FP32 log-softmax, batching con padding a la derecha, sin BOS/EOT extra):

| Modelo | Parametros (no-emb) | Tokens | HellaSwag (acc_norm) | ARC-E (acc) | ARC-C (acc_norm) | SciQ (acc / norm) | PIQA (acc) | LAMBADA (acc / ppl) | ArithMark-3 (acc_norm) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `openai-community/gpt2` | 124M (~85M) | ~40B | 31,37 | 43,52 | 22,95 | 73,30 / 63,20 | 62,79 | 30,86 / 38,43 | 34,80 |
| `allenai/olmicro-275m-base` (stage1, pre-cooldown) | 275M (211M) | ~21B | 34,38 | 50,63 | 26,79 | 79,40 / 71,90 | 63,82 | 30,70 / 42,16 | 36,60 |
| **Mini-K3-v2-Base** | **159M (138M)** | **25B raw (~10B pos)** | **38,75** | **56,94** | **27,73** | **84,30 / 74,10** | **66,49** | **35,13 / 32,66** | **36,90** |
| `HuggingFaceTB/SmolLM-135M` | 135M (~106M) | 600B | 42,63 | 61,57 | 29,01 | 83,40 / 74,80 | 68,17 | 37,45 / 32,36 | 37,50 |
| `HuggingFaceTB/SmolLM2-135M` | 135M (~106M) | 2T | 43,00 | 64,39 | 29,52 | 84,20 / 78,40 | 68,06 | 42,77 / 19,06 | 38,60 |
| `allenai/olmicro-275m-base` (final) | 275M (211M) | 623B | 41,75 | 61,49 | 30,72 | 91,40 / 89,60 | 66,65 | 40,73 / 18,46 | 61,40 |

Adicionalmente, Mini-K3-v2-Base obtiene 62,17 % en `boolq` zero-shot, situado en la linea base de la clase mayoritaria. Perdida final de validacion held-out en el mix 70/15/15: 2.3803 nats/token (perplejidad 10,81; 0,7827 bits/byte). Por fuente: FineWeb-Edu 2.7550 nats/token (0,8862 bpb), Cosmopedia-v2 1.7705 (0,4976 bpb), Stack-Edu Python 1.2413 (0,5620 bpb).

## Requisitos de hardware
- VRAM estimada: ~0,64 GB en FP32 (pesos de ~158,7M parametros), ~0,32 GB en BF16/FP16. Con cache de atencion y overhead de PyTorch y FLA, menos de 2 GB en la mayoria de configuraciones.
- GPU recomendadas: entrenamiento validado en una RTX 3090 (24 GB) durante 82 h 43 min. Para inferencia, cualquier GPU con soporte CUDA contemporanea (RTX 3060, RTX 4060, RTX 4090, A100, H100) es sobrada.
- Cabe en GPU de consumo: si, de forma holgada, en GPUs con 4 GB o mas de VRAM; tambien es viable en CPU (aunque FLA depende de kernels CUDA concretos).
- Opciones de despliegue: la model card no documenta integracion con vLLM, llama.cpp, Ollama ni TGI. El codigo esta pensado para PyTorch + `flash-linear-attention` en el repositorio `gavmc/Mini-K3`, load con `MiniK3(model_cfg)` y `pytorch_model.bin`. No se publican pesos en GGUF ni safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros (no-emb) | Contexto | Tokens de entrenamiento | Licencia | Disponibilidad | Rendimiento (HellaSwag / ARC-E) |
| --- | ---: | ---: | ---: | --- | --- | ---: |
| **Mini-K3-v2-Base** | 159M (138M) | 2.048 | 25B raw (~10B pos) | MIT | Hugging Face + GitHub `gavmc/Mini-K3` | 38,75 / 56,94 |
| `openai-community/gpt2` | 124M (~85M) | 1.024 | ~40B | MIT | Hugging Face | 31,37 / 43,52 |
| `HuggingFaceTB/SmolLM2-135M` | 135M (~106M) | 2.048 | 2T | Apache 2.0 | Hugging Face | 43,00 / 64,39 |
| `allenai/olmicro-275m-base` (final) | 275M (211M) | 2.048 | 623B | Apache 2.0 | Hugging Face | 41,75 / 61,49 |

Mini-K3-v2-Base supera claramente a GPT-2 pese a entrenar con menos tokens (~25B frente a ~40B) y queda por debajo de SmolLM2-135M y OLMicron-275M en HellaSwag, ARC-E y otros benchmarks, algo esperable dado que estos modelos se entrenaron con 1-2 ordenes de magnitud mas de tokens. Su ventaja diferencial es la arquitectura lineal y el coste de inferencia reducido, ademas de una documentacion completa del proceso de entrenamiento desde cero.

## Limitaciones y advertencias
- Modelo base sin ajuste de instrucciones: no responde a preguntas ni sigue instrucciones de forma fiable; produce continuaciones de texto.
- Solo ingles: no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Contexto corto (2.048 tokens): insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinacion: al ser un modelo base de 159M con 25B de tokens, la fidelidad factual es limitada y no hay mitigaciones tipo RLHF.
- Sesgos conocidos: heredados de FineWeb-Edu y Cosmopedia-v2, no se documentan analisis de sesgos en la model card.
- Compatibilidad: no usa `AutoModel` de `transformers`; requiere clonar `gavmc/Mini-K3` (`v4/`) e instalar `flash-linear-attention`, lo que complica su integracion en stacks estandar.
- No hay pesos en safetensors, GGUF ni cuantizaciones oficiales; solo `pytorch_model.bin` en FP32.
- Rendimiento por debajo de modelos como SmolLM2-135M o OLMicron-275M en la mayoria de benchmarks; no es adecuado para producción en tareas de calidad media-alta sin fine-tuning.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero debe conservarse el aviso de copyright.
- Sin garantias: autor unico, 0 descargas y 0 likes en el momento de la publicacion; proyecto de caracter experimental y riesgo de falta de mantenimiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/gav6/Mini-K3-v2-Base
- Repositorio de codigo: https://github.com/gavmc/Mini-K3 (carpeta `v4/`)
- Libreria FLA: https://github.com/fla-org/flash-linear-attention
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Cosmopedia-v2 (SmolLM corpus): https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset Stack-Edu Python: https://huggingface.co/datasets/HuggingFaceTB/stack-edu
