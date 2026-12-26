# LeonidasTGBU/Temple-Tiny-LFM25-350M-Complete

## Resumen

Temple-Tiny-LFM25-350M-Complete es un modelo de generacion de texto de tipo causal, publicado por el usuario LeonidasTGBU, que empaqueta los pesos de un modelo de arquitectura LFM2 (`Lfm2ForCausalLM`) junto con un conjunto de parches de motor, kernels de servicio y artefactos de cuantizacion. Los pesos completos contabilizan 354.483.968 parametros y se distribuyen en un unico shard de safetensors de 1,32 GiB dentro de un repositorio de 1,6 GB.

La arquitectura es un transformer hibrido con 16 capas, de las cuales 6 son capas de atencion y el resto presumiblemente bloques de tipo convolucional o SSM (no se detalla en la informacion disponible). Emplea 16 cabezas de consulta y 8 cabezas de clave-valor con `head_dim` de 64, `rope_theta` de 1.000.000 y una ventana maxima de 204.800 posiciones, además de un vocabulario de 65.536 tokens. No es un modelo MoE: los parametros activos declarados (0,709 B) coinciden con los no-embebidos y no hay enrutamiento disperso.

La relevancia de la publicacion no radica en su rendimiento comparativo, sino en el formato de entrega: incluye maniquestes de integridad SHA-256, sidecars de "engram" con metricas de NLL, artefactos cuantizados de cinco tritios y pruebas de roofline sobre atencion multi-cabeza latente (MLA) y recuperacion tipo needle-in-a-haystack a 200.000 tokens. Es un paquete orientado a experimentacion con tecnicas de inferencia agresivas sobre un modelo pequeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido tipo LFM2 (`Lfm2ForCausalLM`), 16 capas, 6 de atencion |
| Parametros totales | 354.483.968 |
| Parametros activos | No es MoE; 0,709 B en pesos no embebidos |
| Longitud de contexto | 204.800 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | Artefactos cuantizados de 5 tritios incluidos (`htern/`) y kernels `packed_5trit_kernel.py`; no se documentan esquemas GGUF o AWQ/GPTQ convencionales |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (un shard, 1,32 GiB), biblioteca `transformers` |

Datos adicionales de arquitectura declarados en el recibo de servicio: `hidden_size` 1024, 16 cabezas de atencion, 8 cabezas KV, `head_dim` 64, `rope_theta` 1.000.000, `vocab_size` 65.536, peso total en bytes 1.417.952.352.

## Arquitectura y entrenamiento

El modelo sigue el diseno LFM2: un backbone de 16 capas en el que solo 6 son capas de atencion, combinadas con bloques no atencionales, una configuracion pensada para reducir el coste de inferencia a contexto largo. La atencion opera con 8 cabezas KV para 16 cabezas de consulta (ratio GQA de 2:1), `head_dim` de 64 y RoPE con theta 1.000.000 configurado para 204.800 posiciones sin factor YaRN (`yarn_factor` 1,0). El vocabulario es de 65.536 tokens.

No se dispone de informacion sobre la composicion del dataset de entrenamiento, el numero de tokens procesados, ni sobre fases de ajuste como RLHF, DPO o SFT. El model card documenta en cambio los parches y artefactos del "bundle": plugins de vLLM, kernels de servicio, scripts de coadaptacion de engramas, un manifiesto `SHA256SUMS.txt` con verificacion SHA-256 por archivo, y sidecars de evaluacion de engramas con metricas de NLL (por ejemplo, `base_nll=3.961931`, `plugged_nll=0.709037`, ganancia de 3,252894 en la variante v2). Tambien se incluye una configuracion MLA con `d_c` 128 y `d_r` 32 que declara una compresion de KV de 30,12 veces y 408 bytes por token frente a 12.288 bytes por token en bf16. Components como `engine_patches/temple_vllm_plugin`, `serving_kernels`, `engram_cartridge_v2.py` y `dual_engram_coadapt.py` son aportaciones propias del autor que no forman parte del modelo base.

## Capacidades

- Generacion de texto autoregresiva con ventana nominal de 204.800 tokens.
- Recuperacion de informacion en contexto largo: el autor declara 4/4 aciertos en una prueba needle-in-a-haystack a 200.000 tokens con profundidades 0,1, 0,4, 0,7 y 0,95.
- Razonamiento basico y preguntas factuales de baja complejidad, coherente con un modelo de 0,35 B de parametros.
- Generacion de codigo: capacidad probable pero no evaluada en la informacion disponible.
- Tool calling y function calling: no disponible (no se documenta soporte).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales: modo pensamiento no documentado; artefactos de cuantizacion de 5 tritios y engramas como componentes auxiliares propietarios.

## Casos de uso

- Pruebas de contexto largo en laboratorio: validar el comportamiento de decodificacion y de RoPE hasta 204.800 tokens con el modelo y los parches incluidos, y comparar contra configuraciones MLA propias.
- Experimentacion con cuantizacion de 5 tritios: evaluar la perdida de perplejidad de los artefactos `htern/` frente a los pesos bf16 usando las metricas de NLL ya incluidas en el bundle.
- Investigacion sobre engramas como memoria externa: reproducir los sidecars `engrams/quad` y `engrams/v2` y su ganancia de NLL (3,25 puntos en el sidecar v2) sobre un modelo pequeno controlable.
- Desarrollo de plugins de vLLM: usar `temple_vllm_plugin` como base para integrar kernels personalizados (`serving_kernels`) en un despliegue vLLM con `--max-model-len 16384`.
- Generacion de texto de baja latencia en entornos con VRAM limitada: un modelo de 0,35 B en bf16 ocupa del orden de 0,7 GB de pesos, lo que permite servir en una GPU consumer con margen amplio para cache KV.
- Prototipado de asistentes conversacionales: la etiqueta `conversational` del repositorio sugiere un uso como base de chat, siempre que se valide la calidad de forma empirica.
- Evaluacion de integridad de artefactos en pipelines: el manifiesto `SHA256SUMS.txt` y `sha256sum -c` permiten incorporar verificacion de cadena de suministro en un CI/CD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. Los unicos datos numericos son internos del bundle:

| Metrica | Valor | Contexto |
|---|---|---|
| NLL base (engram quad) | 4,477072 | Sidecar `engrams/quad`, `passed=True` |
| NLL con engrama real | 4,193789 | Sidecar `engrams/quad`, `passed=True` |
| NLL con hash mezclado | 4,432970 | Control del sidecar `engrams/quad` |
| NLL base (engram v2) | 3,961931 | Sidecar `engrams/v2`, `passed=True` |
| NLL con cartucho conectado | 0,709037 | Sidecar `engrams/v2` |
| Ganancia de NLL | 3,252894 | Sidecar `engrams/v2` |
| Recuerdo needle-in-a-haystack | 4/4 (100 %) | 200.000 tokens, profundidades 0,1/0,4/0,7/0,95 |
| Compresion de cache KV | 30,12x (408 B/token vs 12.288 B/token) | Configuracion MLA `k4v2_g128` |

El bloque `check3_3x_tok_s_roofline` aparece truncado en el model card, por lo que el dato empirico de throughput no esta completo.

## Requisitos de hardware

- VRAM de pesos en bf16: aproximadamente 0,7 GB (1.417.952.352 bytes), mas overhead de activaciones y cache KV.
- Cache KV: en bf16 se declaran 12.288 bytes por token, lo que a 200.000 tokens supone unos 2,289 GiB; con la configuracion MLA declarada baja a 0,076 GiB.
- Cabe en GPU consumer sin dificultad: RTX 3060 12 GB, RTX 4070, RTX 4090, con margen para contexto largo en bf16 siempre que se use la configuracion MLA o se limite la ventana.
- GPU de centro de datos: A100, H100 o L40S sobradamente capaces; el cuello de botella sera la latencia, no la memoria.
- Opciones de despliegue: `transformers` (ejemplo oficial con `trust_remote_code=True`), vLLM con el plugin incluido (`vllm serve ... --dtype bfloat16 --max-model-len 16384`), y kernels propios en `engine_patches/serving_kernels`. No se documenta soporte de llama.cpp u Ollama.
- Throughput y latencia: solo hay una declaracion de roofline de "3x tok/s" en el recibo, pero el bloque aparece truncado; no disponible un valor concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Temple-Tiny-LFM25-350M-Complete | 0,35 B | 204.800 | No disponible | Hugging Face, 0 descargas, 0 likes |
| LFM2 base del que deriva | No disponible en la informacion | No disponible | No disponible | No disponible |
| Modelos pequenos de 300-400 M (p. ej. familia Qwen2.5-0.5B) | ~0,5 B | 32.768 en el caso de Qwen2.5 | Apache 2.0 en el caso de Qwen2.5 | Hugging Face |

La comparacion cuantitativa con alternativas no es posible con la informacion disponible: no hay benchmarks publicados del modelo ni un identificador del modelo LFM2 original del que procede. El elemento diferencial frente a otras opciones de menos de 1 B es la ventana declarada de 204.800 tokens, muy por encima de los 32.768 tokens tipicos de la categoria.

## Limitaciones y advertencias

- Licencia no especificada: sin licencia explicita no se puede asumir permiso de uso comercial; conviene contactar con el autor o tratar el modelo como uso experimental.
- Idiomas no declarados: no hay garantia de cobertura multilingue ni de calidad en castellano.
- Riesgo de alucinacion alto por el tamano (0,35 B): las capacidades factuales y de razonamiento son limitadas y requieren validacion empirica.
- Rendimiento no verificado: no hay MMLU, HumanEval ni GSM8K publicados; el unico indicador de calidad son las metricas internas de NLL de los engramas, que miden perplejidad, no utilidad.
- Las cifras de "3x tok/s" y de la prueba a 200.000 tokens provienen de recibos generados por el propio autor, con el bloque de roofline truncado en el model card; son afirmaciones no auditadas de forma independiente.
- Requiere `trust_remote_code=True` tanto en `transformers` como en vLLM, lo que implica ejecutar codigo del repositorio: revisar los scripts y el manifiesto SHA-256 antes de desplegar.
- Los parches de motor y kernels (`engine_patches/`, `htern/`) son componentes propietarios no integrados en los frameworks oficiales; su mantenimiento y compatibilidad futura no estan garantizados.
- Repositorio de nueva creacion con 0 descargas y 0 likes: sin comunidad ni verificacion por terceros.
- El prompt de ejemplo de la model card es en ingles; conviene comprobar la calidad en castellano antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-LFM25-350M-Complete
- No se han encontrado papers, blogs, repositorios adicionales ni demos asociados en la busqueda web.
