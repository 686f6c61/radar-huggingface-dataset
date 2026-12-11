# lamm-mit/cephalo-silk-spider-lora

## Resumen

Cephalo-Silk Spider es un adaptador LoRA de tipo PEFT concebido para el ajuste fino de un modelo vision-lenguaje sobre preguntas y respuestas (QA) de propiedades de proteinas, en concreto de seda de arana. Lo desarrolla el grupo lamm-mit (Laboratorio de Materiales Multiescala del MIT) y parte del checkpoint base `lamm-mit/Cephalo-Llama-3.2-11B-Vision-Instruct-128k`, un modelo multimodal construido sobre la arquitectura Llama 3.2 Vision (mllama) con 11.000 millones de parametros y una ventana de contexto de 128.000 tokens.

El adaptador acompana al manuscrito *Cephalo-Silk: Protein Image-Property Analysis through General-to-Spider Vision-Language Adaptation* y su objetivo es especializar un modelo generalista de vision-lenguaje en la lectura de representaciones estructurales de proteinas y en la prediccion de propiedades fisicoquimicas a partir de imagenes. Es un experimento de investigacion academica, no un modelo listo para produccion: la propia model card lo etiqueta como candidato de publicacion privado con verificaciones de licencia, carga e inferencia pendientes.

Su relevancia ahora mismo es metodologica: demuestra el patron de adaptacion "general a especifico" mediante LoRA de rango bajo (r=8, alpha=16) sobre un VLM grande, y publica un banco de pruebas reproducible con respuestas guardadas, scripts de puntuacion y sumas de comprobacion de los pesos del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base multimodal mllama (Llama 3.2 Vision) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 11.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (redistribucion y terminos pendientes de revision) |
| Formato de pesos | safetensors (adaptador PEFT) |
| Rango y alpha de LoRA | r=8, alpha=16 |
| Checkpoint de entrenamiento | checkpoint-13720 |
| SHA-256 de los pesos | 2ef12f806e7e6a74f37cbac2b581d6df0438208276b25f93b8ac854d56e5e168 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Cephalo-Llama-3.2-11B-Vision-Instruct-128k, un transformer multimodal de la familia mllama que combina un codificador de vision con un decodificador de lenguaje de 11.000 millones de parametros y contexto de 128.000 tokens. El ajuste fino se realiza mediante LoRA con rango 8 y alpha 16, lo que mantiene un numero muy reducido de parametros entrenables y un repositorio de apenas 0,1 GB. El adaptador se entrena a partir del checkpoint historico `checkpoint-13720` del modelo base original.

El entrenamiento se centra exclusivamente en seda de arana ("spider-silk-only") dentro de un flujo de adaptacion de general a especifico: se parte de un VLM ya instruido y se especializa en tareas de QA sobre imagenes de estructuras proteicas. La model card no detalla el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos deben consultarse en el repositorio de benchmark. La evaluacion reportada se basa en exactitud de etiquetas cortas estrictas, que incluye el cumplimiento de formato y no mide comprension mecanistica. El autor advierte explicitamente que las representaciones estructurales renderizadas no son mediciones experimentales de propiedades fisicoquimicas derivadas de la secuencia.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre propiedades de proteinas de seda de arana a partir de imagenes estructurales.
- Razonamiento multimodal imagen-texto: interpreta representaciones visuales de estructuras proteicas y las relaciona con propiedades moleculares.
- Capacidad heredada del modelo base para descripcion de imagenes y dialogos multi-turno con contexto largo (128.000 tokens).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking explicito: no disponible; la model card no menciona etiquetas think.

## Casos de uso

- Analisis de estructuras proteicas en investigacion de materiales: dado un render de la estructura de una proteina de seda, el adaptador responde preguntas sobre propiedades fisicoquimicas asociadas, sirviendo como herramienta de cribado preliminar en el laboratorio.
- Reproduccion de experimentos academicos: el repositorio de benchmark incluye respuestas guardadas y scripts de puntuacion, de modo que otros grupos pueden replicar la evaluacion de exactitud de etiquetas cortas con los mismos pesos verificados por SHA-256.
- Prototipado de asistentes cientificos multimodales: el adaptador demuestra como especializar un VLM de 11.000 millones de parametros con LoRA de rango 8, un patron reutilizable para otros dominios cientificos con pocos recursos de computo.
- Exploracion de tecnicas de adaptacion general a especifico: util para investigadores que estudien el efecto del ajuste fino de bajo rango sobre tareas de vision-lenguaje en dominios cientificos acotados.
- Docencia y formacion en IA aplicada a biologia estructural: sirve como ejemplo practico de carga de adaptadores PEFT sobre modelos mllama con su procesador compatible.
- Evaluacion comparativa de VLMs en dominios cientificos: el banco de pruebas permite medir la degradacion o mejora de un modelo generalista al especializarlo en un subconjunto estrecho de proteinas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una metrica de exactitud de etiquetas cortas estrictas, pero no incluye cifras numericas ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el adaptador ocupa 0,1 GB, pero requiere cargar el modelo base de 11.000 millones de parametros.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del modelo base, se situaria en el rango de GPUs de centro de datos (A100, H100) o GPUs de consumo de gama alta con cuantizacion, aunque el autor no lo confirma.
- Compatibilidad con GPU de consumo: no confirmada; depende del modelo base y de la cuantizacion, no documentada.
- Opciones de despliegue: la model card indica el uso de `peft.PeftModel.from_pretrained` con el modelo base mllama y su procesador compatible. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La validacion de carga e inferencia esta explicitamente sin completar segun el autor.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA para QA de proteinas sobre VLMs) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Estado de publicacion: la model card original lo describe como candidato de publicacion privado con permisos de redistribucion, licencia, terminos upstream y liberacion publica pendientes de revision.
- Validacion incompleta: la carga del modelo y la validacion de inferencia no estan confirmadas segun el autor.
- Licencia no disponible: no se puede garantizar el uso comercial; los terminos del modelo base y del adaptador estan sin confirmar.
- Ambito muy restringido: entrenado solo con seda de arana, por lo que su generalizacion a otras proteinas es incierta.
- Metrica limitada: la exactitud de etiquetas cortas estrictas incluye cumplimiento de formato y no mide comprension mecanistica.
- Riesgo de alucinacion: como VLM generativo, puede producir propiedades plausibles pero no verificadas; las imagenes estructurales no son mediciones experimentales.
- Sesgos e idiomas: no documentados en la informacion disponible.
- Caveat de produccion: no debe desplegarse en entornos productivos sin validacion previa de licencia, carga e inferencia.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/lamm-mit/cephalo-silk-spider-lora
- Adaptador original de Wei Lu: https://huggingface.co/wlululu/cephalo-silk-spider-lora/tree/5fe2633d676528707f85ee9150e670a1718f150b
- Modelo base: https://huggingface.co/lamm-mit/Cephalo-Llama-3.2-11B-Vision-Instruct-128k
- Repositorio de benchmark: https://github.com/lamm-mit/cephalo-silk-protein-qa
- Repositorio de benchmark (original, privado hasta aprobacion): https://github.com/wlululu/cephalo-silk-protein-qa
