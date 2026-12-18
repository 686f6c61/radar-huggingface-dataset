# HugMamu/ai-poker-player-lfm3-v1-16bit

## Resumen

`ai-poker-player-lfm3-v1-16bit` es un ajuste fino (fine-tuning) mediante LoRA de LiquidAI/LFM3-1.7B, desarrollado por el usuario HugMamu como oponente de poker para el proyecto de codigo abierto AI Poker Player. El modelo recibe la posicion de la mesa descrita en texto y responde con una jugada legal en la primera linea seguida de una justificacion breve. Se trata de la version original en pesos completos de 16 bits (bfloat16), que el autor sustituyo en el juego por la version v2, mas conversacional; este repositorio sirve para comparar con v2, seguir entrenando o generar nuevas exportaciones.

La arquitectura subyacente es la de LFM3-1.7B de Liquid AI (modelo base en la revision `40ebe0a`), con 1.700 millones de parametros. El entrenamiento se realizo con LoRA de rango 16 sobre todas las capas lineales, usando 9.595 ejemplos de entrenamiento y 2.552 de validacion generados a partir del bot mas fuerte del proyecto (league-v2). El resultado es un modelo que imita a su profesor: coincide con el en el 90 % de las jugadas de validacion, frente al 19 % del modelo base sin ajustar.

Su relevancia es acotada pero clara: demuestra que un modelo de 1,7B puede aprender a jugar poker heads-up con limite fijo de forma consistente (100 % de respuestas legales en 2.204 decisiones en la version de 4 bits) con un presupuesto de entrenamiento minimo (600 pasos en una RTX 4070 Ti), y sirve como caso de estudio de destilacion de un bot heuristico a un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM3 de Liquid AI), con codigo propio (`modeling_lfm3.py`), requiere `trust_remote_code=True` |
| Parametros totales | 1.700 millones (modelo base LFM3-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en bfloat16 (16 bits) en este repo; existe una exportacion ONNX q4f16 en `HugMamu/ai-poker-player-lfm3-v1` |
| Idiomas soportados | Ingles (en) |
| Licencia | LFM Open License v1.0 (`lfm1.0`), licencia "other" en Hugging Face |
| Formato de pesos | safetensors (modelo completo fusionado) y adaptador LoRA en `lora/` (rango 16, ~55 MB) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un transformer de 1,7B parametros de Liquid AI. Sobre el se aplico un ajuste fino con LoRA de rango 16 y alpha 16 en todas las capas lineales, con tasa de aprendizaje 2e-4, batch efectivo de 16, una epoca (600 pasos) y semilla 3407. La perdida se calculo unicamente sobre las respuestas. El entrenamiento se ejecuto con Unsloth en una RTX 4070 Ti; todos los hiperparametros estan registrados en `ml/runs/2026-12-14-llm-v1/run.json` del proyecto.

Los datos provienen de la version 1 del dataset `HugMamu/ai-poker-player-llm-data`: 9.595 ejemplos de entrenamiento y 2.552 de validacion, consistentes en jugadas con su justificacion, generados por el bot league-v2. No se menciona el uso de RLHF ni DPO; el enfoque es de imitacion supervisada (destilacion) de un bot heuristico. El prompt de sistema recomendado es "You are a poker player. You only answer with one legal move and a short reason.", con la posicion descrita en texto y el modo de razonamiento desactivado (`enable_thinking=False` en la plantilla de chat).

## Capacidades

- Generacion de texto orientada a la toma de decisiones en poker: devuelve una jugada legal en la primera linea y una justificacion breve.
- Cumplimiento estricto de formato: 100 % de respuestas legales en 2.204 decisiones registradas en la puerta de validacion en navegador (version de 4 bits).
- Razonamiento de corto alcance: la justificacion es una frase, no una cadena de pensamiento extendida; el modo de razonamiento se desactiva en la plantilla de chat.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta disenado para un unico turno de decision.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: ninguna documentada (sin vision, audio ni modo de pensamiento activo).

## Casos de uso

- Oponente en videojuegos de poker: el modelo recibe la posicion de la mesa en texto y responde con una jugada legal y una justificacion, integrándose en el bucle de juego del proyecto AI Poker Player mediante la funcion `describeSeat` del prompt.
- Evaluacion de bots heuristicos: al imitar a league-v2 con un 90 % de coincidencia en jugadas de validacion, sirve para medir hasta que punto una politica basada en reglas es reproducible por un modelo de lenguaje de 1,7B.
- Destilacion de politicas de juego: el repositorio incluye el adaptador LoRA separado (~55 MB), lo que permite reaplicarlo sobre la revision `40ebe0a` del modelo base para continuar el entrenamiento con nuevos datos.
- Generacion de datos sinteticos de poker: el modelo puede producir pares jugada-justificacion para ampliar el dataset `ai-poker-player-llm-data` o para entrenar variantes posteriores.
- Comparacion de versiones: el autor indica explicitamente que este repositorio sirve para comparar con v2 (que ademas conversa y ejerce de entrenador) y para generar nuevas exportaciones.
- Despliegue ligero en navegador: a partir de estos pesos se genero la exportacion ONNX q4f16 (`HugMamu/ai-poker-player-lfm3-v1`), adecuada para ejecutar el oponente en el cliente web sin servidor.
- Prototipado de agentes de decision acotada: como ejemplo de integracion de un LLM de 1,7B en un entorno de reglas estrictas donde la salida debe ser siempre una accion valida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta las siguientes metricas propias de la tarea:

| Metrica | Resultado |
|---|---|
| Coincidencia con el profesor en jugadas de validacion | 90 de 100 (modelo base sin ajustar: 19 de 100) |
| Respuestas legales en la puerta de validacion en navegador (version 4 bits) | 100 % en 2.204 decisiones |
| Rendimiento frente a otros bots | Nunca claramente peor que su profesor contra ningun bot |
| Nivel de juego | Aproximadamente igual que su profesor, no mejor |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 3,5 GB de pesos mas overhead de activaciones y cache KV; el tamano del repositorio es de 3,5 GB.
- La version cuantizada ONNX q4f16 (`HugMamu/ai-poker-player-lfm3-v1`) reduce el requisito a aproximadamente 1 GB, pensada para navegador.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM o mas para bfloat16; el propio autor entreno el adaptador en una RTX 4070 Ti. Para inferencia en servidor, A100 o H100 son sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 Ti o superiores.
- Opciones de despliegue: transformers con `trust_remote_code=True` (metodo documentado); el autor menciona exportacion a ONNX (q4f16) para navegador. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ai-poker-player-lfm3-v1-16bit | 1,7B | No disponible | Jugadas de poker con justificacion | LFM Open License v1.0 | Hugging Face (repo publico) |
| ai-poker-player-lfm3-v2-16bit | No disponible (derivado de LFM3-1.7B) | No disponible | Jugadas, conversacion y entrenador | LFM Open License v1.0 (presumible, no confirmado en la informacion) | Hugging Face |
| LiquidAI/LFM3-1.7B (base) | 1,7B | No disponible | Generacion de texto general | LFM Open License v1.0 | Hugging Face |
| ai-poker-player-lfm3-v1 (ONNX q4f16) | 1,7B (cuantizado) | No disponible | Jugadas de poker en navegador | LFM Open License v1.0 (presumible) | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance muy restringido: solo poker heads-up con limite fijo; no es un asistente general ni funciona fuera de ese dominio.
- Imita a un bot concreto (league-v2) y no razona para jugar mejor que su profesor; su techo de rendimiento es el del bot original.
- Riesgo de alucinacion fuera de dominio: al ser un modelo de 1,7B ajustado para una tarea cerrada, sus respuestas fuera del formato esperado no estan garantizadas.
- Solo ingles; no hay soporte multilingue.
- Licencia LFM Open License v1.0: es una licencia "other" con terminos propios; conviene revisar el archivo `LICENSE` antes de cualquier uso comercial. El modelo no esta respaldado ni producido por Liquid AI.
- Requiere `trust_remote_code=True` para cargar el codigo propio del modelo (`modeling_lfm3.py`), lo que implica ejecutar codigo del repositorio.
- El modo de razonamiento debe desactivarse (`enable_thinking=False`) para obtener el comportamiento documentado; con el activado el formato de salida puede variar.
- El modelo ha sido sustituido por v2 en el proyecto original; el autor lo mantiene principalmente para comparacion y reentrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HugMamu/ai-poker-player-lfm3-v1-16bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Version v2: https://huggingface.co/HugMamu/ai-poker-player-lfm3-v2-16bit
- Version ONNX q4f16: https://huggingface.co/HugMamu/ai-poker-player-lfm3-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/HugMamu/ai-poker-player-llm-data
- Proyecto AI Poker Player: https://github.com/GitMamu/ai-poker-player
