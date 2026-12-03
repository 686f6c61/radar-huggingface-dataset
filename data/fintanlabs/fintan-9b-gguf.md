# fintanlabs/Fintan-9B-GGUF

## Resumen

Fintan-9B-GGUF es una distribucion en formato GGUF del modelo Fintan-9B, desarrollado por Fintan Labs (Garnet Taurus Ltd, Reino Unido) a partir del modelo base Qwen/Qwen3.5-9B. El modelo incorpora un mecanismo de aprendizaje continuo ("continual learning") que permite aplicar actualizaciones de conocimiento sobre el modelo base sin reentrenar los pesos originales: cada actualizacion se carga junto al modelo base y se activa por peticion. El repositorio incluye tanto los ficheros cuantizados listos para Ollama y llama.cpp como el codigo de enrutamiento ("front door") que decide que peticion va al modelo con la actualizacion y cual al modelo plano.

El interes practico esta en su propuesta de inyectar conocimiento nuevo (en este caso, un paquete de noticias fechado el 27 de noviembre de 2026) manteniendo el rendimiento general del modelo base: segun las mediciones del autor, el modelo con la actualizacion integrada responde correctamente 142 de 172 preguntas sobre esas noticias, mientras que en MMLU (300 preguntas) obtiene un 76,7 % frente al 77,7 % del modelo plano, y en GSM8K (200 preguntas) un 93,0 % en ambos casos.

El modelo tiene 9.197.093.888 parametros (aproximadamente 9,2 mil millones) y se distribuye bajo licencia Apache 2.0, heredando los terminos del modelo base Qwen3.5-9B. Esta pensado para entornos de desarrollo y prototipado que necesiten actualizar conocimiento de forma incremental sin reentrenar, aunque el propio autor advierte que el proyecto esta en fase temprana y que buena parte de los escenarios (contextos menores, tarjetas de 8 GB, LM Studio, Windows) aun no se han medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B); no se detalla en la informacion disponible |
| Parametros totales | 9.197.093.888 (aproximadamente 9,2 B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 8k en las mediciones publicadas; el contexto maximo del modelo base no se detalla |
| Tipos de cuantizacion | Q4_K_M (4 bits, 5,8 GB) y Q8_0 (8 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (el modelo base Qwen3.5-9B mantiene su propia licencia y terminos) |
| Formato de pesos | GGUF (compatible con Ollama y llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.5-9B (numero de capas, dimension del modelo, tipo de atencion, etc.). Lo que si se describe es el mecanismo diferencial de Fintan-9B: un sistema de aprendizaje continuo en el que las actualizaciones de conocimiento se almacenan como artefactos separados (directorio `updates/`, descritos por `manifest.json` y `background.json`) y se cargan junto al modelo base, activandose por peticion. En el despliegue sobre Ollama, un servicio de enrutamiento en Python ("front door", puerto 8900) decide si cada consulta se dirige al modelo con la actualizacion de noticias o al modelo plano.

El modelo base esta cuantizado a Q4_K_M y Q8_0. El fichero Q8_0 (`Fintan-9B-base-Q8_0.gguf`) esta pensado para llama.cpp en Apple Silicon, donde las actualizaciones se aprenden localmente usando MLX de Apple y se cargan junto al modelo base. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de conversaciones multi-turno.
- Respuesta a preguntas sobre un paquete de conocimiento inyectado (noticias fechadas el 27 de noviembre de 2026), con enrutamiento automatico entre el modelo actualizado y el modelo plano.
- Aprendizaje continuo local: en Apple Silicon, las nuevas actualizaciones se aprenden en la maquina con MLX y se aplican por peticion.
- Razonamiento matematico basico (GSM8K, 93,0 % en las mediciones del autor).
- Conocimiento general y academico (MMLU, 76,7 % con actualizacion, 77,7 % en el modelo plano).
- Compatibilidad con la API de chat de Ollama y llama.cpp (`/v1/chat/completions`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Actualizacion de conocimiento sin reentrenamiento: un equipo puede inyectar un paquete de noticias o documentos internos como actualizacion separada y servir un modelo que responde sobre ese contenido sin tocar los pesos base. El enrutamiento del front door garantiza que las preguntas no relacionadas sigan yendo al modelo plano.
- Prototipado de asistentes con conocimiento temporal: util para demos o entornos de investigacion donde el conocimiento cambia con frecuencia y se quiere evitar un ciclo completo de fine-tuning.
- Despliegue local en estaciones de trabajo: con los ficheros Q4_K_M (5,8 GB) el modelo cabe en GPUs de consumo y permite experimentar con Ollama o llama.cpp sin infraestructura en la nube.
- Evaluacion de tecnicas de aprendizaje continuo: el repositorio incluye el codigo del front door, los manifiestos y los scripts de servicio, lo que facilita reproducir las mediciones y comparar variantes.
- Flujos de trabajo en Apple Silicon: el fichero Q8_0 con MLX permite aprender actualizaciones en un Mac y servirlas con llama.cpp, adecuado para desarrolladores que trabajan en local.
- Base para pipelines de curacion de noticias o documentacion: el mecanismo de actualizaciones fechadas encaja en procesos donde se genera periodicamente un paquete de conocimiento y se sirve junto al modelo.
- Experimentacion academica con modelos de ~9B: el rendimiento en MMLU y GSM8K permite usar el modelo como linea base en estudios sobre inyeccion de conocimiento.

## Benchmarks y rendimiento

Mediciones publicadas por el autor (30 de noviembre, una tarjeta grafica, Ollama 0.40.19, contexto de 8k, 8 peticiones simultaneas, a traves del front door, una sola ejecucion):

| Benchmark | Fintan-9B (con actualizacion) | Modelo plano |
|---|---|---|
| Preguntas de noticias incluidas (172) | 142 correctas | No medido |
| MMLU (300 preguntas) | 76,7 % | 77,7 % |
| GSM8K (200 preguntas) | 93,0 % | 93,0 % |
| VRAM en uso (ambos modelos cargados) | 16,2 GB | — |

Enrutamiento observado: las 500 peticiones ordinarias fueron al modelo plano y las 172 preguntas de noticias al modelo con actualizacion. En una prueba del 2 de diciembre sobre el servidor de llama.cpp (ejecutada en una tarjeta grafica), el modelo con actualizacion respondio correctamente 145 de las 172 preguntas de noticias y 0 de 20 peticiones cotidianas se enviaron a la actualizacion. El autor indica que no se han medido contextos menores, la carga de un solo modelo en una tarjeta de 8 GB, LM Studio ni Windows.

## Requisitos de hardware

- VRAM estimada: 16,2 GB con ambos modelos cargados simultaneamente (medicion del autor con Q4_K_M y contexto de 8k). El fichero Q4_K_M ocupa 5,8 GB en disco; el Q8_0 es mayor (el repositorio completo pesa 21,3 GB).
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. Las mediciones se hicieron en una unica tarjeta grafica sin identificar.
- GPU de consumo: el autor no ha medido el escenario de una sola tarjeta de 8 GB con un unico modelo cargado; queda pendiente de validacion.
- Opciones de despliegue: Ollama (version 0.40.19 o superior; la 0.40.17 falla en cada respuesta), llama.cpp (servidor), MLX en Apple Silicon para el aprendizaje de actualizaciones, y el front door en Python 3 (puerto 8900).
- Latencia y throughput: no disponibles. Las mediciones se hicieron con 8 peticiones simultaneas y contexto de 8k, sin publicar cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Fintan-9B-GGUF | 9,2 B | 8k medido | Apache 2.0 | GGUF | Aprendizaje continuo con actualizaciones por peticion; MMLU 76,7 %, GSM8K 93,0 % |
| Qwen/Qwen3.5-9B (base) | 9,2 B | No disponible | Licencia propia de Qwen | Safetensors y otros | Modelo base del que deriva Fintan; sin mecanismo de actualizaciones |
| Alternativas de ~9B en GGUF | No disponible | No disponible | No disponible | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se han publicado en la informacion disponible comparaciones directas con otros modelos de tamano similar mas alla del propio modelo base.

## Limitaciones y advertencias

- El fichero con la actualizacion integrada (`Fintan-9B-news-2026-11-27-Q4_K_M.gguf`) no debe usarse de forma aislada: con la actualizacion siempre activa, el modelo responde todo con el estilo breve aprendido para hechos y no aprende en la maquina del usuario.
- El proyecto esta en fase temprana: el autor reconoce que no se han medido contextos menores, la carga de un solo modelo en tarjetas de 8 GB, LM Studio ni Windows.
- Solo se declara soporte de ingles; no hay capacidades multilingues documentadas.
- El conocimiento inyectado esta fechado (noticias del 27 de noviembre de 2026) y queda obsoleto con el tiempo; requiere regenerar actualizaciones.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es inherente a los modelos de lenguaje de esta escala; las mediciones se basan en una unica ejecucion y muestras pequenas (300 y 200 preguntas), por lo que la variabilidad estadistica no se ha cuantificado.
- Dependencia de version: Ollama 0.40.17 arranca pero falla en cada respuesta; se requiere 0.40.19 o superior.
- Licencia: el modelo se distribuye como Apache 2.0, pero el modelo base Qwen3.5-9B mantiene su propia licencia y terminos, que deben respetarse en uso comercial.
- El front door es codigo Python propio del autor; su robustez en produccion no esta documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fintanlabs/Fintan-9B-GGUF
- Modelo completo con aprendiz y documentacion: https://huggingface.co/fintanlabs/Fintan-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Sitio del autor: https://fintanlabs.com
