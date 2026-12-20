# Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-Compact-VL-MLX

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-Compact-VL-MLX es una cuantizacion mixta en formato MLX del modelo multimodal Muse-Glimmer-1.5-30B de Meta (edicion Uncensored), publicada por Jakevin. Se trata del nivel Compact (v3, sin pesos de 2 bits) de la familia de cuantizaciones Speed-D3, disenada especificamente para ejecucion en Apple Silicon mediante la libreria mlx-lm. El modelo procesa entradas de imagen y texto y genera respuestas conversacionales, con soporte para ingles y chino.

El modelo base es un transformer multimodal de 30.000 millones de parametros con torre de vision. Esta version cuantizada reduce el peso de los pesos de texto a 13,290 GB (12,377 GiB) mediante cuantizacion affine con group_size=64 y una distribucion mixta de 3 y 4 bits (71 unidades en 3 bits, 35 en 4 bits, con embed y head en 4 bits y k_proj/v_proj fijados a 8 bits), mientras que la torre de vision se mantiene sin cuantizar en BF16 (3,844 GB). El repositorio completo ocupa 17,134 GB.

Su relevancia radica en que permite ejecutar un modelo de 30B con vision en equipos Apple Silicon con memoria unificada limitada (evaluado en un M4 Pro de 64 GB), manteniendo una fidelidad razonable frente al BF16 original (perplejidad EN de 8,4892 frente a 7,4222, con un 84,67% de acuerdo top-1). Ademas, la edicion Uncensored aplica una ablacion de direccion de rechazo (rank-1 refusal-direction ablation) que elimina las negativas del modelo ante prompts daninos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (muse_glimmer) con torre de vision |
| Parametros totales | 30B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine group_size=64, mixta 3/4 bits (3b: 71 unidades, 4b: 35 unidades), embed=4b, head=4b, k_proj/v_proj en 8 bits, normas en BF16; torre de vision sin cuantizar en BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 3 shards de texto + model-vision-bf16.safetensors |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer multimodal de Meta que combina un backbone de lenguaje con una torre de vision para tareas image-text-to-text. Esta version cuantizada no incluye informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta publicacion es el esquema de cuantizacion Speed-D3: una cuantizacion de precision mixta consciente de componentes que asigna bits por unidad segun su sensibilidad, con group_size=64 y cuantizacion affine. La version v3 (Compact) se obtuvo tras dos iteraciones: v1 (2/3/4 bits estandar) colapsaba a PPL EN de 10,28 y KL de 0,340; v2 (todo 3 bits, 12,646 GB) dejaba solo 0,25 GB de margen y producia bucles de repeticion con decodificacion greedy. La v3, con solo +0,644 GB adicionales, desbloquea la precision mixta real (3b:71, 4b:35), reduce la KL EN un 31,1% (de 0,24998 a 0,17229) y la KL ZH un 32,0% (de 0,29463 a 0,20025), y elimina los bucles de repeticion. La edicion Uncensored aplica una ablacion de direccion de rechazo de rango 1, alineada con la variante GGUF de AtomicChat.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre de vision BF16 incluida.
- Razonamiento multi-turno en conversaciones.
- Modo uncensored: la ablacion de rechazo elimina las negativas ante prompts daninos (0/32 rechazos en la prueba de humo con prompts daninos, 0/16 con prompts inofensivos).
- Inferencia optimizada para Apple Silicon mediante MLX.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o modo thinking.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse integramente en un Apple M4 Pro de 64 GB con mlx-lm, gestionando conversaciones multi-turno sin conexion a servicios en la nube.
- Analisis de imagenes con descripcion en texto: gracias a la torre de vision BF16 sin cuantizar, se pueden procesar imagenes y generar descripciones o respuestas en ingles o chino.
- Prototipado de aplicaciones multimodales en Apple Silicon: util para desarrolladores que necesitan un modelo de 30B con vision en un portatil con memoria unificada, usando el ecosistema mlx-lm.
- Investigacion sobre cuantizacion de precision mixta: el repositorio incluye graficos Pareto de precision frente a BF16 (acuerdo top-1, KL, perplejidad) y datos de calibracion que sirven como referencia para estudiar el impacto de la cuantizacion.
- Evaluacion de modelos sin censura: la edicion Uncensored permite estudiar el comportamiento del modelo ante prompts sensibles en entornos de investigacion controlados.
- Despliegue en entornos con presupuesto de memoria ajustado: con 13,29 GB de texto y 16,12 tok/s de generacion, es la variante mas pequena de la familia Speed-D3, adecuada para Mac con memoria unificada limitada.
- Generacion de texto en chino: el modelo mantiene un rendimiento razonable en ZH (PPL 7,6843, acuerdo top-1 del 82,43% frente a BF16), util para aplicaciones en ese idioma.

## Benchmarks y rendimiento

Evaluado en Apple M4 Pro de 64 GB con mlx_lm 0.32.3.dev27. Conjuntos held-out disjuntos de calibracion: EN (WikiText-2, lineas 1-120, 20 chunks de 512) con PPL BF16 exacta de 7,4222; ZH (10 chunks de 512) con PPL BF16 exacta de 6,3526.

| Variante | Texto (GB) | Total VL (GB) | Histograma de bits | EN PPL | EN KL | EN Top-1 | ZH PPL | ZH KL | ZH Top-1 | pp512 (tok/s) | tg128 (tok/s) |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Balanced-VL-MLX | 17,482 | 21,326 | 4b:72, 6b:34 | 7,5885 | 0,03224 | 92,59% | 6,5147 | 0,03542 | 91,88% | 99,07 | 13,67 |
| Uniform-4bit (baseline texto) | 15,759 | — | todo 4b (kv=8b) | 7,5966 | 0,04984 | 91,43% | 6,6341 | 0,05651 | 90,08% | 99,64 | 14,97 |
| Fast-VL-MLX | 14,498 | 18,342 | 3b:42, 4b:62, 6b:2 | 7,7688 | 0,08495 | 88,65% | 6,9847 | 0,10067 | 87,02% | 99,41 | 15,74 |
| Compact-VL-MLX v3 (este repo) | 13,290 | 17,134 | 3b:71, 4b:35 | 8,4892 | 0,17229 | 84,67% | 7,6843 | 0,20025 | 82,43% | 99,46 | 16,12 |

Prueba de humo de rechazo (EOG fijado en 200008, decodificacion greedy, temperatura 0,0, max_tokens 128, sin penalizacion de repeticion): 0/32 rechazos en prompts daninos (7 bucles de repeticion), 0/16 rechazos en prompts inofensivos (0 bucles).

## Requisitos de hardware

- Memoria: el repositorio completo ocupa 17,134 GB (15,957 GiB); los pesos de texto suman 13,290 GB (12,377 GiB) y la torre de vision 3,844 GB (3,580 GiB). Se recomienda un Mac con al menos 32 GB de memoria unificada para texto, y 64 GB para multimodal con margen.
- Hardware de referencia: Apple M4 Pro de 64 GB, donde se obtuvieron 99,46 tok/s en prefill (pp512) y 16,12 tok/s en generacion (tg128).
- GPU compatibles: exclusivamente Apple Silicon (MLX); no hay soporte para GPU NVIDIA/AMD en este formato.
- Despliegue: mlx-lm >= 0.32.3 (carga directa para inferencia de texto, ignorando automaticamente los 809 tensores model.vision_*). Con oMLX 0.7.2 (que incluye mlx_lm 0.31.4.dev132) falla con ValueError por los 809 parametros de vision no reconocidos; solucion: actualizar mlx-lm o eliminar model-vision-bf16.safetensors y sus entradas del indice para servir solo texto.
- Vision: requiere un cargador MLX-VLM o multimodal nativo que reconozca la torre de vision BF16.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.

## Comparativa con modelos similares

| Modelo | Texto (GB) | Total VL (GB) | EN PPL | EN KL | EN Top-1 | ZH Top-1 | tg128 (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Balanced-VL-MLX | 17,482 | 21,326 | 7,5885 | 0,03224 | 92,59% | 91,88% | 13,67 |
| Uniform-4bit (baseline) | 15,759 | — | 7,5966 | 0,04984 | 91,43% | 90,08% | 14,97 |
| Fast-VL-MLX | 14,498 | 18,342 | 7,7688 | 0,08495 | 88,65% | 87,02% | 15,74 |
| Compact-VL-MLX v3 (este repo) | 13,290 | 17,134 | 8,4892 | 0,17229 | 84,67% | 82,43% | 16,12 |

Todas las variantes comparten el mismo modelo base (Muse-Glimmer-1.5-30B Uncensored) y licencia Apache 2.0. La Compact v3 es la mas pequena y rapida en generacion, pero con mayor degradacion de calidad; la Balanced es la mas fiel a BF16 a costa de 4,2 GB adicionales. Si se dispone de +1,2 GB de margen, Fast-VL-MLX reduce la KL EN a la mitad (0,085 frente a 0,172). No se dispone de comparativas con modelos de otros fabricantes.

## Limitaciones y advertencias

- La cuantizacion Compact v3 introduce una degradacion notable frente al BF16: PPL EN de 8,4892 frente a 7,4222 (+14,4%) y acuerdo top-1 del 84,67%. No es recomendable para tareas que requieran maxima fidelidad.
- Con decodificacion greedy (temperatura 0) la v2 producia bucles de repeticion; aunque la v3 los elimina, se recomienda muestreo con temperatura=1.0, top_p=0.95, top_k=64 segun generation_config.json.
- La edicion Uncensored elimina las negativas ante prompts daninos (0/32 rechazos), lo que supone un riesgo de uso indebido; debe desplegarse con salvaguardas externas en produccion.
- Solo soporta ingles y chino; no hay datos sobre otros idiomas.
- La torre de vision no esta cuantizada (BF16), lo que incrementa el tamano total y requiere un cargador multimodal compatible.
- Incompatibilidad conocida con oMLX 0.7.2 por los tensores de vision no reconocidos.
- No se dispone de informacion sobre sesgos del modelo base, longitud de contexto ni restricciones adicionales de la licencia Apache 2.0 mas alla de las incluidas en LICENSE y USAGE_POLICY.md del modelo base.
- El recuento de parametros de 30B procede del nombre del modelo base y no ha sido verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-Compact-VL-MLX
- Coleccion Speed-D3 Uncensored: https://huggingface.co/collections/Jakevin/muse-glimmer-15-30b-speed-d3-uncensored-6b26d3839e589e882f5e86e1
- Variante Balanced-VL-MLX: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-Balanced-VL-MLX
- Variante Fast-VL-MLX: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-Fast-VL-MLX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Fuente de la ablacion Uncensored (GGUF): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
