# Angshul/TensorPEFT

## Resumen
TensorPEFT es una librería de ajuste fino eficiente en parámetros (PEFT) desarrollada por el usuario Angshul (repositorio `Angshul/TensorPEFT` en Hugging Face). No es un modelo de lenguaje preentrenado, sino un método y un paquete de adaptadores alternativo a LoRA para modelos de Hugging Face, orientado a presupuestos de parámetros entrenables extremadamente pequeños.

Su idea central es apilar todas las matrices de pesos de igual forma de una red en un único tensor (por ejemplo, `capas x {q,k,v,o} x d_in x d_out`) y aprender unos pocos átomos CP de rango uno de ese tensor. Cada átomo acopla todas las capas y proyecciones consumiendo solo `L + P + d_in + d_out + 1` parámetros. Los átomos se inicializan con componentes CP de rango uno del tensor de gradiente negativo, calculadas mediante una sonda de gradiente antes del entrenamiento.

Es relevante porque, con presupuestos de entre 1,5k y 9k parámetros y alrededor de 55k, supera a LoRA, QLoRA, VeRA, (IA)³, prompt tuning, LayerNorm tuning y BitFit en el escenario evaluado (GPT-2 124M ajustado en noticias en bengalí), y porque el adaptador puede fusionarse en el modelo base sin sobrecoste de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; es una librería de adaptadores PEFT basada en descomposición tensorial CP de rango uno para modelos transformer (probado sobre GPT-2) |
| Parametros totales | No disponible (depende del modelo base; para GPT-2 small, 37.036 parámetros entrenables con `atoms_per_group=4`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base al que se aplica) |
| Tipos de cuantizacion | No disponible (el paquete no documenta soporte de cuantización; los pesos se guardan en safetensors) |
| Idiomas soportados | No disponibles (el estudio usa GPT-2 en inglés ajustado con noticias en bengalí) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento
TensorPEFT no define un transformer propio: es un método de adaptación. Agrupa automáticamente por forma las matrices lineales seleccionadas (por defecto `all-linear`, excluyendo `lm_head` y embeddings) y aprende, para cada grupo, un pequeño número de átomos CP de rango uno. La actualización se expresa como `dW = sum_i a_i · u_i(layer) ⊗ u_i(role) ⊗ u_i(in) ⊗ u_i(out)`, de modo que cada átomo comparte dirección entre todas las capas y proyecciones del grupo.

La inicialización no es aleatoria: `init_atoms` ejecuta iteración de potencia de orden superior con deflación sobre el tensor de gradiente negativo obtenido con una sonda de gradiente de unas pocas batches (`init_batches=4`, `hopm_iters=30`). Los coeficientes arrancan en cero, por lo que el modelo es idéntico al base en el paso 0, y cada átomo parte de una dirección de descenso más pronunciado. A partir de ahí el entrenamiento es convencional (AdamW, lr ≈ 3e-3, warm-up corto, schedule constante, weight decay 0), con soporte para `Trainer` mediante `TensorPEFTTrainer`, que guarda únicamente el adaptador.

No hay datos de entrenamiento propios, RLHF ni DPO: el método se aplica sobre modelos ya entrenados. La innovación clave es el presupuesto de parámetros y la inicialización guiada por gradiente, no cambios en la arquitectura del modelo base. En la evaluación publicada, con GPT-2 124M ajustado sobre 3M de tokens de noticias en bengalí (300 pasos AdamW, batch 8 x 128 tokens), TensorPEFT obtiene mejor entropía cruzada de validación que los baselines en los presupuestos bajos, aunque con presupuestos mayores (≥ 115k) LoRA fue mejor.

## Capacidades
- Adaptación PEFT por sustitución directa de LoRA, con API compatible con modelos de `transformers`.
- Configuración mediante `TensorPEFTConfig` (`atoms_per_group`, `target_modules`, `exclude_modules`, `split_fused_qkv`, `init_batches`, `hopm_iters`, `alpha_scale`).
- División automática de proyecciones QKV fusionadas (por ejemplo `c_attn` en GPT-2).
- Inicialización de átomos mediante iteración de potencia de orden superior con deflación sobre el gradiente.
- Entrenamiento con cualquier optimizador y con `Trainer` de Hugging Face (`TensorPEFTTrainer` guarda solo el adaptador).
- Guardado y carga de adaptadores (`save_pretrained`, `from_pretrained`) y publicación en el Hub (`push_to_hub`).
- Fusión del adaptador en el modelo base (`merge_and_unload`), sin sobrecoste en inferencia.
- Conteo de parámetros entrenables con `print_trainable_parameters`.
- Soporte de dataloaders con diccionarios (`input_ids`, `attention_mask`, `labels`) o tensores de IDs; para LM causal, las etiquetas se toman de las entradas.
- No hay capacidades de visión, audio, tool calling ni agentes: es una librería de adaptadores, no un modelo generativo.

## Casos de uso
- Ajuste fino de modelos de lenguaje en presupuestos de hardware muy limitados: con 37.036 parámetros entrenables en GPT-2 small se puede adaptar el modelo sobre una única GPU de consumo, sin almacenar pesos completos.
- Adaptación de dominio en corpus pequeños: el método fue evaluado con 3M de tokens, un tamaño típico de corpus específico de dominio, y permite especializar el modelo en un registro concreto sin reentrenar el modelo base.
- Despliegue en entornos con poco almacenamiento: los adaptadores ocupan kilobytes o decenas de kilobytes, lo que facilita versionar y distribuir muchas variantes especializadas de un mismo modelo base.
- Integración en pipelines de experimentación con `Trainer`: un investigador puede comparar configuraciones de `atoms_per_group` y módulos objetivo sustituyendo prácticamente solo la línea de creación del modelo.
- Prototipado académico de métodos PEFT: la librería expone la inicialización por búsqueda de gradiente, útil para experimentos sobre inicialización de adaptadores y comparaciones con LoRA, VeRA, (IA)³, prompt tuning o BitFit.
- Producción sin penalización de latencia: tras `merge_and_unload`, el modelo resultante es un modelo estándar de Hugging Face, por lo que puede servirse con las mismas herramientas (vLLM, TGI, llama.cpp una vez convertido a GGUF) que el modelo base.
- Compartición de adaptadores por el Hub: el repo publica `adapter_config.json` y `adapter_model.safetensors`, lo que permite a un equipo publicar variantes ligeras sin redistribuir el modelo base.
- Ajuste fino en tareas con restricciones de memoria de almacenamiento: el checkpoint contiene únicamente el adaptador gracias a `TensorPEFTTrainer`.

## Benchmarks y rendimiento
Los únicos resultados publicados corresponden a GPT-2 124M (base en inglés) ajustado en noticias en bengalí (3M de tokens), 300 pasos AdamW, batch 8 x 128 tokens, midiendo entropía cruzada de validación en nats/token (menor es mejor; modelo base: 1,708). Los baselines usan las tasas de aprendizaje de sus respectivos papers.

Presupuestos bajos, tres semillas, mejor baseline por presupuesto:

| Presupuesto | TensorPEFT | Mejor baseline | Diferencia | Semillas ganadas | p (t pareada) |
|---|---:|---|---:|---:|---:|
| ~9k params | 1,3245 ± 0,004 | prompt tuning: 1,3684 ± 0,010 | -0,044 | 3/3 | 0,008 |
| ~37k | 1,2558 ± 0,010 | LayerNorm tuning (38,4k): 1,2504 ± 0,003 | +0,005 | 1/3 | 0,37 (empate) |
| ~55k | 1,2368 ± 0,017 | (IA)³: 1,2880 ± 0,003 | -0,051 | 3/3 | 0,026 |

Todos los baselines por presupuesto (semilla 0):

| Presupuesto | TensorPEFT | LoRA | QLoRA | VeRA | (IA)³ | prompt tuning | LayerNorm tuning | BitFit |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ~1,5k | 1,461 | - | - | - | - | 1,493 (768 params) | 1,600 | - |
| ~9k | 1,327 | 1,430 | - | - | 1,432 | 1,370 | 1,407 | - |
| ~37k | 1,255 | 1,318 | 1,335 | 1,393 (24,6k) | - | 1,327 | 1,253 | - |
| ~55k | 1,231 | - | - | - | 1,289 | - | - | - |
| ~83k | - | - | - | - | - | - | - | 1,326 |

Correspondencia de presupuestos con configuración: ~1,5k equivale a un átomo solo en el tensor de atención (`target_modules=["c_attn.q", "c_attn.k", "c_attn.v", "attn.c_proj"]`, `atoms_per_group=1`); ~9k a `atoms_per_group=1`; ~37k a 4; ~55k a 6. Un guion indica que el método no puede configurarse a ese presupuesto en GPT-2 o no se ejecutó. LoRA r=1 en q y v de las 3 últimas capas equivale a ~9k; su configuración mínima con todas las capas es r=1 en q, v (~37k). Con presupuestos de ≥ 115k, LoRA fue mejor en las pruebas del autor.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM de inferencia: no disponible como cifra propia; depende del modelo base. El adaptador añade un número de parámetros despreciable (37k en GPT-2 small), por lo que la VRAM equivale a la del modelo base.
- GPU recomendadas: no hay requisitos documentados más allá de `torch>=2.1`; el ejemplo de la model card usa GPT-2, que cabe en cualquier GPU de consumo.
- Consumer GPU: sí, el escenario de entrenamiento evaluado (GPT-2 124M, 300 pasos, batch 8 x 128) es viable en una GPU de consumo.
- Despliegue: al ser un adaptador fusionable con `merge_and_unload`, el modelo resultante es un modelo estándar de Hugging Face, servible con vLLM, TGI o llama.cpp tras conversión a GGUF; la librería en sí es de entrenamiento (`pip install tensorpeft`, dependencias `torch>=2.1`, `transformers>=4.40`, `safetensors`, `huggingface_hub`).
- Latencia y throughput: no disponible; el autor afirma que tras fusionar el adaptador no hay sobrecoste en inferencia respecto al modelo base.

## Comparativa con modelos similares

| Método | Parámetros a ~9k | Entropía cruzada (~9k) | Licencia | Disponibilidad |
|---|---|---:|---|---|
| TensorPEFT | 9.259 (1 átomo por grupo) | 1,327 | Apache-2.0 | Repo Hugging Face `Angshul/TensorPEFT` |
| LoRA | r=1 en q, v de las últimas 3 capas | 1,430 | Apache-2.0 (implementación HF PEFT) | Librería PEFT |
| (IA)³ | Configuración de ~9k | 1,432 | Apache-2.0 (implementación HF PEFT) | Librería PEFT |
| prompt tuning | 768 | 1,370 | Apache-2.0 (implementación HF PEFT) | Librería PEFT |
| LayerNorm tuning | 38,4k | 1,253 | Apache-2.0 (implementación HF PEFT) | Librería PEFT |
| QLoRA | Sin configuración a este presupuesto | no disponible | Apache-2.0 (implementación HF PEFT) | Librería PEFT |
| VeRA | 24,6k | 1,393 | Apache-2.0 (implementación HF PEFT) | Librería PEFT |
| BitFit | 83k | 1,326 | Apache-2.0 | Librería PEFT |

La ventaja de TensorPEFT se concentra en presupuestos de ~1,5k a ~9k parámetros y en ~55k; empata con LayerNorm tuning a ~37k y pierde frente a LoRA a partir de ~115k.

## Limitaciones y advertencias
- Evidencia muy limitada: los resultados publicados cubren un único modelo base (GPT-2 124M) y una única tarea (ajuste en noticias en bengalí con 3M de tokens); no hay garantía de que la ventaja se traslade a modelos grandes, arquitecturas MoE o tareas de instrucción.
- Con presupuestos de 115k parámetros o más, LoRA superó a TensorPEFT en las pruebas del autor.
- El repositorio de Hugging Face tiene 0 descargas, 0 likes y tamaño 0,0 GB; no contiene pesos de modelo, solo la librería.
- La instalación se indica inicialmente como `pip install tensorpeft` "una vez publicado; hasta entonces: pip install .", por lo que la distribución en PyPI puede no estar disponible o ser reciente.
- No hay información sobre sesgos, alucinación ni comportamiento multilingüe propio: cualquier riesgo de este tipo es heredado del modelo base.
- Restricciones de licencia: Apache-2.0 permite uso comercial del código y de los adaptadores, pero el uso del modelo base debe cumplir su licencia original (por ejemplo, el modelo GPT-2 original no es Apache-2.0).
- No hay documentación sobre cuantización del adaptador ni sobre integración con vLLM o TGI antes de hacer `merge_and_unload`.
- La configuración óptima depende de la forma de las matrices del modelo base: los grupos se forman automáticamente por forma, y el recuento exacto de parámetros debe comprobarse con `print_trainable_parameters`.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Angshul/TensorPEFT
- No se encontraron otros enlaces (paper, blog, demo o codebase) en la información disponible.
