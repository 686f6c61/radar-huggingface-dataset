# jgchaparro/Llama-Leonida-1

## Resumen

Leonida es un modelo de traduccion automatica bidireccional griego moderno-tzakonio desarrollado por jgchaparro dentro del proyecto Tsakonian Digital. El tzakonio es una lengua helenica en peligro critico de desaparicion, descendiente del dorico laconio, hablada en el Peloponeso, y este modelo busca facilitar su documentacion y preservacion digital. El modelo se construye sobre `ilsp/Llama-Krikri-8B-Instruct-v1.5`, una adaptacion al griego de Llama 3.1 8B realizada por ILSP (Athena Research Center), con vocabulario griego ampliado.

Con 8.202.227.712 parametros y un entrenamiento en dos fases (supervised fine-tuning sobre 19.004 pares de frases y posterior GRPO sobre 2.132 pares adicionales), Leonida alcanza un chrF++ de 83,8 en el benchmark Bench V2.2. Su relevancia radica en que demuestra que un modelo de 8B puede especializarse en una lengua de muy bajos recursos mediante tecnicas de ajuste eficiente (LoRA con Unsloth) y RL, y ejecutarse localmente en un portatil con cuantizacion Q4_K_M.

Nota importante: el autor indica que existe una version mas reciente del modelo descrita en su articulo (con chrF++ 84,80 en TDB), por lo que este repositorio contiene una version anterior (update 350 de una ejecucion previa) y recomienda usar la version nueva para trabajos futuros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B adaptado al griego por ILSP) |
| Parametros totales | 8.202.227.712 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (entrenado con longitud maxima de secuencia de 768 tokens) |
| Tipos de cuantizacion | 16-bit (modelo fusionado), Q8_0, Q5_K_M, Q4_K_M (GGUF) |
| Idiomas soportados | Griego moderno y tzakonio (tag `el`) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp/Ollama/LM Studio), LoRA adapter |

## Arquitectura y entrenamiento

Leonida parte de `ilsp/Llama-Krikri-8B-Instruct-v1.5`, un Llama 3.1 8B adaptado al griego por ILSP con entrenamiento adicional en griego y vocabulario extendido. El ajuste se realizo en dos etapas. La primera consistio en supervised fine-tuning con Unsloth: LoRA en bf16 con rango 64 y alpha 64 sobre las capas de atencion y MLP, learning rate 0.0002 con decaimiento coseno y 3 % de warmup, AdamW 8-bit, batch efectivo de 16, longitud maxima de 768 tokens, hasta 3 epocas (7.128 pasos). La perdida se calcula solo sobre la respuesta del modelo. Se selecciono el mejor checkpoint cada 750 pasos evaluando 400 ejemplos de validacion con chrF++ en modo greedy, obteniendo un chrF++ de validacion de 80,78.

La segunda etapa aplico Group Relative Policy Optimization (GRPO, con perdida Dr. GRPO sin termino KL) continuando el adapter de la primera fase. Para cada prompt se muestreaban 8 traducciones con temperatura 0,9 y se recompensaba con mitad chrF++ de frase y mitad (1 - TER), mas un bonus por coincidencia exacta y penalizaciones por errores de puntuacion, numeros, mayusculas y diacriticos no presentes en la referencia. Salidas vacias, copias del origen, traducciones de longitud muy distinta o truncadas recibian recompensa 0. Se realizaron 400 actualizaciones de 16 prompts con learning rate 0.00001, y el adapter publicado corresponde a la actualizacion 350 con chrF++ de validacion de 81,30. Los datos de entrenamiento fueron 19.004 pares tzakonio-griego (38.008 ejemplos en ambas direcciones) procedentes principalmente de tsakonika.online, mas 2.132 pares adicionales para la fase de RL, todos en ortografia Kostakis.

## Capacidades

- Traduccion bidireccional griego moderno-tzakonio con un unico modelo.
- Generacion de texto en formato de chat Llama 3.1 con plantilla especifica.
- Lectura y escritura de tzakonio en ortografia Kostakis con diacriticos combinantes (τσ̑, σ̌, κ̔, ν̇, λ̣, ν̂, α̈).
- Salida restringida a la traduccion (sin explicaciones) cuando se usa el prompt de sistema recomendado.
- Capacidades heredadas del modelo base Llama-Krikri (comprension y generacion de griego moderno), aunque el ajuste esta orientado a traduccion.
- No dispone de tool calling, vision, audio ni modo de razonamiento explicito documentados.

## Casos de uso

- Digitalizacion y documentacion de patrimonio linguistico: traducir automaticamente corpus de tzakonio a griego moderno para investigadores y archivos, aprovechando el chrF++ de 83,8 en el benchmark del proyecto.
- Herramientas educativas para hablantes de tzakonio: interfaz de traduccion en tiempo real que funciona en un portatil con el archivo Q4_K_M, sin depender de servicios en la nube.
- Preservacion de textos historicos: convertir textos en ortografias alternativas al estandar Kostakis antes de traducirlos, ya que el modelo esta entrenado en esa ortografia.
- Traduccion asistida en publicaciones bilingues: generar borradores de traduccion griego-tzakonio para revision humana en proyectos editoriales del Peloponeso.
- Integracion en pipelines de investigacion linguistica: uso via transformers con generacion greedy (`do_sample=False`) para producir traducciones reproducibles en estudios comparativos.
- Aplicaciones moviles o de escritorio sin conexion: despliegue con llama.cpp, Ollama o LM Studio usando los GGUF Q8_0/Q5_K_M/Q4_K_M para comunidades con conectividad limitada.
- Traduccion inversa tzakonio-griego moderno para hablantes que quieran consultar textos antiguos o inscripciones en griego actual.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | TER |
|---|---|---|---|
| Bench V2.2 (Leonida-1) | 83,8 | 71,3 | 16,7 |

El autor menciona ademas un chrF++ de 84,80 en el conjunto TDB para la version mas reciente del modelo (Llama-Leonida), no para este repositorio. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16-bit (bf16): aproximadamente 16-17 GB, lo que requiere GPU con 24 GB o mas (RTX 3090, RTX 4090, A10G, L4).
- Con cuantizacion Q8_0: alrededor de 8-9 GB de VRAM; cabe en RTX 4070 Ti, RTX 4080 o GPUs de 12 GB o mas.
- Con Q5_K_M: aproximadamente 6-7 GB; cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB.
- Con Q4_K_M: aproximadamente 5 GB; segun el autor, "runs on a laptop", por lo que es viable en GPUs consumer de 6-8 GB y en CPU con RAM suficiente.
- Despliegue: transformers (safetensors), llama.cpp, Ollama y LM Studio (GGUF), o carga del LoRA adapter sobre `ilsp/Llama-Krikri-8B-Instruct-v1.5`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tzakonio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-Leonida-1 (este) | 8,2 B | No disponible | chrF++ 83,8 (Bench V2.2) | llama3.1 | HF: safetensors, GGUF, LoRA |
| Llama-Leonida (version nueva) | No disponible | No disponible | chrF++ 84,80 (TDB) | llama3.1 (heredada del autor) | HF: safetensors, LoRA, GGUF |
| Llama-Krikri-8B-Instruct-v1.5 | 8 B | No disponible | No disponible (no especializado en tzakonio) | No disponible en la informacion | HF: ilsp/Llama-Krikri-8B-Instruct-v1.5 |
| Modelos de traduccion genericos (p. ej. NLLB) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte de que este repositorio contiene una version anterior del modelo; para trabajos nuevos recomienda usar `jgchaparro/Llama-Leonida` (chrF++ 84,80 en TDB).
- El modelo solo traduce correctamente tzakonio escrito en ortografia Kostakis; textos en otras ortografias obtienen peores resultados.
- El entrenamiento se limita a 19.004 pares de frases, por lo que la cobertura lexica y de dominios es reducida y puede fallar en vocabulario o construcciones no representadas.
- La longitud maxima de secuencia durante el entrenamiento fue de 768 tokens, lo que puede limitar la calidad en textos largos.
- Riesgo de alucinacion en frases fuera de dominio o con estructuras gramaticales poco frecuentes; el prompt de sistema restringe la salida a la traduccion, pero no elimina el riesgo.
- Licencia llama3.1: el uso comercial esta sujeto a los terminos de la licencia de Llama 3.1, que incluyen condiciones de atribucion y restricciones de uso aceptable.
- El modelo esta orientado a un par de idiomas muy concreto; no debe emplearse como traductor general multilingue.
- Los datos de entrenamiento proceden principalmente de una unica fuente (tsakonika.online), lo que puede introducir sesgos de estilo y de variedad dialectal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jgchaparro/Llama-Leonida-1
- GGUF: https://huggingface.co/jgchaparro/Llama-Leonida-1-GGUF
- LoRA adapter: https://huggingface.co/jgchaparro/Llama-Leonida-1-lora
- Version mas reciente: https://huggingface.co/jgchaparro/Llama-Leonida
- LoRA de la version nueva: https://huggingface.co/jgchaparro/Llama-Leonida-lora
- GGUF de la version nueva: https://huggingface.co/jgchaparro/Llama-Leonida-GGUF
- Modelo base: https://huggingface.co/ilsp/Llama-Krikri-8B-Instruct-v1.5
- Proyecto Tsakonian Digital: https://tsakoniandigital.com
- Fuente principal de datos: https://tsakonika.online
- Unsloth: https://github.com/unslothai/unsloth
