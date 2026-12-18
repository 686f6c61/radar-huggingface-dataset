# avnishs17/Qwen3-1.7B-Wordle-SFT

## Resumen

Qwen3-1.7B-Wordle-SFT es un ajuste fino (SFT) del modelo Qwen/Qwen3-1.7B, desarrollado por el usuario avnishs17, orientado a la resolucion de Wordle mediante llamadas a herramientas (tool calls). El modelo se ha entrenado con TRL sobre el dataset avnishs17/wordle-tool-calls-sft, lo que lo especializa en generar llamadas a funciones estructuradas para interactuar con un entorno de Wordle.

El modelo conserva la arquitectura y el tamano del Qwen3-1.7B original (1.720.574.976 parametros), por lo que hereda las capacidades generales de generacion de texto y razonamiento del modelo base, pero orientadas a un dominio muy concreto: la resolucion de partidas de Wordle mediante tool calling. Es relevante como ejemplo de ajuste fino ligero sobre un modelo pequeno para tareas de agentes y entornos interactivos.

No se dispone de informacion sobre licencia, idiomas soportados ni datos de entrenamiento detallados en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del Qwen/Qwen3-1.7B, que es un transformer decoder-only de 1.720.574.976 parametros. El entrenamiento se realizo con TRL 1.16.0, Transformers 5.27.1, PyTorch 2.16.0, Datasets 5.2.0 y Tokenizers 0.23.3.

El dataset de entrenamiento es avnishs17/wordle-tool-calls-sft, orientado a la generacion de llamadas a herramientas para el juego Wordle. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas adicionales como RLHF o DPO. El modelo base Qwen3-1.7B incorpora etiquetas think para el modo de razonamiento, aunque la model card no detalla si el ajuste fino las preserva o modifica.

## Capacidades

- Generacion de texto conversacional en formato de chat (pipeline text-generation con mensajes de rol).
- Llamadas a herramientas (tool calling) orientadas a la resolucion de Wordle.
- Razonamiento multi-paso para interaccion con entornos interactivos.
- Capacidades generales heredadas del Qwen3-1.7B (generacion de texto, razonamiento basico).
- No se dispone de informacion sobre capacidades multilingues, vision, audio ni otros modos.

## Casos de uso

- Agente de Wordle automatizado: el modelo puede generar las llamadas a herramientas necesarias para proponer palabras, recibir retroalimentacion y ajustar la estrategia en cada turno, gracias a su entrenamiento especifico en tool calls para este juego.
- Evaluacion de entornos de agentes: util como modelo de referencia para probar frameworks de tool calling y entornos interactivos (por ejemplo, OpenEnv) en tareas acotadas y reproducibles.
- Generacion de llamadas a funciones estructuradas: puede integrarse en pipelines que requieran emitir JSON o llamadas a herramientas con argumentos concretos, aprovechando el ajuste fino en formato conversacional.
- Prototipado de agentes en entornos de juego: sirve como base para experimentar con tecnicas de planificacion y toma de decisiones en juegos de palabras.
- Investigacion en SFT ligero: ejemplo practico de ajuste fino con TRL sobre un modelo pequeno para una tarea de dominio especifico.
- Despliegue en entornos con recursos limitados: al tener 1.7B de parametros, puede ejecutarse en GPU consumer para pruebas de inferencia y evaluacion de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia general para un modelo de 1.7B, la inferencia en precision completa requiere aproximadamente 3.5 GB de VRAM, y en cuantizacion de 4 bits alrededor de 1-1.5 GB.
- GPU recomendadas: no disponible; por tamano, cabe en GPU consumer como RTX 3060, RTX 4070 o RTX 4090.
- Opciones de despliegue: compatible con transformers (pipeline text-generation) y text-generation-inference segun los tags del Hub; no se confirma soporte de vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-1.7B-Wordle-SFT | 1.720.574.976 | no disponible | no disponible | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1.720.574.976 | no disponible | no disponible | Hugging Face |
| Otros ajustes finos de Qwen3-1.7B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no evaluado; al ser un ajuste fino sobre un modelo pequeno, puede generar llamadas a herramientas incorrectas o argumentos invalidos.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- Caveats para produccion: el modelo esta especializado en Wordle y tool calls; su uso fuera de ese dominio puede degradar respecto al modelo base. No hay benchmarks publicados que avalen su rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/avnishs17/Qwen3-1.7B-Wordle-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/avnishs17/wordle-tool-calls-sft
- Space de trackio: https://huggingface.co/spaces/avnishs17/openenv-wordle-static-2dfdaa
- TRL: https://github.com/huggingface/trl
