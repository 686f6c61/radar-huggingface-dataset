# bngomez/adaption_agentic_conscious_reasoning

## Resumen

adaption_agentic_conscious_reasoning es un adaptador LoRA (PEFT) para el modelo base mistralai/Mixtral-8x7B-Instruct-v0.1, publicado por el usuario bngomez. No se trata de un modelo completo, sino de un conjunto de pesos de bajo rango que se aplican sobre el Mixtral original para especializarlo en tareas de razonamiento agentico y "conscious reasoning" (razonamiento explicito y estructurado). El entrenamiento se realizo con Adaption AutoScientist mediante SFT (supervised fine-tuning) sobre un dataset propio de 42.782 filas con predominio de contenido tecnologico (51%), cientifico (17%) y de codigo (14%).

El interes practico del adaptador radica en que permite obtener un Mixtral-8x7B-Instruct afinado para dominios tecnicos sin necesidad de reentrenar el modelo completo: basta con cargar el adaptador mediante PEFT y fusionarlo con el base. El autor reporta una tasa de victoria del 77% frente al modelo base en el dominio de tecnologia sobre un test set held-out in-distribution.

La relevancia es limitada por su naturaleza experimental: 35 descargas, cero likes, licencia "other" y un unico dominio evaluado. Es un artefacto de investigacion mas que un modelo listo para produccion, pero resulta util como ejemplo de pipeline de adaptacion LoRA con AutoScientist y como punto de partida para quien quiera replicar el flujo sobre Mixtral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE (Mixtral-8x7B-Instruct-v0.1) |
| Parametros totales | 46,7B (modelo base); el adaptador LoRA anade un numero reducido de parametros entrenables (r=8 sobre q_proj y v_proj) |
| Parametros activos | 12,9B (por token, heredado de Mixtral-8x7B) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Mixtral soporta 32.768 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion GGUF/AWQ/GPTQ, pero no se documenta para el adaptador) |
| Idiomas soportados | en (ingles) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Mixtral-8x7B-Instruct-v0.1, un transformer decoder-only con arquitectura Mixture-of-Experts (8 expertos, 2 activos por token, 46,7B parametros totales y 12,9B activos). El entrenamiento consistio en un SFT con LoRA de rango 8 y alpha 8, dropout 0, sobre los modulos q_proj y v_proj, con learning rate 1e-4, scheduler coseno, warmup ratio 0,1, weight decay 0, max grad norm 2, una sola epoca y batch size maximo. Se realizaron 5 evaluaciones durante el entrenamiento y no se entreno sobre las entradas (train_on_inputs=false). El formato de datos fue chat.

El dataset de entrenamiento contiene 42.782 filas con la siguiente distribucion por dominio: tecnologia 51%, ciencia 17%, codigo 14%, matematicas 5%, academico-educacion 5%, how-to 3%, cultura 2%, escritura-edicion-comunicacion 2% y corporativo-negocio 2%. No se documenta el numero total de tokens, la composicion exacta del dataset ni si hubo fases de RLHF o DPO posteriores al SFT. La innovacion tecnica destacable es el uso de la plataforma AutoScientist de Adaption para orquestar el ajuste, no una innovacion arquitectonica propia del adaptador.

## Capacidades

- Generacion de texto y razonamiento en ingles, heredadas del base Mixtral-8x7B-Instruct.
- Razonamiento agentico y "conscious reasoning": el adaptador se entrena especificamente para producir cadenas de razonamiento explicitas orientadas a tareas de agente.
- Generacion de codigo y resolucion de problemas tecnicos, reforzada por el 14% de datos de codigo y el 51% de tecnologia.
- Razonamiento matematico basico (5% del dataset), sin garantias de rendimiento en matematicas avanzadas.
- Soporte de chat multi-turno en formato de mensajes (role/content).
- Capacidades multilingues: limitadas al ingles segun la model card.
- Tool calling / function calling: no documentado de forma explicita para el adaptador; el base Mixtral-8x7B-Instruct tiene soporte nativo, pero no se confirma que el adaptador lo preserve.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente tecnico especializado en dominios de tecnologia: el adaptador esta afinado sobre un 51% de datos tecnologicos y reporta un 77% de win rate frente al base en ese dominio, por lo que es adecuado para responder consultas de ingenieria, arquitectura de software y conceptos tecnicos.
- Generacion de codigo asistida en pipelines internos: con un 14% de datos de codigo, puede integrarse en herramientas de autocompletado o revision de codigo en ingles, siempre con validacion humana.
- Razonamiento agentico en prototipos de agentes: el entrenamiento orientado a "agentic conscious reasoning" lo hace util para experimentar con cadenas de razonamiento paso a paso en flujos de agente, aunque sin garantias de tool calling fiable.
- Investigacion sobre adaptacion LoRA: sirve como referencia reproducible del pipeline de Adaption AutoScientist sobre Mixtral, con hiperparametros y configuracion publicados.
- Base para fine-tuning posterior: al ser un adaptador LoRA, puede fusionarse con Mixtral y servir como punto de partida para ajustes adicionales en dominios cientificos o academicos.
- Experimentacion academica en razonamiento explicito: util para comparar la calidad de cadenas de razonamiento entre el base y el adaptador en tareas de ciencia y educacion.

## Benchmarks y rendimiento

El autor solo publica una metrica de win rate frente al modelo base en un test set held-out in-distribution:

| Dominio | Win rate vs. modelo base |
|---|---|
| technology | 77% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. No se dispone de datos de generalizacion fuera de dominio ni de comparaciones con otros adaptadores.

## Requisitos de hardware

- El adaptador en si ocupa practicamente nada (repo de 0,0 GB); el coste esta en el modelo base Mixtral-8x7B.
- Inferencia en precision completa (bf16/fp16): aproximadamente 90-95 GB de VRAM, requiere multiples GPU (2x A100 80GB, 4x A100 40GB o similar).
- Cuantizacion 8 bits: alrededor de 45-50 GB de VRAM, cabe en una A100 80GB o H100 80GB.
- Cuantizacion 4 bits (GPTQ/AWQ/GGUF Q4): alrededor de 24-26 GB de VRAM; cabe en una RTX 4090 (24 GB) de forma ajustada o en una RTX A6000 (48 GB) con holgura.
- No cabe en GPUs consumer de 16 GB o menos sin cuantizacion agresiva y offloading a CPU.
- Despliegue: transformers + peft (segun el ejemplo de la model card), vLLM o TGI tras fusionar el adaptador, llama.cpp/Ollama solo si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| adaption_agentic_conscious_reasoning (este) | 46,7B totales / 12,9B activos (base) + LoRA r=8 | no disponible | other | Hugging Face, 35 descargas | Adaptador LoRA; win rate 77% en tecnologia vs. base |
| mistralai/Mixtral-8x7B-Instruct-v0.1 | 46,7B / 12,9B activos | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base sin adaptar; referencia de comparacion |
| Adaptadores LoRA comunitarios sobre Mixtral | variables | 32.768 tokens | variables | Hugging Face | Alternativas genericas; sin benchmarks comparables publicados para este caso |

No se dispone de datos de benchmarks comparativos con otros adaptadores o modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "other": no se especifican los terminos exactos, por lo que el uso comercial requiere consultar al autor antes de desplegarlo.
- Solo soporta ingles; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Evaluacion muy limitada: un unico dominio (technology) con un unico win rate del 77%; no hay datos de generalizacion fuera de dominio ni de benchmarks estandar.
- Riesgo de alucinacion heredado del base Mixtral, sin mitigaciones documentadas en el adaptador.
- El adaptador se entrena sobre q_proj y v_proj unicamente con rango 8 y una sola epoca, lo que limita la magnitud del cambio de comportamiento respecto al base.
- No se documenta soporte de tool calling ni de agentes multi-paso verificado tras el ajuste, pese al nombre del adaptador.
- Sesgos conocidos: no documentados por el autor; se heredan los del dataset de entrenamiento y los del base Mixtral.
- Repo con 35 descargas y cero likes: no hay evidencia de uso en produccion ni validacion independiente.
- El contexto maximo del adaptador no se especifica; se asume el del base (32.768 tokens) pero no esta confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/bngomez/adaption_agentic_conscious_reasoning
- Modelo base: https://huggingface.co/mistralai/Mixtral-8x7B-Instruct-v0.1
- Plataforma Adaption: https://adaptionlabs.ai
