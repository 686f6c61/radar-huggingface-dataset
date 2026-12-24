# Cerwn/turkce-roleplay-8b-v1

## Resumen
Cerwn/turkce-roleplay-8b-v1 es un ajuste fino orientado a rol conversacional en turco, publicado por el usuario Cerwn en Hugging Face. El repositorio distribuye unicamente pesos en formato GGUF (fichero Hermes-3-Llama-3.1-8B.Q4_K_M.gguf), lo que indica que el modelo base de partida es Hermes-3-Llama-3.1-8B de NousResearch y que el autor lo reentreno y convirtio con Unsloth.

El modelo tiene 8.030.261.312 parametros (8B) y ocupa 4,9 GB en el repositorio, consistente con una cuantizacion Q4_K_M. Su proposito declarado es el roleplay en turco, con un Modelfile de Ollama incluido para despliegue sencillo y compatibilidad con llama.cpp y endpoints compatibles con la API de chat.

La relevancia es limitada pero clara: cubre un nicho poco atendido (roleplay en turco con pesos ligeros ejecutables en local) y facilita su uso en cualquier maquina consumer. No obstante, no hay informacion publicada sobre licencia, idiomas soportados, benchmark ni datos de entrenamiento, por lo que su evaluacion en produccion exige verificacion manual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (derivada de Hermes-3-Llama-3.1-8B); detalles no disponibles |
| Parametros totales | 8.030.261.312 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en el repo) |
| Idiomas soportados | No disponibles oficialmente; por nombre del modelo, orientado a turco |
| Licencia | No disponible |
| Formato de pesos | GGUF (llama.cpp); un fichero Q4_K_M |

## Arquitectura y entrenamiento
El modelo parte de una base de tipo Llama 3.1 8B, segun el nombre del fichero de pesos (Hermes-3-Llama-3.1-8B.Q4_K_M.gguf), y se ha ajustado para conversacion de rol en turco. El ajuste fino y la conversion a GGUF se realizaron con Unsloth, segun la model card, que tambien indica que el comportamiento del token BOS se modifico para asegurar compatibilidad con GGUF.

No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF, DPO u otras tecnicas de alineacion, ni hiperparametros del ajuste. Tampoco hay informacion sobre novedades tecnicas en la arquitectura: al tratarse de un ajuste fino de un modelo base Llama, cabe esperar la arquitectura transformer estandar con RoPE y attention causal, pero no se documenta explicitamente.

## Capacidades
- Generacion de texto conversacional orientada a roleplay, presumiblemente en turco segun el nombre del modelo.
- Integracion con llama.cpp mediante llama-cli con flag --jinja (plantilla de chat Jinja).
- Compatibilidad con Ollama mediante Modelfile incluido.
- Compatibilidad con endpoints estilo OpenAI indicada por el tag endpoints_compatible del Hub.
- Ejecucion local en recursos modestos gracias a la cuantizacion Q4_K_M.
- Capacidades de razonamiento, codigo, matematicas, tool calling o agentes: no documentadas.
- Capacidades multimodales: no disponibles para este modelo (la plantilla de la model card menciona llama-mtmd-cli, pero no se aportan ficheros multimodales).
- Capacidades multilingues adicionales al turco: no documentadas.

## Casos de uso
- Chatbots de rol en turco para ocio o videojuegos: el modelo esta ajustado especificamente para diálogos de personaje y puede desplegarse en local con Ollama usando el Modelfile provisto, sin depender de APIs externas.
- Asistentes conversacionales en turco para prototipos: con una cuantizacion Q4_K_M de ~4-5 GB, es viable ejecutarlo en portatiles con GPU consumer y usarlo para validar flujos conversacionales antes de escalar a modelos mayores.
- Generacion de narrativa interactiva: adecuado para aplicaciones tipo novela visual o RPG de texto donde el modelo mantiene un personaje consistente a lo largo de la conversacion (siempre que el contexto del modelo base, presumiblemente 8K tokens, sea suficiente).
- Entrenamiento y evaluacion de tecnicas de roleplay: sirve como baseline turco para comparar tecnicas de ajuste fino (LoRA, DPO) frente al modelo base Hermes-3.
- Investigacion sobre modelos pequenos multilingues: permite analizar como un ajuste fino en un idioma concreto afecta a la calidad conversacional y al olvido catastrofico del modelo original.
- Despliegue en entornos sin conexion: al ser GGUF y funcional con llama.cpp, se puede integrar en aplicaciones de escritorio o embebidas sin salida a Internet, util en escenarios de privacidad o entornos aislados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 5-6 GB para el fichero Q4_K_M (4,9 GB en disco), mas overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070, etc.) para uso comodo; A100/H100 innecesarias pero validas para servir en lote.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores con la cuantizacion Q4_K_M; en 6 GB seria ajustado y dependeria del tamano de contexto.
- Despliegue: llama.cpp (llama-cli con --jinja), Ollama (Modelfile incluido), servidores GGUF compatibles y endpoints compatibles con la API de chat.
- Latencia y throughput: no disponibles; al ser 8B en Q4_K_M, cabe esperar decenas de tokens por segundo en GPUs consumer modernas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cerwn/turkce-roleplay-8b-v1 | 8B | No disponible | Roleplay en turco (GGUF Q4_K_M) | No disponible | Hugging Face (repo GGUF) |
| NousResearch/Hermes-3-Llama-3.1-8B | 8B | 128K | Asistente generalista e instruct | Llama 3.1 Community | Hugging Face |
| Llama 3.1 8B Instruct | 8B | 128K | Asistente general multitarea | Llama 3.1 Community | Hugging Face, Meta |
| Modelos de roleplay turco equivalents | No disponible | No disponible | Roleplay | No disponible | No disponible |

La comparativa indica que el modelo se posiciona como un ajuste fino del Hermes-3-Llama-3.1-8B, pero no hay datos publicados sobre metricas que permitan cuantificar la mejora respecto al base.

## Limitaciones y advertencias
- Ausencia total de documentacion sobre licencia: no se puede confirmar si permite uso comercial; debe contactarse con el autor o asumir la licencia del modelo base (Llama 3.1 Community, que tiene restricciones).
- Riesgo de alucinacion no evaluado; al ser un modelo de roleplay, puede priorizar coherencia narrativa sobre exactitud factual.
- No hay informacion sobre el dataset de entrenamiento ni sobre sesgos conocidos; los modelos de roleplay suelen heredar sesgos del modelo base y del corpus de ajuste.
- Calidad en idiomas distintos del turco no documentada; cabe esperar degradacion respecto al modelo base en ingles y otros idiomas.
- Longitud de contexto no indicada; si hereda los 128K de Llama 3.1, la cuantizacion Q4_K_M y la ausencia de evaluacion en ventanas largas son un riesgo.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere poca validacion por parte de la comunidad; no hay informes de uso independiente.
- La modificacion del token BOS para compatibilidad GGUF puede provocar diferencias de comportamiento respecto al modelo original; conviene verificar la calidad con la plantilla Jinja indicada (--jinja).
- Solo se publica una cuantizacion Q4_K_M; si se necesita Q8, FP16 o variantes para vLLM, habra que reconvertir desde el modelo base o contactar con el autor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Cerwn/turkce-roleplay-8b-v1
- Unsloth (framework de ajuste fino y conversion a GGUF): https://github.com/unslothai/unsloth
- Modelo base implicito (Hermes-3-Llama-3.1-8B): https://huggingface.co/NousResearch/Hermes-3-Llama-3.1-8B
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
