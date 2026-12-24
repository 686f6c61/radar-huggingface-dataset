# jaiyu/Qwen2.5-7B-Instruct-anxiety-lora

## Resumen

`jaiyu/Qwen2.5-7B-Instruct-anxiety-lora` es un adaptador LoRA de PEFT entrenado sobre el modelo base Qwen/Qwen2.5-7B-Instruct para una tarea muy concreta: asignar una puntuación de ansiedad en una escala de 1 a 7 a palabras individuales, siguiendo el formato de anotación del conjunto WorryWords / ratings de motivación. No es un modelo de propósito general, sino un ajuste fino especializado que reutiliza los pesos congelados de Qwen2.5-7B-Instruct y solo entrena un conjunto reducido de matrices de bajo rango.

El adaptador se ha entrenado con 2 épocas (de 3 planificadas), rango LoRA 16, alpha 32 y una tasa de aprendizaje de 1e-4, deteniéndose al observar un plateau en validación. En el conjunto de test reservado de 1.000 palabras, nunca visto durante el entrenamiento ni la selección, obtiene un MAE de 0,380, un RMSE de 0,608, una correlación de Pearson de 0,779 y una de Spearman de 0,707 frente a la media de anotadores humanos.

Su relevancia actual es metodológica: sirve como ejemplo reproducible de ajuste fino de un LLM de 7B para una tarea de regresión ordinal a partir de valoraciones humanas, con splits bloqueados y métricas de correlación explícitas, algo poco frecuente en adaptadores publicados. El tamaño del repositorio es de 0,2 GB, coherente con un adaptador LoRA y no con los pesos completos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-7B-Instruct (transformer decoder-only) |
| Parametros totales | No disponible (adaptador LoRA con r=16 sobre Qwen2.5-7B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Rango LoRA (r) | 16 |
| Alpha LoRA | 32 |
| Dropout LoRA | 0.05 |
| Tasa de aprendizaje | 1e-4 |
| Batch efectivo | 16 |
| Epocas planificadas / ejecutadas | 3 / 2 |
| Semilla | 42 |
| Tamano del repositorio | 0,2 GB |
| Descargas / likes | 33 / 0 |

## Arquitectura y entrenamiento

El adaptador se construye mediante PEFT sobre Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de 7 mil millones de parámetros del que se congelan todos los pesos y solo se entrenan matrices de bajo rango con r=16, alpha=32 y dropout 0,05. El entrenamiento emplea una tasa de aprendizaje de 1e-4, batch efectivo de 16 y semilla 42, y estaba planificado para 3 épocas, aunque se detuvo tras la época 2 al observar un plateau en validación: la época 1 alcanzó MAE 0,375 / Pearson 0,787 / Spearman 0,691, y la época 2 mejoró ligeramente a MAE 0,375 (0,3747) / Pearson 0,795 / Spearman 0,704 sobre 1.296 ejemplos de validación.

Los datos pertenecen al conjunto WorryWords / motivación, con splits bloqueados: 1.000 palabras de test quedaron fuera del entrenamiento y del proceso de selección de modelo. El prompt utilizado es el "zero-shot prompt 0" del experimento de rating de 2026-07-13 (`qwen_prompt0.json`), compuesto por un mensaje de sistema y un mensaje de usuario con `Word: <word>`, y el modelo responde con `{"<word>": <rating>}`. La selección del checkpoint se hizo comparando la MAE de validación frente a la línea base zero-shot de un experimento previo de 7B (MAE 0,780, Pearson 0,515, Spearman 0,333 sobre 778 ejemplos), lo que muestra que el LoRA reduce la MAE a menos de la mitad respecto al modelo sin ajuste. No se indica en la información disponible si se empleó RLHF, DPO o alguna técnica de alineación adicional.

## Capacidades

- Regresión ordinal sobre palabras: asigna una puntuación de ansiedad en una escala 1-7 a una palabra dada y devuelve el resultado en formato JSON `{"<word>": <rating>}`.
- Inferencia específica de la tarea de "anxiety" dentro del conjunto WorryWords / ratings de motivación.
- Mantiene el prompt zero-shot 0 del experimento original (system + user con `Word: <word>`), por lo que el comportamiento fuera de ese formato no está garantizado.
- Hereda del modelo base la posibilidad de generar texto en formato conversacional (ChatML de Qwen2.5), aunque no se documentan otras capacidades.
- Capacidades multilingües: no disponibles en la documentación del adaptador (dependen del modelo base).
- Vision, audio o tool calling: no documentadas en la información disponible para este adaptador.

## Casos de uso

- Investigación en psicología y psiquiatría: asignar puntuaciones de ansiedad automatizadas a listas de palabras extraídas de cuestionarios, foros o entrevistas, replicando el paradigma de valoración de WorryWords y acelerando la anotación manual.
- Análisis de contenido en redes sociales: puntuar términos concretos que aparecen en publicaciones para construir índices de tono ansioso por usuario, comunidad o tema, con la escala 1-7 consistente con la que usan los anotadores humanos.
- Filtro previo en pipelines de anotación: ordenar un vocabulario de cientos o miles de palabras antes de enviar solo los casos ambiguos (cerca de 4 en la escala) a revisión humana, dado el MAE de 0,380 y Pearson 0,779 en test.
- Evaluación de léxicos y diccionarios emocionales: generar puntuaciones continuas para vocabulario nuevo que no aparece en diccionarios existentes, con métricas de correlación reportadas (Spearman 0,707) para validar la calidad de la anotación.
- Como base para investigación de alineación con feedback humano: el adaptador y su protocolo de validación sirven como punto de partida reproducible para experimentos de RLHF/DPO sobre valoraciones ordinales, y de hecho el autor lo plantea como paso previo a un "reward run".
- Construcción de datasets de entrenamiento para modelos de emoción: usar el adaptador para pre-etiquetar vocabulario a gran escala y luego revisar por muestreo, amortizando el coste de anotación manual.
- Despliegue de bajo coste en investigación: el adaptador ocupa 0,2 GB y se carga sobre Qwen2.5-7B-Instruct con cuatro líneas de código (transformers + peft), lo que permite reproducir la tarea sin almacenar un modelo completo por variante experimental.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card sobre el conjunto de test reservado de 1.000 palabras (anotación humana media, escala 1-7):

| Conjunto | n | MAE | RMSE | Pearson | Spearman |
|---|---:|---:|---:|---:|---:|
| Test (1.000 palabras) | 1000 | 0.380 | 0.608 | 0.779 | 0.707 |
| Validación, época 2 (seleccionada) | 1296 | 0.375 | 0.590 | 0.795 | 0.704 |
| Validación, época 1 | 1296 | 0.375 | 0.583 | 0.787 | 0.691 |
| Referencia zero-shot 7B (experimento previo, prompt 0) | 778 | 0.780 | 1.038 | 0.515 | 0.333 |

Métricas calculadas con la misma fórmula que `jev_pipeline.metrics.compare_predictions` (comparación entre rating predicho y media de anotadores humanos). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Al ser un adaptador LoRA, la VRAM necesaria la determina el modelo base Qwen2.5-7B-Instruct, no el adaptador (0,2 GB adicionales).
- En bf16, el modelo base de 7B requiere aproximadamente 14-16 GB de VRAM para pesos, más margen para el KV cache y activaciones; en la práctica se necesitan GPUs de 24 GB (RTX 4090, L4, A10) para secuencias moderadas.
- Con cuantización de 4 bits (Qtools, AWQ o GPTQ) del modelo base, la inferencia cabe en GPUs de consumo de 8-12 GB (RTX 3070/4060 Ti/4070), aunque el adaptador LoRA debe fusionarse o cargarse en precisión consistente.
- Para entrenamiento o fine-tuning adicional del adaptador, se recomienda A100/H100 o, al menos, una GPU de 24 GB con descarga de gradientes y optimizador en memoria.
- Opciones de despliegue: transformers + peft (método documentado en la model card), fusión de LoRA y despliegue con vLLM o TGI para throughput alto, y conversión a GGUF para llama.cpp/Ollama si se fusiona con el modelo base.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- No se ha documentado el uso de decodificación especulativa ni requisitos de memoria específicos para la tarea de rating, que produce respuestas muy cortas (un JSON de unos pocos tokens).

## Comparativa con modelos similares

| Modelo | Base | Tipo | Tarea | MAE | Pearson | Spearman | Licencia | Disponibilidad |
|---|---|---|---|---:|---:|---:|---|---|
| jaiyu/Qwen2.5-7B-Instruct-anxiety-lora | Qwen2.5-7B-Instruct | LoRA (0,2 GB) | Rating ansiedad 1-7 | 0.380 | 0.779 | 0.707 | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct (zero-shot, prompt 0) | - | Modelo completo | Rating ansiedad 1-7 | 0.780 | 0.515 | 0.333 | Apache 2.0 | Hugging Face |
| Otros adaptadores WorryWords/anxiety | No disponible | LoRA | Rating 1-7 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de adaptadores comparables publicados por otros autores para la misma tarea; la comparación más informativa es frente al modelo base sin ajuste, donde el LoRA reduce la MAE un 51 % (de 0,780 a 0,380) y aumenta la correlación de Pearson en 0,26 puntos.

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado únicamente para la tarea de rating de ansiedad con la escala 1-7 y el prompt zero-shot 0; usarlo con otros formatos de entrada o para otras emociones no está validado y previsiblemente degradará la calidad.
- No es un modelo conversacional ni un asistente: no debe desplegarse como chatbot ni para generación general de texto; para eso hay que usar Qwen2.5-7B-Instruct sin el adaptador.
- Riesgo de alucinación y fuera de distribución: aunque la tarea produce un número, las palabras sin representación en los datos de entrenamiento pueden recibir puntuaciones poco fiables; el test cubre solo 1.000 palabras del dominio WorryWords.
- Sesgos: no se documentan análisis de sesgos por demografía, dominio o frecuencia léxica; el conjunto de datos y la selección de anotadores pueden introducir sesgos culturales y lingüísticos en las valoraciones.
- Idiomas: la información disponible no especifica los idiomas cubiertos por los datos de entrenamiento; no debe asumirse cobertura multilingüe aunque el modelo base la tenga.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-7B-Instruct impone sus propios términos que deben respetarse al redistribuir el adaptador o los pesos fusionados.
- Reproducibilidad: se ha detenido el entrenamiento en la época 2 por plateau, con una única semilla (42); no hay barrido de hiperparámetros ni intervalos de confianza sobre las métricas de test.
- Número bajo de descargas (33) y ausencia de likes: no hay evidencia externa de uso en producción.
- La fusión del adaptador con el modelo base para cuantización o conversión a GGUF no está documentada en la model card; hay que verificar la compatibilidad antes de desplegarlo en herramientas que no soportan PEFT en caliente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaiyu/Qwen2.5-7B-Instruct-anxiety-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Librería PEFT: https://github.com/huggingface/peft
- Librería transformers: https://github.com/huggingface/transformers
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Paper de Qwen2.5: https://arxiv.org/abs/2412.15115
- Referencia mencionada en la model card: `jev_pipeline.metrics.compare_predictions` (repositorio no enlazado en la información disponible)
- Referencia al prompt: `qwen_prompt0.json` (experimento de rating de 2026-07-13, no enlazado en la información disponible)
