# KyawSu/Myanmar-Gemma-Prompt-Assistant-v1

## Resumen

Myanmar Gemma Prompt Assistant v1 es un adaptador LoRA experimental desarrollado por Kyaw Su Thway dentro del proyecto Myanmar AI Studio. No es un modelo independiente, sino un ajuste fino de bajo rango sobre el modelo base aisingapore/Gemma-SEA-LION-v5-E2B-INT4, pensado para convertir instrucciones en birmano, ingles o mezcla de ambos en instrucciones visuales en ingles utilizables por sistemas de generacion y edicion de imagenes.

El adaptador resuelve un problema concreto de la cadena de generacion de imagenes para usuarios birmanoparlantes: la traduccion de instrucciones visuales preservando terminologia cultural local (prendas tradicionales como taikpon, paso, yinbon o htamein) y restricciones negativas. El modelo base pertenece a la familia SEA-LION de AI Singapore, basada en Gemma de Google DeepMind, con un tamano de 2B parametros en variante E2B cuantizada a INT4.

Su relevancia es limitada pero especifica: es un ejemplo de adaptacion linguistica de bajo coste (5,36 millones de parametros entrenables, adaptador de 20,5 MiB) para una lengua de bajos recursos como el birmano. El propio autor lo califica como lanzamiento de investigacion experimental, no listo para produccion, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma/SEA-LION; rango 16, alpha 32, dropout 0,05 |
| Parametros totales | 5.357.568 parametros entrenables en el adaptador (200 tensores en 100 modulos objetivo); parametros del modelo base no disponibles en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Modelo base en INT4; adaptador en safetensors (BF16 en inferencia) |
| Idiomas soportados | Birmano (my) e ingles (en), incluyendo entrada mixta |
| Licencia | MIT (licencia final del adaptador pendiente de revision segun el autor) |
| Formato de pesos | safetensors (adaptador PEFT); requiere modelo base INT4 aparte |

## Arquitectura y entrenamiento

El adaptador se entrena mediante fine-tuning parametrizado eficiente (LoRA) sobre el modelo base aisingapore/Gemma-SEA-LION-v5-E2B-INT4, en la revision 97c3ce56a59c131245713d367d4ffa3f02997101. La configuracion usa rango 16, alpha 32, dropout 0,05, con 100 modulos objetivo y 200 tensores en el adaptador. El checkpoint seleccionado corresponde a la epoca 3. El tamano del adaptador es de 20,466 MiB y el repositorio completo ocupa 0,1 GB.

El entrenamiento emplea datos especificos de tarea con pares instruccion-respuesta en birmano e ingles, orientados a la conversion de peticiones visuales a prompts en ingles. El autor no publica el dataset ni su procedencia detallada, y senala que la revision de permisos de distribucion de los datos esta pendiente. No se documenta el uso de RLHF, DPO ni datos de preferencias. El flujo de inferencia verificado requiere cargar el modelo base y el tokenizador, ejecutar un warmup seguro para materializar los pesos comprimidos antes de acoplar el adaptador, cargar el adaptador PEFT, poner el modelo en modo evaluacion y congelar parametros.

## Capacidades

- Conversion de instrucciones en birmano, ingles o mezcla de ambos a instrucciones visuales en ingles para generacion de imagenes.
- Traduccion preservando terminologia cultural birmana (prendas y objetos tradicionales).
- Interpretacion de instrucciones de edicion de imagenes, identificando que debe cambiar y que debe permanecer.
- Preservacion de instrucciones negativas y restricciones visuales.
- Procesamiento de peticiones informales y de lengua mixta.
- Generacion de texto orientada a un unico turno de salida: devuelve solo la instruccion final en ingles, sin explicaciones.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Generacion de imagenes para usuarios birmanoparlantes: el adaptador traduce la peticion del usuario a un prompt en ingles que se envia a un modelo de difusion, manteniendo colores, poses y prendas tradicionales.
- Edicion de imagenes con instrucciones locales: el modelo distingue entre elementos a modificar y elementos a conservar, util en herramientas de retoque con interfaz en birmano.
- Preservacion de patrimonio cultural en prompts: al conservar terminos como taikpon, paso, yinbon o htamein, evita que el modelo de imagen sustituya prendas tradicionales por equivalentes genericos occidentales.
- Filtrado de restricciones negativas: incorpora prohibiciones del usuario ("sin sombrero", "sin fondo urbano") al prompt final en ingles, reduciendo resultados no deseados.
- Prototipado de asistentes multilingues para estudio de imagen: sirve como componente de traduccion en un pipeline de investigacion sobre accesibilidad linguistica en generacion visual.
- Investigacion sobre adaptacion LoRA de bajo coste: el adaptador es un caso reproducible de ajuste de 5,36 millones de parametros sobre un modelo INT4 de 2B para una lengua de bajos recursos.
- Normalizacion de prompts en pipelines internos: convierte entradas heterogeneas (birmano informal, ingles, mezcla) en un formato de prompt uniforme antes de llamar al generador de imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta pruebas cualitativas locales en una GPU NVIDIA L4 con computacion BF16, con dos ejemplos que muestran mejora en terminologia de ropa tradicional birmana, y advierte explicitamente que estos ejemplos son preliminares y no establecen precision general de traduccion o semantica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 2B parametros en INT4, por lo que se espera un consumo moderado, pero el autor no publica cifras.
- GPU verificada: NVIDIA L4 con computacion BF16.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del modelo base, GPUs consumer de gama media-alta serian plausibles, pero no esta confirmado.
- Opciones de despliegue: carga mediante Transformers y PEFT; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota operativa: el flujo requiere un warmup de inferencia antes de acoplar el adaptador para materializar los pesos comprimidos del modelo base INT4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Myanmar Gemma Prompt Assistant v1 (este) | Adaptador LoRA de 5,36 M sobre base 2B INT4 | No disponible | Traduccion de instrucciones visuales my/en a ingles | MIT (pendiente de revision final) | Hugging Face, 0 descargas |
| aisingapore/Gemma-SEA-LION-v5-E2B-INT4 | 2B (INT4) | No disponible | LLM multilingue del sudeste asiatico | MIT segun el autor | Hugging Face (modelo base) |
| Myanmar Z-Image LoRA v1 (mismo autor) | No disponible | No disponible | LoRA para generacion de imagenes | No disponible | Hugging Face (proyecto relacionado) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Precision del birmano imperfecta; los terminos culturales pueden traducirse de forma incorrecta.
- Las instrucciones complejas pueden perder detalles importantes.
- Es un asistente especializado de prompts visuales, no un chatbot general en birmano.
- Modelo experimental y no listo para produccion; las salidas deben revisarse antes de su uso.
- Riesgo de alucinacion: el prompt de sistema pide no inventar detalles visuales no especificados, pero no hay evaluacion cuantitativa que lo garantice.
- La licencia final del adaptador y los permisos de los datos de entrenamiento estan pendientes de revision segun el propio autor, aunque el repositorio declara MIT.
- El dataset de entrenamiento no se distribuye y su procedencia no esta documentada.
- El acceso publico a los archivos no implica un servicio de inferencia alojado permanente.
- Uso prohibido por el autor: suplantacion de identidad, imagenes intimas no consentidas, acoso y actividades ilegales o que vulneren derechos.
- Requiere obtener por separado el modelo base compatible en la revision indicada; no funciona de forma autonoma.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/KyawSu/Myanmar-Gemma-Prompt-Assistant-v1
- Modelo base: https://huggingface.co/aisingapore/Gemma-SEA-LION-v5-E2B-INT4
- Proyecto relacionado (Myanmar Z-Image LoRA): https://huggingface.co/KyawSu/Myanmar-Z-Image-LoRA-v1
