# curia007/lotto-mlx

## Resumen

lotto-mlx es un modelo conversacional de generacion de texto publicado por el usuario curia007 en Hugging Face, derivado de curia007/lottery-chat y, en ultima instancia, de mlx-community/Qwen3-4B-4bit (familia Qwen3, 4B parametros, cuantizado a 4 bits en formato MLX). Su proposito declarado es servir como modelo de chat para la aplicacion oMLX mostrando pronosticos guardados y resultados publicados de loterias (Powerball e Idaho Pick 3 Day y Night), no como un predictor numerico real.

El modelo es, en esencia, un Qwen3-4B 4-bit sin cambios en los pesos, al que se le ha modificado la plantilla de chat para incorporar una instantanea fechada de pronosticos y resultados. Los doce modelos numericos originales de MLX se conservan por separado en el directorio `forecast/` del repositorio. La relevancia practica es limitada: es un caso de demostracion de integracion de datos estaticos en una plantilla de chat, publicado el 30 de diciembre de 2026 con 0 descargas y 0 likes.

El autor advierte explicitamente de que el modelo no puede obtener datos en vivo, ejecutar los modelos numericos ni acceder a ningun panel, y de que los pronosticos no tienen ventaja demostrada sobre el azar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (base: mlx-community/Qwen3-4B-4bit), no se detalla configuracion interna |
| Parametros totales | No disponible (el modelo base Qwen3-4B sugiere ~4B, dato no verificado en el repo) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (formato MLX) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (aplicada a los ficheros de Qwen3 segun la model card) |
| Formato de pesos | safetensors en formato MLX (libreria: mlx) |

## Arquitectura y entrenamiento

El repositorio contiene un modelo Qwen3-4B cuantizado a 4 bits en formato MLX, derivado de mlx-community/Qwen3-4B-4bit a traves de curia007/lottery-chat. La model card indica que los pesos del modelo de lenguaje no han sido modificados y que la unica alteracion relevante es la plantilla de chat, que inserta una instantanea fechada con los ultimos pronosticos guardados y los resultados publicados de Powerball e Idaho Pick 3 Day y Night. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO adicionales.

Aparte del modelo conversacional, el repositorio conserva en `forecast/` doce redes de MLX dedicadas a inferencia numerica, con un cargador en Python (`example.py`) y un fichero `requirements.txt` para ejecutarlas en Apple Silicon. Los detalles de entrenamiento y fuentes de datos de esas redes se recogen en `FORECAST.md`. La carga de la cuantizacion 4-bit MLX es la unica optimizacion tecnica documentada.

## Capacidades

- Generacion de texto conversacional multirronda en formato chat (pipeline text-generation).
- Respuesta a preguntas sobre pronosticos y resultados de loterias incluidos en la instantanea de la plantilla de chat (por ejemplo, "Show the five Powerball predictions" o "What are the Idaho Pick 3 Night picks?").
- Capacidad de razonamiento, codigo y matematicas heredada del modelo base Qwen3-4B, aunque no se documenta en el repositorio.
- No dispone de acceso a datos en vivo ni de ejecucion de los modelos numericos de `forecast/` desde el modelo conversacional.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el autor no documenta idiomas soportados.
- Capacidad especial: la plantilla de chat modificada que inyecta la instantanea fechada de pronosticos.

## Casos de uso

- Demostracion de chat integrado en oMLX: el modelo permite iniciar una conversacion nueva con la plantilla empaquetada y consultar los pronosticos y resultados de Powerball e Idaho Pick 3 Day/Night presentes en la instantanea, util para mostrar el flujo de la aplicacion oMLX.
- Consulta de resultados historicos en un entorno sin red: al estar los resultados incrustados en la plantilla, el modelo puede responder preguntas sobre el estado guardado sin requerir conexion, siempre que el usuario verifique la fecha de la instantanea.
- Prototipado de plantillas de chat con datos estaticos: sirve como ejemplo tecnico de como inyectar un snapshot JSON o textual en una plantilla de chat de Qwen3 y evaluar su comportamiento en MLX.
- Referencia para despliegues MLX en Apple Silicon: el repositorio incluye `example.py` y `requirements.txt` para ejecutar las doce redes numericas de `forecast/` junto al chat, util como base para pipelines locales de series temporales en Mac.
- Punto de partida para fine-tuning o adaptacion: al estar bajo licencia Apache 2.0 y conservar los pesos originales de Qwen3-4B, puede reutilizarse como base para experimentos propios con datos de loterias o series temporales.
- Evaluacion de riesgos de alucinacion numerica: el caso de uso documentado por el propio autor, que advierte de que el modelo puede copiar mal o inventar numeros, sirve como ejemplo practico de por que los pronosticos generados por LLM no deben tratarse como datos fiables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el repositorio ocupa 2.3 GB (pesos 4-bit MLX), por lo que el modelo cabe holgadamente en memoria unificada de Apple Silicon.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (chips M1/M2/M3/M4); no se documenta soporte en GPU NVIDIA.
- Cabe en consumer GPU: no aplica en el sentido habitual, ya que MLX no esta pensado para GPUs dedicadas; el modelo base Qwen3-4B en 4-bit cabria en una GPU consumer de 8 GB o mas si se convirtiera a otro formato, pero ese uso no esta documentado.
- Opciones de despliegue: libreria mlx; el autor menciona la aplicacion oMLX y un `example.py` con `requirements.txt` para las redes numericas de `forecast/`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| curia007/lotto-mlx | No disponible (~4B, base Qwen3-4B) | No disponible | MLX, 4-bit, safetensors | Apache 2.0 | Modelo base: curia007/lottery-chat |
| curia007/lottery-chat | No disponible | No disponible | No disponible | Apache 2.0 (segun herencia) | Modelo base directo de lotto-mlx |
| mlx-community/Qwen3-4B-4bit | 4B (segun nombre) | No disponible | MLX, 4-bit, safetensors | Apache 2.0 | Modelo base original del que derivan los anteriores |
| Qwen3-4B (oficial) | 4B (segun nombre) | No disponible | safetensors | Apache 2.0 | Version no cuantizada del modelo base |

La comparativa se limita a la cadena de derivacion documentada; no hay datos de rendimiento ni de contexto que permitan comparar calidad entre variantes.

## Limitaciones y advertencias

- El modelo no puede obtener datos en vivo, ejecutar los modelos numericos ni acceder a ningun panel; la informacion proviene de una instantanea fechada incrustada en la plantilla de chat.
- El autor advierte de que el modelo puede copiar mal o inventar numeros; hay que verificar la instantanea y la fecha del sorteo.
- Los pronosticos no tienen ventaja demostrada sobre el azar, segun la propia model card.
- La ventana de contexto y los idiomas soportados no estan documentados.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Para obtener datos actualizados es necesario volver a descargar la revision main y recargar el modelo.
- Restricciones de licencia: la licencia Apache 2.0 se aplica a los ficheros de Qwen3 segun la model card; no se indican restricciones adicionales para uso comercial, pero conviene revisar los terminos de mlx-community/Qwen3-4B-4bit y de curia007/lottery-chat.
- El repositorio registra 0 descargas y 0 likes, sin evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/curia007/lotto-mlx
- Modelo base directo: https://huggingface.co/curia007/lottery-chat
- Modelo base original: https://huggingface.co/mlx-community/Qwen3-4B-4bit
- Revision numerica original: https://huggingface.co/curia007/lottery-chat/tree/dd878420db2bbcee9055564a4dbbe8779e245a72
- Documentacion de entrenamiento y datos de las redes numericas: `FORECAST.md` (incluido en el repositorio)
- Script de ejemplo: `example.py` (incluido en el repositorio)
