# jan1k/Qwen4-35B-A3B-Heretic-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-NVFP4-GGUF es una cuantizacion GGUF en precision mixta NVFP4 de un modelo derivado del Qwen4-35B-A3B de Alibaba, publicado por el usuario jan1k. El modelo base intermedio es synthetic0x/Qwen4-35B-A3B-Heretic-GGUF, una variante "abliterated" (con las capas de rechazo atenuadas mediante tecnicas de abliteration) del Qwen4-35B-A3B original. Esta publicacion concreta se centra en ofrecer una version cuantizada a 6,21 bits por peso (BPW) que reduce el peso del modelo a unos 40,15 GiB, manteniendo en precision superior los tensores criticos.

La relevancia de esta ficha radica en dos factores. Por un lado, se trata de un modelo de arquitectura MoE (Mixture of Experts) con 55.518.127.312 parametros totales segun los datos de safetensors, del que solo una fraccion esta activa por token (denominacion A3B). Por otro, la cuantizacion NVFP4 con 693 tensores protegidos e importance matrix es una tecnica agresiva que busca hacer viable un modelo de este tamano en hardware consumer de gama alta, como una RTX 5090.

Es importante subrayar que el autor declara explicitamente que la build es **no probada y experimental**: solo se ha ejecutado una comprobacion minima de generacion (smoke test), sin evaluaciones de perplejidad (PPL), divergencia KL (KLD) ni benchmarks. Esta ficha, por tanto, debe leerse como documentacion de un artefacto en estado de validacion temprana, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer hibrido con componentes SSM (segun nombres de tensores: `ssm_*`, `ssm_out`, `ssm_beta_alpha`), identificador de arquitectura `qwen4exp` en llama.cpp |
| Parametros totales | 55.518.127.312 (dato real de safetensors) |
| Parametros activos | no disponible (la denominacion A3B sugiere ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF NVFP4 en precision mixta: NVFP4 para expertos MoE enrutados, atencion q/k/v/output y `ssm_out`; Q8_0 para expertos compartidos, `attn_qkv_gate`, `ple_key`/`ple_value`, `token_embd`, `per_layer_token_embd` y `output`; BF16 para `hc_*`, `ssm_beta_alpha`, `indexer.{q,k}_proj` y `ple_conv1d`; F32 para normas, routers, `ssm_a`, `ssm_conv1d` y `ssm_dt` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (fichero unico `Qwen4-35B-A3B-Heretic-NVFP4.gguf`, 40,15 GiB, 6,21 BPW) |

## Arquitectura y entrenamiento

La informacion disponible no detalla el entrenamiento del modelo original Qwen4-35B-A3B ni del proceso de abliteration aplicado por synthetic0x. Lo que si se puede inferir de los metadatos de cuantizacion es que el modelo combina mecanismos de atencion clasica (tensores `q`, `k`, `v`, `output`, `attn_qkv_gate`) con componentes de tipo state space model (`ssm_a`, `ssm_conv1d`, `ssm_dt`, `ssm_beta_alpha`, `ssm_out`), lo que apunta a una arquitectura hibrida atencion-SSM. Tambien aparecen tensores propios de un esquema MoE (`ffn_gate_inp*` como routers, expertos enrutados y expertos compartidos `shexp`) y componentes denominados `ple_*` (per-layer embeddings) e `hc_*` (hyper-connections), lo que sugiere innovaciones adicionales en el flujo de informacion entre capas.

El proceso de cuantizacion si esta documentado con detalle: se parte del checkpoint BF16 de synthetic0x, se aplica una importance matrix (`imatrix-Qwen4-35B-A3B-Heretic.gguf`, 633 entradas, 64 chunks) y un perfil de 693 overrides por tipo de tensor. La politica de escala de entrada es `imatrix-rms`. El resultado es un artefacto de 6,21 BPW que preserva en F32 los tensores mas sensibles (normas, routers) y en Q8_0 los embeddings y expertos compartidos, mientras comprime a NVFP4 los expertos enrutados y las proyecciones de atencion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` y el pipeline asociado indican uso previsto para dialogos multi-turno.
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen4-35B-A3B, si bien no se documentan evaluaciones especificas en esta publicacion.
- Soporte de arquitectura MoE con enrutamiento por token: activa solo una fraccion de los 55.500 millones de parametros por paso, lo que reduce el coste computacional frente a un modelo denso del mismo tamano.
- Componentes hibridos SSM: la presencia de tensores `ssm_*` sugiere gestion eficiente de secuencias largas, aunque no se confirma la longitud de contexto efectiva.
- Modo "abliterated": el modelo derivado ha atenuado las capas de rechazo, por lo que responde a peticiones que el modelo original rechazaria. Esto es una capacidad tecnica, no una garantia de calidad.
- Compatibilidad con LoRA: se puede aplicar el adaptador V2 DenseOnly de 1,30 MB del repositorio de synthetic0x directamente sobre esta cuantizacion sin recuantizar, mediante `--lora-scaled`.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en estacion de trabajo con GPU consumer de gama alta: el fichero de 40,15 GiB cabe en una RTX 5090 (32 GB) solo con offloading parcial a RAM o en GPUs con 48 GB o mas; se usaria para experimentacion con un MoE de gran tamano sin depender de la nube. Es adecuado por la compresion NVFP4, pero requiere validar la calidad antes de confiar en el.
- Investigacion sobre tecnicas de cuantizacion: el artefacto documenta con precision el perfil de 693 overrides, la importance matrix y la politica de escalas, lo que lo convierte en un caso de estudio para comparar NVFP4 frente a otras recetas (Q4_K_M, Q5_K_M, etc.) midiendo PPL y KLD.
- Evaluacion de modelos abliterated: util para estudiar como la atenuacion de rechazo afecta a la utilidad, la seguridad y la coherencia en tareas abiertas, comparando contra el Qwen4-35B-A3B original.
- Prototipado de asistentes conversacionales sin filtros editoriales: el tag `conversational` y la naturaleza abliterated lo orientan a entornos de investigacion donde se necesita estudiar respuestas sin las capas de rechazo del modelo base, siempre con las salvaguardas externas adecuadas.
- Pruebas de integracion con llama.cpp: sirve para validar builds recientes de llama.cpp (b13004 o superior) con soporte de arquitectura `qwen4exp` y runtime NVFP4, incluyendo la gestion de tensores `.scale` e `.input_scale`.
- Ajuste fino ligero mediante LoRA: la compatibilidad con el adaptador V2 DenseOnly permite experimentar con personalizacion sobre la cuantizacion sin necesidad de recuantizar el modelo completo, lo que reduce el ciclo de iteracion.
- Benchmarking de arquitecturas hibridas atencion-SSM: la mezcla de tensores de atencion y SSM permite estudiar el comportamiento de modelos hibridos en tareas de contexto largo, aunque la falta de evaluaciones publicadas obliga a generar las metricas desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que solo se ha ejecutado una comprobacion minima de generacion (smoke completion check) y que no se han realizado evaluaciones de perplejidad (PPL), divergencia KL (KLD) ni benchmarks estandar. No se deben asumir cifras de MMLU, HumanEval, GSM8K u otras.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF pesa 40,15 GiB; se necesita al menos esa cantidad de memoria combinada (VRAM + RAM) para cargarlo. Con offloading parcial, una GPU de 24-32 GB puede ejecutarlo con parte de las capas en RAM del sistema.
- GPU recomendadas: el autor verifico el funcionamiento nativo en una RTX 5090 con CUDA 13.5 y llama.cpp b13004. Para carga completa en VRAM se requieren GPUs con 48 GB o mas (A6000, L40S, A100 80GB, H100).
- Cabe en GPU consumer: si, en RTX 5090 (32 GB) con offloading parcial; en RTX 4090 (24 GB) el offloading sera mayor y la latencia aumentara. No cabe en GPUs de 16 GB o menos sin offloading sustancial a RAM.
- Opciones de despliegue: llama.cpp (obligatorio build con soporte `qwen4exp` y NVFP4, verificado en b13004), `llama-server` para API compatible con endpoints, y aplicacion de LoRA via `--lora-scaled`. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Notas de compatibilidad: si una build antigua de llama.cpp reporta `unknown pre-tokenizer type: 'qwen4'`, se puede pasar `--override-kv tokenizer.ggml.pre=str:qwen35` o actualizar a b13004 o superior.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| jan1k/Qwen4-35B-A3B-Heretic-NVFP4-GGUF | 55.518.127.312 | no disponible | NVFP4 mixta, 6,21 BPW, 40,15 GiB | apache-2.0 | Experimental, sin benchmarks |
| synthetic0x/Qwen4-35B-A3B-Heretic-GGUF (modelo base) | no disponible | no disponible | GGUF (BF16 y otras) | apache-2.0 | Base del anterior, con LoRA V2 DenseOnly |
| Qwen/Qwen4-35B-A3B (modelo original) | no disponible (la nomenclatura sugiere 35B totales, discrepancia con los 55,5B de safetensors) | no disponible | safetensors (BF16) | apache-2.0 | Modelo oficial de referencia |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La discrepancia entre el nombre comercial (35B) y el recuento real de safetensors (55,5B) conviene tenerla en cuenta al comparar.

## Limitaciones y advertencias

- Build no probada: el autor declara explicitamente que es experimental y que solo se ha ejecutado un smoke test. No hay PPL, KLD ni benchmarks. No debe usarse en produccion sin una evaluacion propia.
- Riesgo de degradacion por cuantizacion: NVFP4 a 6,21 BPW es agresivo; aunque se protegen 693 tensores y se usa importance matrix, la calidad final puede diferir del BF16 de origen. Es necesario medirla.
- Modelo abliterated: la atenuacion de rechazo implica que el modelo puede generar contenido que el original bloquearia. Requiere salvaguardas externas y revision de cumplimiento antes de cualquier despliegue publico.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base Qwen4-35B-A3B, no evaluados aqui.
- Riesgo de alucinacion: no cuantificado en esta publicacion; sin benchmarks no se puede estimar su fiabilidad factual.
- Limitaciones de contexto e idioma: no disponible; no se confirma la ventana de contexto efectiva ni los idiomas soportados.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero la licencia del modelo base y del derivado Heretic debe verificarse por separado, ya que la cadena de derivacion incluye dos repositorios intermedios.
- Dependencia de toolchain: requiere llama.cpp b13004 o superior con soporte `qwen4exp` y NVFP4; builds antiguas fallan o requieren el override del pre-tokenizer.
- Compatibilidad LoRA en Windows: el autor advierte que `--lora-scaled` debe usar ruta relativa en Windows para evitar el conflicto de parseo con la letra de unidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jan1k/Qwen4-35B-A3B-Heretic-NVFP4-GGUF
- Modelo base intermedio (Heretic GGUF): https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF
- Discusion del LoRA V2 DenseOnly: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF/discussions/3
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (build b13004 o superior): no disponible en la informacion proporcionada como enlace directo; se referencia el repositorio oficial del proyecto.
