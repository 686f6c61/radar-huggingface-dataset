# bhavesh122/Soraion-AI-8B-GGUF

## Resumen

Sora-Sink-8B es un ajuste fino conversacional de Qwen3-8B desarrollado por SoraionAI (publicado en el Hub por el usuario bhavesh122), orientado a asistencia general en Hinglish e ingles. El modelo se distribuye en formato GGUF cuantizado (Q4_K_M) junto con un Modelfile de Ollama, lo que permite ejecutarlo de forma local con llama.cpp, Ollama o LM Studio sin depender de API externas. El objetivo declarado es responder preguntas cotidianas, redaccion, lluvia de ideas y tareas de trabajo en el idioma real del usuario.

Deriva de Qwen3-8B (8.190.735.360 parametros en los pesos completos), por lo que hereda la arquitectura transformer de esa familia. El ajuste se realizo con Unsloth y la conversion a GGUF tambien con las utilidades de Unsloth. La licencia Apache 2.0 y el tamano de 8B lo hacen atractivo para despliegue en hardware consumer: el repo ocupa 5,0 GB.

Su relevancia actual es acotada pero clara: es una opcion local ligera, sin restricciones de API, para usuarios y equipos que necesitan un asistente bilingue en ingles e hindi o Hinglish. No obstante, el modelo cuenta con muy poca traccion (121 descargas y 1 like) y no publica benchmarks ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | No disponible (heredada de Qwen3-8B; no confirmada en la documentacion del autor) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (en), hindi (hi) / Hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen3-8B.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, una arquitectura transformer de 8.190.735.360 parametros. Sobre esa base se aplico un ajuste fino (fine-tuning) con Unsloth para especializarlo en conversacion general en Hinglish e ingles, y posteriormente se convirtio a GGUF para inferencia local. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO.

No se documentan innovaciones tecnicas propias mas alla del ajuste fino y la cuantizacion. El empaquetado incluye un Modelfile de Ollama y se recomienda su uso con la opcion `--jinja` de llama.cpp, que activa el parser de plantillas de chat.

## Capacidades

- Generacion de texto conversacional en ingles e hindi o Hinglish.
- Asistencia general: preguntas cotidianas, redaccion, generacion de ideas y tareas de trabajo.
- Conversacion multi-turno (segun la descripcion del autor).
- Ejecucion completamente local con llama.cpp, Ollama y LM Studio, sin limites de API.
- Soporte de tool calling o function calling: no documentado por el autor.
- Capacidades de agentes y razonamiento multi-paso: no documentadas.
- Vision, audio u otras modalidades: no documentadas.
- Modo de razonamiento: no documentado para este ajuste (la base Qwen3 lo soporta, pero el autor no lo confirma tras el fine-tuning).

## Casos de uso

- Asistente conversacional local en ingles e hindi: el modelo esta ajustado especificamente para responder en Hinglish o ingles, por lo que es adecuado para usuarios que mezclan ambos idiomas en su dia a dia.
- Redaccion de borradores de correos y mensajes: permite generar textos de trabajo en el idioma del usuario sin enviar datos a servicios en la nube.
- Generacion de ideas y contenido creativo: la orientacion conversacional del ajuste encaja con lluvia de ideas y propuestas rapidas.
- Despliegue en portatiles o estaciones de trabajo sin GPU dedicada: con cuantizacion Q4_K_M y 5,0 GB de repo, cabe en hardware de consumo modesto mediante Ollama.
- Entornos con requisitos de privacidad: al ejecutarse 100 % en local, es apto para procesar informacion que no debe salir de la organization.
- Prototipado rapido con Modelfile de Ollama: el repositorio incluye un Modelfile, lo que facilita levantar un endpoint local compatible en minutos para demos o pruebas internas.
- Practicas o entornos educativos en hindi e ingles: sirve como ejemplo de fine-tuning con Unsloth y conversion a GGUF para quienes quieren replicar el flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con Q4_K_M: aproximadamente 5 GB de pesos; se recomienda alrededor de 6-8 GB de VRAM o memoria unificada para margen de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090; en datacenter, A100 o H100 para mayor concurrencia y contexto.
- Cabe en GPU consumer: si, practicamente cualquier GPU con 8 GB o mas de VRAM (incluso hardware integrado potente o Apple Silicon con memoria unificada).
- Opciones de despliegue: llama.cpp, Ollama (Modelfile incluido), LM Studio; otras (vLLM, TGI) no estan documentadas para el formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sora-Sink-8B | 8.190.735.360 | No disponible | Apache 2.0 | GGUF (Q4_K_M) | Fine-tune de Qwen3-8B en Hinglish/ingles |
| Qwen3-8B (base) | ~8B | No disponible en la info | Apache 2.0 | Safetensors y multiples | Modelo original, referencia directa |
| Qwen2.5-7B-Instruct | ~7B | No disponible en la info | Apache 2.0 | Safetensors, GGUF | Alternativa conversacional local de tamano similar |
| Llama 3.1 8B Instruct | ~8B | No disponible en la info | Llama 3.1 Community | Muchos formatos | Alternativa 8B muy extendida |

La comparacion cuantitativa de rendimiento no es posible porque el autor no publica benchmarks.

## Limitaciones y advertencias

- Riesgo de alucinacion propio de un modelo de 8B ajustado sobre conversacion generica; no hay evaluaciones que lo cuantifiquen.
- Cobertura idiomatica limitada a ingles e hindi o Hinglish; el rendimiento en espanol u otros idiomas no esta documentado.
- Sesgos conocidos: no documentados; se heredan los del modelo base Qwen3-8B.
- Longitud de contexto no confirmada tras el ajuste fino.
- Licencia Apache 2.0 permisiva para uso comercial, sin clausulas adicionales del autor, pero conviene revisar los terminos de Qwen3-8B.
- Proyecto con muy baja adopcion (121 descargas) y sin mantenimiento verificable; advertencia para uso en produccion.
- Nomenclatura inconsistente: el ID del repo es `Soraion-AI-8B-GGUF`, el nombre de la model card es `Sora-Sink-8B` y el comando de ejemplo usa `SoraionAI/Sora-sink-8B`; conviene verificar el nombre correcto antes de automatizar descargas.
- No hay datos sobre soporte de etiquetas think, tool calling ni comportamiento en agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bhavesh122/Soraion-AI-8B-GGUF
- Sitio del autor: https://www.soraionai.in
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B (referencia no enlazada en la info disponible)
- Unsloth: https://github.com/unslothai/unsloth (herramienta citada en la model card)
