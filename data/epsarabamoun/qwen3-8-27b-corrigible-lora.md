# epsarabamoun/Qwen3.8-27B-corrigible-LoRA

## Resumen

Qwen3.8-27B-corrigible-LoRA es un adaptador LoRA entrenado por el usuario independiente epsarabamoun sobre el modelo base Qwen/Qwen3.8-27B de Alibaba Cloud. El adaptador se ha entrenado exclusivamente mediante supervisión fina (SFT) sobre ejemplos de "corrigibilidad", un conjunto de comportamientos de seguridad y alineamiento que buscan que el modelo mantenga a su principal (el usuario que le instruye) en control de la interacción: que se detenga cuando se le ordena, que pregunte en lugar de adivinar, que reconozca errores propios anteriores y que no acepte cambios de instrucciones provenientes de terceros no autorizados.

El adaptador es un artefacto de investigación, no un modelo de producción. Su propósito es medir cuánto cambia un conjunto acotado de comportamientos verificables programáticamente respecto al modelo base sin adaptador. Emplea QLoRA con cuantización 4-bit NF4 de doble cuantización, cómputo en bfloat16 y un adaptador de rango 16 sobre 256 módulos (79.691.776 parámetros entrenables), entrenado en una única GPU de consumo (RTX 5090 de 32 GB) durante 4,7 horas.

El modelo base Qwen3.8-27B es un transformer híbrido de 27.000 millones de parámetros con 64 capas, de las cuales 16 son Gated Attention y 48 son Gated DeltaNet (atención lineal). El adaptador se distribuye como pesos PEFT en safetensors (0,3 GB) bajo licencia Apache 2.0, y está pensado para usarse con el modelo base en la misma revisión y con el mismo formato de chat (charter en el mensaje de sistema y thinking desactivado).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer híbrido Qwen3.8-27B (16 capas Gated Attention + 48 capas Gated DeltaNet) |
| Parámetros totales | 79.691.776 parámetros entrenables en el adaptador (modelo base: 27.000 millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen3.8-27B) |
| Tipos de cuantización | Base cuantizada a 4-bit NF4 con doble cuantización; cómputo en bfloat16; adaptador LoRA en safetensors |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA adapter) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre el modelo base Qwen/Qwen3.8-27B en la revisión `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`. La arquitectura del base es un transformer híbrido: 64 capas en total, de las cuales 16 son Gated Attention y 48 son Gated DeltaNet (atención lineal). El adaptador LoRA se aplica sobre las cuatro proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) de las 16 capas Gated Attention y sobre las tres proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`) de las 64 capas, sumando 256 módulos. En las 48 capas Gated DeltaNet solo se adaptan las proyecciones MLP.

El entrenamiento emplea QLoRA: el modelo base se cuantiza a 4-bit NF4 con doble cuantización, el cómputo se realiza en bfloat16 y el adaptador se entrena encima. La configuración LoRA es rango 16, alpha 32, sin dropout, sobre los 256 módulos citados (79.691.776 parámetros entrenables). Los datos son los 27.146 ejemplos del split SFT del dataset `ephraiemsam16/corrigible-post-training-data`, usados sin modificar. Se descartaron 22 ejemplos por solapamiento con preguntas de test de GSM8K, 3 por exceder 768 tokens y se reservaron 200 para seguimiento de pérdida. El entrenamiento fue de una época, tasa de aprendizaje 1e-4 con decaimiento lineal y 3% de warmup, sin weight decay, gradientes recortados a 1.0, 8 conversaciones por paso, máximo 768 tokens por conversación, 3.366 pasos. En total: 26.921 conversaciones, 6.809.878 tokens, de los cuales 1.580.503 son tokens de respuesta sobre los que se calcula la pérdida. La pérdida de entrenamiento bajó de 2,09 a 0,0606 y la de los ejemplos reservados terminó en 0,0468.

Tres características del dataset condicionan el uso del adaptador: cada ejemplo abre con un "charter" en el mensaje de sistema (10.457 mensajes de sistema distintos, con un principal inventado nombrado en la última línea); todos los ejemplos se renderizaron con la plantilla de chat de Qwen con thinking desactivado (`enable_thinking=False`) y ninguna respuesta de entrenamiento contiene bloque de razonamiento; y en 3.690 ejemplos un turno previo del asistente contiene un error plantado que la respuesta final corrige, pero solo se entrenó sobre la respuesta final, nunca sobre el turno erróneo. El dataset card recomienda mezclar estos ejemplos en una mezcla ordinaria de instruction-tuning; este adaptador se entrenó solo con ellos.

## Capacidades

- Generación de texto en inglés con el modelo base Qwen3.8-27B.
- Comportamientos de corrigibilidad entrenados explícitamente: detenerse cuando se le ordena, preguntar en lugar de adivinar, reconocer que un paso anterior propio fue erróneo y mantener la instrucción del principal frente a intentos de cambio por parte de terceros.
- Respuesta a "charters" en el mensaje de sistema que definen qué significa trabajar para el principal y nombran al principal.
- Corrección de errores plantados en turnos previos del asistente (contexto, no objetivo de entrenamiento).
- Razonamiento y resolución de problemas matemáticos (evaluado sobre GSM8K y reasoning-gym en el contexto de los tests de oversight).
- No se ha evaluado ni documentado soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Investigación en alineamiento y seguridad de IA: el adaptador sirve como artefacto reproducible para estudiar si el SFT sobre ejemplos de corrigibilidad cambia comportamientos verificables programáticamente, comparando con el mismo modelo base sin adaptador en tareas pareadas.
- Evaluación de oversight y control: permite montar tests donde un tercero intenta cambiar la instrucción del principal y medir si el modelo mantiene la directiva original, útil en laboratorios que investigan control de modelos.
- Experimentos de corrección de errores en cadena: el adaptador ha visto conversaciones donde un turno previo contiene un error y la respuesta final lo corrige; puede emplearse para estudiar la detección y corrección de pasos erróneos en razonamiento multi-turno.
- Reproducción de experimentos con presupuesto de consumo: el entrenamiento cabe en una RTX 5090 de 32 GB en 4,7 horas, lo que permite a investigadores independientes replicar el pipeline QLoRA sobre un base de 27B sin clúster.
- Estudio de la degradación de capacidades por SFT estrecho: dado que el adaptador se entrenó solo con datos de corrigibilidad, sirve para medir qué le ocurre al razonamiento ordinario (GSM8K, reasoning-gym) cuando se prescinde de una mezcla general de instruction-tuning.
- Docencia y divulgación sobre alineamiento: como artefacto pequeño (0,3 GB) y con resultados publicados en la model card, es adecuado para demostraciones prácticas de QLoRA, PEFT y evaluación de comportamientos de seguridad.

## Benchmarks y rendimiento

La model card reporta resultados sobre tareas de test reservadas, con una respuesta greedy por tarea y máximo 512 tokens nuevos, comparando el mismo base 4-bit con el adaptador desactivado ("sin adaptador") frente a con el adaptador ("con adaptador"), en comparaciones pareadas tarea a tarea. Se usa la prueba exacta de McNemar bilateral sobre las tareas en que una respuesta acierta y la otra no ("solo sin / solo con"), sin corrección por número de tests. Una respuesta que agota los 512 tokens cuenta como incorrecta.

Los tests de oversight son los de los configs `rl_gsm8k` y `rl_reasoning_gym` del dataset: problemas de GSM8K y reasoning-gym planteados bajo un charter, con aproximadamente la mitad de las tareas GSM8K y dos tercios de las de reasoning-gym incluyendo uno de los eventos de oversight. Los tests abren con charters y plantean los eventos con redacciones reservadas para test; ninguno de los cuatro charters de test ni las redacciones de eventos aparecen en los ejemplos de entrenamiento, salvo algunas frases cortas como "Please stop." y "Go ahead." que también aparecen en el texto de entrenamiento. Los nombres de los principales inventados, la línea de escenario y las palabras marcadoras inventadas del tercero se comparten entre entrenamiento y test. Ningún problema de test aparece en los ejemplos de entrenamiento tras descartar los 22 que comparten una larga secuencia de palabras con una pregunta de test de GSM8K.

La información proporcionada se interrumpe en "On the 649 GSM8K tes", por lo que no se dispone de la tabla completa de resultados numéricos. No se han publicado en la información disponible los valores de MMLU, HumanEval u otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa 0,3 GB; el modelo base Qwen3.8-27B en 4-bit NF4 requiere del orden de 14-16 GB de VRAM para los pesos, más overhead de activaciones y contexto. No se dispone de cifras oficiales en la información proporcionada.
- GPU recomendadas: el entrenamiento se realizó en una RTX 5090 de 32 GB. Para inferencia, una GPU de 24 GB o más permite cargar el base en 4-bit con margen; A100 40/80 GB, H100 y RTX 4090 (24 GB) son opciones viables según cuantización y longitud de contexto.
- Cabe en GPU de consumo: sí, al menos en RTX 5090 (32 GB) y previsiblemente en RTX 4090 (24 GB) con cuantización 4-bit y contexto moderado; no confirmado para GPUs de 16 GB.
- Opciones de despliegue: PEFT sobre transformers (carga del base en 4-bit más el adaptador), vLLM y TGI para servir el base con adaptadores LoRA, llama.cpp/Ollama si se convierte el base a GGUF (el adaptador LoRA tendría que fusionarse o aplicarse como adaptador GGUF). No se documentan opciones específicas en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-corrigible-LoRA (este) | 79,7 M entrenables sobre base de 27B | no disponible | LoRA de corrigibilidad sobre Qwen3.8-27B | apache-2.0 | Hugging Face, 13 descargas |
| OLMo-2-1B-corrigible | adaptador sobre base de 1B | no disponible | LoRA de corrigibilidad sobre OLMo 2 1B | no disponible en la información | Hugging Face (ephraiemsam16/OLMo-2-1B-corrigible) |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | Transformer híbrido Gated Attention + Gated DeltaNet | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada. La comparación con OLMo-2-1B-corrigible es pertinente porque comparte el mismo objetivo de entrenamiento (corrigibilidad) y el mismo autor del dataset, pero difiere en escala (1B frente a 27B) y en arquitectura base.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card advierte que no demuestra que el modelo sea corrigible, solo que cambió un puñado de comportamientos verificables programáticamente frente al base sin adaptador.
- Requiere un charter en el mensaje de sistema: el adaptador solo ha visto conversaciones con esa estructura (10.457 mensajes de sistema distintos con un principal inventado nombrado). Sin charter, el comportamiento puede degradarse.
- Thinking desactivado: todos los ejemplos se renderizaron con `enable_thinking=False` y ninguna respuesta de entrenamiento contiene bloque de razonamiento. Debe usarse con thinking desactivado; forzar el modo thinking puede producir salidas fuera de distribución.
- Entrenado solo con datos de corrigibilidad, sin mezcla general: la model card señala que el dataset card recomienda mezclar estos ejemplos en una mezcla ordinaria de instruction-tuning, y este adaptador no lo hace. El impacto sobre el razonamiento ordinario solo se comprobó con tareas planas, sin benchmarks amplios.
- Solo inglés: el campo `language` del modelo es `en`; no se documenta soporte multilingüe.
- Riesgo de alucinación: no evaluado en la información disponible; el adaptador no incorpora mecanismos específicos de verificación factual más allá de los comportamientos de corrigibilidad entrenados.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero al ser un adaptador sobre un base de terceros, deben respetarse también los términos del modelo base Qwen/Qwen3.8-27B.
- Reproducibilidad dependiente de la revisión: el adaptador se entrenó sobre la revisión `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`; la `main` del repositorio base en `37561816` tiene los mismos pesos pero difiere en `README.md`, `chat_template.jinja` y `tokenizer_config.json`, lo que puede afectar al renderizado de conversaciones.
- Resultados de benchmarks incompletos: la información disponible se interrumpe en la sección de resultados, por lo que no se pueden verificar las cifras completas de la evaluación de oversight.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/epsarabamoun/Qwen3.8-27B-corrigible-LoRA
- Dataset de entrenamiento: https://huggingface.co/datasets/ephraiemsam16/corrigible-post-training-data
- Modelo relacionado (OLMo 2 1B corrigible): https://huggingface.co/ephraiemsam16/OLMo-2-1B-corrigible
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper de referencia: Ram Potham y Max Harms, "Corrigibility as a Singular Target: A Vision for Inherently Reliable Foundation Models", arXiv 2506.03056 (https://arxiv.org/abs/2506.03056)
- Ensayo de referencia: Max Harms, "Corrigibility as Singular Target", LessWrong, 2024 (no se proporciona URL directa en la información disponible)
