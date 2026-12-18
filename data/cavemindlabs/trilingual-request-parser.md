# CaveMindLabs/trilingual-request-parser

## Resumen

Trilingual request parser es un modelo de lenguaje de 1.700 millones de pesos derivado de Qwen/Qwen3-1.7B, desarrollado por CaveMindLabs mediante ajuste fino con LoRA (rango 16). Su funcion es convertir una peticion corta en ingles, frances o chino tradicional en una instruccion estructurada en JSON con dos campos: la intencion (intent) y los detalles o ranuras (slots). Resuelve el problema de parsear lenguaje natural hacia acciones de software sin necesidad de un pipeline clasico de NLU con reglas.

El modelo conoce 60 intenciones (alarmas, calendario, correo, listas, musica, clima, transporte, domotica, etc.) y 55 tipos de detalles, definidos en el archivo `schema.json` del repositorio. Se entreno sobre las 34.542 peticiones de entrenamiento en tres idiomas del dataset MASSIVE (AmazonScience) y sobre el dataset propio CaveMindLabs/trilingual-requests, en una unica GPU de portatil (RTX 4060 de 8 GB).

Es relevante porque demuestra que un ajuste fino ligero sobre un modelo base pequeno puede igualar o superar ligeramente al mejor modelo del paper original de MASSIVE (mT5 Base entrenado en 51 idiomas) en la tarea completa de intent + slots, con un coste de entrenamiento minimo y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con LoRA de rango 16 |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion estandar via transformers/vLLM) |
| Idiomas soportados | Ingles, frances y chino tradicional (Taiwan) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (carpeta `adapter` con los pesos LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only de 1.700 millones de parametros, y se ajusta con LoRA de rango 16. El entrenamiento usa las 34.542 peticiones de entrenamiento en tres idiomas del dataset MASSIVE (AmazonScience, CC BY 4.0, construido sobre SLURP) y el dataset CaveMindLabs/trilingual-requests. Todo el proceso se ejecuto en una RTX 4060 de 8 GB, lo que indica un coste computacional muy bajo.

El prompt de entrenamiento se inyecta automaticamente mediante la plantilla de chat del propio modelo, de modo que basta con enviar la peticion del usuario como mensaje. No se mencionan tecnicas de RLHF ni DPO; el ajuste es supervisado sobre pares peticion-respuesta JSON. La innovacion principal es el formato de salida estrictamente estructurado (JSON con intent y slots) y la especializacion multilingue en tres idiomas con un modelo de menos de 2.000 millones de parametros.

## Capacidades

- Generacion de texto orientada a clasificacion de intenciones y extraccion de ranuras (slot filling) en formato JSON.
- Salida estructurada estricta: el 0,0 % de las respuestas resultaron ilegibles para un programa en el conjunto de evaluacion.
- Cobertura de 60 intenciones y 55 tipos de detalles definidos en `schema.json`.
- Soporte multilingue en ingles, frances y chino tradicional (Taiwan).
- Compatible con servidores en formato OpenAI (vLLM, text-generation-inference) y con `pipeline` de transformers.
- No soporta tool calling generico, agentes multi-paso ni conversaciones multi-turno; el modelo procesa una peticion corta cada vez.
- No incluye vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistentes de voz y chatbots de domotica: el modelo convierte "mets du jazz dans le salon" en `{"intent": "play_music", "slots": {"music_genre": ["jazz"], "house_place": ["salon"]}}`, permitiendo ejecutar acciones sin reglas manuales.
- Enrutado de peticiones en aplicaciones moviles: clasificar solicitudes de usuario en 60 intenciones para despachar al microservicio correspondiente (calendario, correo, transporte, clima).
- Extraccion de entidades para formularios: rellenar campos de busqueda de vuelos, trenes o reservas a partir de frases como "reserva un billete a Taichung".
- Automatizacion de correo y listas: detectar intenciones de enviar correo, crear recordatorios o anadir elementos a listas con sus detalles asociados.
- Sistemas de atencion al cliente multilingues: atender peticiones en ingles, frances y chino tradicional con una unica instancia del modelo, reduciendo el numero de modelos desplegados.
- Prototipado rapido de NLU: sustituir pipelines clasicos (intent classifier + NER) por un unico modelo generativo que devuelve JSON listo para consumir.
- Evaluacion de calidad de datos: usar el modelo para etiquetar peticiones nuevas y comparar contra anotaciones humanas en tareas de intent/slot.

## Benchmarks y rendimiento

Evaluacion sobre 500 peticiones por idioma del conjunto de test (respuestas completamente correctas, intent y todos los detalles):

| Modelo | Ingles | Frances | Chino tradicional | Los tres | Respuestas ilegibles |
|---|---:|---:|---:|---:|---:|
| Base Qwen3-1.7B con reglas y 6 ejemplos | 14,8 % | 10,8 % | 10,8 % | 12,1 % | 0,6 % |
| Base con 8 ejemplos de entrenamiento | 56,0 % | 47,6 % | 48,8 % | 50,8 % | 0,7 % |
| **Tras el ajuste (este modelo)** | 69,8 % | 65,4 % | 62,4 % | 65,9 % | 0,0 % |

Evaluacion sobre el test completo de MASSIVE (2.974 peticiones por idioma):

| Idioma | Intent correcto | Detalles correctos (F1) | Respuesta completa correcta | Paper de MASSIVE (respuesta completa) |
|---|---:|---:|---:|---:|
| Ingles | 89,6 % | 81,7 % | **72,9 %** (± 1,6) | 72,5 % (± 1,6) |
| Frances | 88,5 % | 75,0 % | **66,3 %** (± 1,7) | 66,2 % (± 1,7) |
| Chino tradicional | 85,0 % | 74,9 % | **63,5 %** (± 1,7) | 61,0 % (± 1,8) |
| Los tres | 87,7 % | 77,2 % | **67,6 %** (± 1,0) | No disponible |

Nota del autor: la metrica de detalles del paper original es por palabra y la de este modelo es por detalle, por lo que la comparacion es aproximada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1.700 millones de parametros, en FP16 ronda los 3,4 GB y en cuantizacion de 4 bits puede bajar a ~1 GB (estimacion general, no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM; el propio autor entreno con una RTX 4060 de 8 GB.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4070 y similares.
- Opciones de despliegue: transformers (`pipeline`), vLLM y cualquier servidor compatible con el formato OpenAI; text-generation-inference aparece en los tags del repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (respuesta completa, tres idiomas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trilingual request parser (este) | 1.700 M | No disponible | 67,6 % en MASSIVE test | Apache 2.0 | Hugging Face |
| mT5 Base (paper MASSIVE) | No disponible en la ficha | No disponible | 72,5 % EN / 66,2 % FR / 61,0 % ZH | No disponible | Paper arXiv 2204.08582 |
| Qwen3-1.7B base (sin ajuste) | 1.700 M | No disponible | 12,1 % con prompt minimo; 50,8 % con 8 ejemplos | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de parsing de intenciones y slots en la informacion proporcionada.

## Limitaciones y advertencias

- Solo conoce sus 60 intenciones: una peticion fuera de ese conjunto se asigna igualmente a una de ellas, sin senal de rechazo.
- Los detalles se copian tal como se dijeron ("tomorrow", "neuf heures"); convertirlos a fecha u hora es trabajo del programa posterior.
- Procesa una peticion corta cada vez, sin conversacion multi-turno ni contexto largo.
- El chino soportado es el tradicional de Taiwan; el chino simplificado no fue probado.
- Tasa de error no nula: en el test completo la respuesta completa correcta es del 67,6 % en los tres idiomas; conviene pedir confirmacion antes de acciones irreversibles.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: puede generar JSON valido pero con intent o slots incorrectos cuando la peticion es ambigua o fuera de dominio.
- Licencia Apache 2.0, sin restricciones conocidas para uso comercial; los datos MASSIVE son CC BY 4.0 y requieren atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CaveMindLabs/trilingual-request-parser
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
- Paper MASSIVE (arXiv 2204.08582): https://arxiv.org/abs/2204.08582
- Codigo y scripts en GitHub: https://github.com/CaveMindLabs/trilingual-request-parser
