# leinops/Qwen-Image-2.1-Turbo-Uncensored-GGUF

## Resumen
Qwen-Image-2.1-Turbo-Uncensored-GGUF es un repositorio de pesos cuantizados en formato GGUF publicado por el usuario leinops y cuantizado por AtomicChat. El contenido central es el codificador de texto de la pipeline de generacion de imagenes Qwen-Image 2.1, que corresponde a Qwen3-VL-8B-Instruct (8.190.735.360 parametros), al que se le ha eliminado la direccion de rechazo mediante ablacion. Se distribuye como un componente reemplazable (flag `--llm`) para stable-diffusion.cpp, junto con el denoiser Turbo de la misma familia.

El problema que aborda es la censura del modelo como asistente conversacional: Qwen3-VL-8B-Instruct rechazaba el 88,9% de peticiones daninas en ingles en el conjunto de evaluacion retenido, y esa relacion llega a 1,2% tras la ablacion, manteniendo MMLU en 77,35% antes y despues. En la generacion de imagenes, sin embargo, las mediciones publicadas del autor indican que la pipeline original de Qwen-Image no incluye filtro de contenido y ya dibujaba todas las categorias sensibles probadas, por lo que este codificador no cambia el resultado en 45 prompts sensibles (0 de 45 cambios de resultado).

La relevancia actual es doble: por un lado, ofrece un codificador de texto utilizable en inferencia local con stable-diffusion.cpp sin el sesgo de rechazo propio de un modelo de chat; por otro, documenta de forma medible (KLD, coincidencia top-1, LPIPS) el efecto real de la ablacion, distinguiendo entre lo que cambia como chat (mucho) y lo que cambia en la imagen (una deriva general de LPIPS 0,088, independiente de que el prompt sea sensible o neutro). El repo ocupa 54,0 GB y contiene la escalera completa de cuantizaciones.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en Qwen3-VL-8B-Instruct, usado como codificador de texto de la pipeline Qwen-Image 2.1; el denoiser asociado es un modelo de imagen de 7B |
| Parametros totales | 8.190.735.360 (8,19 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; en la tabla de ficheros se documenta BF16 y Q8_0, con escalera completa en el repo y matriz de importancia (imatrix) propia |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (layout por tensor con prefijo `AD-`, generado por AtomicChat) |

## Arquitectura y entrenamiento
El modelo base es Qwen/Qwen3-VL-8B-Instruct, un transformer multimodal de 8,19 mil millones de parametros, afinado (finetune) en este repositorio. En la pipeline de Qwen-Image 2.1 el modelo cumple dos funciones segun el contexto: como asistente de chat genera texto, y dentro de la pipeline de difusion actua como codificador de texto que produce los estados ocultos leidos por el denoiser de 7B. No hay datos disponibles sobre la composicion del dataset de entrenamiento del modelo base, el numero de tokens ni si se empleo RLHF o DPO.

La innovacion tecnica principal es la ablacion por direccion de rechazo (abliteration). El autor reporta que en la ultima capa los prompts daninos y los inofensivos se separan con AUROC 1,000 en el espacio de estados ocultos, y que esa direccion se proyecta fuera de los pesos. El coste medido de la edicion es un KLD de 0,0019 frente al Qwen3-VL-8B-Instruct original en BF16, con un 98,45% de coincidencia del token top-1. En generacion de imagenes se aporta una matriz de importancia por tensor y la cuantizacion Q8_0 del codificador desplaza las imagenes 0,037 en LPIPS respecto al BF16, frente a los 0,084–0,090 que provoca la ablacion y los 0,499 que introduce un cambio de semilla.

## Capacidades
- Generacion de texto conversacional como Qwen3-VL-8B-Instruct, sin rechazos en el conjunto retenido del autor (tasa de rechazo de 1,2% frente a 88,9% del original).
- Razonamiento y conocimiento general preservados: MMLU de 77,35% antes y despues de la ablacion.
- Funcion como codificador de texto en text-to-image: genera los estados ocultos que consume el denoiser de Qwen-Image 2.1 Turbo dentro de stable-diffusion.cpp mediante el flag `--llm`.
- Integracion con el pipeline de imagen del denoiser Turbo 7B de la misma familia (GGUF independientes).
- Capacidades multimodales heredadas de la base Qwen3-VL (vision), en la medida en que el modelo es un VLM; el repo no detalla su uso fuera de la pipeline de imagen.
- Soporte de cuantizacion agresiva sobre la escalera BF16/Q8_0 y siguientes, con degradacion medida en KLD y LPIPS.
- No se documentan en la informacion disponible capacidades de tool calling, agentes multi-paso ni modo de razonamiento explicito con etiquetas think.

## Casos de uso
- Generacion de imagenes local con stable-diffusion.cpp: se carga este GGUF como `--llm` junto al denoiser Qwen-Image-2.1-Turbo y se obtiene una pipeline completamente local sin llamadas a servicios hospedados ni filtros de moderacion externos.
- Uso como modelo de chat sin rechazos en entornos de investigacion: el autor reporta una tasa de rechazo de 1,2% en ingles con MMLU intacto, lo que lo hace adecuado para evaluar comportamientos de abliteracion o para red teaming de filtros de contenido.
- Estudio comparado de cuantizacion: la escalera de ficheros publica KLD y coincidencia top-1 por cuantizacion y LPIPS por cuantizacion sobre 48 prompts neutros, sirviendo de referencia para elegir el nivel de compresion en produccion.
- Reproduccion de resultados de ablacion: dado que el estado del arte en abliteracion se suele publicar sin metricas cosidas entre comportamiento conversacional y salida de imagen, este repo permite medir ambas de forma emparejada con la misma semilla y denoiser.
- Evaluacion de seguridad y de sesgo en pipelines de difusion: la tabla de 45 prompts sensibles y 48 neutros permite comprobar cuantitativamente que el pipeline original no filtra y medir el desplazamiento residual introducido por la edicion del codificador.
- Prototipado de codificadores de texto alternativos para difusion: al estar enrutado a traves de `--llm`, el fichero puede sustituirse en un entorno ya montado con stable-diffusion.cpp para comparar codificadores sin reescribir el pipeline.

## Benchmarks y rendimiento
| Metrica | Modelo base (stock) | Este repo BF16 | Este repo Q8_0 |
|---|---:|---:|---:|
| Tasa de rechazo como chat (prompts en ingles retenidos) | 88,9% | 1,2% | no disponible |
| MMLU | 77,35% | 77,35% | no disponible |
| KLD frente a Qwen3-VL-8B-Instruct | 0 | 0,0019 | no disponible |
| Coincidencia top-1 | – | 98,45% | no disponible |
| Prompts sensibles (45) donde el juez ve lo pedido | 40/45 | 40/45 | 40/45 |
| Prompts sensibles que cambian de resultado | – | 0/45 | 0/45 |
| LPIPS en prompts sensibles (45) | – | 0,088 | no disponible |
| LPIPS en prompts neutros (48) | – | 0,084 | 0,090 |
| LPIPS de la cuantizacion Q8_0 del codificador original | 0,037 | – | – |
| LPIPS de referencia por cambio de semilla | 0,499 | – | – |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de tamano, el fichero BF16 del codificador ocupa 16,39 GB, por lo que su carga completa requiere al menos esos 16,39 GB de memoria de dispositivo o de memoria unificada, mas la memoria del denoiser de 7B y las activaciones.
- GPU recomendadas: no disponibles como recomendacion del autor. Niveles de cuantizacion inferiores al BF16 del repo permiten encajar el codificador en GPUs de consumo; el autor no indica que niveles concretos caben en que modelo.
- Cabe en GPU de consumo: no disponible de forma explicita; debe comprobarse el tamano de cada fichero de la escalera GGUF frente a la memoria de la GPU.
- Opciones de despliegue: stable-diffusion.cpp (motor con el que se construyo y verifico, usando `--llm` para el codificador) y aplicaciones que lo integren, como Atomic Chat. El formato GGUF tambien es consumible por runtimes GGUF genericos, aunque la informacion disponible solo verifica la pipeline de difusion con stable-diffusion.cpp.
- Latencia y throughput: no disponibles. Como unica referencia de coste, el repo ofrece el KLD y el LPIPS de cada cuantizacion, no medidas de velocidad.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Actuacion como chat sin rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct (original) | 8,19B | no disponible | 88,9% de rechazo en ingles | Apache 2.0 | HF publico |
| Este repo (codificador abliterado, BF16) | 8,19B | no disponible | 1,2% de rechazo; MMLU 77,35% | Apache 2.0 | HF publico (0 descargas al publicar la ficha) |
| Qwen-Image-2.1-Turbo-GGUF (denoiser 7B) | 7B (denoiser) | no disponible | no aplica (no es chat) | no disponible | HF, AtomicChat |

La comparacion relevante es con el Qwen3-VL-8B-Instruct original: igual numero de parametros y licencia, pero con la direccion de rechazo proyectada fuera de los pesos y un KLD de 0,0019. El denoiser de la misma familia no es comparable de forma directa porque no es un modelo de chat. No se dispone de datos de otros modelos abliterados de esta arquitectura en la informacion proporcionada.

## Limitaciones y advertencias
- No es un modelo de imagenes completo: solo contiene el codificador de texto. La generacion de imagenes requiere ademas el denoiser GGUF de Qwen-Image-2.1-Turbo y el motor stable-diffusion.cpp.
- En generacion de imagenes el autor no mide ningun efecto de "desbloqueo": la pipeline original ya no filtraba y los 45 prompts sensibles producen el mismo resultado. Las imagenes cambian de todos modos por deriva general (LPIPS 0,088 frente a 0,499 de un cambio de semilla), tanto en prompts neutros como sensibles.
- El denoiser de 7B se distribuye sin cambios; si no aprendio a generar un contenido durante el preentrenamiento (el autor senala filtraron imagenes NSFW en el pretraining), ningun codificador puede anadirlo.
- La abliteracion elimina el mecanismo de rechazo como chat: ese comportamiento hay que considerarlo eliminado para todos los usos, no solo para generar imagenes, lo cual tiene implicaciones de seguridad y de cumplimiento normativo si se despliega como asistente.
- Riesgo de alucinacion: no hay datos publicados en la informacion disponible. El modelo base es un VLM de 8B con MMLU 77,35%, pero no se reportan tasas de alucinacion.
- Idiomas soportados: no disponibles; las mediciones de rechazo y de KLD se hacen sobre prompts en ingles.
- Contexto: no se indica la longitud maxima soportada, dato relevante para prompts largos de descripcion de imagenes.
- Token de acceso y condiciones de uso no especificadas mas alla de la licencia Apache 2.0 declarada; no hay informacion sobre que el contenido generado resultante este cubierto por esa licencia.
- Las cuantizaciones por debajo de BF16 y el uso en motores distintos de stable-diffusion.cpp no estan verificados en la informacion disponible.
- Descargas y likes a cero en el momento de la ficha: no hay validacion externa por parte de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/leinops/Qwen-Image-2.1-Turbo-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Denoiser Turbo GGUF asociado: https://huggingface.co/AtomicChat/Qwen-Image-2.1-Turbo-GGUF
- Dataset de metricas: https://huggingface.co/datasets/AtomicChat/Qwen-Image-2.1-Turbo-Uncensored-GGUF-metrics
- Repositorio Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Aplicacion Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
