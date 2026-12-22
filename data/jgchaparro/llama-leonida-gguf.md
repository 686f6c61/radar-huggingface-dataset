# jgchaparro/Llama-Leonida-GGUF

## Resumen

Leonida es un traductor griego ⇄ tsakoniano distribuido en formato GGUF por el usuario jgchaparro dentro del proyecto Tsakonian Digital. Se construye fusionando el adaptador LoRA `jgchaparro/Llama-Leonida-lora` (actualización GRPO 250) sobre el modelo base `ilsp/Llama-Krikri-8B-Instruct-v1.5`, un Llama 3.1 de 8B orientado al griego, y convirtiendo el resultado a GGUF para su uso con llama.cpp, Ollama y LM Studio. El problema que aborda es la traducción automática de una lengua griega en peligro de extinción con recursos muy limitados, el tsakoniano, escrito en ortografía de Kostakis.

El modelo tiene 8.202.227.776 parámetros (8B) y se publica en una única cuantización Q8_0 de 8,7 GB. Según la model card, la versión sin cuantizar obtiene un chrF++ de 84,80 en el conjunto TDB con decodificación greedy, y el archivo Q8_0 produjo la misma salida que el modelo sin cuantizar en 116 de las primeras 119 traducciones evaluadas del TDB. Es relevante ahora porque demuestra que un modelo de 8B ajustado con RL (GRPO) puede cubrir una lengua de bajísimos recursos con calidad utilizable, siempre con revisión humana.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1, base `ilsp/Llama-Krikri-8B-Instruct-v1.5`) con adaptador LoRA fusionado |
| Parámetros totales | 8.202.227.776 (8B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la ficha; el ejemplo de uso emplea `n_ctx=1024` |
| Tipos de cuantización | Q8_0 (único archivo publicado: `leonida3-q8_0.gguf`) |
| Idiomas soportados | Griego (el) y tsakoniano (traducción bidireccional) |
| Licencia | Llama 3.1 Community License (Built with Llama) |
| Formato de pesos | GGUF (para llama.cpp, Ollama y LM Studio) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8B parámetros basado en Llama 3.1, concretamente sobre el checkpoint `ilsp/Llama-Krikri-8B-Instruct-v1.5`, especializado en griego. Sobre esa base se entrenó un adaptador LoRA (`jgchaparro/Llama-Leonida-lora`) que después se fusionó en los pesos del modelo base y se convirtió a GGUF. La model card indica que el adaptador corresponde a la "actualización GRPO 250", es decir, un ajuste con Group Relative Policy Optimization, una técnica de aprendizaje por refuerzo empleada habitualmente para alinear la salida con una recompensa (en este caso, presumiblemente métricas de traducción).

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases previas de SFT o DPO; esos datos remiten a la ficha del adaptador. La innovación destacable es el propio enfoque: aplicar RL sobre un modelo de 8B para una lengua de recursos extremadamente limitados y publicar el resultado en GGUF cuantizado para que sea ejecutable en CPU. La model card reporta que, con 4 hilos de CPU, el tiempo mediano por frase es de 6,1 segundos.

## Capacidades

- Traducción bidireccional griego → tsakoniano y tsakoniano → griego mediante un prompt fijo con plantilla de chat de Llama 3.1.
- Generación de texto conversacional (etiqueta `conversational` en el Hub), aunque el uso previsto es la traducción.
- Manejo de la ortografía de Kostakis del tsakoniano (caracteres como τσ̑, σ̌, κ̔, ν̇, λ̣, ν̂, α̈).
- Decodificación greedy recomendada por el autor para maximizar la consistencia de la traducción.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al par griego–tsakoniano; no hay evidencia de buen rendimiento en otros idiomas.

## Casos de uso

- Digitalización de textos en tsakoniano: traducción de documentos históricos o transcripciones al griego moderno para su catalogación en archivos y bibliotecas, aprovechando el chrF++ de 84,80 en TDB como indicador de calidad base.
- Apoyo a la enseñanza de la lengua: generación de glosas y traducciones de apoyo para materiales didácticos de tsakoniano, siempre con revisión posterior por un hablante nativo.
- Etiquetado y ampliación de corpus: traducción automática de frases griegas a tsakoniano para crear datos sintéticos que alimenten futuros entrenamientos o herramientas lingüísticas.
- Subtitulado y señalización con revisión humana: borradores de traducción para carteles, señalética o subtítulos en comunidades donde se habla tsakoniano, con validación obligatoria por hablantes.
- Investigación en lenguas de bajos recursos: línea base reproducible (GGUF Q8_0 + prompt y decodificación documentados) para comparar técnicas de RL, LoRA o cuantización en un par lingüístico extremo.
- Despliegue local sin GPU: integración en llama.cpp, Ollama o LM Studio para traducción offline en equipos modestos, con un coste mediano de 6,1 s por frase en 4 hilos de CPU.
- Prototipos de asistentes de traducción en aplicaciones comunitarias: uso como backend en herramientas web o de escritorio para consultas puntuales de traducción entre griego y tsakoniano.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| chrF++ en TDB | 84,80 | Modelo sin cuantizar, decodificación greedy |
| Consistencia Q8_0 vs. sin cuantizar | 116 de 119 traducciones idénticas | Primeras 119 frases del TDB (600 en total) |
| Latencia | 6,1 s por frase (mediana) | Q8_0, 4 hilos de CPU |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) ni comparativas numéricas con otros sistemas de traducción griego–tsakoniano.

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 ocupa 8,7 GB; en GPU se necesita aproximadamente esa cifra más overhead de contexto (del orden de 9-10 GB para `n_ctx=1024`).
- GPU recomendadas: cualquier GPU con 12 GB o más de VRAM (RTX 3060 12GB, RTX 4070, RTX 4090, A10, L4); en A100/H100 sobra capacidad y se puede aumentar el contexto o el batch.
- Cabe en GPU de consumo: sí, en modelos con 12 GB o más en Q8_0; no se han publicado cuantizaciones menores (Q4, Q5) que reducirían el requisito a ~5-6 GB.
- Despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; también es compatible con endpoints del Hub (`endpoints_compatible`).
- Latencia y throughput: 6,1 s por frase en CPU con 4 hilos (Q8_0); no hay datos publicados de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Leonida (este modelo) | 8B | No disponible (ejemplo con 1024) | Traducción griego ⇄ tsakoniano, GGUF Q8_0 | Llama 3.1 Community | Hugging Face (GGUF) |
| `ilsp/Llama-Krikri-8B-Instruct-v1.5` | 8B | No disponible | LLM generalista en griego | Llama 3.1 Community | Hugging Face |
| `jgchaparro/Llama-Leonida-lora` | Adaptador sobre 8B | No disponible | Adaptador LoRA del mismo traductor, sin cuantizar | Llama 3.1 Community | Hugging Face |

No se dispone de información sobre otros sistemas de traducción griego–tsakoniano comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La propia model card advierte de que Leonida no sustituye a un hablante nativo: cualquier texto destinado a publicación, enseñanza o señalización debe ser revisado por un hablante.
- Riesgo de alucinación y de traducciones plausibles pero incorrectas, especialmente fuera del dominio del corpus TDB; no hay evaluación en dominios externos.
- Solo se publica una cuantización Q8_0 (8,7 GB), lo que limita el despliegue en equipos con menos de ~10 GB de VRAM o RAM.
- El prompt y la decodificación están fuertemente prescritos (plantilla de chat de Llama 3.1, temperatura 0,0, prompt de sistema concreto); desviarse puede degradar la calidad.
- El contexto de ejemplo es de 1024 tokens; no se documenta el rendimiento en secuencias largas.
- Licencia Llama 3.1 Community: uso comercial permitido con condiciones (atribución "Built with Llama", política de uso aceptable y umbral de 700 millones de usuarios mensuales para licencia adicional).
- El modelo está especializado únicamente en el par griego–tsakoniano; no debe esperarse calidad en otras lenguas.
- Los datos de entrenamiento y la composición del dataset no están detallados en esta ficha; conviene consultar la ficha del adaptador para evaluar sesgos del corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jgchaparro/Llama-Leonida-GGUF
- Adaptador LoRA base: https://huggingface.co/jgchaparro/Llama-Leonida-lora
- Modelo base: https://huggingface.co/ilsp/Llama-Krikri-8B-Instruct-v1.5
- Proyecto Tsakonian Digital: https://tsakoniandigital.com
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
