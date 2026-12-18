# Henil1/Indraa-Agent-2B-GGUF

## Resumen

Indraa-Agent-2B-GGUF es la distribucion en formato GGUF del modelo Henil1/Indraa-Agent-2B, un modelo de lenguaje conversacional de aproximadamente 1.940 millones de parametros orientado a agentes y tool calling, con soporte para hindi e ingles (incluyendo hinglish). Lo publica el usuario Henil1 en Hugging Face bajo licencia Apache 2.0, y esta pensado para su uso en llama.cpp, Ollama y LM Studio.

El modelo base deriva de la familia Qwen (la etiqueta del repositorio indica qwen3_5) y se ha ajustado especificamente para tareas de agente y llamada a herramientas. Esta ficha cubre la version cuantizada en GGUF, que incluye los formatos Q4_K_M y Q8_0, con un tamano de repositorio de 4,1 GB.

Es relevante porque ofrece un modelo de 2B con capacidad de tool calling y soporte multilingue hindi/ingles en un formato directamente ejecutable en hardware de consumo, aunque el propio autor advierte de que estos ficheros GGUF aun no han sido evaluados con benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen, etiqueta qwen3_5) |
| Parametros totales | 1.942.653.248 (~1,94B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 |
| Idiomas soportados | Hindi (hi), ingles (en); se menciona hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo pertenece a la familia Qwen (etiqueta qwen3_5) y que ha sido ajustado para tareas de agente y tool calling. El modelo base es Henil1/Indraa-Agent-2B, del cual esta version GGUF es una cuantizacion.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card menciona que las puntuaciones publicadas en la tarjeta del modelo principal corresponden al adaptador LoRA, no a estos ficheros GGUF. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en hindi e ingles, con soporte de hinglish.
- Tool calling / function calling: el autor indica que es necesario un runtime que aplique la plantilla de chat del modelo (en llama.cpp, con la opcion `--jinja`) para que las llamadas a herramientas funcionen.
- Uso en flujos de agente, segun la orientacion del modelo (Agent en el nombre).
- Capacidad multilingue limitada a hindi e ingles.
- No se documentan capacidades de vision, audio, matemticas avanzadas ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Asistentes conversacionales en hindi e ingles: el modelo puede gestionar dialogos multi-turno en ambos idiomas, adecuado para aplicaciones de atencion al usuario dirigidas a hablantes de hindi o hinglish.
- Integracion de tool calling en aplicaciones locales: al ejecutarse en llama.cpp, Ollama o LM Studio, permite conectar el modelo a funciones externas (APIs, calculadoras, busquedas) en entornos de escritorio o servidores ligeros.
- Prototipado rapido de agentes: su tamano de ~2B y formato GGUF facilitan experimentar con flujos de agente en hardware de consumo antes de escalar a modelos mayores.
- Despliegue en entornos con recursos limitados: la cuantizacion Q4_K_M reduce el uso de memoria, permitiendo ejecutar el modelo en equipos sin GPU dedicada o con GPU de gama media.
- Automatizacion de tareas locales con privacidad: al ejecutarse en local mediante Ollama o LM Studio, los datos no salen del equipo, util para procesar texto sensible en hindi o ingles.
- Educacion y pruebas de modelos multilingues: util para investigar el comportamiento de modelos pequenos en hinglish y evaluar su fiabilidad en tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que estos ficheros GGUF no han sido evaluados y que las puntuaciones de la tarjeta del modelo principal corresponden al adaptador LoRA.

## Requisitos de hardware

- VRAM estimada: para Q4_K_M, aproximadamente 1,5-2 GB de memoria; para Q8_0, aproximadamente 2,5-3 GB (estimacion segun el numero de parametros y la cuantizacion; no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; el modelo tambien puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores; tambien en equipos sin GPU mediante CPU.
- Opciones de despliegue: llama.cpp (con `--jinja` para tool calling), Ollama, LM Studio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Indraa-Agent-2B-GGUF | ~1,94B | no disponible | Apache 2.0 | GGUF | Orientado a tool calling, hindi/ingles |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32K (segun documentacion de Qwen) | Apache 2.0 | safetensors, GGUF | Modelo generalista multilingue |
| Llama-3.2-1B-Instruct | ~1,2B | 128K (segun documentacion de Meta) | Llama 3.2 Community License | safetensors, GGUF | Modelo generalista, licencia con restricciones |

Nota: los datos de contexto y licencia de los modelos comparables provienen de documentacion publica general y no de la informacion proporcionada en esta busqueda; verificar antes de usar en produccion.

## Limitaciones y advertencias

- Los ficheros GGUF no han sido evaluados con benchmarks; el rendimiento real es desconocido.
- El tool calling requiere un runtime que aplique la plantilla de chat del modelo (en llama.cpp, `--jinja`); sin ello, las llamadas a herramientas pueden fallar.
- Cobertura linguistica limitada a hindi e ingles; no se garantiza un buen rendimiento en otros idiomas.
- Riesgo de alucinacion propio de modelos de ~2B parametros, especialmente en tareas de razonamiento complejo.
- No se documentan sesgos conocidos ni datos de entrenamiento, lo que dificulta evaluar su comportamiento en dominios sensibles.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base (Henil1/Indraa-Agent-2B) y de la familia Qwen subyacente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Henil1/Indraa-Agent-2B-GGUF
- Modelo base: https://huggingface.co/Henil1/Indraa-Agent-2B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
