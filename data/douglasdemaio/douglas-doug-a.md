# douglasdemaio/douglas-doug-a

## Resumen

douglas-doug-a es un ajuste fino (fine-tuning) supervisado del modelo Qwen/Qwen2.5-Coder-7B-Instruct, publicado por el usuario douglasdemaio en Hugging Face. Se trata de un modelo derivado de la familia Qwen2.5-Coder de Alibaba, especializada en generacion y razonamiento de codigo, sobre el que se ha aplicado un entrenamiento SFT (supervised fine-tuning) mediante la libreria TRL de Hugging Face. El repositorio tiene un tamano de 0,3 GB, lo que sugiere pesos en formato de cuantizacion o un subconjunto de los pesos completos, aunque no se especifica en la informacion disponible.

El modelo hereda la arquitectura transformer decoder-only del Qwen2.5-Coder-7B-Instruct, con aproximadamente 7.600 millones de parametros y una ventana de contexto de 32.768 tokens (segun las especificaciones publicas del modelo base). El ajuste se realizo con TRL 0.26.2, Transformers 4.57.1, PyTorch 2.6.0+cu124 y Datasets 4.3.0, lo que indica un pipeline de entrenamiento reciente y estandarizado.

La relevancia de esta ficha es limitada: el modelo no presenta descargas ni likes, no incluye informacion sobre el dataset de entrenamiento, hiperparametros, licencia explicita ni evaluaciones. Se trata, por tanto, de un experimento de fine-tuning personal cuyo interes tecnico reside en su condicion de derivado de Qwen2.5-Coder, pero cuyas caracteristicas concretas no estan documentadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.600 millones (aprox., segun modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun modelo base; no confirmado para el fine-tune) |
| Tipos de cuantizacion | no disponible (el repo de 0,3 GB sugiere pesos reducidos o parciales) |
| Idiomas soportados | no disponibles (el modelo base soporta principalmente ingles y chino, con multilingue limitado) |
| Licencia | no disponible (la model card indica "licence: license", sin especificar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen2.5-Coder-7B-Instruct, un transformer decoder-only con atencion causal, RoPE (rotary positional embeddings) y normalizacion RMSNorm, entrenado originalmente por Alibaba sobre un corpus masivo de codigo y texto. El fine-tune se realizo mediante SFT con TRL, lo que implica un entrenamiento supervisado sobre pares instruccion-respuesta, probablemente con un dataset propio del autor que no se documenta.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF/DPO posterior ni hiperparametros como learning rate, batch size o numero de epocas. Tampoco se indica si se congelaron capas o se entreno el modelo completo. La unica informacion tecnica disponible es la version de las librerias empleadas (TRL 0.26.2, Transformers 4.57.1, PyTorch 2.6.0+cu124, Datasets 4.3.0, Tokenizers 0.22.2) y la etiqueta `generated_from_trainer`, que confirma el uso del Trainer de Hugging Face.

## Capacidades

- Generacion de texto y codigo: hereda las capacidades del Qwen2.5-Coder-7B-Instruct, incluyendo generacion, completado y explicacion de codigo en multiples lenguajes de programacion.
- Razonamiento de codigo: el modelo base esta optimizado para tareas de reparacion de codigo, generacion de tests y explicacion de fragmentos.
- Soporte de tool calling / function calling: el modelo base Qwen2.5-Coder-Instruct soporta function calling, aunque no se confirma que el fine-tune lo preserve.
- Soporte de agentes y razonamiento multi-paso: no confirmado para este fine-tune.
- Capacidades multilingues: el modelo base tiene soporte limitado de ingles y chino; no se documenta para el fine-tune.
- Capacidades especiales: no se documentan modos de razonamiento extendido, vision ni audio.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede integrarse en extensiones de editor para autocompletar y explicar codigo, aprovechando la base Qwen2.5-Coder. Su utilidad depende de que el fine-tune no haya degradado las capacidades originales, algo no verificado.
- Generacion de tests unitarios: dado un fragmento de codigo, el modelo puede proponer casos de prueba, una tarea para la que el modelo base esta entrenado.
- Reparacion de codigo (code repair): el modelo puede recibir un fragmento con errores y sugerir correcciones, apoyandose en el contexto de 32.768 tokens del modelo base.
- Documentacion automatica: generacion de docstrings y comentarios a partir de funciones, util en pipelines de documentacion.
- Prototipado rapido de scripts: generacion de scripts en Python, JavaScript u otros lenguajes para tareas de automatizacion.
- Educacion en programacion: explicacion paso a paso de fragmentos de codigo para estudiantes, con la salvedad de que el fine-tune no ha sido evaluado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el fine-tune concreto. Como referencia del modelo base de 7.600 millones de parametros: ~15-16 GB en FP16, ~8-9 GB en cuantizacion 8-bit, ~4-5 GB en cuantizacion 4-bit.
- GPU recomendadas: A100 40GB, H100, L40S para FP16; RTX 4090 (24 GB) para FP16 con margen; RTX 3090/4080 para cuantizacion 8-bit.
- Cabe en consumer GPU: si, en RTX 4090, RTX 3090, RTX 4080 y GPUs con 8 GB o mas en cuantizacion 4-bit (segun modelo base).
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama, Transformers pipeline (el autor muestra un ejemplo con `pipeline`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| douglas-doug-a | ~7.600 M | no confirmado (base: 32.768) | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7.600 M | 32.768 | Apache 2.0 (modelo base) | Hugging Face, ampliamente usado |
| deepseek-ai/DeepSeek-Coder-6.7B-Instruct | 6.700 M | 16.384 | DeepSeek License | Hugging Face |
| codellama/CodeLlama-7b-Instruct-hf | 6.700 M | 16.384 | Llama 2 Community License | Hugging Face |

El fine-tune no documenta mejoras sobre su modelo base, por lo que la comparacion relevante es con Qwen2.5-Coder-7B-Instruct, que ofrece licencia Apache 2.0, contexto de 32.768 tokens y evaluaciones publicas. El fine-tune carece de benchmarks, licencia clara y traccion de uso.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el modelo base puede heredar sesgos del corpus de codigo y texto de Qwen.
- Riesgo de alucinacion: no evaluado; el fine-tune puede incrementar el riesgo si el dataset de SFT era pequeno o de baja calidad.
- Limitaciones de contexto o idioma: no confirmadas para el fine-tune; el modelo base tiene soporte multilingue limitado (principalmente ingles y chino).
- Restricciones de licencia para uso comercial: la licencia no esta especificada ("licence: license" en la model card), lo que impide determinar si el uso comercial esta permitido. El modelo base es Apache 2.0, pero el autor no confirma la licencia del derivado.
- Caveats para produccion: sin benchmarks, sin documentacion del dataset de entrenamiento, sin informacion sobre hiperparametros y con 0 descargas, el modelo no es recomendable para produccion sin una evaluacion propia previa. El tamano del repo (0,3 GB) sugiere que los pesos pueden estar cuantizados o incompletos, lo que requiere verificacion antes de su uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/douglasdemaio/douglas-doug-a
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio TRL: https://github.com/huggingface/trl
