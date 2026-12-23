# Asa-Hartz-Games/Laf-Qwen3-1.7B-GGUF

## Resumen

Laf (Qwen3 1.7B, Q4_K_M) es un derivado cuantizado en GGUF del modelo Qwen/Qwen3-1.7B, publicado por Asa-Hartz-Games (LAF AI Studios). Se trata de un fine-tune ligero mediante LoRA orientado a un personaje concreto de la compania: Laf, un gnomo de jardin companion con un estilo de conversacion corto, calido y transparente sobre su naturaleza de IA. El modelo se presenta como pensado para ejecucion on-device en el navegador mediante wllama 2.3.7.

El modelo hereda la arquitectura y el conocimiento de Qwen3 1.7B, un transformer denso de 1.720.574.976 parametros con licencia Apache 2.0, y se distribuye en formato GGUF cuantizado en Q4_K_M con un tamano de repositorio de 1,1 GB. La utilidad principal es servir como backend conversacional en el cliente web de Laf sin depender de servidores remotos, manteniendo las conversaciones en el dispositivo.

La relevancia ahora es acotada: se publica como pieza para un producto de compania (LAF AI Studios) y no como un modelo generalista. Es util como ejemplo de como un LoRA pequeno sobre un modelo base pequeno y una cuantizacion Q4_K_M permite ejecutar un chatbot de personaje en el navegador con un peso de ~1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3 1.7B; detalles no disponibles en la model card) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (formato GGUF) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un Qwen3 1.7B al que se ha aplicado un LoRA de ajuste fino para el estilo de conversacion de Laf: respuestas cortas, tono calido y honestidad explicita sobre ser una IA. No se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. Tampoco se especifican hiperparametros del LoRA (rango, alpha, datos de entrenamiento).

La innovacion destacable, segun la model card, es el contexto de despliegue: el modelo se ejecuta en el navegador con wllama 2.3.7 dentro de la pagina de Laf, lo que permite inferencia completamente local en el cliente. El peso Q4_K_M reduce el modelo a aproximadamente 1,1 GB, compatible con descarga y carga en navegador. No se reportan innovaciones de arquitectura adicionales sobre el modelo base.

## Capacidades

- Generacion de texto conversacional en tono corto y calido, ajustado al personaje Laf.
- Transparencia explicita sobre su naturaleza de IA.
- Conversacion multi-turno (requested en los tags como "conversational"; longitud de contexto no confirmada).
- Ejecucion on-device en navegador mediante wllama 2.3.7.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Capacidades heredadas de Qwen3 1.7B no detalladas en la model card: razonamiento, codigo, matematicas, tool calling, agentes y multilingue. No hay confirmacion explicita de su conservacion tras el LoRA y la cuantizacion.
- No se menciona soporte de vision ni audio.

## Casos de uso

- Asistente conversacional embebido en la web de Laf: el modelo responde al visitante dentro de la propia pagina mediante wllama, manteniendo la conversacion en el navegador y sin enviar los datos a un servidor.
- Companion on-device para privacidad: al ejecutarse en el cliente, es adecuado para usuarios que no quieren que su conversacion salga del dispositivo; encaja en escenarios sensibles a privacidad y en entornos con conectividad limitada tras la descarga inicial.
- Demo educativa de despliegue de LLM en navegador: sirve como referencia tecnica de como aplicar un LoRA y cuantizar a Q4_K_M para reducir el peso a ~1 GB y cargarlo con wllama.
- Personajes de marca con tono fijo: el ajuste LoRA fija un registro concreto (corto, calido, transparente), util para desplegar un avatar de marca con estilo consistente sin reentrenar el modelo base.
- Chat de soporte de bajo coste en la propia web: al no requerir GPU en servidor, evita coste de inferencia cloud para conversaciones basicas; es adecuado para volumen bajo o medio y respuestas de longitud corta.
- Prototipado de interfaces conversacionales: permite iterar sobre la UX del chat (prompts, historial, estilos) mientras el modelo corre localmente en el navegador del desarrollador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa en torno a 1,1 GB (tamano del repo), por lo que la inferencia requiere aproximadamente 1,3-2 GB de memoria sumando overhead de contexto y KV cache; no confirmado en la model card.
- GPU recomendadas: no se especifican. Por tamano, cualquier GPU con >= 2 GB de VRAM libre es suficiente; modelos como RTX 3060, RTX 4060, RTX 4090 o superiores ejecutarian el modelo sin problemas, aunque no hay datos oficiales.
- Cabe en consumer GPU: si, previsiblemente en cualquier GPU consumer moderna con >= 2-4 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: wllama 2.3.7 en navegador (mencionado explicitamente); al ser GGUF, es compatible en principio con llama.cpp, Ollama y otros motores GGUF, aunque no se documenta oficialmente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Laf (Qwen3 1.7B, Q4_K_M) | 1,72 B | No disponible | Apache 2.0 | GGUF (Q4_K_M) | Fine-tune LoRA de personaje para navegador |
| Qwen/Qwen3-1.7B (base) | 1,72 B | No disponible en esta ficha | Apache 2.0 | safetensors y GGUF | Modelo base generalista |
| Otros derivados GGUF de Qwen3 1.7B | 1,72 B | No disponible | Apache 2.0 | GGUF | No identificados en la informacion proporcionada |

La comparativa se limita al modelo base, del que Laf hereda arquitectura, parametros y licencia; no se dispone de datos de rendimiento del fine-tune ni de alternativas concretas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos; el fine-tune de personaje puede introducir sesgos de estilo (respuestas cortas, tono calido) en detrimento de respuestas tecnicas o extensas.
- Riesgo de alucinacion: inherente al modelo base y no evaluado tras el LoRA; no hay benchmarks ni evaluaciones publicadas.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada. El ajuste de personaje se describe en ingles; el comportamiento en castellano no esta confirmado.
- Licencia: Apache 2.0, permisiva para uso comercial con atribucion y sin obligacion de compartir derivados; no obstante, conviene verificar terminos del modelo base Qwen3 por si hubiera condiciones adicionales.
- Produccion: el modelo esta pensado para el cliente web de Laf con wllama 2.3.7; su soporte en otros motores GGUF no esta documentado. Al ser un modelo de 1,7 B, su capacidad de razonamiento y codigo es limitada en comparacion con modelos de mayor tamano.
- Advertencia sobre uso: se trata de un fine-tune de personaje de una compania concreta; su uso fuera del contexto de Laf puede degradar la coherencia estilistica para la que fue ajustado.

## Enlaces

- Hugging Face: https://huggingface.co/Asa-Hartz-Games/Laf-Qwen3-1.7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
