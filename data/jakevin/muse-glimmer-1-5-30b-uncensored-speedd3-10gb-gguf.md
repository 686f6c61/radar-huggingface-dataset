# Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-10GB-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-10GB-GGUF es una cuantizacion GGUF de precision mixta del modelo multimodal Muse-Glimmer-1.5-30B de Meta, en su variante "Uncensored" (sin censura, obtenida mediante una ablacion de direccion de rechazo de rango 1). El modelo base es un transformer denso de 27,85 mil millones de parametros con arquitectura hibrida de atencion deslizante y atencion completa, disenado para tareas de imagen-texto a texto. La cuantizacion, denominada Speed-D3, aplica una receta de 731 reglas de tipos de tensor por unidad (bloques de atencion y FFN), con un imatrix multidominio que combina calibracion en ingles, chino y codigo.

El resultado es un archivo GGUF de 9,800 GB (9,127 GiB) que, junto al proyector multimodal BF16 de 3,853 GB, suma una descarga total de 13,653 GB. La relevancia de esta variante radica en que, frente a una cuantizacion uniforme IQ2_M de tamano casi identico, reduce la divergencia KL en un 22,6% en ingles y un 20,3% en chino, con una mejora de Top-1 de 1,08 y 1,57 puntos porcentuales y un 5,2% mas de velocidad de decodificacion. Esta pensada para despliegue local con llama.cpp en equipos con memoria limitada (por ejemplo, Apple M4 Pro de 64 GB con 30 capas descargadas a GPU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida: 52 capas, proporcion 3:1 de sliding_attention (ventana 2048, RoPE) y full_attention (NoPE), GQA 32Q/2KV, head_dim=128, hidden=6656, ffn=19968, gated attention output, RMSNorms centrados, vocab=202048, final_logit_softcapping=20.0 |
| Parametros totales | 27.854.794.240 (27,85B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma explicita; la ventana de atencion deslizante es de 2048 tokens |
| Tipos de cuantizacion | GGUF de precision mixta Speed-D3: iq2_xxs (36 unidades), iq2_xs (2), iq2_s (22), q2_k (1), iq3_xxs (20), iq3_s (18), iq4_xs (5); embed=q3_k, head=q4_k; attn_k/attn_v fijados a q8_0; normas fijadas a f32 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye proyector multimodal mmproj en BF16 |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer denso de 52 capas con una combinacion 3:1 de atencion deslizante con RoPE (ventana de 2048 tokens) y atencion completa sin posicionamiento (NoPE). Emplea atencion con consultas agrupadas (GQA) con 32 cabezas de consulta y 2 de clave/valor, dimension de cabeza 128, dimension oculta 6656 y capa feed-forward de 19968 con salida de atencion con compuerta. El vocabulario es de 202.048 tokens y aplica un softcapping final de logits de 20,0. La variante "Uncensored" incorpora una ablacion de direccion de rechazo de rango 1 ya fusionada en los pesos, segun la receta de AtomicChat.

La cuantizacion Speed-D3 se realizo directamente desde BF16 con una receta de 731 reglas ancladas por unidad (104 unidades de bloque mas embed y head), sin fallbacks en modo dry-run. El imatrix multidominio combina 9.577 fragmentos de AtomicChat con 40 fragmentos de calibracion en chino y 40 de codigo, estrictamente disjuntos de los conjuntos de evaluacion. La verificacion de paridad con la fuente BF16 sin censura muestra 15/15 tensores comprobados frente al Q8_0 de AtomicChat (coseno 0,999983-0,999985) y una KLD media de 0,000520 ± 0,000145 con 99,804 ± 0,139% de mismo top-p. La calibracion de anclas MLX a GGUF con 126 sondas obtiene Pearson LOO de 0,9696 y Spearman de 0,9655.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante el proyector multimodal BF16 incluido.
- Razonamiento y generacion de codigo, con calibracion especifica en fragmentos de codigo.
- Capacidad multimodal verificada en prueba en vivo con llama-mtmd-cli --jinja sobre SpeedD3-16GB + mmproj-BF16 (identificacion de cuadrado rojo y circulo azul).
- Modelo "uncensored": la ablacion de direccion de rechazo reduce las negativas a peticiones daninas (4/32 en SpeedD3-16GB, 5/32 en SpeedD3-12GB, con repeticion 0).
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o modo de razonamiento explicito en la documentacion proporcionada.

## Casos de uso

- Asistente conversacional local en equipos con memoria limitada: el GGUF de 9,8 GB cabe en GPU de consumo de 12-16 GB junto con el proyector de 3,85 GB, permitiendo conversaciones multi-turno en ingles y chino sin conexion.
- Analisis de imagenes en produccion ligera: el pipeline image-text-to-text con mmproj BF16 permite describir, clasificar o extraer informacion de imagenes en flujos donde no se puede enviar datos a la nube.
- Generacion de codigo asistida en entornos aislados: la calibracion con 40 fragmentos de codigo y el soporte de llama.cpp facilitan su integracion en editores o pipelines locales de revision de codigo.
- Investigacion sobre cuantizacion de precision mixta: la receta .types de 731 reglas y las metricas de KLD y ΔPPL por dominio sirven como referencia reproducible para estudiar el compromiso entre tamano y fidelidad.
- Despliegue en Apple Silicon: las metricas medidas en Apple M4 Pro 64 GB (pp512 105,56 tok/s, tg128 13,08 tok/s con -ngl 30) lo hacen adecuado para prototipos y demos en portatiles.
- Evaluacion de modelos sin censura para investigacion de seguridad: la variante abliterated permite estudiar comportamientos de rechazo y sesgos en entornos controlados, con las advertencias correspondientes.
- Servidor local compatible con endpoints: la etiqueta endpoints_compatible y el lanzamiento directo con llama-server -hf simplifican la exposicion de una API compatible con OpenAI para pruebas internas.

## Benchmarks y rendimiento

Evaluacion held-out con llama.cpp commit d01252f en Apple M4 Pro 64 GB (-ngl 30 para la referencia BF16 exacta). Conjuntos disjuntos de calibracion: ingles WikiText-2 lineas 1-120 (20 x 512 chunks, PPL BF16 = 7,4212) y chino held-out (10 x 512 chunks, PPL BF16 = 6,3598).

| Modelo | Tamano (GB / GiB) | EN PPL | EN ΔPPL | EN KLD | EN Top-1 | ZH PPL | ZH ΔPPL | ZH KLD | ZH Top-1 | pp512 (tok/s) | tg128 (tok/s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SpeedD3-20GB | 19,499 / 18,160 | 7,4232 | +0,0153 | 0,00501 | 97,06% | 6,3738 | +0,0139 | 0,00589 | 97,22% | 97,35 | 9,58 |
| SpeedD3-16GB (v3) | 15,199 / 14,155 | 7,5010 | +0,0931 | 0,02312 | 93,69% | 6,4829 | +0,1231 | 0,03151 | 92,63% | 101,15 | 11,35 |
| Uniform-IQ4_XS (base) | 15,218 / 14,173 | 7,5561 | +0,1481 | 0,02285 | 94,20% | 6,5186 | +0,1587 | 0,02987 | 93,22% | 105,99 | 12,90 |
| SpeedD3-12GB (v2) | 12,500 / 11,641 | 7,7407 | +0,3328 | 0,06221 | 90,55% | 6,7652 | +0,4054 | 0,08328 | 88,51% | 105,07 | 12,56 |
| Uniform-IQ3_S (base) | 12,524 / 11,664 | 7,7435 | +0,3356 | 0,07218 | 89,55% | 6,7812 | +0,4214 | 0,09169 | 87,96% | 104,06 | 11,46 |
| SpeedD3-10GB (este repo) | 9,800 / 9,127 | 8,4620 | +1,0541 | 0,17249 | 83,90% | 7,5405 | +1,1807 | 0,23348 | 80,75% | 105,56 | 13,08 |
| Uniform-IQ2_M (base) | 9,845 / 9,169 | 8,7881 | +1,3802 | 0,22294 | 82,82% | 7,7914 | +1,4316 | 0,29285 | 79,18% | 104,86 | 12,43 |

Notas: ΔPPL = PPL(Q) - PPL(base) segun llama-perplexity --kl-divergence-base (informe base comprimido en cache: 7,4079 EN / 6,3598 ZH). Menor es mejor para PPL, ΔPPL y KLD; mayor es mejor para Top-1 y tok/s. Sensibilidad global NoPE frente a sliding RoPE: KL media de attn 2b NoPE 0,010352 frente a RoPE 0,008648 (1,197x).

## Requisitos de hardware

- VRAM estimada: 9,8 GB para el modelo cuantizado mas 3,85 GB del proyector multimodal BF16 (total 13,65 GB de descarga); con overhead de contexto y KV cache, se recomienda al menos 16 GB de memoria unificada o VRAM.
- GPU recomendadas: Apple M4 Pro 64 GB (medido con -ngl 30), GPUs de consumo con 16 GB o mas (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 4090) y GPUs de datacenter (A100, H100) para mayor margen de contexto y concurrencia.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o superiores; en tarjetas de 12 GB habria que descargar capas a CPU o reducir el contexto.
- Opciones de despliegue: llama.cpp (llama-server -hf, llama-mtmd-cli --jinja para vision), Ollama y cualquier runtime compatible con GGUF; etiqueta endpoints_compatible para APIs estilo OpenAI.
- Latencia y throughput estimados: pp512 105,56 tok/s y tg128 13,08 tok/s en Apple M4 Pro 64 GB con -ngl 30; en GPU dedicada se espera mayor throughput de prefill y decodificacion, aunque no se proporcionan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (EN KLD / Top-1) | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| SpeedD3-10GB (este repo) | 27,85B (GGUF 9,8 GB) | No disponible (ventana deslizante 2048) | 0,17249 / 83,90% | Apache 2.0 | Hugging Face, 0 descargas |
| Uniform-IQ2_M (mismo tamano) | 27,85B (GGUF 9,845 GB) | No disponible | 0,22294 / 82,82% | Apache 2.0 | Hugging Face |
| SpeedD3-12GB (v2) | 27,85B (GGUF 12,5 GB) | No disponible | 0,06221 / 90,55% | Apache 2.0 | Hugging Face |
| SpeedD3-16GB (v3) | 27,85B (GGUF 15,2 GB) | No disponible | 0,02312 / 93,69% | Apache 2.0 | Hugging Face |
| Uniform-IQ4_XS | 27,85B (GGUF 15,218 GB) | No disponible | 0,02285 / 94,20% | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base y a las cuantizaciones uniformes de referencia; no se dispone de datos de modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 10 GB introduce una degradacion notable: ΔPPL de +1,0541 en ingles y +1,1807 en chino, con KLD de 0,17249 y 0,23348 y Top-1 de 83,90% y 80,75%, muy por debajo de las variantes de 12, 16 y 20 GB. No es recomendable para tareas sensibles a la fidelidad.
- El modelo es "uncensored" (ablacion de direccion de rechazo): puede generar contenido danino o inapropiado; requiere filtros y politicas de uso en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo base y la calibracion se centran en ingles y chino, con posible sesgo hacia esos dominios.
- Riesgo de alucinacion: no cuantificado en la documentacion; la degradacion por cuantizacion agresiva puede aumentarlo.
- Limitaciones de idioma: solo ingles y chino; el rendimiento en castellano no esta evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la naturaleza sin censura traslada la responsabilidad legal y etica al desplegador.
- Caveat de produccion: el repo tiene 0 descargas y 0 likes, creado en diciembre de 2026; la verificacion de paridad se limita a 15 tensores y a pruebas de rechazo con 48 prompts, por lo que se recomienda validacion propia antes de uso en produccion.
- El proyector multimodal es BF16 (3,85 GB) y no se cuantiza en esta receta, lo que incrementa el requisito total de memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-10GB-GGUF
- Coleccion Speed-D3 Uncensored: https://huggingface.co/collections/Jakevin/muse-glimmer-15-30b-speed-d3-uncensored-6b26d3839e589e882f5e86e1
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en la model card)
- Variante Uncensored original (AtomicChat): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- SpeedD3-20GB: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-20GB-GGUF
- SpeedD3-16GB: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-16GB-GGUF
- SpeedD3-12GB: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-12GB-GGUF
