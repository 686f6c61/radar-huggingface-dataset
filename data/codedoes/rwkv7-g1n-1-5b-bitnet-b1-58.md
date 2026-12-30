# CodeDoes/RWKV7-G1n-1.5B-BitNet-b1.58

## Resumen

RWKV7-G1n-1.5B-BitNet-b1.58 es una variante con cuantizacion ternaria (1,58 bits) de los pesos del modelo RWKV7-G1n-1.5B-20261212, obtenida mediante quantisation-aware training (QAT) con el esquema BitNet b1.58 (W1.58A8). Lo publica el usuario CodeDoes en Hugging Face como derivado del checkpoint base de BlinkDL/RWKV en formato `.pth` de 1.500 millones de parametros y 65.536 tokens de contexto.

El modelo aplica pesos ternarios {-1, 0, +1} con una escala absmean por tensor a las seis proyecciones grandes de cada capa (receptance, key, value, output de atencion, key y value de la FFN), que suman 1.208 millones de los 1.528 millones de parametros (79,1 %). El resto de tensores (LoRA, gates, normas, embedding y head) permanecen en bf16 congelados. El objetivo es demostrar que un modelo RWKV7 puede recuperar calidad tras una cuantizacion agresiva con solo 10 millones de tokens de ajuste y una unica GPU de consumo.

Es relevante ahora porque RWKV7 es una arquitectura recurrente lineal sin atencion cuadratica, y combinarla con pesos ternarios abre la puerta a inferencia de muy bajo coste en hardware modesto. El artefacto incluye tanto los codigos ternarios como el checkpoint dequantizado en bf16 (PPL de evaluacion verificada de 27,15 frente a 11,660 del modelo base en el mismo slice).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV7 (recurrente lineal, WKV7 con scan por chunks), transformer-like sin atencion cuadratica |
| Parametros totales | 1.528 millones de parametros (1.500M nominales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens (segun el nombre del checkpoint base `ctx65536`) |
| Tipos de cuantizacion | Pesos ternarios b1.58 (int8 en {-1,0,1} + escala absmean por tensor), activaciones int8 por fila (W1.58A8); resto de tensores en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (`model_ternary.pt` con codigos y escalas) y `.pth` dequantizado en bf16 (`rwkv7-g1n-1.5b-bitnet-b158-qat.pth`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura RWKV7-G1n-1.5B-20261212: 24 capas RWKV7 con recurrencia WKV7 implementada mediante un scan diferenciable por chunks, validado frente al kernel Triton `wkv7` del motor roco (error relativo en forward de 3,7e-9 y error en gradientes frente a diferencias finitas en fp64 de 1,7e-5). La cuantizacion se aplica a seis proyecciones por capa: receptance/key/value de atencion apiladas en un tensor 3×2048×2048, output de atencion 2048×2048, y las proyecciones key (2048×8192) y value (8192×2048) de la FFN. En total, 1.208M de los 1.528M parametros son ternarios.

El entrenamiento QAT utilizo estimadores straight-through: los pesos se cuantizan con `s = 1/mean|w|`, `q = round(w·s).clamp(-1,1)` y peso efectivo `q/s`, con la escala recalculada en cada forward; las activaciones se cuantizan por fila a int8 con `s = 127/amax`. Se entrenó con AdamW (β 0.9/0.95, weight decay 0.01, lr 2e-5 con warmup de 50 pasos y decaimiento coseno) y pesos maestros en fp32, sobre fineweb-edu (tokenizador G1l WordPiece) con batches de 16×512 = 8.192 tokens por paso, durante 1.220 pasos (9,99M tokens) en una unica RTX 5090 con checkpointing de activaciones por capa (~5,2 s/paso). Los tensores LoRA, gates g1/g2, x-mix, normas, embedding y head se mantuvieron congelados en bf16.

## Capacidades

- Generacion de texto autoregresiva con ventana de 65.536 tokens en el modelo base.
- Razonamiento y conocimiento general heredados del RWKV7-G1n-1.5B base (no se documentan evaluaciones especificas en la ficha).
- Inferencia recurrente de coste lineal en longitud de secuencia, sin cache KV de atencion cuadratica.
- Ejecucion con pesos ternarios de 1,58 bits en las proyecciones principales, reduciendo huella de memoria y ancho de banda.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No se documentan modos de razonamiento explicito ni capacidades multilingues verificadas.

## Casos de uso

- Investigacion de cuantizacion extrema en arquitecturas recurrentes: el repositorio incluye trainer completo (`qat_g1l.py`, `wkv7_scan.py`, `qat_data.py`), logs (`log.jsonl`, `stats.csv`, `eval.csv`) y curva de entrenamiento, lo que permite reproducir el experimento desde un checkpoint RWKV7 en una sola GPU.
- Despliegue en hardware de consumo: con pesos ternarios en las seis proyecciones dominantes, el modelo reduce el coste de memoria y ancho de banda, algo util para probar inferencia local en GPUs de gama media o en CPU.
- Experimentos de inferencia de bajo ancho de banda: la representacion ternaria con escalas por tensor permite evaluar kernels de multiplicacion ternaria sobre una arquitectura no-transformer.
- Base para fine-tuning ligero de tareas concretas: como los tensores LoRA y el head quedan en bf16, se puede partir del `.pth` dequantizado para adaptar el modelo a dominios especificos sin reformatear el estado de pesos.
- Estudio de recuperacion de calidad tras cuantizacion: la curva de PPL con 12 puntos de evaluacion ofrece una referencia para comparar metodos QAT alternativos sobre el mismo slice fineweb-edu de 8.192 tokens.
- Integracion en pipelines de investigacion de modelos recurrentes: el `model_ternary.pt` expone codigos int8 y escalas con un mapeo documentado clave a clave, facil de consumir desde un cargador personalizado.
- Evaluacion comparativa frente al modelo base: la ficha reporta PPL base de 11,660 y PPL dequantizada de 27,15, lo que permite medir el coste de compresion en la misma particion de validacion.

## Benchmarks y rendimiento

Los unicos datos publicados son de perplexity en un slice fijo de evaluacion fineweb-edu de 8.192 tokens (16 × 512, tokenizador G1l WordPiece), identico para todas las filas.

| Modelo / paso | Tokens vistos | PPL de evaluacion |
|---|---|---|
| Base bf16 (G1n-1.5B) | — | 11,660 |
| Cuantizado, paso 0 (swap) | 0 | 371.908,8 |
| Paso 200 | 1,64M | 58,28 |
| Paso 400 | 3,28M | 40,14 |
| Paso 600 | 4,92M | 33,26 |
| Paso 800 | 6,55M | 29,74 |
| Paso 1000 | 8,19M | 27,93 |
| Paso 1220 | 9,99M | 27,18 |
| Dequantizado a bf16 (verificado) | 9,99M | 27,15 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16 dequantizado: ~3 GB para pesos (1,528B × 2 bytes) mas overhead de activaciones y estado recurrente.
- VRAM estimada con pesos ternarios empaquetados: el artefacto ternario reduce los 1.208M de parametros cuantizados a codigos de 8 bits con escalas por tensor, por lo que la huella practica de pesos baja a menos de 1,5 GB, aunque el ahorro real depende de que el runtime soporte kernels ternarios; el repositorio es de 6,7 GB, incluyendo artefactos de entrenamiento.
- GPU recomendadas: el training se realizo en una unica RTX 5090 (~5,2 s/paso con batch de 8.192 tokens y checkpointing de activaciones). Para inferencia caben modelos de consumo como RTX 4090, RTX 3090 o tarjetas con 8-16 GB. No se documenta soporte ni rendimiento en A100/H100.
- Capacidad en GPU de consumo: si, con 8 GB de VRAM o mas en bf16, y presumiblemente menos con kernels ternarios.
- Opciones de despliegue: la libreria declarada en el repositorio es `rwkv`; el formato `.pth` es compatible con los cargadores habituales de RWKV7. No se documenta soporte empaquetado en vLLM, llama.cpp, Ollama, TGI ni formatos GGUF.
- Latencia y throughput: no disponibles. Solo se conoce el coste de training (~5,2 s/paso en RTX 5090 con 8.192 tokens por paso) y el estado recurrente constante por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RWKV7-G1n-1.5B-BitNet-b1.58 (este) | 1.528M (1.208M ternarios) | 65.536 tokens | PPL 27,18 en slice fineweb-edu de 8.192 tokens | Apache 2.0 | Hugging Face, 252 descargas |
| RWKV7-G1n-1.5B-20261212 (base) | 1.528M | 65.536 tokens | PPL 11,660 en el mismo slice | No disponible en la informacion proporcionada | Hugging Face (RWKV/RWKV7-G1n-1.5B-20261212) |
| BitNet b1.58 2B4T | ~2.000M | No disponible | No disponible en esta ficha | No disponible | No disponible |
| Modelos transformers de 1,5B en bf16 | ~1.500M | No disponible | No disponible | Variable | Amplia |

No se dispone de cifras de benchmarks comparativos adicionales en la informacion proporcionada; la comparativa utilizable se limita al par base/cuantizado del mismo checkpoint.

## Limitaciones y advertencias

- El PPL de evaluacion empeora de 11,660 en el modelo base bf16 a 27,15 en el dequantizado, aproximadamente un 133 % de aumento, lo que indica una perdida relevante de calidad tras solo 9,99M tokens de QAT.
- El ajuste QAT se realizo con un presupuesto bajo de tokens (9,99M) y un unico dataset (fineweb-edu), por lo que el dominio de entrenamiento es limitado.
- El `model_ternary.pt` almacena los pesos maestros en disposicion `(in, out)`, transpuesta respecto al layout canonico de Linear, y requiere un proceso de dequantizacion explicito (documentado en la model card) antes de usarse con cargadores RWKV estandar.
- El artefacto ternario expone codigos int8 y escalas por tensor sin integrar kernels de inferencia optimizados en el repositorio; el beneficio de velocidad no esta verificado dentro de los datos publicados.
- No hay informacion sobre idiomas soportados, sesgos, riesgos de alucinacion ni evaluaciones de seguridad en la ficha.
- El modelo se publica sin likes y con 252 descargas al momento de la ficha; no hay validacion externa de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base RWKV7-G1n-1.5B-20261212 tenga la misma licencia antes de redistribuir o comercializar derivados, dado que la informacion proporcionada no lo confirma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CodeDoes/RWKV7-G1n-1.5B-BitNet-b1.58
- Modelo base en Hugging Face: https://huggingface.co/RWKV/RWKV7-G1n-1.5B-20261212
- Repositorio rwkv7-g1 de BlinkDL: https://huggingface.co/BlinkDL/rwkv7-g1
