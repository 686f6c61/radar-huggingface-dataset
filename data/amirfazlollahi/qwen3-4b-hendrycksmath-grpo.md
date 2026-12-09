# AmirFazlollahi/Qwen3-4B-HendrycksMATH-GRPO

## Resumen

Qwen3-4B-HendrycksMATH-GRPO es un ajuste fino del modelo Qwen3-4B, desarrollado por el usuario AmirFazlollahi, orientado a la resolucion de problemas matematicos. Se trata de la segunda etapa de un pipeline de entrenamiento: parte de un checkpoint intermedio (Qwen3-4B-HendrycksMATH-SFT) ya afinado con aprendizaje supervisado sobre el dataset Hendrycks MATH y aplica despues optimizacion de politica con Group Relative Policy Optimization (GRPO), una variante de RL sin modelo critico. El resultado es un modelo de 4.022 millones de parametros (4,02 B) especializado en razonamiento matematico en ingles.

El modelo hereda la arquitectura transformer decoder-only de la familia Qwen3, con licencia Apache 2.0 y pesos en formato safetensors (8,1 GB en el repositorio, lo que corresponde a precision bf16/fp16). Es relevante como ejemplo de receta completa SFT + RL para dominios especializados con recursos modestos: el autor indica que el entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, lo que permite reproducir el proceso en una unica GPU de consumo.

No obstante, conviene contextualizar su alcance: se trata de un experimento de ajuste fino con 19 descargas y sin resultados de benchmarks publicados en la informacion disponible. Su utilidad principal es como punto de partida o referencia metodologica para quien quiera replicar un ciclo de RL sobre un modelo de 4 B en el dominio matematico, no como un modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B; el valor concreto no se especifica) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 4,02 B parametros, base arquitectonica de Qwen3-4B. Sobre esa base se aplico un pipeline en dos fases: primero un ajuste supervisado (SFT) sobre el dataset Hendrycks MATH, que da lugar al checkpoint Qwen3-4B-HendrycksMATH-SFT; despues, un entrenamiento con GRPO (Group Relative Policy Optimization) que constituye este repositorio. GRPO elimina la necesidad de un modelo critico separado estimando la linea base de ventaja a partir de un grupo de respuestas muestreadas para cada prompt, lo que reduce el coste de memoria frente a PPO clasico y hace viable el RL en GPUs de consumo.

Segun la model card, el entrenamiento se realizo con Unsloth y TRL, con una mejora de velocidad declarada de 2x respecto al flujo estandar. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, la funcion de recompensa empleada en GRPO ni los hiperparametros (tamano de grupo, tasa de aprendizaje, numero de pasos). Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal mas alla de las que ya incorpora Qwen3 de serie.

## Capacidades

- Generacion de texto y razonamiento matematico en ingles, especializado mediante SFT y RL sobre problemas de competicion del dataset Hendrycks MATH.
- Resolucion de problemas de algebra, geometria, teoria de numeros, combinatoria y calculo, con enfasis en la produccion de cadenas de razonamiento paso a paso.
- Razonamiento multi-paso orientado a la verificacion de resultados, favorecido por el entrenamiento con recompensas de GRPO.
- Generacion de codigo y matematicas basicas como capacidad heredada de Qwen3-4B, aunque no es el foco del ajuste.
- Soporte multilingue limitado al ingles segun la model card (el Qwen3 base es multilingue, pero el ajuste declara solo `en`).
- No se documenta soporte explicito de tool calling, function calling ni uso como agente en la informacion proporcionada.
- No se documentan capacidades de vision, audio ni modo thinking explicito en la model card.

## Casos de uso

- Generacion de soluciones paso a paso para problemas de matematicas de nivel secundaria y competicion: el modelo puede recibir un enunciado del dataset Hendrycks MATH y producir una cadena de razonamiento con resultado final, util para construir un corpus de soluciones sinteticas.
- Evaluacion comparativa de tecnicas de RL: sirve como referencia para medir el efecto de GRPO frente a SFT puro en tareas matematicas, comparando ambos checkpoints sobre el mismo conjunto de validacion.
- Generacion de datos sinteticos para destilacion: sus soluciones razonadas pueden filtrarse y usarse para entrenar modelos mas pequenos en dominios STEM.
- Tutorizacion matematica offline en ingles: integrado en una aplicacion de escritorio o servidor local, puede explicar la resolucion de ejercicios a estudiantes, siempre con revision humana por el riesgo de alucinacion en pasos intermedios.
- Prototipado de pipelines de verificacion formal: combinado con un comprobador simbolico (SymPy, Lean) que valide el resultado final, el modelo actua como generador de candidatos de demostracion.
- Investigacion academica sobre recompensas en RL: al estar entrenado con GRPO sobre un dataset publico, permite reproducir experimentos sobre funciones de recompensa basadas en exactitud de respuesta.
- Base para un ajuste fino posterior en otro idioma o dominio: al ser Apache 2.0 y pesar solo 8,1 GB, se puede reentrenar con LoRA en una GPU de consumo para adaptarlo a matematicas en castellano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MATH, GSM8K, MMLU ni HumanEval, ni comparaciones con el checkpoint SFT previo o con Qwen3-4B base.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 8-9 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 10-12 GB para contextos cortos.
- Cuantizacion a 8 bits (int8): unos 4-5 GB de pesos; a 4 bits (NF4/GPTQ): unos 2,5-3 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas para bf16: NVIDIA A100 40 GB, H100 o L40S para servir con concurrencia; una RTX 4090 (24 GB) es suficiente para inferencia individual.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y RTX 4090 en bf16; en GPUs de 8 GB requeriria cuantizacion a 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (el tag `text-generation-inference` esta presente), vLLM, llama.cpp/Ollama solo si se generan pesos GGUF (no publicados), y SGLang.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-HendrycksMATH-GRPO | 4,02 B | no disponible | SFT + GRPO en MATH | Apache 2.0 | Hugging Face |
| Qwen3-4B (base) | 4,02 B | no disponible en esta ficha | Modelo generalista | Apache 2.0 | Hugging Face |
| Qwen3-4B-HendrycksMATH-SFT | 4,02 B | no disponible | Solo SFT en MATH | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B | 32 K (segun su model card) | Destilacion de razonamiento | MIT | Hugging Face |

La comparacion mas directa es con el checkpoint SFT del que deriva, ya que permite aislar el efecto de GRPO. Frente al Qwen3-4B base, este modelo sacrifica generalidad y multilingueismo a cambio de especializacion matematica. No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Riesgo alto de alucinacion en pasos intermedios: el modelo puede producir razonamientos plausibles pero incorrectos, especialmente fuera del dominio o distribucion del dataset Hendrycks MATH.
- Sesgo de dominio: el ajuste se limita a matematicas de competicion en ingles; el rendimiento en conversacion general, codigo o tareas multilingues puede degradarse respecto al Qwen3-4B original.
- Idioma: solo se declara ingles; no hay evidencia de calidad en castellano.
- Sin benchmarks publicados: no es posible verificar la mejora real de GRPO frente al checkpoint SFT ni frente al modelo base.
- Trazabilidad limitada: el autor no documenta hiperparametros, funcion de recompensa ni conjunto de validacion, lo que dificulta la reproducibilidad.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe asumir la responsabilidad de validar las salidas; no hay garantias del autor.
- Madurez: 19 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de mantenimiento.
- No se documentan salvaguardas de seguridad ni filtros de contenido; en un despliegue real habria que anadir moderacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmirFazlollahi/Qwen3-4B-HendrycksMATH-GRPO
- Checkpoint SFT previo: https://huggingface.co/AmirFazlollahi/Qwen3-4B-HendrycksMATH-SFT
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: https://github.com/huggingface/trl
- Dataset Hendrycks MATH (referencia): https://github.com/hendrycks/math
- Modelo base Qwen3-4B (referencia): https://huggingface.co/Qwen/Qwen3-4B
