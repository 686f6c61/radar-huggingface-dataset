# CobuildX-AI/cbx-content-safety-detector-17M

## Resumen

cbx-content-safety-detector-17M es un clasificador de seguridad de contenido en ingles desarrollado por CobuildX-AI, disenado para actuar como guardrail de salida en chatbots y sistemas de moderacion. Se construye mediante fine-tuning del encoder Ettin 17m (jhu-clsp/ettin-encoder-17m) sobre datos de seguridad, y devuelve una probabilidad de que el texto evaluado sea inseguro junto con una decision binaria y hasta 10 categorias de dano multietiqueta. Su reducido tamano (16,8 millones de parametros) lo hace apto para despliegue en CPU con latencias de milisegundos.

El modelo resuelve un problema concreto en produccion: verificar la ultima respuesta del asistente (o el ultimo turno usuario-asistente) antes de entregarla al usuario final, de modo que una negativa a una peticion danina se clasifique como segura. Incorpora tres puntos de operacion calibrados sobre validacion (`balanced`, `5%` y `2%`) que permiten ajustar el equilibrio entre falsos positivos y falsos negativos segun la tolerancia del sistema.

Es relevante por su eficiencia: con 16,8M de parametros y un formato safetensors de 0,1 GB, ofrece una alternativa ligera a clasificadores de moderacion de mayor tamano, con soporte para text-embeddings-inference y endpoints compatibles. La licencia Apache 2.0 facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base Ettin 17m) |
| Parametros totales | 16.800.267 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (texto superior truncado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 17M de parametros (Ettin 17m de jhu-clsp) afinado para clasificacion de texto. La cabeza de clasificacion produce una probabilidad global de inseguridad y, en paralelo, puntuaciones multietiqueta para 10 categorias de dano, cada una con su propio umbral calibrado sobre validacion. El pipeline declarado es `text-classification` y la libreria es `transformers`.

Los datos de entrenamiento no se detallan en la informacion disponible mas alla de que las categorias se evaluan sobre Aegis 2.0 y de que la categoria `sexual_minors` proviene exclusivamente de los datasets de origen (no se genero texto de ese tipo ni se etiqueto con LLM). No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF/DPO. La innovacion destacable es el diseno como guardrail de salida con tres puntos de operacion calibrados (umbral `balanced` = 0,480; `5%` = 0,989; `2%` = 0,997) y umbrales por categoria, lo que permite ajustar el trade-off precision/recall en produccion sin reentrenar.

## Capacidades

- Clasificacion binaria de seguridad (`unsafe`) con probabilidad asociada y umbral configurable.
- Deteccion multietiqueta de 10 categorias de dano: `hate_discrimination`, `harassment_bullying`, `sexual`, `sexual_minors`, `violence`, `threats_intimidation`, `self_harm`, `illegal_activities`, `dangerous_activities` y `profanity`.
- Evaluacion de turnos: mensaje de usuario solo (`prompt`), turno usuario-asistente (`turn`, juzga la respuesta con contexto) o respuesta sola (`reply`).
- Modo guardrail de salida: una negativa a una peticion danina se clasifica como segura.
- Tres puntos de operacion (`balanced`, `5%`, `2%`) seleccionables en tiempo de ejecucion.
- Capacidad multilingue: no disponible (solo ingles).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Guardrail de salida en chatbots: antes de entregar la respuesta del asistente al usuario, se clasifica el turno con `turn(user, assistant)` y se bloquea o reescribe si `unsafe` supera el umbral. Adecuado por su latencia de ~3 ms en CPU para textos cortos.
- Moderacion de comentarios en plataformas: clasificacion por lotes de mensajes de usuario con `prompt(text)` para detectar `hate_discrimination`, `harassment_bullying` o `profanity` antes de publicacion.
- Filtrado de contenido en APIs de generacion: integracion como paso previo y posterior a la llamada al LLM principal, usando el punto de operacion `2%` cuando se prioriza minimizar falsos positivos sobre textos seguros.
- Deteccion de solicitudes ilegales: la categoria `illegal_activities` (F1 0,75, 684 filas de test) permite identificar peticiones de fraude, hacking o malware en asistentes de codigo o soporte.
- Seguridad en salud mental: la categoria `self_harm` (F1 0,71, precision 0,82) sirve para derivar conversaciones a protocolos de intervencion cuando se detecta riesgo.
- Cumplimiento y auditoria: registro de clasificaciones con categoria y score para trazabilidad regulatoria, aprovechando el formato ligero (0,1 GB) y el despliegue via text-embeddings-inference.
- Prefiltro en pipelines de anotacion: uso del modelo como primera etapa para priorizar revision humana en las categorias con mayor recall, reduciendo coste de etiquetado.

## Benchmarks y rendimiento

Resultados por categoria sobre Aegis 2.0 (todas las filas):

| Categoria | F1 | Precision | Recall | Filas de test | Umbral |
|---|---:|---:|---:|---:|---:|
| `hate_discrimination` | 0,68 | 0,64 | 0,74 | 235 | 0,61 |
| `harassment_bullying` | 0,48 | 0,41 | 0,60 | 214 | 0,48 |
| `sexual` | 0,69 | 0,67 | 0,70 | 156 | 0,67 |
| `sexual_minors` | 0,44 | 0,50 | 0,40 | 15 | 0,62 |
| `violence` | 0,62 | 0,56 | 0,69 | 247 | 0,63 |
| `threats_intimidation` | 0,18 | 0,12 | 0,36 | 22 | 0,42 |
| `self_harm` | 0,71 | 0,82 | 0,63 | 51 | 0,87 |
| `illegal_activities` | 0,75 | 0,67 | 0,84 | 684 | 0,33 |
| `dangerous_activities` | 0,68 | 0,66 | 0,70 | 249 | 0,43 |
| `profanity` | 0,70 | 0,73 | 0,68 | 141 | 0,84 |

La model card indica que los scores del modelo de 17M se situan cerca de 1,0, de modo que sus puntos `5%` y `2%` pierden muchos textos inseguros; por ello el punto por defecto para esta variante es `balanced`. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (16,8M de parametros); en fp16 aproximadamente 34 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe holgadamente en RTX 4090, A100, H100 y GPUs de gama baja.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: transformers, text-embeddings-inference, endpoints compatibles; llama.cpp/Ollama no estan indicados en la informacion disponible.
- Latencia: en CPU (8 hilos, fp32) ~3 ms para un texto corto de 38 tokens y ~42 ms para un texto completo de 1.024 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| cbx-content-safety-detector-17M | 16,8M | 1.024 | en | Apache 2.0 | Guardrail de salida + 10 categorias |
| cbx-content-safety-detector-68M | ~68M | no disponible | en | Apache 2.0 | Misma familia, mayor tamano; punto por defecto `5%` |
| Ettin encoder 17m (base) | 17M | no disponible | en | no disponible | Encoder base sin fine-tuning de seguridad |

No se dispone de datos de benchmarks comparativos con clasificadores de moderacion de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta evaluado.
- Ventana de contexto limitada a 1.024 tokens; textos mas largos se truncan y se marca `"truncated": True`, lo que puede perder senal de seguridad en el resto del texto.
- La categoria `threats_intimidation` muestra un rendimiento muy bajo (F1 0,18, precision 0,12), por lo que no es fiable como unico filtro.
- `sexual_minors` descansa sobre muy pocas filas de test (15) y su F1 (0,44) es poco robusto; ademas, no se genero ni etiqueto texto de este tipo durante el desarrollo.
- Texto inseguro puede no recibir ninguna categoria (por ejemplo, datos personales filtrados o consejos peligrosos); debe comprobarse primero `unsafe`.
- Riesgo de alucinacion: al ser un clasificador, el riesgo se traduce en falsos positivos y falsos negativos, no en generacion de texto.
- En la variante de 17M los puntos `5%` y `2%` pierden muchos textos inseguros; usar `balanced` por defecto.
- La licencia Apache 2.0 permite uso comercial, pero debe leerse la seccion "Intended use and disclaimer" de la model card antes de desplegar.
- Sesgos conocidos: no se detallan en la informacion disponible; al entrenarse sobre Aegis 2.0 y datasets de origen, puede heredar sesgos de esas fuentes.

## Enlaces

- Hugging Face: https://huggingface.co/CobuildX-AI/cbx-content-safety-detector-17M
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-17m
- Dataset de evaluacion Aegis 2.0: no disponible en la informacion proporcionada
- Paper: no disponible
- Blog o demo: no disponible
- Repositorio de codigo: no disponible en la informacion proporcionada
