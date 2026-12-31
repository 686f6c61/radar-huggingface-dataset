# ggufvault/Qwen3.5-0.8B-Base-i1-GGUF

## Resumen

Qwen3.5-0.8B-Base-i1-GGUF es un conjunto de cuantizaciones GGUF no lineales (perfil iMatrix) del modelo base Qwen/Qwen3.5-0.8B-Base, publicadas por el usuario ggufvault en Hugging Face. No es un modelo entrenado desde cero: es una redistribucion optimizada para inferencia local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con variantes IQ4_NL, IQ4_XS e IQ3_M.

El modelo subyacente pertenece a la familia Qwen3.5 de Alibaba y cuenta con 772.845.888 parametros segun los metadatos del Hub (la model card indica 873M). La arquitectura declarada es Qwen3_5ForConditionalGeneration, con plantilla de chat ChatML compatible con tool calling y con etiquetas think para modo de razonamiento. Su relevancia actual radica en que permite ejecutar un modelo de menos de mil millones de parametros en hardware de consumo, con una cuantizacion calibrada sobre un corpus mixto de chat, herramientas, codigo y matemáticas (bartowski_v6).

La licencia Apache 2.0 y el formato GGUF lo hacen adecuado para prototipado rapido, despliegues en el borde y entornos con recursos limitados, aunque al estar basado en una variante "Base" sin ajuste instructivo completo conviene revisar la calidad de las respuestas conversacionales antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, segun metadatos del Hub) |
| Parametros totales | 772.845.888 (metadatos Hub); 873M segun la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (perfil i1-GGUF con proteccion Q8_0 en tensores de salida/embedding) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el entrenamiento del modelo base; unicamente indica que la arquitectura declarada es Qwen3_5ForConditionalGeneration y que el modelo base es Qwen/Qwen3.5-0.8B-Base. El repositorio no contiene informacion sobre numero de tokens de entrenamiento, composicion del dataset original, ni si hubo fases de RLHF o DPO.

Lo que si se documenta es el proceso de cuantizacion: se aplico un perfil i1-GGUF con cuantizaciones no lineales IQ* y proteccion de tensores de salida y embeddings en Q8_0, usando el corpus de calibracion bartowski_v6 (GGUFVault v6 Hybrid). Ese corpus combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, es decir, una mezcla estratificada de chat multi-turno, tool calling, matemáticas con cadena de pensamiento y codigo Python. La plantilla de chat embebida es ChatML con soporte de etiquetas think y de bloques de vision (image_pad/video_pad), lo que sugiere que el modelo base tiene alguna capacidad multimodal aunque el pipeline declarado sea text-generation.

## Capacidades

- Generacion de texto en formato conversacional con plantilla ChatML.
- Soporte de tool calling / function calling mediante el formato `<tool_call>` definido en la plantilla Jinja2.
- Compatibilidad con modo de razonamiento mediante etiquetas think (la plantilla se describe como "Thinking-Ready").
- Capacidad multimodal potencial: la plantilla incluye marcadores para imagenes y video (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`), coherente con el tag image-text-to-text, aunque no se documenta el modelo de vision asociado.
- Multilingue: no disponible.
- Razonamiento matematico y generacion de codigo: probable por el corpus de calibracion (gsm8k y python_code_instructions), pero no se aportan benchmarks que lo confirmen.
- Ejecucion local en entornos de consumo gracias a cuantizaciones de 3 a 4 bits.

## Casos de uso

- Asistente conversacional local en portatil: con cuantizacion IQ4_XS o IQ3_M el modelo cabe en GPU integrada o en CPU con pocos GB de RAM, y la plantilla ChatML permite mantener turnos de conversacion sin infraestructura en la nube.
- Automatizacion de agentes con tool calling: la plantilla embebida define el formato `<tool_call>` con parametros, por lo que puede integrarse en pipelines que invoquen APIs externas (busqueda, bases de datos) desde entornos como Ollama o LM Studio.
- Prototipado de chatbots en entornos con restricciones de privacidad: al ejecutarse en local y con licencia Apache 2.0, es adecuado para pruebas internas donde no se pueden enviar datos a servicios externos.
- Generacion asistida de codigo en editores locales: la calibracion incluye instrucciones de codigo Python, lo que favorece completados y explicaciones de fragmentos cortos; encaja en extensiones tipo Continue o similares que hablan con servidores llama.cpp.
- Clasificacion y extraccion de informacion en lotes: para tareas de etiquetado o resumen de textos cortos en pipelines por lotes, el bajo coste por token en hardware de consumo resulta ventajoso.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece tres variantes (IQ4_NL, IQ4_XS, IQ3_M) para medir el compromiso entre tamano y calidad en un mismo modelo base, util para decidir el formato de despliegue.
- Educacion e investigacion: modelo pequeno y ligero para experimentar con plantillas ChatML, tool calling y cuantizacion sin necesidad de GPUs de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el corpus de calibracion y el perfil de cuantizacion, sin cifras de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el tamano total del repositorio es de 1,8 GB, por lo que cada variante individual de cuantizacion IQ4/IQ3 deberia ocupar aproximadamente entre 0,5 y 1 GB, aunque no se detalla el peso por archivo.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del modelo (menos de mil millones de parametros) es razonable esperar que funcione en GPUs de consumo como RTX 3060 o superiores, pero no se confirma.
- Cabe en GPU de consumo: si, segun el tamano del repositorio y las cuantizaciones de 3-4 bits, aunque no hay cifras oficiales.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, segun los tags y la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Base-i1-GGUF (este) | ~773M-873M | no disponible | apache-2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Cuantizacion iMatrix de ggufvault |
| Qwen/Qwen3.5-0.8B-Base | ~773M-873M | no disponible | apache-2.0 | safetensors (original) | Modelo base sin cuantizar |
| ggufvault/Qwen3.5-0.8B-Base-GGUF | ~773M-873M | no disponible | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Variante con K-quants estandar del mismo autor |
| Otros modelos de <1B (p. ej. familias Qwen3 o Llama de tamano similar) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Al derivar de una variante "Base", puede carecer de ajuste instructivo completo, lo que afectaria a la calidad de respuestas conversacionales y al seguimiento de instrucciones.
- Las cuantizaciones IQ3_M e IQ4_XS introducen perdida de precision respecto al modelo original; conviene validar la calidad en la tarea concreta antes de desplegar.
- No se documentan sesgos conocidos ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; en modelos pequenos y sin ajuste instructivo suele ser relevante.
- Limitaciones de contexto e idioma: no disponibles; no se indica la ventana de contexto ni la cobertura linguistica.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y la cuantizacion deben verificarse contra las condiciones del repositorio original de Qwen.
- La capacidad multimodal sugerida por la plantilla (marcadores de imagen y video) no esta documentada como funcional en este repositorio GGUF; el pipeline declarado es text-generation.
- No se aportan benchmarks que respalden el rendimiento en matematicas, codigo o tool calling, pese a la composicion del corpus de calibracion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-0.8B-Base-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Variante con K-quants estandar: https://huggingface.co/ggufvault/Qwen3.5-0.8B-Base-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
