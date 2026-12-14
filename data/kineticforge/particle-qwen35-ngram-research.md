# kineticforge/particle-qwen35-ngram-research

## Resumen

Particle Qwen3.5 N-Gram Research es un adaptador experimental publicado por kineticforge sobre el modelo base Qwen/Qwen3.5-0.8B, un transformer denso de 0,8 mil millones de parametros. El adaptador no modifica los pesos del modelo base, que permanece congelado, sino que anade un modulo de memoria de lookup basado en n-gramas aprendidos. El objetivo del experimento es comprobar si una memoria compacta externa puede aportar capacidades utiles a un modelo pequeno sin necesidad de reentrenarlo.

El resultado principal que reporta el autor es un incremento en tareas de codigo (HumanEval de 4/50 a 9/50 respuestas correctas) y de seguimiento de instrucciones (IFEval de 27/50 a 32/50), a costa de un descenso notable en matematicas (GSM8K de 25/50 a 16/50). La memoria exportada para inferencia ocupa unos 140 MB y el checkpoint original de entrenamiento unos 270 MB, con una sobrecarga de decodificacion medida del 4-6% frente al modelo base sin adaptador.

Se trata de un artefacto de investigacion, no de un modelo listo para produccion: el repositorio no declara pipeline, no especifica idiomas soportados y las cifras se basan en 50 preguntas por benchmark con intervalos de incertidumbre amplios que en varios casos incluyen el cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-0.8B) con modulo de memoria n-grama de lookup anadido; base congelada |
| Parametros totales | 0,8 mil millones en el modelo base; el adaptador no se expresa en parametros sino en tamano de fichero (270 MB checkpoint, 140 MB export de inferencia) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 para el export de memoria; el autor menciona experimentos con NF4 y Q4 sobre el modelo base, sin detallar el conjunto completo de formatos soportados |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (checkpoint de entrenamiento y sidecar de inferencia en BF16); no se mencionan safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 0,8 mil millones de parametros que permanece completamente congelado durante el entrenamiento del adaptador. Sobre el se anade un modulo de memoria de lookup basado en n-gramas: una estructura que almacena asociaciones entre secuencias de tokens y sus continuaciones, aprendida a partir de los datos de entrenamiento. El autor distingue entre el checkpoint maestro de entrenamiento (unos 270 MB) y un export compacto para inferencia (unos 140 MB) que mantiene la misma lectura de memoria en BF16.

El entrenamiento se realizo con datos y exposicion de tokens emparejados frente a una LoRA de control, segun indica el autor, aunque los conteos de parametros y el computo no estan igualados entre ambas aproximaciones. El par especializado en codigo comparte aproximadamente 410 000 tokens de entrada y 140 000 objetivos de entrenamiento con su LoRA equivalente. No se detalla la composicion del dataset, el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO. El autor senala como siguiente paso experimental el uso selectivo de la memoria, dado el deterioro observado en matematicas.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3.5-0.8B.
- Generacion de codigo: el adaptador general mejora HumanEval de 4/50 a 9/50, y la variante especializada en codigo alcanza 12/50.
- Seguimiento de instrucciones: IFEval sube de 27/50 a 32/50 con la memoria general.
- Razonamiento matematico: presente en el modelo base (25/50 en GSM8K) pero degradado con el adaptador (16/50).
- Modo thinking: los benchmarks se ejecutaron con thinking habilitado, segun la model card.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: no disponibles.
- Vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre memorias externas en modelos pequenos: el artefacto sirve para reproducir y extender el experimento de anadir memoria n-grama a un transformer congelado, comparando con LoRA bajo el mismo presupuesto de datos.
- Prototipado de asistentes de codigo en entornos con VRAM limitada: la variante especializada en codigo ofrece 12/50 en HumanEval con un consumo de unos 2,0 GB de ficheros, adecuado para experimentos en GPU de consumo.
- Evaluacion de tecnicas de adaptacion sin reentrenamiento: util para equipos que quieran medir el coste-beneficio de un sidecar de memoria frente a una LoRA en terminos de tamano (140 MB frente a 22 MB) y latencia (4-6% de sobrecarga).
- Estudio del trade-off entre capacidades: el descenso en GSM8K permite investigar tecnicas de enrutamiento selectivo de memoria por tipo de tarea.
- Benchmarking de infraestructura de inferencia: las mediciones de throughput en RTX 5090 (89 frente a 93 tokens/s) sirven como referencia para comparar pipelines de decodificacion con adaptadores externos.
- Docencia y divulgacion: ejemplo practico y reproducible de como una memoria compacta altera el perfil de capacidades de un modelo pequeno, con intervalos de confianza y conteos pareados publicados.

## Benchmarks y rendimiento

Resultados del autor, 50 preguntas por modelo y benchmark, thinking habilitado, respuestas correctas sobre 50:

| Benchmark | Stock 0.8B | + n-gram | + LoRA | Stock 2B |
|---|---:|---:|---:|---:|
| Razonamiento · MMLU-Pro | 17/50 | 18/50 | 19/50 | 30/50 |
| Codigo · HumanEval | 4/50 | 9/50 | 7/50 | 25/50 |
| Matematicas · GSM8K | 25/50 | 16/50 | 7/50 | 42/50 |
| Instrucciones · IFEval | 27/50 | 32/50 | 24/50 | 42/50 |

Variantes especializadas en codigo:

| Modelo | HumanEval | IFEval |
|---|---:|---:|
| Stock 0.8B | 4/50 | 27/50 |
| n-grama general | 9/50 | 32/50 |
| LoRA general | 7/50 | 24/50 |
| n-grama de codigo | 12/50 | 29/50 |
| LoRA de codigo | 5/50 | 27/50 |
| Stock 2B | 25/50 | 42/50 |

Rendimiento de decodificacion medido en RTX 5090, batch 1:

| Modelo | Ficheros totales | Tokens/s de decodificacion | Asignacion maxima de GPU (GiB) |
|---|---:|---:|---:|
| Stock 0.8B | ~1,8 GB | 93 | 1,7 |
| 0.8B + n-grama | ~2,0 GB | 89 | 2,0 |
| 0.8B + LoRA | ~1,8 GB | 60 | 1,7 |
| Stock 2B | ~4,6 GB | 89 | 4,3 |

El autor advierte que los intervalos de incertidumbre del 95% por bootstrap de preguntas incluyen el cero en varias comparaciones (razonamiento, instrucciones) y que no se han medido semillas adicionales ni preguntas nuevas.

## Requisitos de hardware

- VRAM estimada: unos 2,0 GB de asignacion maxima de GPU para el modelo 0.8B con memoria n-grama en BF16, segun la medicion del autor en RTX 5090.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre; el autor midio en RTX 5090, pero el tamano permite GPUs de consumo de gama media.
- Cabe en GPU de consumo: si, con amplio margen, dado el consumo de 2,0 GB.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la libreria declarada es PyTorch y el autor proporciona un sidecar de inferencia con comprobaciones de equivalencia en COMPACT_INFERENCE.md.
- Latencia y throughput: 89 tokens/s de decodificacion en RTX 5090 a batch 1, frente a 93 tokens/s del modelo base, es decir, una sobrecarga del 4-6%.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Particle Qwen3.5 n-gram (general) | 0,8B + memoria 140 MB | no disponible | 9/50 | 32/50 | apache-2.0 | Hugging Face |
| Particle Qwen3.5 n-gram (codigo) | 0,8B + memoria 270 MB | no disponible | 12/50 | 29/50 | apache-2.0 | Hugging Face |
| Qwen3.5-0.8B stock | 0,8B | no disponible | 4/50 | 27/50 | no disponible | Hugging Face |
| Qwen3.5-2B stock | 2B | no disponible | 25/50 | 42/50 | no disponible | Hugging Face |
| LoRA de control (general) | 0,8B + 22 MB | no disponible | 7/50 | 24/50 | no disponible | no disponible |

## Limitaciones y advertencias

- Resultados basados en 50 preguntas por benchmark, con intervalos de confianza amplios que en varias comparaciones incluyen el cero; el autor recomienda replicacion con semillas y preguntas nuevas.
- Descenso acusado en matematicas: GSM8K cae de 25/50 a 16/50, lo que desaconseja el uso general sin enrutamiento selectivo de la memoria.
- El adaptador ocupa 270 MB frente a 22 MB de la LoRA de control, y los conteos de parametros y computo no estan igualados entre ambas aproximaciones.
- Bucles de instrucciones: 11 de 50 respuestas de la memoria de codigo muestran repeticiones exactas, frente a 4 de 50 en la LoRA de codigo.
- No hay datos publicados sobre sesgos, alucinacion, idiomas soportados ni contexto maximo; el pipeline no esta declarado en Hugging Face.
- Las capacidades de tool calling, agentes y multimodalidad no estan documentadas.
- El modelo sigue por detras del stock 2B en todas las pruebas de calidad, por lo que no sustituye a modelos mayores en produccion.
- Aunque la licencia es apache-2.0, conviene verificar las condiciones del modelo base Qwen3.5-0.8B antes de un uso comercial.
- Artefacto de investigacion con cero descargas en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/kineticforge/particle-qwen35-ngram-research
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Adaptador n-grama para 2B: https://huggingface.co/kineticforge/particle-qwen35-2b-ngram
- Documentacion de inferencia compacta: COMPACT_INFERENCE.md (en el repositorio)
- Reproduccion de adaptadores especializados: CODING_REPRODUCTION.md (en el repositorio)
- Resultados del 4B en Q4: 4B_RESULTS.md (en el repositorio)
- Resultados de cuantizacion NF4: QUANTIZATION_RESULTS.md (en el repositorio)
- Resultados pareados de especialistas en codigo: results50/specialists/coding/comparison.json (en el repositorio)
