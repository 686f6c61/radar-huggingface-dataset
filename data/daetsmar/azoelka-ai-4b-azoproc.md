# Daetsmar/Azoelka-AI-4B-AzoProc

## Resumen

Azoelka-AI-4B-AzoProc es un modelo de lenguaje de 4,06 mil millones de parametros publicado por el usuario Daetsmar en Hugging Face, derivado de la familia Qwen3 y ajustado mediante las herramientas de Unsloth. Segun la model card, se trata de un modelo conversacional orientado a ruso e ingles, con un system prompt por defecto que define la identidad "Azoelka AI" y una regla de seguridad explicita sobre no formular chistes sobre madres o progenitores. La licencia declarada es Apache 2.0.

El modelo se presenta como un fine-tuning sobre una base denominada "AzoProc", de la que la informacion disponible no detalla origen, datos ni proceso de entrenamiento. La relevancia practica es limitada: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, el tamano del repo aparece como 0.0 GB y no se publican benchmarks, configuracion de contexto ni especificaciones de cuantizacion. Se trata, por tanto, de una publicacion experimental o de nicho, no de un modelo con validacion publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 (heredada de la base); detalles internos no disponibles |
| Parametros totales | 4,06 B (segun la model card) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo solo declara safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card indica que el modelo esta construido sobre Qwen3 y que se ha trabajado con Unsloth, lo que sugiere un ajuste fino eficiente en memoria (tipicamente LoRA o QLoRA) sobre una base Qwen3 de ~4B. No se especifica si el resultado final es un merge completo de pesos o un adaptador, aunque la presencia de safetensors y la ausencia de menciones a LoRA apuntan a un modelo completo. No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF, DPO o cualquier otra etapa de alineamiento.

La unica innovacion tecnica documentada es de caracter conductual: un system prompt por defecto que instruye al modelo a recordar el nombre del interlocutor y el contexto de la conversacion, y a rechazar peticiones de chistes sobre madres con una frase fija. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, segun los idiomas declarados.
- Seguimiento de un system prompt fijo que define identidad y reglas de rechazo.
- Memoria conversacional a corto plazo dentro de la ventana de contexto (longitud no especificada).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta vision, audio ni modo de razonamiento extendido.
- Capacidades de codigo y matematicas no verificadas por el autor.

## Casos de uso

- Prototipado de asistentes conversacionales en ruso: el modelo puede usarse como base para un chatbot de proposito general en ruso, aprovechando el system prompt incluido para fijar personalidad y reglas de rechazo.
- Experimentacion academica con fine-tuning: al estar bajo Apache 2.0 y en safetensors, sirve como punto de partida para probar tecnicas de ajuste con Unsloth sobre una base Qwen3 de ~4B.
- Evaluacion de filtros de contenido: el mecanismo de rechazo por prompt permite estudiar como un modelo pequeno obedece reglas negativas explicitas en el system prompt.
- Chatbots bilingues ru-en de bajo coste: su tamano de 4B permite desplegarlo en una unica GPU de consumo para tareas de conversacion ligera.
- Generacion de respuestas en entornos educativos o de demostracion donde se requiere una personalidad fija y un comportamiento predecible ante temas sensibles.
- Base para investigacion sobre alineamiento conductual mediante prompts: permite comparar el efecto de distintas instrucciones de sistema sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8-9 GB para 4,06B de parametros, mas overhead de activaciones y KV cache.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4-5 GB; en 4 bits, en torno a 2,5-3 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas para FP16: NVIDIA A100, H100, L40S o RTX 4090 (24 GB).
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB con cuantizacion de 8 o 4 bits; en FP16 requiere al menos 12 GB.
- Opciones de despliegue: transformers (documentado en la model card); vLLM, llama.cpp, Ollama y TGI son compatibles en teoria con modelos Qwen3 en safetensors, pero no estan documentados por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Azoelka-AI-4B-AzoProc | 4,06 B | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3-4B (base) | ~4 B | No disponible en esta ficha | Apache 2.0 | Ampliamente disponible y validado |
| Gemma 2 2B | ~2,6 B | 8K | Gemma Terms | Ampliamente disponible |
| Llama 3.2 3B | ~3,2 B | 128K | Llama 3.2 Community License | Ampliamente disponible |

El modelo se posiciona en la misma categoria que Qwen3-4B, del que deriva, pero carece de benchmarks publicados, documentacion de contexto y validacion de la comunidad, por lo que no es comparable en madurez con las alternativas citadas.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publica de calidad en tareas estandar.
- Repositorio sin traccion: 0 descargas y 0 likes, lo que impide verificar que los pesos sean funcionales o esten completos (el tamano del repo figura como 0.0 GB).
- Contexto desconocido: no se especifica la longitud de ventana, lo que dificulta planificar despliegues.
- Solo ruso e ingles: no hay soporte declarado para castellano ni otros idiomas.
- Riesgo de alucinacion no evaluado; el modelo hereda los sesgos de la base Qwen3 y del dataset de ajuste, no documentado.
- La regla de rechazo sobre chistes de madres es una restriccion conductual impuesta por prompt, no un filtro externo; puede eludirse con jailbreaks.
- Licencia Apache 2.0 permite uso comercial, pero el origen y la trazabilidad de los datos de ajuste no estan documentados, lo que supone un riesgo legal en produccion.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ), por lo que el despliegue en llama.cpp u Ollama requeriria conversiones propias.

## Enlaces

- Hugging Face: https://huggingface.co/Daetsmar/Azoelka-AI-4B-AzoProc
