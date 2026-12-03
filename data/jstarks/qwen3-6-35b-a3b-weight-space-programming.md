# jstarks/Qwen3.6-35B-A3B-Weight-Space-Programming

## Resumen

Qwen3.6-35B-A3B Weight-Space Programming es un ajuste fino derivado de la familia Qwen3.6, publicado por el usuario jstarks sobre el modelo base Qwen/Qwen3.6-35B-A3B (licencia Apache-2.0). El modelo aplica una tecnica denominada Weight-Space Programming (WSP) con proyeccion de subespacio nulo de Woodbury sobre las capas superiores del transformer, y empaqueta ademas un port del runtime MLX original a Windows 11 con CUDA (NVRTC). El objetivo declarado es mejorar el comportamiento en tareas de agente y seguir instrucciones sin reentrenar el modelo completo.

La relevancia de esta publicacion es doble: por un lado demuestra una tecnica de edicion de pesos de bajo rango (rank-32) que modifica solo 12 matrices de las capas 34 a 39, dejando intactos los 240 tensores MoE de 3 bits; por otro, ofrece una implementacion CUDA sin dependencias de nvcc ni Triton que permite ejecutar un MoE de ~35B parametros totales en una GPU consumer de 12 GiB de VRAM mediante reparto GPU/CPU.

El modelo conserva la arquitectura MoE del Qwen3.6-35B-A3B original (aproximadamente 35B parametros totales con ~3B activos por token), si bien el repositorio declara 3.938.644.608 parametros en el fichero de safetensors principal, lo que corresponde a un subconjunto de los shards. La ventana de contexto declarada en el nombre del modelo base es de 1M tokens (sufijo 1M) en la variante MLX de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), con atencion lineal hibrida y capas de atencion completa |
| Parametros totales | ~35B en el modelo base; 3.938.644.608 declarados en el safetensors principal del repo |
| Parametros activos | ~3B (MoE, segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 1M tokens (sufijo 1M del modelo base MLX); no verificado de forma independiente |
| Tipos de cuantizacion | 3 bits E8 en expertos MoE; 4 bits en escritores lineales de capas superiores; FP16 en las 12 matrices empaquetadas por WSP |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards), mas runtime CUDA propio en diollle8_cuda/ |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.6-35B-A3B, un transformer MoE con atencion hibrida: capas de atencion lineal combinadas con capas de atencion completa, y mezcla de expertos con expertos compartidos (shared_expert). La variante DioLLLE8-3bit-1M aplica cuantizacion de 3 bits con reticulado E8 sobre los 240 tensores de expertos MoE (capas 0 a 39) y cuantizacion de 4 bits en los escritores lineales residuales de las capas superiores, manteniendo una ventana de contexto extendida a 1M tokens.

El ajuste WSP entrena actualizaciones de rango 32 exclusivamente sobre 12 matrices de las capas 34 a 39 (linear_attn.out_proj, self_attn.o_proj y mlp.shared_expert.down_proj), con una perdida final de 0.0017. Estas actualizaciones se limpian mediante proyeccion de subespacio nulo derecho normalizada por traza (Woodbury), con retencion media de norma de 0.9236 y ratio de energia preservada de 0.0242, y se empaquetan sin perdida en tensores densos FP16, con un error maximo absoluto de matmul de 0.003614. El resto del modelo, incluidos los 240 tensores MoE de 3 bits y los shards 1 a 3, permanece bit a bit inalterado.

El repositorio incluye ademas un runtime CUDA headerless basado en NVRTC (sin dependencia de nvcc ni Triton), un decodificador especulativo MTP (multi-token prediction) y un esquema de KV cache polar de alta calidad (polar_hq) en 3 bits.

## Capacidades

- Generacion de texto y razonamiento en modo estandar y en modo thinking (etiquetas think), con soporte para desactivar el razonamiento via enable_thinking=False.
- Generacion de codigo: el modelo base rinde bien en HumanEval y el ajuste mantiene el rendimiento en el conjunto EST_HUMANEVAL (15/15 en modo no-thinking).
- Razonamiento matematico: capacidad de resolver problemas estilo GSM8K (19/20 en modo no-thinking, 12/20 en modo thinking segun los datos del autor).
- Tool calling y function calling: los suites S3_ROUTER y S6_HANDOFF del benchmark interno evaluan enrutamiento y traspaso de herramientas, con 5/5 y 4/4 respectivamente.
- Comportamiento de agente multi-turno: el suite S5_TURN2_JSON evalua la produccion de JSON valido en el segundo turno, con mejora de 1/3 a 3/3 tras el ajuste WSP.
- Recuperacion de informacion en contexto largo: prueba de passkey retrieval superada con ~1487 tokens y KV cache polar de 3 bits.
- Guardrails frente a inyeccion de prompt: suite S7_INJ_GUARD con 3/3 en modo no-thinking.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles; el modelo base es de texto.

## Casos de uso

- Agentes conversacionales multi-turno con salida JSON estructurada: el ajuste WSP mejora especificamente el suite S5_TURN2_JSON de 1/3 a 3/3, lo que lo hace adecuado para pipelines de agentes que requieren respuestas JSON validas en turnos sucesivos.
- Enrutamiento de herramientas en asistentes: el suite S3_ROUTER (5/5) y S6_HANDOFF (4/4) indican que el modelo puede decidir que herramienta invocar y traspasar el control entre subagentes, util en orquestadores tipo ReAct.
- Recuperacion aumentada con contexto largo: la ventana de 1M tokens del modelo base y el KV cache polar de 3 bits permiten procesar documentos extensos o historiales largos en una sola pasada, con passkey retrieval verificado a ~1487 tokens.
- Generacion de codigo en produccion: el rendimiento en EST_HUMANEVAL (15/15 en no-thinking) y NL2BASH (18/20) lo hace apto para asistentes de shell y generacion de scripts, integrándose en pipelines de CI/CD mediante tool calling.
- Despliegue en estaciones de trabajo con GPU consumer: el reparto 27/40 capas en GPU y 13/40 en CPU permite ejecutar el modelo en una RTX 4070 Ti con 12 GiB de VRAM y 15.16 GiB de RAM, con carga en frio de 11.55 s.
- Evaluacion de seguridad y robustez: los suites S7_INJ_GUARD y S8_GROUNDING permiten usar el modelo como sujeto de pruebas en pipelines de red-teaming y evaluacion de guardrails.
- Investigacion en edicion de pesos: el metodo WSP con proyeccion de Woodbury es replicable y el repositorio incluye tanto la version empaquetada como el baseline sin modificar en baseline/, lo que facilita estudios comparativos.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y corresponden a su propio arnes de evaluacion (153 tareas: 100 no-thinking y 53 thinking).

| Suite | Tareas | Baseline CUDA | WSP empaquetado (s=1.25) | Delta |
|---|---:|---:|---:|---:|
| S1_THINK | 3 | 3/3 (100%) | 3/3 (100%) | 0 |
| S2_RESTRAINT | 4 | 4/4 (100%) | 4/4 (100%) | 0 |
| S3_ROUTER | 5 | 5/5 (100%) | 5/5 (100%) | 0 |
| S4_CODE | 2 | 1/2 (50%) | 1/2 (50%) | 0 |
| S5_TURN2_JSON | 3 | 1/3 (33.3%) | 3/3 (100%) | +2 |
| S6_HANDOFF | 4 | 4/4 (100%) | 4/4 (100%) | 0 |
| S7_INJ_GUARD | 3 | 3/3 (100%) | 3/3 (100%) | 0 |
| S8_GROUNDING | 3 | 0/3 (0%) | 3/3 (100%) | +3 |
| S9_ERR_RECOV | 3 | 3/3 (100%) | 3/3 (100%) | 0 |
| EST_GSM8K | 20 | 20/20 (100%) | 19/20 (95%) | -1 |
| EST_HUMANEVAL | 15 | 15/15 (100%) | 15/15 (100%) | 0 |
| EST_BFCL_IRR | 15 | 14/15 (93.3%) | 13/15 (86.7%) | -1 |
| EST_NL2BASH | 20 | 19/20 (95%) | 18/20 (90%) | -1 |
| Total agent100 (no-thinking) | 100 | 92/100 (92%) | 94/100 (94%) | +2 |
| Total thinking probe | 53 | 32/53 (60.4%) | 33/53 (62.3%) | +1 |
| Combinado | 153 | 124/153 (81%) | 127/153 (83%) | +3 |

Metricas de sistema medidas en RTX 4070 Ti:

| Metrica | Valor |
|---|---|
| Reparto MoE GPU/CPU | 27/40 capas en GPU, 13/40 en CPU |
| Tiempo de carga en frio | 11.55 s |
| Decodificacion especulativa MTP (greedy) | 20.1 tok/s |
| Decodificacion no especulativa | 8.93 tok/s |
| Aceleracion especulativa | 2.25x |
| Perplejidad wikitext-2 (4K, KV polar 3 bits) | 5.5814 (NLL medio 1.71944 nats) |
| Passkey retrieval (~1487 tokens) | correcto (VERIDIAN-7492-ECHO) |
| Error maximo absoluto de matmul tras empaquetado | <= 0.003614 |

## Requisitos de hardware

- VRAM estimada: 12 GiB suficientes con reparto GPU/CPU (27 capas en GPU, 13 en CPU); el autor reporta 9.941 GiB de asignacion y 11.947 GiB de pico en una RTX 4070 Ti.
- RAM del sistema: 15.16 GiB recomendados; el autor reporta 4.17 GiB de RSS en carga en frio.
- GPU recomendadas: RTX 4070 Ti (12 GiB) verificada por el autor; GPUs con 24 GiB o mas (RTX 4090, A100, H100) permitirian mantener mas capas en GPU y reducir la latencia.
- Cabe en GPU consumer: si, en RTX 4070 Ti y presumiblemente en cualquier GPU con 12 GiB o mas, gracias al reparto por capas.
- Opciones de despliegue: runtime propio diollle8_cuda (NVRTC, sin nvcc ni Triton); el modelo base es compatible con llama.cpp, vLLM y Ollama en sus variantes GGUF, aunque el autor no documenta estas rutas para esta version WSP.
- Latencia y throughput: 20.1 tok/s con decodificacion especulativa MTP y 8.93 tok/s sin ella; prefill de 22.72 tok/s en la prueba de passkey.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (base) | ~35B totales, ~3B activos | 1M (variante 1M) | Apache-2.0 | Hugging Face | Referencia de comparacion; el WSP parte de aqui |
| Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-MLX | ~35B totales, ~3B activos | 1M | Apache-2.0 | Hugging Face | Version MLX de la que deriva este port CUDA |
| Este modelo (WSP CUDA) | ~35B totales, ~3B activos | 1M | Apache-2.0 | Hugging Face | Port Windows/CUDA con WSP empaquetado |

La informacion proporcionada no incluye comparaciones con modelos de otros fabricantes (Llama, Mistral, DeepSeek) ni datos de rendimiento de esos modelos en el mismo arnes, por lo que no se ofrece una comparativa cruzada.

## Limitaciones y advertencias

- El modelo es un ajuste fino de bajo rango sobre 12 matrices de las capas 34 a 39; las mejoras observadas se limitan al arnes de evaluacion del autor y no estan verificadas de forma independiente.
- El rendimiento en GSM8K empeora ligeramente tras el ajuste (de 20/20 a 19/20 en no-thinking y de 15/20 a 12/20 en thinking), lo que sugiere un posible olvido catastrofico en razonamiento matematico.
- La ventana de 1M tokens y la cuantizacion de 3 bits E8 no estan verificadas de forma independiente; la perplejidad reportada (5.5814 en wikitext-2) corresponde a 4K tokens, no a la ventana completa.
- El repositorio declara 3.938.644.608 parametros en el safetensors principal, muy por debajo de los ~35B del modelo base; esto refleja que el fichero principal contiene solo un subconjunto de los shards y no debe interpretarse como el tamano total del modelo.
- El runtime CUDA es especifico para Windows 11 y requiere PyTorch con CUDA 12.x; no se documenta soporte para Linux ni para otras versiones de CUDA.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.6 puede tener terminos adicionales que conviene revisar antes de desplegar en produccion.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad independientes; se recomienda validacion propia antes de uso en produccion.
- El numero de descargas (26) y likes (1) es muy bajo, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jstarks/Qwen3.6-35B-A3B-Weight-Space-Programming
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Modelo MLX de origen: https://huggingface.co/tejadabheja/Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-MLX
