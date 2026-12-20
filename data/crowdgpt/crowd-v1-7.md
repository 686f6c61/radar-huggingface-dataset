# CrowdGPT/Crowd-v1.7

## Resumen

Crowd-v1.7 es una arquitectura tentativa de modelo de lenguaje de aproximadamente 1.011 millones de parametros (1.01B) desarrollada por CrowdGPT para preentrenamiento comunitario y descentralizado. Se trata de una vista previa de arquitectura (architecture preview) que, en el momento de la publicacion, no incluye pesos entrenados: el repositorio contiene unicamente el codigo de modelado (`modeling_crowd_v1_7.py`), la configuracion, el tokenizador BPE de 65k tokens y tests de invariantes automatizados.

La propuesta combina tres innovaciones tecnicas: un nucleo simetrico con pesos compartidos y doble bucle (20 capas fisicas que rinden como 28 capas efectivas), una hibridacion 3:1 entre Gated DeltaNet (recurrencia lineal) y atencion GQA completa, y una memoria lexica "Engram" de n-gramas activa de 350M de parametros inyectada tras la capa 2. El objetivo declarado es maximizar la profundidad efectiva y la capacidad de contexto por byte de ancho de banda de subida en un esquema de entrenamiento descentralizado tipo DiLoCo, compatible con hardware heterogeneo de consumidor (AMD ROCm y NVIDIA CUDA).

Su relevancia actual es experimental: sirve como referencia para investigadores interesados en arquitecturas hibridas SSM/atencion, pesos compartidos entre bucles y entrenamiento distribuido de bajo ancho de banda, pero no es un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con nucleo de pesos compartidos en bucle (looped transformer) + Gated DeltaNet 3:1 + memoria Engram de n-gramas |
| Parametros totales | 1.011.048.849 (~1.01B) |
| Parametros activos | No es MoE. Nucleo fisico: 661.049.233 (~661.05M); tabla Engram: 349.999.616 (~350M) |
| Longitud de contexto | 4.096 tokens nativa de entrenamiento; 16.384 maximo por RoPE (`rope_theta=50000.0`) |
| Tipos de cuantizacion | No disponible (no se publican pesos ni recetas de cuantizacion) |
| Idiomas soportados | Ingles (en), aleman (de) y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible. El layout previsto es `model_bf16.safetensors` + `engram_bf16.safetensors` (offloadable a CPU), pero aun no hay checkpoints publicados |

Hiperparametros clave de `config.json`:

| Parametro | Valor |
|---|---|
| `hidden_size` (d_model) | 1536 |
| `intermediate_size` (SwiGLU d_ff) | 4352 |
| Cabezas de atencion / KV / head_dim | 16 / 4 / 96 |
| Capas entry / core / exit | 6 / 8 / 6 (20 fisicas) |
| Bucles (`num_loops` / `max_loops`) | 2 / 3 (28 capas efectivas) |
| `deltanet_full_every` / `deltanet_chunk_size` | 4 (hibrido 3:1) / 64 |
| `engram_buckets` / `engram_dim` / `engram_layer` | 683593 / 512 / 2 |
| `vocab_size` | 65536 (bos=65472, eos=65473, pad=65474) |

## Arquitectura y entrenamiento

La arquitectura se organiza en tres bloques simetricos. El bloque de entrada (6 bloques GQA completos) produce el valor residual `v0` para Value Residuals al estilo ResFormer, e inyecta la memoria Engram estrictamente despues de la capa 2. El nucleo central consta de 8 bloques fisicos ejecutados en 2 bucles con pesos compartidos, lo que da 16 capas efectivas; cada bucle aplica un FiLM AdaRMSNorm (`loop_film_attn`, `loop_film_mlp`), embeddings de bucle aprendidos (`loop_emb`) y mezcla residual (`loop_alpha`). El bloque de salida (6 bloques GQA) termina con RMSNorm y una cabeza LM atada a los embeddings, mas una cabeza de prediccion multi-token `t+2` solo para entrenamiento que se desactiva en `eval()`. Toda la recursion es estrictamente causal, con profundidad fija y sin enrutamiento no causal.

Dentro del nucleo, 6 de los 8 bloques usan Gated DeltaNet en paralelo por chunks (estado recurrente O(1) por cabeza, recurrencia interna en float32 para estabilidad en FP16/BF16) y cada cuarto bloque usa GQA completo con QK-Norm y RoPE. La implementacion despacha a kernels Triton de `fla-core` en GPUs CUDA/ROCm compatibles y recurre a un solver triangular WY en PyTorch puro como fallback en CPU, MPS, Windows o Triton incompatible. La memoria Engram es una tabla hash determinista de 2-gramas y 3-gramas de 683.593 x 512 entradas, inyectada via RMSNorm, proyeccion lineal a 1536 y compuerta tanh, inicializada con identidad exacta en el paso 0 y con `weight_decay = 0.0`. El tokenizador es un BPE byte-level de 65.536 tokens nativo en `uint16`.

No hay datos de entrenamiento publicados: el modelo no ha sido entrenado todavia. El plan declarado es un preentrenamiento comunitario descentralizado tipo DiLoCo sobre hardware de consumidor heterogeneo, con el layout de checkpoints dividido en nucleo y Engram offloadable a CPU para contribuyentes con poca VRAM. Los hiperparametros, ratios de capas y tamanos de Engram son tentativos y pueden cambiar antes del lanzamiento del entrenamiento.

## Capacidades

- Generacion de texto autoregresiva causal (una vez disponibles los pesos entrenados).
- Razonamiento y conversacion multi-turno, segun el tag `conversational` del repositorio.
- Generacion de codigo, con soporte de tokenizador optimizado para codigo (tag `code`).
- Capacidad multilingue limitada: ingles y aleman.
- Contexto nativo de 4.096 tokens y extension hasta 16.384 via RoPE.
- Memoria lexica de n-gramas (Engram) para mejorar la fertilidad y el modelado de secuencias frecuentes.
- Prediccion multi-token (`t+2`) durante entrenamiento, desactivada en inferencia.
- Soporte de offload de la tabla Engram a CPU para reducir requisitos de VRAM.
- No se declara soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Investigacion en arquitecturas hibridas: el modelo sirve como banco de pruebas reproducible para comparar Gated DeltaNet frente a atencion completa en un mismo nucleo con pesos compartidos, usando los tests de invariantes incluidos.
- Experimentos de pesos compartidos en bucle: permite estudiar el efecto de `loop_film_attn`, `loop_emb` y `loop_alpha` sobre la profundidad efectiva (20 capas fisicas frente a 28 efectivas) sin necesidad de un checkpoint entrenado.
- Entrenamiento descentralizado tipo DiLoCo: el layout dividido `model_bf16.safetensors` + `engram_bf16.safetensors` con offload a CPU esta disenado para contribuyentes con GPUs de consumidor y ancho de banda de subida limitado.
- Integracion cliente/servidor: la model card indica que se puede instanciar desde configuracion (`AutoModelForCausalLM.from_config(cfg, trust_remote_code=True)`) para probar pipelines de servicio antes de que existan pesos.
- Evaluacion de tokenizadores BPE de 65k: el tokenizador `uint16`-nativo permite medir fertilidad en ingles, aleman y codigo frente a tokenizadores de 50k, sin sobrecoste de almacenamiento.
- Prototipado de memoria lexica Engram: util para investigar el impacto de tablas hash de 2/3-gramas de 350M de parametros inyectadas en capas tempranas y su interaccion con el gradiente.
- Pruebas de portabilidad de kernels: el despacho automatico entre Triton (`fla-core`) y el solver WY en PyTorch puro permite validar comportamiento en CUDA, ROCm, CPU y MPS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene pesos entrenados, por lo que no existen metricas de MMLU, HumanEval, GSM8K ni de ninguna otra tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa a partir del recuento de parametros, en BF16 el modelo completo (~1.01B) requeriria del orden de 2 GB de pesos mas overhead de activaciones y KV cache; con la tabla Engram (350M) descargada a CPU mediante `set_engram_cpu_offload(True)`, el nucleo (~661M) ocuparia aproximadamente 1,3 GB en BF16.
- GPU recomendadas: no especificadas por el autor. El diseno apunta a hardware de consumidor con AMD ROCm o NVIDIA CUDA; los kernels Triton de `fla-core` requieren GPU compatible con Triton.
- GPU de consumidor: por tamano, el modelo deberia caber en GPUs de consumidor con 4-8 GB de VRAM en BF16 o cuantizado, aunque no hay validacion publicada.
- Opciones de despliegue: la libreria declarada es `transformers` con `trust_remote_code=True`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; los pesos en formato GGUF no estan disponibles.
- Latencia y throughput: no disponibles. No hay pesos entrenados ni mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Estado |
|---|---|---|---|---|---|
| Crowd-v1.7 | ~1.01B (661M nucleo + 350M Engram) | 4.096 nativo / 16.384 max | Looped transformer + Gated DeltaNet 3:1 + Engram | Apache 2.0 | Vista previa sin pesos |
| Qwen2.5-1.5B | ~1.5B | 32.768 | Transformer denso GQA | Apache 2.0 | Publicado con pesos |
| Llama 3.2 1B | ~1.2B | 128.000 | Transformer denso GQA | Llama Community License | Publicado con pesos |
| Mamba-2 (referencia hibrida) | variable | variable | SSM puro | Apache 2.0 | Publicado con pesos |

No hay datos de rendimiento del modelo para comparar. La comparativa se limita a parametros, contexto y licencia; el resto de modelos citados son referencias de categoria, no alternativas equivalentes en disponibilidad, ya que Crowd-v1.7 no tiene checkpoints entrenados.

## Limitaciones y advertencias

- No hay pesos entrenados publicados: `AutoModelForCausalLM.from_pretrained("CrowdGPT/Crowd-v1.7")` fallara hasta que se suban checkpoints. Solo es instanciable desde configuracion.
- Los hiperparametros, ratios de capas, tamano de Engram y valores por defecto de optimizador y codec son tentativos y pueden cambiar antes del entrenamiento.
- El contexto nativo de entrenamiento es de 4.096 tokens; el maximo de 16.384 depende de RoPE y no esta validado empiricamente.
- Cobertura de idiomas limitada a ingles, aleman y codigo; no se declara soporte de castellano.
- No se declara soporte de tool calling, agentes, vision ni audio.
- La recurrencia de Gated DeltaNet requiere float32 interno, lo que puede afectar al rendimiento en inferencia de baja precision.
- El uso de `trust_remote_code=True` implica ejecutar codigo personalizado del autor; conviene auditar `modeling_crowd_v1_7.py` antes de desplegarlo.
- No se han publicado evaluaciones de sesgos, alucinacion ni seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no es funcional para produccion al carecer de pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CrowdGPT/Crowd-v1.7
- Repositorio del constructor de dataset y tokenizador: https://github.com/drluc1/CrowdGPT-Dataset-Builder
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.
