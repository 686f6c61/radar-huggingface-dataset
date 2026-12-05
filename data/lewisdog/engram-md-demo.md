# lewisdog/engram-md-demo

## Resumen

Engram-md-demo es un repositorio experimental publicado por el usuario lewisdog que implementa el concepto de "engram cartridges": memorias de hechos desmontables basadas en tablas de búsqueda n-gram con hashing (estilo DeepSeek) que se montan sobre un modelo base congelado en milisegundos y se desmontan dejando el modelo base byte a byte idéntico. El modelo base es Qwen/Qwen3-0.6B-Base (y una variante instruct para el espacio de chat), y los cartuchos añaden conocimiento de recuperación exacta que el modelo base no puede tener por corte de entrenamiento.

El repositorio no contiene un modelo entrenado de forma convencional, sino un conjunto de artefactos GGUF: el modelo base en F16, varios cartuchos de hechos (resultados de la Premier League 2024-25 y 2025-26, poblaciones de 16.000 ciudades) y un adaptador LoRA de formato. Se ejecuta en una rama de llama.cpp y en el navegador mediante un fork de wllama. Es relevante como demostración de una arquitectura de memoria externa plug-and-play para modelos congelados, un patrón que evita el reentrenamiento para inyectar hechos verificables.

El dato de parámetros reportado en safetensors (3.551.232) corresponde a los tensores del adaptador/cartucho, no al modelo base Qwen3-0.6B, que tiene aproximadamente 0,6 mil millones de parámetros. El tamaño total del repositorio es de 3,6 GB, dominado por las conversiones F16 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-0.6B) + memorias n-gram con hashing (engram cartridges) y adaptador LoRA |
| Parametros totales | 3.551.232 en safetensors (artefacto del cartucho/adaptador); base Qwen3-0.6B ~0,6 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (GGUF); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors para el artefacto de parámetros) |

## Arquitectura y entrenamiento

La arquitectura combina un modelo base transformer congelado (Qwen3-0.6B-Base, o Qwen3-0.6B instruct para el espacio de chat) con cartuchos de memoria externa que implementan tablas de búsqueda n-gram con claves hasheadas, inspiradas en el enfoque de memoria tipo DeepSeek. Cada cartucho está vinculado por huella (fingerprint) a una versión exacta del modelo base: los cartuchos de fútbol se entrenan contra el base fusionado con el LoRA de formato, mientras que el cartucho de ciudades se entrena contra el base desnudo. El montaje y desmontaje es instantáneo y no altera los pesos del base.

El entrenamiento de los cartuchos consiste en almacenar pares clave-valor con formato de consulta exacto, por ejemplo "Newcastle v Liverpool | result |" devuelve "2-3 (Liverpool)" y "Nanjing, CN | population |" devuelve "9314685". El adaptador format-lora-2324.gguf se entrenó sobre la temporada 2023-24 para fijar el formato de respuesta y el criterio de parada. Las fuentes de datos son football-data.co.uk (resultados históricos gratuitos) y GeoNames cities15000 (CC-BY 4.0). No se documentan número de tokens de entrenamiento, composición del dataset lingüístico ni fases de RLHF/DPO.

## Capacidades

- Recuperación exacta de hechos almacenados en cartuchos: resultados de partidos de la Premier League 2024-25 y 2025-26 (380 partidos por temporada) y poblaciones de las 16.000 ciudades más grandes del mundo.
- Generación de texto y conversación mediante el base Qwen3-0.6B (variante instruct en el espacio de chat).
- Montaje y desmontaje de memoria en milisegundos sin modificar el modelo base.
- Ejecución nativa en llama.cpp (rama engram) y en navegador mediante fork de wllama.
- Adaptación de formato y parada de generación mediante LoRA (format-lora-2324).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Consulta de resultados deportivos actualizados: montar el cartucho de la temporada 2025-26 sobre el base congelado permite responder con exactitud sobre partidos posteriores al corte de entrenamiento, sin reentrenar ni hacer fine-tuning.
- Base de datos de poblaciones consultable en local: el cartucho de 16.000 ciudades sirve para responder consultas de demografía con una tasa de acierto auditada del 99,49 %, útil en entornos sin conexión.
- Demostración educativa de memoria externa: sirve para ilustrar en clase o en un blog cómo separar conocimiento factual del modelo base y actualizarlo de forma modular.
- Despliegue en navegador: mediante el fork de wllama, permite una demo interactiva de recuperación exacta de hechos sin backend, útil para documentación técnica o demos de producto.
- Sustitución de RAG ligero en dominios acotados: para catálogos pequeños y estables (resultados, censos, tablas de referencia), un cartucho evita la latencia y complejidad de un pipeline de recuperación vectorial.
- Investigación sobre edición de conocimiento: permite experimentar con inyección y revocación de hechos sin tocar los pesos, midiendo el impacto en la generación del base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card reporta únicamente auditorías de recuperación sobre el almacén completo:

| Cartucho | Cobertura | Tasa de acierto |
|---|---|---|
| cartridge-premier-league-2526.gguf | 380 partidos | 100 % (auditoría de generación greedy) |
| cartridge-premier-league-2425.gguf | 380 partidos | 100 % (auditoría de generación greedy) |
| cartridge-cities-16k.gguf | 16.000 ciudades | 99,49 % (81 fallos residuales en stored-keys.json) |
| cartridge-chat-premier-league-2526.gguf | 380 partidos | 100 % (auditoría de almacén completo) |
| cartridge-chat-premier-league-2425.gguf | 380 partidos | 100 % (auditoría de almacén completo) |
| cartridge-chat-cities-16k.gguf | 16.000 ciudades | 99,48 % (fallos en stored-keys.json) |

## Requisitos de hardware

- VRAM estimada: el base Qwen3-0.6B en F16 ocupa aproximadamente 1,2 GB; con los cartuchos y el LoRA, el conjunto cabe holgadamente en menos de 2 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más (RTX 3060, RTX 4060, RTX 4090); también CPU por la baja carga computacional del base.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU discreta moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp (rama engram) y fork de wllama para navegador. No se documenta soporte de vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. El repositorio pesa 3,6 GB por incluir varias conversiones F16 del base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| engram-md-demo (este) | ~0,6 B base + cartuchos | no disponible | Memoria externa n-gram sobre base congelado | Apache-2.0 | GGUF, llama.cpp, wllama |
| Qwen/Qwen3-0.6B-Base | ~0,6 B | no disponible | Transformer estándar | Apache-2.0 | safetensors, GGUF |
| Qwen/Qwen3-0.6B (instruct) | ~0,6 B | no disponible | Transformer ajustado por instrucciones | Apache-2.0 | safetensors, GGUF |

La comparación con sistemas de memoria externa tipo RAG o con arquitecturas de memoria nativa (por ejemplo, enfoques de memoria hash en modelos mayores) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es una demostración experimental, no un modelo listo para producción: el autor lo presenta como "demo" y depende de una rama específica de llama.cpp y de un fork de wllama.
- Los cartuchos están vinculados por huella a una versión exacta del base; cualquier cambio en el base invalida el cartucho.
- La recuperación es exacta solo para el formato de consulta documentado en engram.md; consultas en lenguaje natural libre no están garantizadas.
- El cartucho de ciudades tiene un 0,5 % de fallos residuales documentados en stored-keys.json.
- El modelo base de 0,6 B tiene capacidad limitada de razonamiento y generación; los cartuchos añaden hechos, no capacidades cognitivas.
- No se documentan sesgos, comportamiento multilingüe ni riesgos de alucinación específicos; al ser un base pequeño, la alucinación fuera del almacén de hechos es esperable.
- Licencia Apache-2.0 permite uso comercial, pero los datos de GeoNames son CC-BY 4.0 y requieren atribución; verificar los términos de football-data.co.uk para uso comercial.
- El dato de parámetros en safetensors (3,55 M) no debe confundirse con el tamaño del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lewisdog/engram-md-demo
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Repositorio aoa-engram: https://github.com/trunksio
- Datos de fútbol: https://www.football-data.co.uk/
- Datos de ciudades: https://www.geonames.org/
