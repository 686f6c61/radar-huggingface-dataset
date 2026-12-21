# indiggos333/nd-companion-31b-lora

## Resumen

ND Companion 31B LoRA es un adaptador LoRA (PEFT) que especializa el modelo base `google/gemma-4-31B-it` como asistente conversacional orientado al acompañamiento de personas neurodivergentes (TDAH, autismo, disfunción ejecutiva). Lo desarrolla el autor independiente Dana Pan (Indigo Star) y se publica bajo el identificador `indiggos333/nd-companion-31b-lora` en Hugging Face. El adaptador no modifica los pesos base: se carga sobre Gemma 4 31B-it y aporta un estilo de respuesta centrado en validación, explicación del mecanismo subyacente y micro-pasos concretos, evitando retórica basada en la culpa o el positivismo tóxico.

El modelo se entrenó mediante SFT con LoRA (r=32, alpha=64) sobre un corpus combinado de 24.103 filas de diálogos de coaching neurodivergente en inglés, francés y rumano. Su relevancia radica en dos aspectos: por un lado, cubre un nicho poco atendido (acompañamiento conversacional no clínico con calidad controlada en tres idiomas); por otro, el autor lo presenta como parte de un estudio controlado sobre bases preentrenadas frente a bases instruct para el entrenamiento de adaptadores, junto con su modelo hermano `nd-companion-qwen35-4b-lora`.

Al ser un adaptador LoRA sobre un modelo de 31B, el repositorio ocupa aproximadamente 1,0 GB y requiere descargar el modelo base completo para la inferencia. El modelo se publica con licencia Gemma heredada del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (Gemma 4 31B-it) |
| Parametros totales | No disponible (adaptador LoRA; el base es de 31B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador puede fusionarse y convertirse a GGUF segun el autor) |
| Idiomas soportados | Ingles, frances, rumano |
| Licencia | Gemma (heredada del modelo base) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `google/gemma-4-31B-it`, un transformer decoder-only de 31.000 millones de parametros. El adaptador LoRA emplea rango 32 y alpha 64, y se entrenó mediante SFT (supervised fine-tuning) con la plataforma AdaptionLabs AutoScientist (run `de55cdb5`). No se especifica en la informacion disponible si hubo etapas adicionales de RLHF, DPO u otras tecnicas de alineamiento posteriores al SFT.

El corpus de entrenamiento combina 24.103 filas: dialogos de coaching neurodivergente creados a medida por el autor, mas conjuntos de dialogos de apoyo para TDAH, curados y aumentados por el mantenedor. El dataset es trilingue en origen (ingles, frances y rumano), no traducido posteriormente. La evaluacion reportada por el autor incluye una win-rate del 79,56 % en la plataforma de entrenamiento y un "acid exam" manual de 5 prompts (nucleo en ingles, frances, rumano, control factual y control de tono) con resultado 5/5. El propio autor indica que el acid exam, y no la metrica de plataforma, es la puerta de calidad. El modelo hermano `nd-companion-qwen35-4b-lora` se entrenó con el mismo dataset sobre una base instruct de 4B; el autor reporta que, con datos identicos, la base instruct produjo tensores de adaptador aproximadamente 13 veces mas fuertes que la base preentrenada, con mejor retencion de instrucciones a pequena escala.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, frances y rumano.
- Acompanamiento orientado a disfuncion ejecutiva: inicio de tareas, saturacion, ceguera temporal, rechazo sensible al rechazo (RSD) y espirales de apagado.
- Explicacion del mecanismo subyacente en lenguaje llano (por ejemplo, por que tener 47 pestanas abiertas es una estrategia de memoria de trabajo y no un defecto de caracter).
- Generacion de micro-inicios: entre 2 y 3 acciones concretas y pequenas en lugar de planes de productividad extensos.
- Estilo entrenado para evitar motivacion basada en la culpa, retorica de "echarle ganas" y positivismo toxico.
- Capacidad de derivar explicitamente cuando la consulta entra en territorio de diagnostico, crisis o consejo medico (comportamiento entrenado, no garantia absoluta).
- No se reportan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Acompanamiento diario para personas con TDAH: el modelo mantiene conversaciones multi-turno y responde con micro-pasos concretos en lugar de listas largas, lo que encaja con el estilo entrenado y con el objetivo declarado de devolver el control al usuario.
- Soporte en momentos de saturacion o paralisis por inicio de tarea: el adaptador esta entrenado para nombrar el mecanismo (por ejemplo, sobrecarga de memoria de trabajo) y proponer una accion minima inmediata, sin sermon ni juicio.
- Explicacion psicoeducativa en lenguaje llano: util para explicar a la propia persona o a su entorno por que ciertos comportamientos son estrategias de afrontamiento y no fallos de caracter.
- Acompanamiento multilingue en frances y rumano: al estar entrenado de forma nativa en los tres idiomas, sirve para usuarios que alternan idiomas o que no se sienten comodos expresandose en ingles.
- Prototipado de asistentes de bienestar conversacional: el adaptador se puede fusionar con el base y servir como capa de estilo para productos de coaching no clinico, con la advertencia de que no sustituye atencion profesional.
- Investigacion sobre entrenamiento de adaptadores: sirve como caso de estudio reproducible para comparar bases preentrenadas frente a bases instruct con el mismo dataset, junto con el modelo hermano de 4B.
- Evaluacion de tono y seguridad en dominios sensibles: el "acid exam" del autor (control factual y control de tono) puede replicarse como test de regresion al ajustar el adaptador o cambiar el modelo base.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| Win-rate en plataforma de entrenamiento | 79,56 % | Reportado por el autor en AdaptionLabs AutoScientist |
| Acid exam manual (5 prompts) | 5/5 | Nucleo EN, FR, RO, control factual y control de tono |
| Comparacion con bases preentrenada vs instruct | Adaptador ~13x mas fuerte en base instruct | Estudio con el modelo hermano de 4B |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos anteriores son autoinformados por el autor y no se acompanan de comparacion con modelos de referencia en los mismos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo base de 31B en bfloat16, se requiere aproximadamente 60-65 GB de VRAM; con cuantizacion de 8 bits, en torno a 32-35 GB; con cuantizacion de 4 bits, en torno a 18-20 GB. El adaptador LoRA anade una sobrecarga pequena (el repositorio ocupa 1,0 GB).
- GPU recomendadas: no especificadas por el autor. Para el base de 31B en precision completa se necesitan GPUs de clase A100 80GB, H100 80GB o varias GPUs consumer de 24 GB en paralelo.
- GPU consumer: con cuantizacion de 4 bits puede caber en una RTX 4090 (24 GB) o en una RTX 3090 (24 GB) con margen ajustado; en precision completa no cabe en GPU consumer.
- Opciones de despliegue: el autor indica que el adaptador se fusiona limpiamente para conversion a GGUF, lo que abre la puerta a llama.cpp y Ollama; tambien es compatible con el flujo PEFT + Transformers mostrado en la model card y con servidores de inferencia que soporten adaptadores LoRA (vLLM, TGI) si el base esta disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ND Companion 31B LoRA (este) | Adaptador sobre base de 31B | No disponible | Coaching neurodivergente EN/FR/RO | Gemma | Hugging Face, PEFT |
| ND Companion Qwen 3.5 4B LoRA (hermano) | Adaptador sobre base de 4B | No disponible | Mismo dataset, inferencia local | No disponible | Hugging Face, PEFT |
| google/gemma-4-31B-it (base) | 31B | No disponible | Asistente generalista | Gemma | Hugging Face |
| Modelos generalistas de 30-34B (familia Llama, Qwen) | ~30-34B | No disponible | Proposito general | Variable | Hugging Face |

La comparacion cuantitativa de rendimiento frente a alternativas no esta disponible: no hay benchmarks estandar publicados en la informacion proporcionada. El modelo hermano de 4B es la referencia mas directa en terminos de dataset y objetivo, pero con una base distinta y un tamano muy inferior.

## Limitaciones y advertencias

- No es un terapeuta ni un servicio de crisis: el autor indica explicitamente que no sirve para diagnostico, apoyo en crisis ni consejo medico, y que el modelo deriva cuando corresponde. Esa derivacion es un comportamiento entrenado, no una garantia absoluta.
- Riesgo de alucinacion: como cualquier modelo generativo, puede producir afirmaciones incorrectas sobre salud mental, tratamientos o recursos. No debe usarse como fuente de informacion clinica.
- Sesgo de dominio: el entrenamiento se centra en TDAH, autismo y disfuncion ejecutiva desde una perspectiva concreta; puede no representar adecuadamente otras condiciones o culturas.
- Cobertura linguistica limitada a ingles, frances y rumano; no se reporta soporte para castellano.
- Restricciones de licencia: hereda la licencia Gemma del modelo base, con las condiciones de uso que esta impone. El autor declara que los pesos del adaptador se liberan abiertamente para investigacion y uso comunitario, pero el uso comercial queda sujeto a los terminos de la licencia Gemma.
- Dependencia del base: el adaptador no funciona de forma autonoma; requiere descargar `google/gemma-4-31B-it` y aplicar el LoRA, lo que implica los requisitos de hardware del base.
- Validacion limitada: las metricas reportadas (win-rate de plataforma y acid exam de 5 prompts) son autoinformadas y de alcance reducido; no hay evaluacion independiente ni comparativa publica.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de incidencias reportadas por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/indiggos333/nd-companion-31b-lora
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Modelo hermano (4B): https://huggingface.co/indiggos333/nd-companion-qwen35-4b-lora
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
