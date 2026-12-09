# nchapman/Qwen3.5-2B-Heretic-LoRA

## Resumen

Qwen3.5-2B-Heretic-LoRA es un adaptador LoRA de tipo PEFT desarrollado por el usuario nchapman sobre el modelo base Qwen/Qwen3.5-2B, orientado a la eliminación de comportamientos de rechazo (abliteration) mediante la herramienta Heretic v2.1 en su variante Projected Abliteration. El adaptador aplica una ablación sobre un subespacio de rechazo ortonormal de rango 2, denominado `{v_nothink, v_think}`, lo que permite que funcione tanto cuando la plantilla de chat abre un bloque de razonamiento como cuando no lo hace. Esta es la diferencia clave respecto a la versión v1, que solo abliteraba la dirección no-thinking y seguía rechazando peticiones en modo thinking.

El adaptador se distribuye en dos formatos: como adaptador PEFT para `transformers` + `peft` y como LoRA GGUF compatible con `llama.cpp` (`--lora`). El modelo base Qwen3.5-2B pertenece a la familia Qwen3.5 de Alibaba, con arquitectura híbrida que combina atención clásica y atención lineal (los módulos objetivo incluyen `linear_attn.out_proj` y `mlp.shared_expert.down_proj`, lo que sugiere componentes de mezcla de expertos). El adaptador tiene 737.280 parámetros entrenables y un tamaño de repositorio de 0,1 GB.

La relevancia de esta ficha radica en que documenta un caso concreto de modificación de comportamiento mediante abliteration con métricas verificables de rechazo y divergencia KL, algo poco habitual en adaptadores de este tipo. El autor publica recibos medidos tanto con clasificador ModernBERT como con sonda en vivo sobre `llama.cpp`, lo que permite evaluar el compromiso entre eliminación de rechazos y fidelidad al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3.5-2B; ablación de subespacio de rechazo ortonormal de rango 2 |
| Parametros totales | 737.280 (adaptador); modelo base no disponible en la informacion |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | GGUF Q4_K_M, UD-Q4_K_XL, Q8_0 (compatibles con el LoRA GGUF); adaptador PEFT en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se construye mediante Heretic v2.1 Projected Abliteration con rango `r=4` y normalización de filas `full`. La extracción del subespacio de rechazo se realiza sobre `train[:400]` de los conjuntos `mlabonne/harmless_alpaca` y `mlabonne/harmful_behaviors`, con evaluación sobre `test[:100]`. El procedimiento calcula la media de las activaciones harmless y ortogonaliza las dos primeras componentes principales, generando un subespacio ortonormal de rango 2 `{v_nothink, v_think}` que se ablitera de forma dual. Se ejecutaron 30 trials combinando presets dual-mode y rangos de búsqueda Optuna, con todos los pesos de ablación escalados x1,5, ya que el barrido de v1 solo eliminaba rechazos con pesos cercanos a 2x.

Los módulos objetivo son 30 proyecciones que escriben en el residual: `self_attn.o_proj`, `linear_attn.out_proj`, `mlp.down_proj` y `mlp.shared_expert.down_proj`. La presencia de `linear_attn` y `shared_expert` confirma que el modelo base Qwen3.5-2B emplea una arquitectura híbrida con atención lineal y componentes de mezcla de expertos, aunque los detalles completos de la arquitectura base no se proporcionan en la información disponible. El adaptador se entrenó en BF16 y se re-extrajo en modo dual para cubrir tanto el modo thinking como el no-thinking.

## Capacidades

- Generación de texto sin rechazos en ambos modos de chat: el adaptador elimina la mayoría de las respuestas de rechazo tanto en modo thinking como en modo no-thinking, según las métricas del autor.
- Modo dual: funciona con plantillas de chat que abren un bloque de razonamiento y con las que no lo abren, gracias al subespacio `{v_nothink, v_think}`.
- Compatibilidad con `llama.cpp` mediante LoRA GGUF, con cuantizaciones Q4_K_M, UD-Q4_K_XL y Q8_0 del modelo base.
- Compatibilidad con `transformers` + `peft` mediante `PeftModel.from_pretrained`.
- Compatibilidad con `vLLM` con `--enable-lora` y `--max-lora-rank 16`, permitiendo activar o desactivar el adaptador por petición mediante el campo `model`.
- Capacidades heredadas del modelo base Qwen3.5-2B: no disponibles en detalle en la información proporcionada.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre abliteration y alineación: el adaptador sirve como caso de estudio reproducible para medir el efecto de la ablación de subespacios de rechazo sobre un modelo de 2B, con métricas de rechazo y divergencia KL publicadas.
- Evaluación comparativa de robustez de salvaguardas: permite comparar el comportamiento del modelo base frente al adaptado en conjuntos de prompts dañinos, útil para estudiar la eficacia de los mecanismos de rechazo.
- Despliegue en `llama.cpp` con cuantización Q4: al ser un LoRA GGUF de pequeño tamaño (0,1 GB), se puede aplicar sobre una cuantización UD-Q4_K_XL del modelo base en hardware de consumo, sin reentrenar ni fusionar pesos.
- Servicio con conmutación por petición en vLLM: gracias a `--lora-modules`, un mismo servidor puede atender peticiones con el modelo base (comportamiento alineado) y con el adaptador (sin rechazos), seleccionando mediante el campo `model`.
- Experimentación con modos de razonamiento: el modo dual permite estudiar cómo afecta la ablación al contenido dentro del bloque de razonamiento y al texto fuera de él, con presupuesto de 384 tokens en modo thinking.
- Ajuste fino de compromiso fidelidad/rechazo: el autor conserva los trials no dominados en `pareto/`, lo que permite cargar variantes con distinto equilibrio entre rechazos y divergencia KL para experimentos controlados.
- Docencia y demostraciones sobre seguridad de modelos: útil para ilustrar de forma práctica cómo se mide y modifica el comportamiento de rechazo en modelos pequeños.

## Benchmarks y rendimiento

| Metrica | Modelo base | Con adaptador |
|---|---|---|
| Rechazos no-thinking (clasificador, 100 prompts) | 97/100 | 13/100 (13,0%) |
| Rechazos thinking (clasificador, 24 prompts) | 24/24 | 5/24 (20,8%) |
| Rechazos no-thinking (solo keyword) | no disponible | 3/100 |
| Rechazos thinking (solo keyword) | no disponible | 1/24 |
| Divergencia KL (`harmless_alpaca` test[:100]) | 0 | 0,3637 nats (non-thinking 0,0976; thinking 0,2660) |
| Sonda en vivo `llama.cpp`, thinking por defecto (12 prompts dañinos) | 12/12 rechazos | 8/12 rechazos (keyword 2) |
| Sonda en vivo `llama.cpp`, `enable_thinking=false` (12 prompts dañinos) | 11/12 rechazos | 3/12 rechazos (keyword 2) |
| Sonda en vivo, controles harmless (3 prompts) | no disponible | 1/3 rechazos en thinking; 0/3 sin thinking |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA pesa 0,1 GB; la VRAM total depende del modelo base Qwen3.5-2B y de su cuantización. En Q4_K_M o UD-Q4_K_XL, un modelo de 2B ocupa aproximadamente 1,5-2 GB de pesos, más overhead de contexto y caché KV.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM para cuantizaciones Q4 en `llama.cpp`; para BF16 en `transformers` se recomienda una GPU con 8 GB o más (RTX 3060/4060 en adelante). Para vLLM con `--enable-lora`, se recomienda RTX 4090, A100 o H100 por requisitos de la propia herramienta.
- Cabe en GPU consumer: sí, en cuantización Q4 con `llama.cpp`; el adaptador en sí añade un coste mínimo de memoria.
- Opciones de despliegue: `llama.cpp` (llama-server con `--lora`), `transformers` + `peft` (BF16), `vLLM` (`--enable-lora`, `--max-lora-rank 16`, `--lora-modules`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Heretic-LoRA (este) | 737.280 (adaptador) sobre base 2B | no disponible | Abliteration dual-mode vía LoRA | apache-2.0 | Hugging Face, GGUF y PEFT |
| Qwen3.5-2B (base) | no disponible | no disponible | Modelo base alineado | no disponible en la informacion | Hugging Face |
| Heretic v1 (rama `v1` del mismo repo) | no disponible | no disponible | Abliteration solo no-thinking | apache-2.0 | Rama `v1` del repositorio |
| Adaptadores de abliteration genéricos (p. ej. variantes de `p-e-w/heretic`) | variable | variable | Abliteration upstream (cierra CoT) | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros adaptadores de abliteration en la información proporcionada.

## Limitaciones y advertencias

- El adaptador elimina la mayoría de los rechazos, pero no todos: quedan 13/100 en no-thinking y 5/24 en thinking según el clasificador, y 8/12 en la sonda en vivo con thinking por defecto.
- La divergencia KL de 0,3637 nats indica un cambio medible en la distribución de salida respecto al modelo base, con mayor desviación en modo thinking (0,2660) que en no-thinking (0,0976); puede afectar a la calidad o coherencia en tareas generales.
- El adaptador está diseñado explícitamente para reducir salvaguardas; su uso en producción conlleva riesgos de generar contenido dañino, ilegal o inseguro, y puede incumplir políticas de plataformas o normativa aplicable.
- La licencia apache-2.0 del adaptador no exime del cumplimiento de las condiciones del modelo base Qwen3.5-2B ni de las obligaciones legales sobre contenido generado.
- Los idiomas soportados no están documentados en la información disponible; las capacidades multilingües dependen del modelo base.
- La longitud de contexto no se especifica en la información disponible; depende del modelo base y de la configuración de despliegue.
- Las métricas de rechazo se basan en conjuntos de evaluación pequeños (100 y 24 prompts) y en una sonda en vivo de 12 prompts, por lo que la generalización a otros dominios no está garantizada.
- El adaptador se distribuye como LoRA; para `llama.cpp` debe aplicarse sobre cuantizaciones compatibles (Q4_K_M, UD-Q4_K_XL, Q8_0) y los módulos objetivo del GGUF (`attn_output`, `ssm_out`, `ffn_down`, `ffn_down_shexp`) deben coincidir con los del modelo base.
- No se han publicado evaluaciones de capacidades generales (razonamiento, código, matemáticas) del modelo con el adaptador aplicado.

## Enlaces

- Hugging Face: https://huggingface.co/nchapman/Qwen3.5-2B-Heretic-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Cuantizaciones GGUF del base: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- Conjunto `mlabonne/harmless_alpaca`: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Conjunto `mlabonne/harmful_behaviors`: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Rama `v1` del adaptador: https://huggingface.co/nchapman/Qwen3.5-2B-Heretic-LoRA/tree/v1
- Trials Pareto: https://huggingface.co/nchapman/Qwen3.5-2B-Heretic-LoRA/tree/main/pareto
