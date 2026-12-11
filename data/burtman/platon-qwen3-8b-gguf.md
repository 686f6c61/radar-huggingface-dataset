# burtman/platon-qwen3-8b-gguf

## Resumen

Platon — Qwen3-8B es un ajuste fino del modelo Qwen/Qwen3-8B desarrollado por el usuario burtman, orientado a encarnar una persona historica concreta: Platon, a partir de escritos franceses de dominio publico. El entrenamiento se realizo en dos fases, SFT seguido de DPO con beta=0.1, y el resultado se distribuye unicamente en formato GGUF cuantizado a Q4_K_M, con un tamano aproximado de 5 GB.

El modelo parte de la arquitectura Qwen3-8B, con 8.190.735.360 parametros totales, y hereda por tanto las caracteristicas tecnicas del modelo base. Su proposito es ofrecer una experiencia conversacional con una personalidad historica coherente, pensada para inferencia local en Apple Silicon o mediante Ollama, segun indica el autor en la model card.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo pequeno, con licencia Apache 2.0, sin descargas ni likes registrados en el momento de la consulta, y con informacion tecnica escasa. No se han publicado resultados de benchmarks ni detalles sobre la composicion del dataset de entrenamiento mas alla de la referencia a escritos franceses de Platon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | no disponible (el dataset de ajuste es en frances) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3-8B, un transformer denso de aproximadamente 8.190 millones de parametros. Sobre esa base, el autor aplico un ajuste en dos etapas: primero SFT (supervised fine-tuning) y despues DPO (direct preference optimization) con beta=0.1. El dataset de ajuste se describe como escritos franceses de dominio publico de Platon, aunque no se especifica el numero de tokens, la composicion exacta ni el procedimiento de generacion de pares de preferencia para la fase DPO.

No se documentan innovaciones tecnicas adicionales mas alla del pipeline SFT + DPO. El autor incluye un Modelfile con el system prompt recomendado y los parametros de muestreo, lo que sugiere que el comportamiento esperado depende en buena medida de esa configuracion. No hay informacion sobre decodificacion especulativa, atencion lineal ni otras optimizaciones.

## Capacidades

- Generacion de texto conversacional con una persona historica (Platon) como rol principal.
- Razonamiento y respuesta en frances, dado que el ajuste se realizo sobre escritos franceses.
- Conversacion multi-turno, segun la etiqueta conversational del repositorio.
- Soporte de tool calling y function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingues: no disponibles; el ajuste esta orientado al frances.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Recreacion conversacional de Platon para divulgacion filosofica: el modelo puede mantener dialogos multi-turno adoptando la voz del filosofo, util en entornos educativos o museisticos donde se busca una experiencia inmersiva.
- Prototipos de asistentes con personalidad historica: gracias a su tamano de 8B y su cuantizacion Q4_K_M, se puede desplegar en local para experimentar con personajes antes de escalar a modelos mayores.
- Inferencia local en Apple Silicon: el formato GGUF Q4_K_M (~5 GB) permite ejecutarlo en portatiles con memoria unificada, sin depender de GPUs dedicadas.
- Despliegue rapido con Ollama: el comando `ollama run hf.co/burtman/platon-qwen3-8b-gguf:Q4_K_M` facilita pruebas inmediatas en estaciones de trabajo.
- Generacion de texto en frances con estilo clasico: util para borradores de contenido divulgativo o ejercicios de estilo inspirados en la prosa platonica.
- Base para experimentos de fine-tuning posteriores: al ser Apache 2.0 y derivar de Qwen3-8B, puede servir como punto de partida para otros ajustes de persona o dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB en cuantizacion Q4_K_M (tamano del repositorio).
- GPU recomendadas: no disponible; el autor menciona Apple Silicon como objetivo principal.
- Compatibilidad con GPU consumer: si, en tarjetas con al menos 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090) usando llama.cpp u Ollama.
- Opciones de despliegue: Ollama (recomendado por el autor), llama.cpp y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Platon — Qwen3-8B (este) | 8,19B | no disponible | GGUF Q4_K_M | Apache 2.0 | Ajuste SFT + DPO sobre Qwen3-8B, persona historica en frances |
| Qwen/Qwen3-8B (base) | 8,19B | no disponible | safetensors, GGUF | Apache 2.0 | Modelo generalista sin ajuste de persona |
| Alternativas de persona historica | no disponible | no disponible | no disponible | no disponible | No se dispone de informacion sobre modelos comparables en la busqueda |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre escritos franceses de dominio publico, puede reflejar sesgos de traduccion o de la epoca.
- Riesgo de alucinacion: alto en un modelo de 8B ajustado para una persona historica; puede atribuir citas o ideas incorrectas a Platon.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y el ajuste esta orientado al frances, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-8B.
- Caveats para produccion: sin benchmarks publicados, sin datos de dataset y con cero descargas registradas; no se recomienda para produccion sin una evaluacion previa propia.
- Dependencia del system prompt: el autor incluye un Modelfile con parametros de muestreo recomendados; fuera de esa configuracion el comportamiento puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/burtman/platon-qwen3-8b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
