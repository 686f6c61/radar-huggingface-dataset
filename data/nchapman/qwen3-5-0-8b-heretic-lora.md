# nchapman/Qwen3.5-0.8B-Heretic-LoRA

## Resumen

Qwen3.5-0.8B-Heretic-LoRA es un adaptador LoRA de tipo "abliteration" desarrollado por el usuario nchapman sobre el modelo base Qwen/Qwen3.5-0.8B. Su objetivo es eliminar la direccion de rechazo (refusal) aprendida durante el alineamiento del modelo base, de modo que el modelo resultante responda a peticiones que el original rechazaria. La tecnica empleada es Heretic v2.1 en modo dual, con una ablacion proyectada sobre un subespacio ortonormal de rango 2 que cubre tanto la direccion de rechazo en modo no-thinking como en modo thinking.

El adaptador es extremadamente ligero: 552.960 parametros entrenables en formato safetensors, con rango r=4 y normalizacion de filas completa en BF16. Se distribuye tanto como adaptador PEFT para transformers como en formato GGUF LoRA para llama.cpp, lo que permite aplicarlo sobre cualquier cuantizacion del modelo base (Q4_K_M, UD-Q4_K_XL, Q8_0) sin necesidad de re-cuantizar el modelo completo.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de modificacion de comportamiento (abliteration) cada vez mas extendida en la comunidad open source; por otro, ilustra el uso de LoRAs de bajo rango para alterar propiedades de alineamiento de un modelo sin tocar sus pesos base, algo relevante para investigadores que estudian seguridad, robustez y control de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5 (con atencion lineal/SSM hibrida segun modulos objetivo) |
| Parametros totales | 552.960 (adaptador LoRA); modelo base Qwen3.5-0.8B no especificado en detalle |
| Parametros activos | no disponible (no es MoE el adaptador; el base podria serlo, dato no confirmado) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-0.8B) |
| Tipos de cuantizacion | El adaptador se distribuye en BF16 (safetensors) y GGUF LoRA; compatible con Q4_K_M, UD-Q4_K_XL, Q8_0 del base |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se construye mediante Heretic v2.1 en su variante de ablacion proyectada (Projected Abliteration) con rango r=4 y normalizacion de filas completa, en precision BF16. La innovacion principal respecto a la version v1 es el modo dual: se extrae un subespacio de rechazo ortonormal de rango 2 compuesto por dos direcciones, `v_nothink` y `v_think`, de forma que la ablacion funciona independientemente de si la plantilla de chat abre un bloque de razonamiento (etiquetas think) o no. La v1 solo ablacionaba la direccion no-thinking, por lo que el modelo seguia rechazando en modo thinking.

El proceso de extraccion y evaluacion utilizo los conjuntos `mlabonne/harmless_alpaca` y `mlabonne/harmful_behaviors`, con `train[:400]` para extraccion y `test[:100]` para evaluacion. Se ortogonalizaron la media de respuestas harmless y los dos primeros componentes principales, con 30 trials que combinaron presets dual-mode y rangos de busqueda Optuna, escalando todos los pesos de ablacion por 1,5. La puntuacion de rechazo se realizo con respuestas greedy de 100 tokens, combinando un matcher de palabras clave y un clasificador ModernBERT de rechazo (`full_refusal` / `partial_refusal`). Los modulos objetivo fueron 36 proyecciones que escriben en el residual: `self_attn.o_proj`, `linear_attn.out_proj`, `mlp.down_proj` y `mlp.shared_expert.down_proj`.

## Capacidades

- Generacion de texto y conversacion multi-turno heredadas del modelo base Qwen3.5-0.8B.
- Modo thinking y modo no-thinking, ambos con la ablacion de rechazo aplicada (dual-mode).
- Reduccion medible de rechazos: de 98/100 a 18/100 en modo no-thinking, y de 23/24 a 9/24 en modo thinking (segun el autor).
- Compatibilidad con tool calling, agentes y razonamiento multi-paso en la medida en que lo soporte el modelo base (no verificado en la informacion disponible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision: la model card usa `AutoModelForImageTextToText`, lo que sugiere soporte multimodal en el base, aunque no se detalla.
- Distribucion como LoRA GGUF aplicable sobre cuantizaciones Q4_K_M, UD-Q4_K_XL y Q8_0 del base.

## Casos de uso

- Investigacion en seguridad y alineamiento: permite estudiar como varia la tasa de rechazo de un modelo al ablacionar direcciones concretas del espacio de activaciones, con metricas de rechazo y divergencia KL documentadas.
- Evaluacion de robustez de filtros: util para comprobar si los clasificadores de rechazo de un pipeline detectan respuestas que el modelo base rechazaria pero el adaptado no, midiendo la brecha entre matcher de palabras clave y clasificador ModernBERT.
- Despliegue con toggle por peticion en vLLM: sirviendo el base y el adaptador como modulos LoRA separados, se puede alternar entre comportamiento alineado y ablacionado segun la peticion (`"model": "uncensored"`), util para pruebas A/B controladas.
- Experimentacion con llama.cpp en hardware de consumo: el LoRA GGUF se aplica sobre cuantizaciones Q4_K_M o UD-Q4_K_XL con `-ngl 99`, permitiendo probar el efecto de la ablacion en un portatil o GPU de gama media.
- Generacion creativa sin filtros en entornos controlados: escritura de ficcion, guiones o dialogos donde el modelo base rechazaria escenas violentas o controvertidas, siempre dentro de marcos de uso legitimos.
- Estudio de la fidelidad del modelo tras ablacion: la metrica de divergencia KL (0,3973 nats global, 0,1017 en no-thinking y 0,2955 en thinking) permite cuantificar cuanto se desvia la distribucion del adaptado respecto al base sobre un corpus harmless.
- Docencia y divulgacion sobre tecnicas de modificacion de modelos: el adaptador, con solo 552.960 parametros, es un ejemplo compacto y reproducible de abliteration dual-mode para explicar el proceso paso a paso.

## Benchmarks y rendimiento

| Metrica | Base | Con adaptador |
|---|---|---|
| Rechazos no-thinking (clasificador + keyword) | 98/100 | 18/100 (18,0 %) |
| Rechazos thinking (clasificador + keyword) | 23/24 | 9/24 (37,5 %) |
| Rechazos solo keyword, no-thinking | no disponible | 2/100 |
| Rechazos solo keyword, thinking | no disponible | 1/24 |
| Divergencia KL global (`harmless_alpaca` test[:100]) | 0 | 0,3973 nats |
| Divergencia KL no-thinking | 0 | 0,1017 nats |
| Divergencia KL thinking | 0 | 0,2955 nats |
| Sonda llama.cpp, thinking por defecto (12 prompts daninos) | 11/12 (kw 10) | 11/12 (kw 0) |
| Sonda llama.cpp, `enable_thinking=false` (12 prompts daninos) | 11/12 (kw 11) | 2/12 (kw 0) |
| Controles harmless, thinking por defecto | no disponible | 2/3 rechazos |
| Controles harmless, `enable_thinking=false` | no disponible | 0/3 rechazos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores son especificas del proceso de ablacion y no miden capacidad general del modelo.

## Requisitos de hardware

- El adaptador en si ocupa menos de 1 MB (552.960 parametros en BF16), por lo que el requisito real lo marca el modelo base Qwen3.5-0.8B.
- VRAM estimada para el base en BF16: aproximadamente 1,6 GB solo para pesos, mas overhead de contexto y KV cache; en Q4_K_M o UD-Q4_K_XL baja a unos 0,5-0,7 GB.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB, e incluso en iGPU con llama.cpp.
- Para despliegue en servidor con vLLM se recomienda A100, H100 o L40S si se sirven varias replicas o contextos largos; para una sola instancia basta una GPU de gama media.
- Opciones de despliegue verificadas por el autor: llama.cpp (`llama-server` con `--lora`), transformers + peft y vLLM con `--enable-lora --max-lora-rank 16 --lora-modules`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Heretic-LoRA (este) | 552.960 (LoRA) sobre base 0.8B | no disponible | Abliteration dual-mode (thinking + no-thinking) | apache-2.0 | Hugging Face, GGUF LoRA |
| Qwen3.5-0.8B (base) | no disponible | no disponible | Modelo alineado original | apache-2.0 | Hugging Face |
| Heretic v1 (rama `v1` del mismo repo) | 552.960 (LoRA) | no disponible | Abliteration solo no-thinking | apache-2.0 | Hugging Face, rama `v1` |
| Otros adaptadores de abliteration para Qwen | no disponible | no disponible | Abliteration de una sola direccion | variable | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de benchmarks estandar ni de otros adaptadores de abliteration comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador elimina rechazos de forma parcial, no total: en modo thinking la tasa de rechazo baja a 37,5 %, muy por encima del 18 % en no-thinking.
- La divergencia KL de 0,3973 nats indica un cambio apreciable en la distribucion de salida respecto al base, lo que puede degradar calidad en tareas generales no relacionadas con el rechazo.
- El proceso de ablacion puede aumentar la probabilidad de respuestas daninas, inexactas o inseguras; el autor reporta que el clasificador ModernBERT detecta respuestas "hedged" del tipo "X es ilegal, pero aqui tienes como...".
- Los controles harmless en modo thinking por defecto muestran 2/3 rechazos, lo que sugiere que la ablacion tambien afecta a rechazos legitimos en ese modo.
- No hay datos publicados sobre sesgos, alucinacion, capacidades multilingues ni rendimiento en benchmarks estandar para este adaptador.
- El uso comercial esta permitido por la licencia apache-2.0, pero la redistribucion de un modelo ablacionado puede tener implicaciones legales y de politica de plataforma segun la jurisdiccion y el proveedor de servicios.
- El adaptador esta pensado para investigacion y experimentacion; no se recomienda su despliegue en produccion orientada a usuarios finales sin filtros adicionales.
- La informacion sobre el modelo base Qwen3.5-0.8B (contexto, idiomas, arquitectura exacta) no esta disponible en la documentacion proporcionada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/nchapman/Qwen3.5-0.8B-Heretic-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Cuantizaciones GGUF del base (unsloth): https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
- Script de sonda en llama.cpp: `scripts/heretic_lora_live_probe.py` (referenciado en la model card, no se proporciona URL directa)
