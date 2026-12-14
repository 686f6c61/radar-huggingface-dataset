# ankitpokhrel/Kurakani-Portfolio

## Resumen

Kurakani-Portfolio es un adaptador LoRA de generacion de texto publicado por Ankit Pokhrel sobre el modelo base Qwen/Qwen3.5-2B. Su proposito es responder preguntas sobre el perfil publico del autor (formacion, experiencia laboral, proyectos, habilidades y datos de contacto) en nepalí romanizado o en ingles. Se distribuye como un repositorio de 0,2 GB en formato safetensors y libreria PEFT, con licencia Apache 2.0.

El modelo no es un entrenamiento desde cero, sino una pila de tres adaptadores LoRA: una capa base de chat en nepalí romanizado entrenada con SFT, una capa intermedia de seguridad y honestidad entrenada con DPO, y una capa superior de perfil entrenada con SFT sobre aproximadamente 200 preguntas acerca del autor durante 4 epocas, alcanzando una perdida de 0,11. Esta arquitectura apilada permite reutilizar el conocimiento conversacional del modelo base y anadir solo el conocimiento especifico del perfil sin desplegar un modelo nuevo.

Su relevancia es acotada: se trata de un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, pensado como demostracion de adaptacion de bajo coste de un LLM pequeno a un dominio cerrado y a un idioma de bajos recursos como el nepalí romanizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen/Qwen3.5-2B) con adaptadores LoRA apilados via PEFT |
| Parametros totales | No disponible (modelo base de 2B; el repositorio contiene solo adaptadores LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el ejemplo usa float16) |
| Idiomas soportados | Nepalí romanizado (ne) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-2B, un transformer de 2.000 millones de parametros, y anade tres adaptadores LoRA apilados que se fusionan secuencialmente con `merge_and_unload()` en el orden `parent/parent`, `parent` y la raiz del repositorio. La primera capa (`parent/parent`) fue entrenada con SFT para conversacion en nepalí romanizado. La segunda (`parent`) se entreno con DPO para reforzar seguridad y honestidad. La tercera, que corresponde al repositorio publicado, se entreno con SFT sobre aproximadamente 200 preguntas acerca de Ankit Pokhrel durante 4 epocas, con una perdida final de 0,11.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni detalles del proceso de DPO (pares preferidos, funcion de perdida, hiperparametros). El autor indica que la fuente de verdad del perfil es su sitio web personal y que el perfil refleja el estado a diciembre de 2026.

## Capacidades

- Generacion de texto conversacional en nepalí romanizado y en ingles.
- Respuesta a preguntas factuales sobre el perfil publico del autor: formacion, trabajo, proyectos, habilidades y contacto.
- Control de seguridad: declina preguntas personales y solo comparte datos de contacto publicos (correo, web, LinkedIn, GitHub).
- Ajuste de honestidad mediante la capa DPO intermedia.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento. El ejemplo de uso desactiva explicitamente el modo de pensamiento del modelo base (`enable_thinking=False`).

## Casos de uso

- Asistente de portfolio personal: integrar el modelo en una web personal para responder visitantes sobre formacion, experiencia y proyectos del autor en nepalí romanizado o ingles, aprovechando que el conocimiento esta fijado en los adaptadores.
- Chatbot de contacto profesional: gestionar preguntas sobre como contactar al autor (correo, LinkedIn, GitHub) y declinar solicitudes de informacion personal, gracias a la capa DPO de seguridad.
- Demostracion de adaptacion LoRA de bajo coste: servir como ejemplo reproducible de apilado de adaptadores PEFT sobre un modelo de 2B para un dominio cerrado, util en articulos tecnicos y talleres.
- Atencion en nepalí romanizado: ofrecer respuestas en un registro romanizado (no en devanagari) para usuarios que escriben nepalí con alfabeto latino, un caso poco cubierto por modelos generalistas.
- Evaluacion de tecnicas de memorizacion controlada: usar el modelo como banco de pruebas para medir hasta que punto un SFT de ~200 preguntas y 4 epocas memoriza un perfil sin degradar el comportamiento conversacional base.
- Prototipo de FAQ personal: sustituir una seccion de preguntas frecuentes por un modelo generativo que parafrasee respuestas sobre el autor, con la web personal como fuente de verdad.

## Benchmarks y rendimiento

El autor reporta una evaluacion interna sobre las 203 preguntas de perfil usadas en el entrenamiento: las respuestas contienen de media el 99 % de las palabras de referencia, y 201 de 203 superan el 80 % de coincidencia. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Metrica | Resultado |
|---|---|
| Cobertura de palabras de referencia (203 preguntas de perfil) | 99 % de media |
| Preguntas con mas del 80 % de coincidencia | 201 de 203 |
| Perdida final de entrenamiento (SFT de perfil) | 0,11 |
| Benchmarks publicos (MMLU, HumanEval, GSM8K) | No disponible |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Al ser un modelo base de 2B en float16, la inferencia requiere aproximadamente 4-5 GB de VRAM para los pesos, mas la memoria de activaciones y contexto; los adaptadores LoRA anaden una cantidad marginal.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; el ejemplo del autor usa `device_map="auto"` con `dtype=torch.float16`.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares. En GPUs con menos de 6 GB puede requerir cuantizacion del modelo base.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` con fusion de adaptadores. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI; al ser adaptadores LoRA sobre un modelo de 2B, seria necesario fusionarlos antes de exportar a GGUF u otros formatos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de Kurakani-Portfolio frente a alternativas, y el modelo es de nicho (perfil personal en nepalí romanizado), por lo que no hay comparables directos publicados. Se ofrece una comparacion estructural con el modelo base y con un adaptador generico.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kurakani-Portfolio | Base 2B + LoRA | No disponible | 99 % cobertura en 203 preguntas de perfil | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Kurakani-2B (modelo padre) | Base 2B + 2 LoRA | No disponible | No disponible | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos; al entrenarse sobre un perfil personal unico, el modelo puede reflejar sesgos del autor y del dataset de ~200 preguntas.
- Alucinacion: el autor advierte que preguntas formuladas de forma muy distinta pueden producir respuestas mezcladas o incorrectas. La fuente de verdad es el sitio web personal.
- Contexto e idioma: solo nepalí romanizado e ingles; no se documenta soporte de devanagari ni de otros idiomas. La longitud de contexto no esta disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe respetarse al redistribuir o desplegar.
- Caveats de produccion: el conocimiento del perfil esta congelado a diciembre de 2026 y requiere reentrenamiento para actualizarlo. El modelo esta disenado para un unico sujeto y no generaliza a otros dominios. La evaluacion reportada es interna y sobre las mismas preguntas de entrenamiento, por lo que no mide generalizacion. El repositorio tiene 0 descargas y 0 likes, sin validacion externa.
- Uso de adaptadores: es necesario fusionar los tres LoRA en el orden correcto (`parent/parent`, `parent`, raiz); un orden incorrecto o la omision de capas puede degradar el comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ankitpokhrel/Kurakani-Portfolio
- Modelo padre Kurakani-2B: https://huggingface.co/ankitpokhrel/Kurakani-2B
- Modelo base Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Sitio web del autor (fuente de verdad del perfil): https://pokhrelankit.com.np
