# gandharvk422/gemma-2-2B-it-thinking-function-calling-v0

## Resumen

`gemma-2-2B-it-thinking-function-calling-v0` es un ajuste fino (SFT) del modelo instructivo `google/gemma-2-2b-it` de Google, publicado por el usuario `gandharvk422`. El objetivo declarado en el nombre del repositorio es dotar al modelo base de capacidades de razonamiento explicito (etiquetas think) y de llamada a funciones (function calling), partiendo de la arquitectura Gemma 2 de 2.000 millones de parametros. El entrenamiento se ha realizado con TRL (version 1.20.0) y Transformers 5.27.1, lo que lo encuadra en el ecosistema estandar de Hugging Face.

El modelo es relevante como ejemplo de adaptacion de un modelo pequeno y abierto (licencia Gemma) a tareas de agentes y tool calling, un caso de uso que normalmente exige modelos de mayor tamano. Al estar construido sobre Gemma 2 2B, hereda su ventana de contexto de 8.192 tokens y su soporte multilingue, pero las capacidades especificas de razonamiento y function calling no estan documentadas con benchmarks ni datos de evaluacion en la informacion disponible.

El repositorio es muy reciente (creado el 27 de diciembre de 2026), sin descargas ni likes, y el autor no ha publicado detalles sobre el dataset de entrenamiento, hiperparametros ni licencia especifica mas alla del campo `licence: license` sin desarrollo. Debe tratarse como un experimento preliminar (version v0) mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2, con atencion alternada local/global y logit soft-capping), segun el modelo base `google/gemma-2-2b-it` |
| Parametros totales | 2.000 millones (modelo base, no confirmado en la ficha) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (heredada del modelo base, no confirmada en la ficha) |
| Tipos de cuantizacion | No disponible (no se indican cuantizaciones pregeneradas; el repo pesa 1,3 GB, coherente con pesos en safetensors de precision reducida o bfloat16 parcial) |
| Idiomas soportados | No disponibles (Gemma 2 base soporta principalmente ingles y varios idiomas europeos, no confirmado en la ficha) |
| Licencia | No disponible (la model card incluye `licence: license` sin especificar; el modelo base Gemma esta sujeto a Gemma Terms of Use) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Modelo base | google/gemma-2b-it (google/gemma-2-2b-it) |
| Metodo de entrenamiento | SFT (supervised fine-tuning) con TRL |
| Tarea (pipeline) | No disponible |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-2-2b-it`, un transformer decoder-only denso de 2B parametros de la familia Gemma 2. Gemma 2 incorpora atencion alternada entre capas locales (ventana deslizante) y globales, junto con logit soft-capping para estabilizar el entrenamiento. El ajuste realizado sobre esta base es un SFT (fine-tuning supervisado) con TRL, orientado segun el nombre del repo a two tareas: habilitar un modo de razonamiento con etiquetas think y soportar function calling.

No se han publicado datos sobre el dataset de entrenamiento (numero de tokens, composicion, proporciones de ejemplos de tool calling frente a razonamiento, fuentes), ni sobre hiperparametros, epochs o si se aplico alguna tecnica de regularizacion o RLHF/DPO posterior. Las unicas referencias tecnicas son las versiones de framework: TRL 1.20.0, Transformers 5.27.1, PyTorch 2.14.1+cu126, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Generacion de texto conversacional en formato instructivo (heredada de `gemma-2-2b-it`).
- Razonamiento explicito mediante etiquetas think (declarado en el nombre del modelo, sin documentacion adicional).
- Function calling / tool calling (declarado en el nombre del modelo, sin esquema de herramienta especificado).
- Capacidad de agentes y razonamiento multi-paso (presumiblemente ligada al modo think y al function calling, no verificado).
- Capacidades multilingues: no disponibles (depende del modelo base, no documentadas en la ficha).
- Capacidades de codigo y matematicas: no disponibles de forma especifica (heredadas del modelo base, no evaluadas).
- Vision y audio: no soportadas (el modelo base es solo texto).
- Compatibilidad con endpoints de Hugging Face (etiqueta `endpoints_compatible`).

## Casos de uso

- Prototipado de agentes con tool calling en local: el modelo puede usarse como base para experimentos de llamada a funciones en un entorno de desarrollo con pocos recursos, al tener solo 2B parametros y caber en GPU de consumo.
- Razonamiento previo a la respuesta en asistentes: el modo think permite generar cadenas de razonamiento antes de la respuesta final, util en tareas de resolucion de problemas sencillos con trazabilidad del proceso.
- Integracion en pipelines de CI/CD para generacion de codigo y comandos: mediante function calling se puede invocar herramientas externas (ejecutar tests, consultar APIs) en flujos automatizados, aunque el rendimiento real no esta evaluado.
- Educacion y demostraciones: modelo ligero para mostrar en talleres como se ajusta un LLM pequeno para razonamiento y uso de herramientas con TRL.
- Chatbot de bajo coste en entornos con GPU limitada: con 2B parametros y contexto de 8K tokens, puede gestionar conversaciones multi-turno en hardware modestero siempre que la calidad sea suficiente (no verificada).
- Evaluacion comparativa de tecnicas de SFT: sirve como referencia v0 para medir el impacto de anadir modos de razonamiento y function calling a un modelo base instructivo.
- Investigacion sobre alineacion de modelos pequenos: permite estudiar como un SFT dirigido modifica el comportamiento de Gemma 2 2B en tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB en bfloat16/fp16 (2B parametros), ~2,5-3 GB en cuantizacion de 8 bits y ~1,5-2 GB en cuantizacion de 4 bits (estimaciones basadas en el tamano del modelo base, no confirmadas para esta ficha).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM en precision completa (RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4); para cuantizacion 4 bits, GPUs de 4-6 GB pueden ser suficientes.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060 Ti 16 GB, RTX 4070 y superiores; tambien en GPUs integradas o Apple Silicon con memoria unificada mediante llama.cpp u Ollama.
- Opciones de despliegue: transformers (pipeline, con `device_map="auto"`), vLLM, TGI, Ollama y llama.cpp (requieren conversion a GGUF, no incluida en el repo), y endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gandharvk422/gemma-2-2B-it-thinking-function-calling-v0 | 2B (base) | 8.192 (base) | No disponible | HF (0 descargas, 0 likes) | SFT con TRL sobre gemma-2-2b-it; sin benchmarks |
| google/gemma-2-2b-it | 2B | 8.192 | Gemma Terms of Use | HF (modelo oficial) | Modelo instructivo base, ampliamente evaluado |
| Qwen2.5-1.5B-Instruct (referencia) | 1.5B | 32.768 | Apache 2.0 (modelo base Qwen2.5) | HF | Soporta function calling y contexto mayor; datos no verificados aqui |
| Llama 3.2 3B Instruct (referencia) | 3B | 128K | Llama 3.2 Community License | HF | Mayor contexto y soporte de tool calling oficial; datos no verificados aqui |

## Limitaciones y advertencias

- El modelo es una version v0 sin descargas ni evaluaciones publicas: no hay evidencia de que el function calling o el modo think funcionen de forma fiable.
- No se documenta el dataset de entrenamiento, por lo que no se puede evaluar cobertura de herramientas, idiomas ni sesgos introducidos en el SFT.
- Riesgo de alucinacion alto en modelos de 2B, especialmente en tool calling (nombres de funciones inventados, argumentos mal formados). No hay evaluacion de tasas de acierto.
- Contexto limitado a 8.192 tokens (heredado del base), insuficiente para documentos largos o conversaciones muy extensas.
- La licencia no esta explicitada en la ficha; el modelo base Gemma esta sujeto a Gemma Terms of Use, que imponen restricciones de uso comercial y de redistribucion. Conviene verificar la licencia aplicable antes de uso comercial.
- La ficha incluye `licence: license` sin detallar, lo que no es una declaracion de licencia valida.
- No se han publicado cuantizaciones ni conversiones a GGUF; el despliegue en llama.cpp/Ollama requiere conversion manual.
- El modelo usa etiquetas think propias del ajuste; la compatibilidad con clientes que no esperen esas etiquetas puede requerir procesado adicional.
- Al ser un modelo pequeno (2B), su rendimiento en tareas complejas de razonamiento o codigo sera inferior al de modelos de 7B o mas, incluso con el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gandharvk422/gemma-2-2B-it-thinking-function-calling-v0
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Repositorio TRL: https://github.com/huggingface/trl
- Citacion TRL (BibTeX) incluida en la model card: von Werra et al., 2020, https://github.com/huggingface/trl
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion disponible.
