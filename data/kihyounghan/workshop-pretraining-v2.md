# kihyounghan/workshop-pretraining-v2

## Resumen

workshop-pretraining-v2 es un checkpoint de un modelo de lenguaje decoder-only de 123,6 millones de parametros, entrenado desde cero por el usuario kihyounghan como material practico de un taller de preentrenamiento de LLM. No es un modelo destinado a uso real: se entrenó durante solo 100 pasos de optimizador, lo que equivale a unos 52,4 millones de tokens procesados, aproximadamente el 0,5 % del plan de 10 000 millones de tokens previsto en el cuaderno del taller. El autor lo describe explicitamente como "educational checkpoint, not a usable language model".

La relevancia del artefacto es pedagogica y de ingenieria: sirve para verificar de extremo a extremo el pipeline de preentrenamiento, guardado, exportacion a safetensors y publicacion en Hugging Face. La arquitectura es una variante moderna del tamano GPT-2 (12 capas, 768 de dimension oculta, 12 cabezas) con componentes actuales como RMSNorm, activacion ReLU², embeddings rotatorios (RoPE) y soft-capping del logit de salida.

Al no haber recibido entrenamiento suficiente, el modelo no produce lenguaje coherente: la perdida final de entrenamiento es 6,97 (frente a 10,8 de una eleccion uniforme aleatoria sobre el vocabulario), y su precision en LAMBADA es 0,0000. Cualquier evaluacion de capacidades debe interpretarse en ese contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (tamano GPT-2 con componentes modernos), codigo propio |
| Parametros totales | 123.587.328 (123,6 M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (el repo solo publica pesos en safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | ingles (entrenado exclusivamente con texto web en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 1,5 GB) |
| Capas / dimension oculta / cabezas | 12 / 768 / 12 (dimension de cabeza 64) |
| Vocabulario | 50.304 (BPE de GPT-2 con 50.257 tokens, rellenado a multiplo de 64) |
| Normalizacion | RMSNorm, pre-norm |
| Codificacion posicional | RoPE (theta = 10000) |
| Feed-forward | expansion 4x, activacion ReLU², sin sesgos |
| Cabeza de salida | atada al embedding de entrada, soft-capping tanh del logit (cap = 30) |
| Dropout | 0,1 (solo entrenamiento) |
| Tokenizer | codificacion GPT-2 de `tiktoken` (`<|endoftext|>` = 50256) |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only denso de 12 capas con 768 de dimension oculta y 12 cabezas de atencion. Incorpora decisiones de diseno propias de modelos posteriores a GPT-2: normalizacion RMSNorm en configuracion pre-norm, activacion ReLU² en el bloque feed-forward con expansion 4x y sin terminos de sesgo, embeddings rotatorios RoPE para la posicion y una cabeza de salida atada al embedding de entrada con soft-capping tanh del logit a 30. La implementacion es personalizada (`configuration_gpt2workshop.py` y `modeling_gpt2workshop.py`), no `GPT2LMHeadModel`, por lo que requiere `trust_remote_code=True`. El tokenizer es la codificacion BPE de GPT-2 via `tiktoken`, con el vocabulario rellenado de 50.257 a 50.304 entradas para que sea multiplo de 64.

El entrenamiento uso el subconjunto `sample-10BT` de HuggingFaceFW/fineweb-edu, en streaming y tokenizado en fragmentos `uint16`. Se ejecutaron 100 pasos de optimizador con AdamW (betas 0,9 y 0,95, weight decay 0,1 no aplicado a normas ni parametros 1-D, implementacion fused), un batch efectivo de 524.288 tokens por paso (micro-batch de 4 x 1024 tokens x 128 pasos de acumulacion de gradiente), learning rate pico de 6e-4 con calentamiento lineal de 10 pasos y decaimiento coseno hasta 6e-5, recorte de gradiente a 1,0 y autocast en bfloat16. Todo el entrenamiento se completo en aproximadamente 93 minutos en una unica NVIDIA GeForce RTX 3080 Laptop GPU de 8 GB, a unos 9.000 tokens/s, sin `torch.compile`. No se aplico RLHF, DPO ni ajuste fino posterior de ningun tipo.

## Capacidades

- Generacion de texto a nivel de token: el modelo ha aprendido la distribucion de palabras frecuentes en ingles, pero no gramatica ni semantica.
- No hay evidencia de razonamiento, matematicas, codigo ni capacidades de vision.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: nulas fuera del ingles; el entrenamiento fue solo con texto web en ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Uso practico como referencia: permite inspeccionar y reproducir el pipeline de preentrenamiento, exportacion y publicacion.

## Casos de uso

- Docencia de preentrenamiento de LLM: el checkpoint sirve como ejemplo reproducible de un ciclo completo de entrenamiento, guardado en safetensors y subida a Hugging Face, ejecutable en una GPU de portatil de 8 GB en menos de dos horas.
- Pruebas del pipeline de publicacion: permite validar scripts de carga con `trust_remote_code=True`, gestion de codigo personalizado en el repo y verificacion de integridad de pesos antes de escalar a un modelo mayor.
- Verificacion de la implementacion de arquitectura: util para comprobar que RMSNorm, RoPE, ReLU² y el soft-capping de logits se comportan como se espera comparando la perdida inicial con la de una distribucion uniforme (10,8).
- Benchmark de infraestructura: con 9.000 tokens/s medidos en una RTX 3080 Laptop, sirve como linea base de throughput para comparar configuraciones de hardware o de acumulacion de gradiente.
- Estudio de curvas de aprendizaje tempranas: las perdidas en los pasos 10 (8,58), 50 (7,28) y 100 (6,97) permiten analizar el comportamiento del optimizador y del learning rate en las primeras fases del entrenamiento.
- Material de auditoria de seguridad de codigo remoto: al requerir `trust_remote_code=True`, es un caso practico para ensenar a revisar o fijar un commit con `revision` antes de ejecutar codigo de un repositorio de terceros.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida de entrenamiento, paso 10 | 8,58 |
| Perdida de entrenamiento, paso 50 | 7,28 |
| Perdida de entrenamiento, paso 100 | 6,97 |
| Precision en LAMBADA (pasos 50 y 100) | 0,0000 |
| Perdida de referencia con eleccion uniforme aleatoria | ~10,8 |
| Throughput de entrenamiento | ~9.000 tokens/s en RTX 3080 Laptop (8 GB) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16 o float32: el modelo tiene 123,6 M de parametros, por lo que los pesos ocupan aproximadamente 0,25 GB en bf16 y 0,5 GB en fp32; con cache KV para 1024 tokens el consumo total se mantiene por debajo de 1-2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el propio autor entreno en una RTX 3080 Laptop de 8 GB. Tambien funciona en CPU para pruebas.
- Cabe holgadamente en GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: al ser una arquitectura personalizada con `trust_remote_code=True`, la via directa es `transformers` con `AutoModelForCausalLM`; no hay soporte confirmado en vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput de inferencia: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| workshop-pretraining-v2 | 123,6 M | 1024 | 100 pasos, ~52,4 M tokens | no disponible | Hugging Face, codigo propio |
| GPT-2 (124M) | 124 M | 1024 | Preentrenamiento completo en WebText | MIT (pesos publicos de OpenAI) | Hugging Face, amplio ecosistema |
| GPT-2 small destilado / variantes educativas | ~124 M | 1024 | Variable, normalmente miles de millones de tokens | variable | Hugging Face |

La comparacion relevante es con GPT-2 de 124 M: misma escala y misma ventana de contexto, pero GPT-2 se entreno con decenas de miles de millones de tokens y produce texto gramatical, mientras que este checkpoint, con solo 52,4 M tokens vistos, no alcanza ese nivel. No se dispone de datos de benchmarks comparativos publicados para este modelo.

## Limitaciones y advertencias

- Entrenado solo 100 pasos: las salidas son repetitivas, agramaticales y sin relacion con el prompt; no es apto para ninguna aplicacion real.
- Precision en LAMBADA de 0,0000 y perdida final de 6,97 indican que el modelo no ha aprendido a predecir el siguiente token de forma util.
- No evaluado en seguridad, factualidad ni sesgos; el corpus fineweb-edu puede contener sesgos y errores que el modelo reproduce.
- Solo ingles: no hay capacidades multilingues.
- Licencia no especificada: no hay autorizacion explicita para uso comercial; conviene tratar los pesos como no licenciados hasta contactar con el autor.
- Requiere `trust_remote_code=True`: ejecuta codigo Python alojado en el repositorio; hay que revisarlo o fijar un commit con `revision` antes de cargarlo.
- Ventana de contexto de solo 1024 tokens, insuficiente para tareas de contexto largo.
- Riesgo de alucinacion irrelevante en la practica porque el modelo no genera contenido factible; el riesgo real es usarlo por error como si fuera un modelo funcional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kihyounghan/workshop-pretraining-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Codigo de arquitectura en el repo: `configuration_gpt2workshop.py` y `modeling_gpt2workshop.py` (dentro del repositorio de Hugging Face)
- Paper, blog o demo adicionales: no disponible
