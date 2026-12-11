# ByteDance-Seed/Qwen3-30B-A3B-MoE-SAE

## Resumen

Qwen3-30B-A3B-MoE-SAE es un conjunto de tres autoencoders dispersos (sparse autoencoders, SAE) de tipo TopK entrenados por ByteDance-Seed sobre las activaciones de salida del bloque MoE del modelo Qwen3-30B-A3B. No es un modelo generativo: es una herramienta de interpretabilidad que descompone las activaciones internas de la capa MoE en 2^20 (1.048.576) latentes dispersos, de los cuales solo se activan los 100 de mayor magnitud por token. Se publica junto al articulo *Sparse AutoEncoders Reveal That MoE Experts Exhibit Human-Interpretable Fine-Grained Specialization* (arXiv:2611.08089).

El objetivo es auditar y comprender el comportamiento interno de un transformer de mezcla de expertos. Los SAE permiten identificar que caracteristicas semanticas codifica cada direccion latente y, en el caso del paper asociado, analizar si los expertos del bloque MoE se especializan de forma fina e interpretable para un humano. Se liberan tres SAE correspondientes a las capas 4, 30 y 46 (indexadas desde 0), lo que permite estudiar capas tempranas, medias y tardias.

Cada SAE ocupa aproximadamente 17,2 GB en float32 (tensores `W_enc` de forma [2048, 1048576], `b_enc`, `W_dec` de forma [1048576, 2048] con filas de norma unitaria y `b_dec`), lo que lo hace computacionalmente exigente: requiere cargar el modelo base Qwen3-30B-A3B (en bf16) mas el SAE en GPU. La licencia es Apache 2.0 y el pipeline declarado es `feature-extraction`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder TopK (k = 100) sobre salida del bloque MoE de Qwen3-30B-A3B |
| Parametros totales | No disponible como cifra unica; el tensor `W_enc` tiene 2048 x 1048576 = 2.147.483.648 entradas y `W_dec` otras tantas; en total ≈ 4,3 mil millones de parametros float32 por SAE |
| Parametros activos | No aplica (el SAE no es MoE); se activan 100 latentes por token |
| Longitud de contexto | No aplica (opera sobre activaciones por token; el modelo base Qwen3-30B-A3B define el contexto) |
| Tipos de cuantizacion | No disponible (pesos publicados en float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32) y config.json por capa |

## Arquitectura y entrenamiento

Cada SAE es un autoencoder lineal con activacion ReLU seguida de seleccion TopK. La codificacion es `f = TopK_100(ReLU(y @ W_enc + b_enc))` y la decodificacion `y_hat = f @ W_dec + b_dec`, donde `y` es la salida cruda del bloque `Qwen3MoeSparseMoeBlock` (antes de la suma residual) de la capa correspondiente, sin normalizacion. El diccionario tiene 2^20 latentes y el latente `i` se identifica como columna `i` de `W_enc` y fila `i` de `W_dec`; el paper los denota como `L-F<i>`, por ejemplo `30-F97783`.

El entrenamiento se realizo de forma independiente por capa sobre activaciones recogidas del corpus de entrenamiento de Olmo 3: 5/8 de datos de preentrenamiento Dolma 3, 1/4 de Dolci-Think-SFT (cadenas de razonamiento) y 1/8 de Dolci-Instruct-SFT (seguimiento de instrucciones). Se usaron aproximadamente 3.200 millones de tokens por SAE, activacion TopK con k decayendo de 1000 a 100 durante los primeros 10.000 pasos, una perdida auxiliar, optimizador AdamW y decodificacion float32. La receta completa figura en el apendice "SAE training details" del paper.

## Capacidades

- Extraccion de caracteristicas interpretables a partir de activaciones internas del bloque MoE de Qwen3-30B-A3B.
- Descomposicion dispersa: representa cada token mediante 100 latentes activos de un diccionario de 1.048.576.
- Reconstruccion de activaciones (encode/decode) con error medido en FVU por capa.
- Analisis de especializacion de expertos MoE: permite estudiar si los expertos muestran especializacion fina e interpretable.
- Soporte para tres capas (4, 30 y 46), lo que permite comparar representaciones tempranas, medias y tardias.
- Integracion con `transformers` mediante `register_forward_hook` sobre `model.model.layers[L].mlp`.
- No soporta generacion de texto, tool calling, agentes ni vision: es exclusivamente una herramienta de interpretabilidad.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: descomponer las activaciones del bloque MoE y estudiar que caracteristicas semanticas capturan los latentes mas activados en un corpus dado.
- Auditoria de especializacion de expertos: correlacionar los latentes del SAE con los expertos enrutados por el router MoE para detectar si existen expertos dedicados a dominios concretos (codigo, matematicas, idiomas).
- Deteccion de caracteristicas de seguridad: identificar latentes asociados a contenido toxico, sesgos o dominios sensibles para monitorizar el comportamiento del modelo base.
- Analisis de cadenas de razonamiento: usar el SAE sobre Dolci-Think-SFT para estudiar que latentes se activan durante el razonamiento paso a paso.
- Depuracion de comportamiento anomalo: localizar en que capa y latente se origina una respuesta erronea o una alucinacion concreta del modelo base.
- Investigacion academica reproducible: servir como referencia publica (Apache 2.0) para comparar metodos SAE sobre arquitecturas MoE de gran escala.
- Construccion de clasificadores ligeros sobre latentes: usar los 100 latentes activos por token como features para tareas de monitorizacion o deteccion de dominios.

## Benchmarks y rendimiento

La model card solo publica la fraccion de varianza no explicada (FVU) de la reconstruccion por capa, segun el paper:

| Capa | FVU |
|---|---|
| 4 | 12,6 % |
| 30 | 25,1 % |
| 46 | 7,6 % |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para estos SAE, ya que no son modelos generativos.

## Requisitos de hardware

- VRAM para el SAE: aproximadamente 17 GB en float32 por capa (el tensor `W_enc` y `W_dec` dominan el uso).
- VRAM adicional para el modelo base Qwen3-30B-A3B en bf16: el modelo completo requiere del orden de decenas de GB; la model card indica `device_map = "auto"` y sugiere GPU con suficiente memoria.
- GPU recomendadas: A100 80 GB o H100 para cargar modelo base y SAE con holgura; en GPUs de 24 GB (RTX 4090) no cabe el modelo base completo junto al SAE en bf16 sin tecnicas de offload o cuantizacion del modelo base.
- Coste de codificacion: la preactivacion densa ocupa 4 MiB por token, por lo que se recomienda procesar entradas largas por fragmentos (chunks).
- Opciones de despliegue: no aplican servidores de inferencia tipo vLLM, TGI o llama.cpp; el uso previsto es via `transformers` + `safetensors` + hooks, en scripts de investigacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Latentes | k | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ByteDance-Seed/Qwen3-30B-A3B-MoE-SAE | SAE TopK sobre bloque MoE | Qwen3-30B-A3B | 2^20 | 100 | Apache 2.0 | Hugging Face |
| SAE sobre modelos densos (genericos) | SAE sobre residual stream | Distintos transformers densos | Variable | Variable | Variable | No disponible en la informacion |
| Alternativas comparables de ByteDance-Seed | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de otros SAE publicos especificamente entrenados sobre el bloque MoE de Qwen3-30B-A3B para una comparacion cuantitativa directa.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, codigo ni respuestas; solo codifica y decodifica activaciones.
- El FVU de la capa 30 es del 25,1 %, lo que implica que una cuarta parte de la varianza de las activaciones no se explica por la reconstruccion; las interpretaciones deben tomarse con cautela.
- Solo cubre tres capas (4, 30 y 46); no ofrece cobertura completa del modelo.
- Entrenado exclusivamente sobre corpus en ingles (Dolma 3, Dolci-Think-SFT, Dolci-Instruct-SFT); el comportamiento sobre otros idiomas no esta validado.
- Depende de la version de `transformers`: la salida de `Qwen3MoeSparseMoeBlock` puede ser tupla `(hidden_states, router_logits)` o tensor segun version, lo que exige adaptar el hook.
- Requiere cargar el modelo base completo en GPU, con el coste de memoria asociado.
- El coste de la preactivacion densa (4 MiB por token) limita el procesamiento de secuencias largas sin chunking.
- Aunque la licencia es Apache 2.0, los datos de entrenamiento (Dolma 3, Dolci) estan bajo ODC-BY v1.0; conviene revisar las condiciones de atribucion en usos derivados.
- Los latentes pueden capturar correlatos superficiales y no necesariamente mecanismos causales; la interpretabilidad debe validarse con experimentos de intervencion.

## Enlaces

- Hugging Face: https://huggingface.co/ByteDance-Seed/Qwen3-30B-A3B-MoE-SAE
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Paper: https://arxiv.org/abs/2611.08089
- Pagina del proyecto: https://bytedance-seed.github.io/SAE-interprets-MoE/
- Codigo: https://github.com/ByteDance-Seed/SAE-interprets-MoE
- Licencia ODC-BY v1.0 (datos): https://opendatacommons.org/licenses/by/1-0/
