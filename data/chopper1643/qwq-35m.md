# Chopper1643/QwQ-35M

## Resumen

QwQ-35M es un modelo de lenguaje experimental de aproximadamente 35 millones de parametros, desarrollado por Chopper1643 (con direccion declarada de ChatGPT-6) y publicado bajo licencia Apache 2.0. Se trata de un transformer decoder-only causal entrenado desde cero, con inicializacion aleatoria y sin pesos preentrenados de Llama, Qwen ni de ningun otro modelo existente. Su objetivo declarado no es actuar como asistente convencional, sino explorar una personalidad conversacional deliberadamente caotica, con ingles roto, respuestas inusuales y razonamiento impredecible.

El modelo emplea un tokenizador ByteLevel BPE propio de unos 32.000 tokens y una longitud de contexto de 2.048 tokens. El checkpoint documentado corresponde a la configuracion V6, tras 10.800 pasos de entrenamiento en FP32, con una tasa de aprendizaje de 3e-5. El repositorio ocupa aproximadamente 0,1 GB en formato safetensors y es compatible con la libreria transformers.

Su relevancia es acotada: no compite con modelos de proposito general, sino que sirve como caso de estudio de modelado de personalidad a escala reducida, experimentacion educativa y analisis del comportamiento de modelos pequenos entrenados desde cero. No se han publicado resultados de benchmarks estandarizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, modelo de lenguaje causal |
| Parametros totales | Aproximadamente 35 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles (el autor lo describe como "broken English") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

QwQ-35M es un transformer decoder-only con objetivo de modelado de lenguaje causal. El autor indica que fue inicializado de forma aleatoria y entrenado desde cero, sin reutilizar pesos de modelos preentrenados. El tokenizador es un ByteLevel BPE personalizado de aproximadamente 32.000 tokens, con tokens especiales dedicados. La configuracion de arquitectura reportada en la model card incluye el tamano de parametros y el vocabulario, pero el resto de hiperparametros de la red (numero de capas, dimension oculta, cabezas de atencion) no esta disponible en la informacion proporcionada.

El entrenamiento se realizo en FP32 sin precision mixta, con tasa de aprendizaje 3e-5 en la configuracion V6 y un checkpoint documentado a 10.800 pasos. El optimizador, el hardware y la duracion total del entrenamiento no estan documentados. Los datos de entrenamiento proceden de un dataset conversacional desarrollado manualmente, que incluye discusiones sobre IA y tecnologia, temas cotidianos, ejemplos de dialogo entre usuario y QwQ y patrones conversacionales orientados a la personalidad. La mayor parte de los datos proviene de FineWeb y de generacion con IA (Claude, GPT y DeepSeek). No se documenta el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, con un estilo deliberadamente informal y roto.
- Interacciones de tipo dialogo con formato de turnos usuario/QwQ.
- Generacion de respuestas cortas cuando se configura adecuadamente (el autor recomienda `max_new_tokens=40`, `temperature=0.7`, `top_p=0.9` y `repetition_penalty=1.3`).
- Exploracion de personalidad y consistencia de personaje en modelos pequenos.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- No dispone de capacidades multimodales (vision, audio) ni de modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles; no se documentan otros idiomas.

## Casos de uso

- Experimentacion academica sobre modelado de personalidad: el modelo permite estudiar como un transformer de 35M entrenado desde cero puede adquirir un estilo conversacional reconocible, sirviendo como base para trabajos sobre consistencia de personaje en modelos pequenos.
- Educacion en entrenamiento de LLM: por su tamano reducido y su entrenamiento desde cero con tokenizador propio, es util para ilustrar el pipeline completo de tokenizacion, preentrenamiento y evaluacion cualitativa en cursos y talleres.
- Generacion de texto creativo y experimental: puede emplearse para producir dialogos con un tono impredecible y humoristico, adecuado para prototipos de entretenimiento o narrativa experimental donde no se requiere precision factual.
- Investigacion sobre repeticion y coherencia: el autor documenta problemas de repeticion y coherencia, lo que convierte al modelo en un banco de pruebas para estudiar tecnicas de mitigacion (penalizacion de repeticion, ajuste de temperatura, decodificacion) en modelos muy pequenos.
- Prototipado rapido de interfaces conversacionales: al ocupar unos 0,1 GB y cargarse con transformers, puede integrarse en demos locales de chat para validar interfaces de usuario antes de conectar un modelo mayor.
- Fine-tuning posterior como ejercicio: el autor permite experimentar con entrenamiento adicional; un investigador podria reentrenar el modelo sobre un corpus especifico para estudiar como cambia el estilo y la coherencia con datos nuevos.
- Analisis de sesgos en datos generados por IA: al entrenarse con datos de FineWeb y generaciones de Claude, GPT y DeepSeek, puede usarse para estudiar que sesgos y artefactos se heredan de esas fuentes en un modelo pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La evaluacion descrita por el autor es exclusivamente cualitativa, mediante prompts conversacionales informales y pruebas manuales centradas en consistencia de personalidad, calidad de respuesta, repeticion y capacidad de producir respuestas cortas.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 35M de parametros en FP32, los pesos ocupan del orden de 140 MB; en FP16 o BF16, unos 70 MB. La VRAM total depende del contexto (2.048 tokens) y del tamano de lote, pero en la practica es inferior a 1 GB en configuraciones habituales.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GPU integrada con suficiente memoria pueden ejecutarlo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 1 GB de VRAM libre, y tambien en CPU.
- Opciones de despliegue: la model card documenta el uso con `transformers` (`AutoTokenizer` y `AutoModelForCausalLM`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput estimados: no disponibles. El autor no publica mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QwQ-35M | ~35M | 2.048 tokens | Desde cero, inicializacion aleatoria | Apache 2.0 | Hugging Face (transformers, safetensors) |
| GPT-2 small | 124M | 1.024 tokens | Preentrenado en WebText | MIT | Hugging Face, ampliamente disponible |
| SmolLM-135M | 135M | 2.048 tokens | Preentrenado en corpus web curado | Apache 2.0 | Hugging Face |
| TinyStories-33M | ~33M | 512-1.024 tokens (segun variante) | Entrenado en dataset sintetico TinyStories | MIT (segun variante) | Hugging Face |

La comparativa es aproximada: QwQ-35M es un experimento de personalidad conversacional, mientras que los modelos citados se orientan a generacion general o a tareas especificas de investigacion. No se dispone de benchmarks comparativos publicados para QwQ-35M.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo genera informacion incorrecta o sin sentido con frecuencia y no debe usarse para respuestas factuales fiables.
- Puede tener dificultades con instrucciones complejas y su consistencia conversacional es limitada.
- Puede producir texto repetitivo; el autor recomienda `repetition_penalty=1.3` para mitigarlo.
- Conocimiento general y capacidades de razonamiento muy limitadas por el tamano (35M) y por el entrenamiento desde cero.
- Los datos de entrenamiento pueden contener sesgos; no se documenta ninguna evaluacion de sesgos.
- El ingles generado es deliberadamente "roto", lo que lo hace inadecuado para produccion en aplicaciones que requieran correccion linguistica.
- No apto para asistencia profesional, toma de decisiones criticas ni asesoramiento medico, legal o financiero.
- La licencia Apache 2.0 permite uso comercial, pero las limitaciones tecnicas hacen que el uso en produccion no sea recomendable.
- No se documentan el optimizador, el hardware de entrenamiento ni el impacto ambiental, lo que dificulta la reproducibilidad.
- El modelo fue creado en diciembre de 2026 segun los metadatos del repositorio; la informacion sobre su ecosistema y mantenimiento es minima (0 descargas, 0 likes en el momento de la consulta).

## Enlaces

- Hugging Face: https://huggingface.co/Chopper1643/QwQ-35M
- Paper: no disponible
- Demo: no disponible
- Repositorio adicional: no disponible
