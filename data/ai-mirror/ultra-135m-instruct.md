# ai-mirror/Ultra-135M-Instruct

## Resumen

Ultra-135M-Instruct es un modelo de lenguaje causal compacto de aproximadamente 135 millones de parametros, ajustado para instrucciones y desarrollado originalmente por Ultra Labs. Se distribuye aqui a traves del repositorio espejo `ai-mirror`, que replica el modelo original manteniendo la licencia Apache 2.0 y la autoria de Ultra Labs. Su proposito es ofrecer inferencia local de baja latencia en entornos con recursos limitados, como dispositivos de borde, portatiles o contenedores sin GPU dedicada.

El modelo emplea la arquitectura `LlamaForCausalLM` y una plantilla de chat basada en ChatML (etiquetas `im_start` / `im_end`). Por su tamano reducido, esta pensado para cuantizacion agresiva (GGUF, ONNX, FP8) y para despliegues donde el coste por token y la huella de memoria son criticos. Su unico idioma declarado es el ingles.

La relevancia actual de este tipo de modelos radica en la demanda de asistentes conversacionales que quepan en hardware de consumo y funcionen sin conexion. No obstante, la informacion publicada sobre el modelo es muy limitada: la model card apenas detalla arquitectura, datos de entrenamiento o benchmarks, por lo que muchas especificaciones quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal decoder-only) |
| Parametros totales | ~135M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF, ONNX, FP8 (mencionados en la model card) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato nativo de transformers); no se detalla en la model card |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `LlamaForCausalLM`, es decir, un transformer causal decoder-only con aproximadamente 135 millones de parametros. La model card no especifica el numero de capas, dimensiones ocultas, numero de cabezas de atencion ni el mecanismo de atencion empleado. Tampoco se detalla la longitud de contexto soportada.

En cuanto al entrenamiento, la informacion disponible es practicamente nula: no se indica el volumen de tokens de preentrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o SFT (mas alla de la mencion "instruction-tuned" en el nombre y la descripcion). No se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o arquitecturas hibridas. La unica innovacion implicita es el enfoque en eficiencia: el modelo esta disenado explicitamente para cuantizacion (GGUF, ONNX, FP8) y despliegue en el borde.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat ChatML.
- Ajuste para instrucciones (instruction-tuned), orientado a seguir indicaciones en formato de dialogo.
- Soporte de cuantizacion para reducir huella de memoria (GGUF, ONNX, FP8), lo que facilita su ejecucion en hardware modesto.
- Capacidad multilingue: limitada al ingles segun la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistentes conversacionales en dispositivos de borde: el modelo puede ejecutarse en moviles, Raspberry Pi o microcontroladores con suficiente RAM gracias a su tamano de 135M y a las opciones de cuantizacion, ofreciendo respuestas sin conexion.
- Prototipado rapido de chatbots: permite validar pipelines de generacion de texto y plantillas ChatML en local antes de escalar a modelos mayores, con coste de hardware minimo.
- Clasificacion y etiquetado de texto ligero: puede emplearse para tareas de extraccion o categorizacion simple en ingles dentro de pipelines de procesamiento por lotes, donde la latencia importa mas que la precision de un modelo grande.
- Filtrado y preprocesamiento en produccion: util como primer nivel de un sistema en cascada que derive consultas complejas a modelos mayores, reduciendo coste computacional.
- Educacion y experimentacion: sirve como modelo de referencia para estudiar ajuste de instrucciones, cuantizacion y despliegue en transformers, vLLM u Ollama.
- Aplicaciones embebidas con requisitos de privacidad: al ejecutarse localmente, evita enviar datos a la nube, lo que resulta adecuado para entornos con restricciones de confidencialidad.
- Generacion de texto auxiliar en herramientas de desarrollo: autocompletado de mensajes, resumenes breves o respuestas plantilla en ingles dentro de IDE o asistentes de documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en FP16, aproximadamente 270 MB de pesos (135M x 2 bytes); en cuantizacion de 8 bits, ~135 MB; en 4 bits, ~70 MB. La memoria total requerida depende del contexto y de la implementacion.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) puede ejecutarlo con holgura; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre, e incluso en CPU.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp/Ollama mediante GGUF, ONNX Runtime y FP8 segun la model card. vLLM y TGI no se mencionan explicitamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Ultra-135M-Instruct | ~135M | no disponible | Apache 2.0 | en | Instruction-tuned, orientado a edge |
| SmolLM-135M-Instruct (HuggingFaceTB) | ~135M | no disponible en esta ficha | Apache 2.0 | en (principalmente) | Alternativa de tamano comparable |
| Qwen2.5-0.5B-Instruct | ~500M | no disponible en esta ficha | Apache 2.0 | multilingue | Mayor tamano y cobertura idiomatica |

Nota: los datos de los modelos comparables se ofrecen a modo de referencia general y no proceden de la informacion proporcionada; verifiquense en sus respectivas model cards.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un modelo entrenado principalmente en ingles, es probable que herede sesgos de sus datos de entrenamiento, pero no se detalla.
- Riesgo de alucinacion: alto en modelos de este tamano; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto e idioma: solo se declara soporte de ingles y no se especifica la longitud de contexto, lo que impide garantizar conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene conservar los avisos de atribucion a Ultra Labs como autor original.
- Caveat de espejo: este repositorio es una copia mantenida por `ai-mirror`; para la version canonica y posibles actualizaciones debe consultarse el repositorio original de Ultra Labs.
- Falta de documentacion: la ausencia de datos sobre entrenamiento, contexto y benchmarks limita la evaluacion de su idoneidad para produccion.
- Fecha de creacion futura en los metadatos (2026-12-08): conviene verificar la integridad y procedencia del repositorio antes de usarlo en entornos criticos.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/ai-mirror/Ultra-135M-Instruct
- Repositorio original: https://huggingface.co/ultra-labs/Ultra-135M-Instruct
- Organizacion Ultra Labs: https://huggingface.co/ultra-labs
