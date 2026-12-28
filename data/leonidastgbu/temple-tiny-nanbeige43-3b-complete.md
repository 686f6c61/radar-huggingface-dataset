# LeonidasTGBU/Temple-Tiny-Nanbeige43-3B-Complete

## Resumen

Temple-Tiny-Nanbeige43-3B-Complete es un paquete de publicacion autocontenido publicado por el usuario LeonidasTGBU el 25 de diciembre de 2026, que empaqueta un modelo de lenguaje de arquitectura Nanbeige (clase `NanbeigeForCausalLM`) de aproximadamente 4.170 millones de parametros en pesos completos, junto con parches de motor de inferencia, artefactos cuantizados y "engrams" (adaptadores de tipo sidecar) orientados al ecosistema que el autor denomina runa-os / temple-models.

El modelo es un transformer denso (no MoE) de 22 capas, dimension oculta de 3072, 48 cabezas de atencion con 8 cabezas KV (GQA), `head_dim` de 128, vocabulario de 166.144 tokens y una ventana maxima declarada de 524.288 posiciones con `rope_theta` de 120.000.000. El bundle incluye evaluacion verificada en IFEval y GSM8K, y una bateria de comprobaciones de servicio ("roofline", atencion MLA sub4, prueba needle-in-a-haystack a 200.000 tokens).

Es relevante para desarrolladores interesados en despliegues de contexto largo en VRAM reducida: el bundle documenta una compresion de KV de aproximadamente 31x (de ~16,8 GiB en bf16 a ~0,54 GiB) y una recuperacion de aguja del 100% a 200.000 tokens, aunque con licencia no declarada y con artefactos propietarios que requieren revisar con cautela antes de uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`NanbeigeForCausalLM`), 22 capas |
| Parametros totales | 4.169.800.704 (~4,17 B) |
| Parametros activos | No aplica (modelo denso, `is_moe: false`) |
| Longitud de contexto | 524.288 (`max_position_embeddings`); ejemplo de servicio con 16.384 y prueba NIAH a 200.000 |
| Tipos de cuantizacion | Artefactos "H-Tern 5-Trit" incluidos en `htern/`; bfloat16 en servido; no se detallan otros formatos (GGUF, GPTQ, AWQ no disponibles) |
| Idiomas soportados | No disponibles en la documentacion |
| Licencia | No disponible |
| Formato de pesos | safetensors (1 shard, ~7,77 GiB; ~8,34 GB) |

Datos adicionales de configuracion: `hidden_size` 3072, 48 cabezas de atencion, 8 cabezas KV, `head_dim` 128, `vocab_size` 166.144, `rope_theta` 120.000.000. Tamano total del repositorio: 10,2 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only de tipo Nanbeige, denso y de 22 capas, con atencion de grupo (8 cabezas KV frente a 48 de consulta) y RoPE de base 1,2e8 que habilita ventanas muy largas (524.288 posiciones configuradas). El bundle introduce dos elementos diferenciales: por un lado, una compresion de atencion del tipo MLA (multi-head latent attention) con perfil `k4v2_g128`, latente `d_c` de 256 y componente RoPE `d_r` de 64, que reduce el coste de KV a 2.904 bytes por token frente a 90.112 en bf16 (ratio 31,03; de 16,785 GiB a 0,5409 GiB para la misma longitud); por otro, un sistema de "engrams": adaptadores externos cargados como sidecar (v2 "Cuckoo Cartridge" y quad/tri-donor) que se enchufan al modelo base sin modificar los pesos principales.

Sobre el entrenamiento, la informacion disponible no detalla volumen de tokens, composicion del corpus ni si hubo fases de RLHF o DPO; lo que si se documenta son metricas de ajuste de los propios engrams: el sidecar quad/tri-donor reporta `base_nll` 4,203332 frente a `true_engram_nll` 3,173664 (y 3,988919 con hashes permutados), y el cartucho engram v2 reporta `base_nll` 3,406569 frente a `plugged_nll` 0,307871, con una ganancia de NLL de 3,098698. La validacion integra se comprueba mediante `SHA256SUMS.txt`, que incluye SHA-256 de cada fichero del bundle.

## Capacidades

- Generacion de texto conversacional autoconsistente (etiquetas del Hub: `text-generation`, `conversational`).
- Razonamiento aritmetico de varios pasos: GSM8K con `exact_match` de 0,8036 en modo estricto (1.319 muestras).
- Seguimiento de instrucciones en formato IFEval: 0,5102 de exactitud estricta a nivel de prompt y 0,5983 a nivel de instruccion (541 muestras); 0,5434 y 0,6307 en modo laxo.
- Contexto largo verificado: prueba needle-in-a-haystack con `needle_recall` 1,0 a 200.000 tokens en profundidades 0,1 / 0,4 / 0,7 / 0,95.
- Eficiencia de memoria de atencion: atencion MLA sub4 con difusion de absorcion maxima de 6e-8 y compresion 31,03x del estado KV.
- Soporte de cuantizacion empaquetada de 5 trits (`packed_5trit_kernel.py`) incluida en `engine_patches/`.
- Modulos de adaptacion en tiempo de inferencia: engrams v2 y quad/tri-donor, con orquestacion dual (`dual_engram_coadapt.py`).
- Compatibilidad con `transformers` (`trust_remote_code=True`) y con vLLM mediante el plugin `temple_vllm_plugin`.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline declarado es solo texto.
- Agentes y razonamiento multi-paso: no hay documentacion explicita; el soporte de contexto largo y NIAH lo hace tecnicamente viable, pero sin evidencia publicada de evaluaciones de agentes.

## Casos de uso

- Analisis de documentos muy largos (expedientes, manuales, normativa): el modelo admite hasta 524.288 posiciones configuradas y ha demostrado recuperacion de aguja del 100% a 200.000 tokens, por lo que se le puede pasar un contrato completo o un dossier y hacer preguntas sobre pasajes concretos sin trocear.
- Atencion al cliente con memoria de sesion extensa: combinando la ventana de 200.000+ tokens con la compresion de KV de 31x, se pueden mantener historiales largos o bases de conocimiento inyectadas en el prompt en una sola GPU.
- Razonamiento aritmetico y resolucion de problemas de texto: con un 80,4% de `exact_match` en GSM8K, es adecuado para calculos encadenados en asistentes internos (facturacion, estimaciones, conversiones de unidades) en lugar de un modelo mayor.
- Generacion sujeta a instrucciones en pipelines deterministas: IFEval con 0,598 de cumplimiento estricto por instruccion permite usarlo en tareas con restricciones de formato (listas, longitudes, palabras prohibidas) con validacion posterior.
- Despliegue autoalojado con vLLM: el paquete incluye `temple_vllm_plugin` y un ejemplo de servido via `vllm serve`; es util para equipos que quieran un endpoint OpenAI-compatible en una GPU de 24 GB o superior.
- Prototipado de adaptadores "engram" sin reentrenamiento: el cartucho v2 reporta una reduccion de perplejidad de 3,4066 a 0,3079, lo que apunta a casos de inyeccion de conocimiento o dominio con adaptadores enchufables sobre los pesos base.
- Pruebas de investigacion en atencion lineal/MLA: el bundle con verificaciones de compresion (2,194x de ratio en el perfil de sondeo, 31x de KV completo) y de error numerico (1,192e-07 en RoPE) sirve como banco de pruebas reproducible para experimentos de memoria de contexto.
- Evaluacion comparativa en entorno interno: las recetas de IFEval y GSM8K incluidas (5 few-shot, `openai/gsm8k` split test) permiten replicar la evaluacion para validar versiones propias.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| GSM8K (1.319 muestras, 5-shot) | `exact_match` estricto | 0,8036 (±0,0109) |
| GSM8K | `exact_match` extraccion flexible | 0,8089 (±0,0108) |
| IFEval (541 muestras) | precision estricta nivel prompt | 0,5102 (±0,0215) |
| IFEval | precision estricta nivel instruccion | 0,5983 |
| IFEval | precision laxa nivel prompt | 0,5434 (±0,0214) |
| IFEval | precision laxa nivel instruccion | 0,6307 |
| NIAH a 200.000 tokens | `needle_recall` | 1,0 (4/4 posiciones) |
| Compresion KV MLA sub4 | ratio | 31,03x (16,785 GiB -> 0,5409 GiB) |
| Engram v2 | NLL base -> plugged | 3,406569 -> 0,307871 |
| Engram quad/tri-donor | NLL base -> true engram | 4,203332 -> 3,173664 |

No se han publicado resultados de MMLU, HumanEval ni benchmarks comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM de pesos: el shard safetensors ocupa ~7,77 GiB (~8,34 GB) en bf16; en la practica, con el repo completo (10,2 GB) se necesita un disco de al menos 11 GB libres.
- VRAM de contexto: ~16,785 GiB de estado KV por 200.000 tokens en bf16 si no se aplica la compresion; con la ruta MLA sub4 del bundle baja a ~0,5409 GiB.
- GPU consumer: cabe en una RTX 4090 / 5090 (24-32 GB) en bf16 para contextos moderados; para contextos de 200.000 tokens la ruta MLA es obligatoria en consumer.
- GPU profesional recomendada: A100 40/80 GB, H100 80 GB, o L40S para servido con `gpu-memory-utilization` alto.
- Opciones de despliegue: `transformers` (con `trust_remote_code=True`), vLLM con el plugin incluido (`temple_vllm_plugin`), y kernels propios (`serving_kernels/`); llama.cpp, Ollama o TGI no estan documentados.
- Latencia y throughput: el bundle cita una comprobacion "3x tok/s roofline" con streaming empirico, pero el dato numerico de throughput queda truncado en la informacion disponible; no se puede reportar cifra concreta.
- Nota de plataforma: los receipts mencionan `cuda:0` y una ruta local de autor (`/home/templehorse/...`), lo que sugiere que las verificaciones se hicieron en una unica GPU NVIDIA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Tiny-Nanbeige43-3B-Complete | ~4,17 B (denso) | 524.288 | GSM8K 0,8036; IFEval 0,5102 estricto prompt; NIAH 1,0 a 200k | No disponible | Hugging Face (213 descargas, 0 likes) |
| Alternativa clase Nanbeige 3B (modelo base de origen) | ~3 B segun nomenclatura | No disponible en el bundle | No disponible en la informacion proporcionada | No disponible | No disponible |
| Modelos densos de ~3-4B con contexto largo estandar (referencia generica) | ~3-4 B | 32k-128k tipico | No disponible en la informacion proporcionada | Variable segun modelo | No disponible |

La comparativa cuantitativa queda limitada: el bundle no incluye evaluaciones contra otros modelos y la documentacion del modelo base Nanbeige no esta recogida en la informacion disponible.

## Limitaciones y advertencias

- Licencia no declarada: sin una licencia explicita, el uso comercial queda en zona gris; presumiblemente deben aplicarse las condiciones del modelo base Nanbeige, no documentadas aqui.
- Artefactos propietarios y kernels personalizados: requiere `trust_remote_code=True` y ejecuta codigo del repositorio (plugins vLLM, kernels, scripts de engram); conviene auditoria de seguridad antes de produccion.
- Reputacion y adopcion muy bajas: 213 descargas y 0 likes en el Hub; el bundle se publico y actualizo en dos dias (25-26 de diciembre de 2026), sin autoria institucional identificada.
- Idiomas soportados sin declarar: se desconoce oficialmente el soporte multilingue, aunque el vocabulario es amplio (166.144 tokens).
- Riesgo de alucinacion: no hay evaluaciones de fidelidad, busqueda web ni TruthfulQA; los unicos datos de calidad son IFEval y GSM8K.
- IFEval modesto (0,51 de precision estricta a nivel de prompt): no apto para tareas con restricciones de instruccion estrictas sin validacion posterior.
- Numeros de "engram" autocertificados: las NLL reportadas (0,307871) provienen de los receipts del propio autor y no de un tercero independiente; deben tratarse como valores a reproducir.
- Sin evidencia de tool calling, agentes, vision o audio.
- La ruta de contexto extendido (524.288) se demuestra a 200.000 tokens con NIAH; no hay pruebas de calidad de respuesta a 524.000 posiciones.
- Ejemplos de despliegue truncados en el README (`vllm serve` con `max-model-len 16384`): para contextos mayores hay que ajustar configuracion del plugin y validar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Nanbeige43-3B-Complete
- Ficha del paquete y receipts (`SHA256SUMS.txt`, `engine_patches/`, `engrams/`, `htern/`): disponibles dentro del propio repositorio de Hugging Face.
- Repositorio de codigo, paper o blog del autor: no disponibles en la informacion proporcionada.
- Demo o espacio asociado: no disponible.
