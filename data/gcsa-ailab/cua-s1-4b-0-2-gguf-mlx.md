# GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX

## Resumen

Cua-S1 4B 0.2 es un modelo vision-lenguaje de 4.205.751.296 parametros (~4,2 mil millones) especializado en computer use, es decir, en interpretar capturas de pantalla de interfaces graficas y emitir acciones sobre ellas (clics, teclado, navegacion). Lo desarrolla cua-ai como adaptador multimodal sobre Qwen3.5-4B, y la version aqui descrita la publica GCSA-AiLab, que fusiona el LoRA multimodal en el modelo base y lo convierte a GGUF y MLX, ademas de distribuir el modelo fusionado en BF16 para Transformers.

El modelo resuelve un problema concreto: dotar a un agente de una ventana de contexto visual suficiente para operar aplicaciones de escritorio y web sin depender de APIs propietarias, con licencia Apache-2.0 y pesos abiertos. La relevancia actual viene de la expansion de los agentes de computer use y de la demanda de modelos pequenos (4B) que puedan ejecutarse en hardware de consumo, no solo en clusters.

Arquitectura transformer multimodal heredada de Qwen3.5-4B, con proyeccion de vision y un LoRA entrenado especificamente para tareas de interaccion con interfaces. El repositorio incluye el modelo completo en BF16, conversiones GGUF y MLX, y esta pensado para despliegue local en macOS (MLX) y entornos con llama.cpp/Ollama (GGUF).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) basado en Qwen3.5-4B, con LoRA multimodal fusionado |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF y MLX (niveles concretos no especificados en la informacion disponible); BF16 en la version Transformers |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer denso de aproximadamente 4,2 mil millones de parametros. Sobre el se entreno un LoRA multimodal (vision-lenguaje) orientado a computer use, que GCSA-AiLab fusiona con los pesos base para producir un unico modelo de pesos completos. La fusion elimina la necesidad de cargar el adaptador por separado, lo que simplifica el despliegue y permite convertir directamente a GGUF y MLX.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). La model card solo documenta el proceso de fusion y conversion, no el entrenamiento del LoRA original, que corresponde al proyecto Cua-S1 de cua-ai.

## Capacidades

- Comprension de imagenes y texto (pipeline image-text-to-text): interpreta capturas de pantalla y las combina con instrucciones en lenguaje natural.
- Computer use: generacion de acciones sobre interfaces graficas, tipicamente clics, entrada de texto y navegacion.
- Razonamiento multi-paso orientado a tareas de agente, necesario para completar flujos de varios pasos en una aplicacion.
- Conversacion multi-turno (tag conversational), lo que permite mantener el estado de una tarea a lo largo de varias interacciones.
- Compatibilidad con endpoints (tag endpoints_compatible), orientada a despliegue como servicio.
- Capacidades de codigo, matematicas, tool calling o thinking mode: no documentadas en la informacion disponible.

## Casos de uso

- Automatizacion de tareas de escritorio: el modelo recibe capturas de pantalla y devuelve coordenadas y acciones, lo que permite construir agentes que rellenan formularios, gestionan correo o manipulan aplicaciones nativas sin API.
- Testing de interfaces de usuario: un agente basado en el modelo puede recorrer una aplicacion web o de escritorio, verificar estados visuales y detectar regresiones de UI en pipelines de CI.
- Soporte remoto asistido: dado un escritorio compartido, el modelo interpreta el estado de la pantalla y sugiere o ejecuta los siguientes pasos para resolver un problema del usuario.
- Extraccion de datos de aplicaciones legacy: cuando una aplicacion no expone API, el modelo puede leer la pantalla y transcribir informacion a un formato estructurado.
- Agentes de navegacion web: combinado con un navegador headless, el modelo puede interpretar la pagina renderizada y decidir el siguiente clic o campo a rellenar.
- Automatizacion en macOS: la version MLX permite ejecutar el modelo en local en equipos Apple Silicon, util para prototipos y despliegues de escritorio sin GPU dedicada.
- Entornos con restricciones de privacidad: al ser pesos abiertos con licencia Apache-2.0, puede desplegarse on-premise sin enviar capturas de pantalla a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo completo en BF16 ocupa aproximadamente 8,4 GB (4,2 B x 2 bytes) mas el overhead del proyector de vision; las versiones GGUF/MLX cuantizadas reducen esta cifra, aunque los niveles concretos no estan documentados.
- GPU recomendadas: para BF16, una GPU con 16 GB o mas (RTX 4090, A100 40 GB, H100). Para cuantizaciones de 4-8 bits, una GPU consumer de 8-12 GB puede ser suficiente.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas usando cuantizacion, y de forma nativa en Apple Silicon mediante MLX.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; MLX para macOS; vLLM o TGI para la version Transformers BF16 (compatibilidad no verificada en la informacion disponible); el tag endpoints_compatible sugiere despliegue como endpoint HTTP.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Cua-S1 4B 0.2 (este) | ~4,2 B | no disponible | Apache-2.0 | HF (GGUF, MLX, BF16) | Especializado en computer use |
| Qwen3.5-4B (base) | ~4,2 B | no disponible | no disponible | HF | Modelo generalista sin adaptacion a computer use |
| Alternativas de computer use de 4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- No hay informacion sobre sesgos del modelo ni sobre la composicion del dataset de entrenamiento del LoRA, por lo que no puede evaluarse su comportamiento en dominios sensibles.
- Riesgo de alucinacion en la interpretacion de capturas de pantalla: el modelo puede generar acciones sobre elementos que no existen o malinterpretar el estado de la UI.
- Longitud de contexto no documentada, lo que impide planificar tareas de agente con historiales largos sin validacion previa.
- Idiomas soportados no documentados; el rendimiento multilingue no esta garantizado.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones adicionales que deben revisarse antes de produccion.
- El repositorio ocupa 41,1 GB por incluir BF16, GGUF y MLX; conviene descargar solo los ficheros necesarios.
- Es un modelo de 4B: su capacidad de razonamiento complejo es limitada en comparacion con modelos de mayor tamano, lo que puede afectar a tareas de agente de muchos pasos.
- No se han publicado benchmarks, por lo que la calidad real en computer use no puede contrastarse con datos objetivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- LoRA multimodal Cua-S1: https://huggingface.co/cua-ai/cua-s1-4b-0.2
- Proyecto Cua-S1: https://github.com/trycua/cua/tree/main/libs/cua-s1
- Guia en ingles: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX/blob/main/docs/en.md
- Registro de conversion: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX/blob/main/provenance.json
- Licencia: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX/blob/main/LICENSE
