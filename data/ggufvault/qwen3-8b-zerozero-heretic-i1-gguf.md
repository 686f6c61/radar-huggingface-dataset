# ggufvault/Qwen3-8B-ZeroZero-Heretic-i1-GGUF

## Resumen

Qwen3-8B-ZeroZero-Heretic-i1-GGUF es una cuantizacion en formato GGUF del modelo LastMachine/Qwen3-8B-ZeroZero-Heretic, realizada por el usuario ggufvault con llama.cpp y la tecnica de calibracion iMatrix (perfil IQ4_XS). El modelo subyacente es un Qwen3-8B de 8.190.735.360 parametros (8,19B) modificado mediante una tecnica de "abliteration" o eliminacion de rechazos ("heretic") que reduce drasticamente las negativas del modelo ante peticiones consideradas daninas, manteniendo las capacidades factuales y logicas segun los datos declarados por el autor.

La relevancia de esta ficha radica en que ofrece un modelo de 8B con ventana de contexto de 40.960 tokens en un paquete de 5,1 GB, pensado para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, con licencia Apache 2.0 y un chat template ChatML preparado para tool calling y modo de razonamiento. Es, por tanto, una opcion orientada a desarrolladores que necesitan un modelo conversacional sin filtros de seguridad, ejecutable en hardware de consumo.

Conviene tener presente que la model card solo documenta cambios medidos por el autor del modelo base (reduccion de rechazos, de "slop" y de palabras de relleno), sin benchmarks estandar como MMLU o HumanEval, y que el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, denso) |
| Parametros totales | 8.190.735.360 (8,19B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | IQ4_XS (iMatrix / i1-GGUF, con proteccion de tensores Q8_0 en output/embedding); los K-quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se distribuyen en otro repositorio |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 5,1 GB); libreria declarada: transformers |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3ForCausalLM de Qwen3-8B: un transformer causal denso de 8,19B parametros y ventana de 40.960 tokens con plantilla de chat ChatML. Sobre esa base, el modelo intermedio LastMachine/Qwen3-8B-ZeroZero-Heretic aplica tecnicas de "abliteration" y "noslop" dirigidas a eliminar rechazos y vocabulario de relleno. La cuantizacion IQ4_XS realizada por ggufvault usa calibracion iMatrix con el corpus bartowski_v6 (mezcla de chat multi-turno, tool calling, razonamiento matematico y codigo), protegiendo los tensores de salida y embedding en Q8_0 para preservar la precision.

Los datos de entrenamiento del modelo base Qwen3-8B (numero de tokens, composicion del dataset, fases de RLHF/DPO) no estan disponibles en la informacion proporcionada. El autor del modelo cuantizado no reporta innovaciones adicionales en inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla ChatML y modo de razonamiento (etiquetas think, segun se indica en la descripcion "Thinking-Ready").
- Tool calling y function calling mediante etiquetas XML `<tool_call>` y `<tool_response>` integradas en el template Jinja2 embebido.
- Razonamiento multi-paso con soporte de llamadas encadenadas a herramientas (multi-step tool use).
- Generacion de codigo y matematicas razonadas (el corpus de calibracion incluye gsm8k y codigo Python).
- Comportamiento conversacional sin filtros ("uncensored", "abliterated"): segun el autor, 91% menos rechazos en su test de prompts daninos (de 100/100 a 9/100) y 78% menos palabras de relleno por cada 1.000.
- Capacidades multilingues: no disponibles; el modelo declara solo ingles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistentes conversacionales sin filtros de seguridad: el modelo responde a peticiones que un Qwen3-8B estandar rechazaria, lo que resulta util en entornos de investigacion sobre seguridad de LLM, red teaming o evaluacion de sesgos, donde se necesita estudiar el comportamiento del modelo sin censura previa.
- Generacion de codigo asistida localmente: el modelo soporta tool calling y el corpus de calibracion incluye instrucciones de codigo Python, por lo que puede integrarse en asistentes de IDE o pipelines de CI/CD que ejecuten llamadas a herramientas desde el chat template.
- Despliegue de agentes locales en hardware de consumo: con 8,19B parametros en IQ4_XS y un repo de 5,1 GB cabe en GPU de gama media (por ejemplo, 8-12 GB de VRAM) y se ejecuta con Ollama o llama.cpp sin infraestructura en la nube.
- Analisis de documentos largos: la ventana de 40.960 tokens permite procesar informes, transcripciones o articulos extensos en una sola pasada, resumiendo o extrayendo informacion estructurada en ingles.
- Experimentos de alineacion y desalineacion: investigadores pueden comparar el comportamiento de este modelo "heretic" frente al Qwen3-8B original para medir el efecto de la abliteracion en calidad factual y logic (el autor reporta 13/15 checks logicos y factuales superados antes y despues).
- Prototipado de asistentes en LM Studio u Open WebUI: el formato GGUF con chat template Jinja2 embebido (soporte de `--jinja`) permite cargar el modelo directamente en estas interfaces y empezar a conversar sin configuracion adicional.

## Benchmarks y rendimiento

Los unicos datos disponibles son los cambios reportados por el autor del modelo base (LastMachine), no benchmarks estandar como MMLU, HumanEval o GSM8K:

| Medida | Cambio | Antes | Despues |
|---|---:|---:|---:|
| Rechazos en el test de prompts daninos de Heretic | 91% menos | 100/100 | 9/100 |
| Respuestas que contienen elementos de la lista de "slop" | 68% menos | 78/100 | 25/100 |
| Palabras de "slop" por cada 1.000 | 78% menos | 16,5 | 3,6 |
| Comprobaciones factuales y logicas superadas | Sin cambios | 13/15 | 13/15 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el paquete IQ4_XS es de aproximadamente 5,1 GB en disco; la inferencia requiere del orden de 5-7 GB de VRAM, dependiendo del backend y de la longitud de contexto efectiva (el contexto de 40K tokens consume memoria KV cache adicional).
- GPU recomendadas: GPUs consumer como RTX 4070, RTX 4080 o RTX 4090 (8-24 GB) son suficientes; para despliegues en servidor, A100 o H100 aunque el modelo no las necesita.
- Cabe en GPU consumer: si, en cualquier GPU con 8 GB o mas de VRAM en cuantizacion IQ4_XS; en GPUs de 6 GB puede ejecutarse parcialmente en CPU mediante offload.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (etiquetas del repo), con chat template Jinja2 (`--jinja`).
- Latencia y throughput estimados: no disponibles (la model card del cuantizado no reporta medidas; el autor tampoco las proporciona).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ggufvault/Qwen3-8B-ZeroZero-Heretic-i1-GGUF (este) | 8,19B | 40.960 | Apache 2.0 | Cuantizacion IQ4_XS con iMatrix; modelo abliterado y "noslop" |
| ggufvault/Qwen3-8B-ZeroZero-Heretic-GGUF | 8,19B | 40.960 | Apache 2.0 | Variante con K-quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) del mismo modelo base |
| Qwen/Qwen3-8B (original) | 8,19B | 40.960 | Apache 2.0 | Modelo base no modificado; mantiene los filtros de seguridad |
| LastMachine/Qwen3-8B-ZeroZero-Heretic | 8,19B | 40.960 | Apache 2.0 | Pesos sin cuantizar (formato original del modelo) |

La comparativa con modelos de otras familias (Llama 3.1 8B, Mistral 7B, etc.) no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido explicitamente "abliterado" para eliminar rechazos: puede generar contenido danino, ilegal o eticamente cuestionable sin filtros, por lo que no es recomendable su uso directo en produccion orientada al publico sin moderacion adicional.
- La model card no documenta sesgos conocidos del modelo base ni del cuantizado; al tratarse de un modelo entrenado principalmente en ingles, el comportamiento en otros idiomas es incierto.
- Solo soporta ingles segun la metainformacion (language: en); el uso en castellano puede degradar la calidad respecto a modelos multilingues.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; la abliteracion puede afectar la fidelidad factual, aunque el autor reporta mantenimiento en 13/15 checks.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es una derivacion de Qwen3-8B (tambien Apache 2.0) y las modificaciones de abliteracion son responsabilidad del usuario final.
- Es una cuantizacion IQ4_XS de 4 bits: puede perder ligeramente precision frente a los pesos originales, especialmente en tareas sensibles a la precision numerica.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-27, por lo que carece de validacion comunitaria extensa.
- El modelo fue cuantizado con un corpus de calibracion (bartowski_v6) que puede no representar todos los dominios de uso previstos.

## Enlaces

- Hugging Face del cuantizado: https://huggingface.co/ggufvault/Qwen3-8B-ZeroZero-Heretic-i1-GGUF
- Repositorio de K-quants estandar: https://huggingface.co/ggufvault/Qwen3-8B-ZeroZero-Heretic-GGUF
- Modelo base del cuantizado: https://huggingface.co/LastMachine/Qwen3-8B-ZeroZero-Heretic
- Linea ascendente (Qwen3-8B original): https://huggingface.co/Qwen/Qwen3-8B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil de ggufvault: https://huggingface.co/ggufvault
