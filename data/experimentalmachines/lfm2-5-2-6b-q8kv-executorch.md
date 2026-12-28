# experimentalmachines/LFM2.5-2.6B-q8kv-ExecuTorch

## Resumen

LFM2.5-2.6B-q8kv-ExecuTorch es una version cuantizada del modelo LiquidAI/LFM2.5-2.6B preparada por experimentalmachines para su ejecucion en dispositivos moviles mediante ExecuTorch. El paquete mantiene los pesos en 4 bits (esquema 8da4w-gptq) y reduce la cache KV de 32 bits a 8 bits, lo que disminuye el ancho de banda de memoria y acelera la generacion cuando la ventana de contexto esta casi llena.

El modelo base tiene 2.600 millones de parametros y esta pensado para generacion de texto en el propio dispositivo (no en la nube), con especial atencion a tareas de tool calling. El repositorio ofrece cinco variantes de ventana de contexto (2.048, 4.096, 8.192, 16.384 y 32.768 tokens), cada una empaquetada en un archivo .pte de aproximadamente 1,78 a 1,81 GB para el runtime XNNPACK sobre CPU.

Es relevante ahora porque demuestra que es posible servir un modelo de 2,6B con contexto de hasta 32K tokens dentro de un telefono Android, sin depender de aceleradores externos ni de conexion de red. El autor informa de que el almacenamiento en 8 bits de la cache KV acelera la escritura de respuestas entre 1,2 y 3,4 veces respecto a la version de 32 bits, con ganancias mayores a ventanas mas largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base: LiquidAI/LFM2.5-2.6B) |
| Parametros totales | 2.600 millones (segun el nombre del modelo base) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | 2.048, 4.096, 8.192, 16.384 o 32.768 tokens, segun la variante del archivo |
| Tipos de cuantizacion | Pesos en 4 bits con esquema 8da4w-gptq; cache KV en 8 bits (int8) |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | ExecuTorch (.pte), runtime XNNPACK; libros/meta empaquetados en el mismo archivo |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo base. Lo unico que se documenta es el proceso de conversion: se parte de LiquidAI/LFM2.5-2.6B (revision 654f9463ce32), se cuantizan los pesos a 4 bits mediante GPTQ con esquema 8da4w y se exporta a ExecuTorch con los kernels cuantizados y la operacion personalizada llama::custom_quantized_sdpa. Los archivos se generaron con ExecuTorch 1.5.1 y requieren esa version o posterior.

La innovacion principal frente a la release anterior (experimentalmachines/LFM2.5-2.6B-ExecuTorch) es que la cache KV se almacena en 8 bits en lugar de 32. El ancho de cache queda fijado dentro de cada archivo, de modo que la longitud de ventana es una decision de empaquetado y no de ejecucion. En el estudio del autor sobre cuatro modelos distintos, la variante de 8 bits escribio respuestas entre 1,2 y 3,4 veces mas rapido que la de 32 bits con la ventana casi llena, uso menos memoria y no penalizo (o incluso mejoro ligeramente) el tiempo de lectura del prompt.

No se ha documentado en esta infomacion el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si hubo RLHF o DPO. Tampoco se detallan mecanismos como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto auto-regresiva en el propio dispositivo, con ventanas de contexto seleccionables entre 2.048 y 32.768 tokens.
- Soporte de tool calling / function calling, expresamente citado como caso de validacion en la model card (las pruebas de calidad comparan los archivos con el original en unos pocos prompts de tool calling).
- Ejecucion en CPU usando XNNPACK, sin GPU ni acelerador dedicado, dentro de Android.
- Integracion con las apps openweights y ExecuServe (en esta ultima, el nombre corto del modelo termina en -q8kv).
- Razonamiento multi-paso y agentes: no hay informacion directa sobre estas capacidades; el autor solo valida prompts de tool calling.
- Capacidades multilingues: no disponibles.
- Vision o audio: no disponibles; el pipeline declarado es text-generation.
- Modo "thinking" o etiquetas think: no disponible.

## Casos de uso

- Asistentes de voz o chat en telefono Android sin conexion: el modelo ocupa unos 1,8 GB en disco y se ejecuta en CPU, por lo que puede servir respuestas directamente en el dispositivo con una ventana de 2K o 4K tokens, sin subir conversaciones a la nube.
- Automatizacion de tareas mediante tool calling en apps moviles: el autor valida precisamente con prompts de function calling, de modo que el modelo puede invocar clientes de calendario, notificaciones o llamadas a APIs locales en una metodologia agentica basica.
- Procesamiento de documentos largos en local: con la variante de 32.768 tokens es posible resumir o hacer Q&A sobre notas, correos o articulos sin partir en fragmentos, y sin coste de latencia de red.
- Servidores de borde o mini-PC ARM: los archivos .pte con XNNPACK pueden desplegarse en dispositivos ARM y x86 sin GPU, lo que permite sustituir a un modelo remoto en entornos con requisitos de privacidad.
- Prototipado de experiencias de IA generativa en Android: la integracion con openweights y ExecuServe permite prototipar rapidamente una app que genere texto o invoque funciones locales, con un coste de memoria menor que un modelo en 32 bits.
- Comparacion de tecnicas de cuantizacion en investigacion: este repositorio sirve como referencia reproducible para medir el impacto de cache KV en 8 bits frente a 32 bits en un modelo real de 2,6B sobre CPU.
- Despliegue en hardware con memoria limitada: variantes de ventana reducida (2K) permiten caber en dispositivos con poca RAM, donde una cache KV de 32 bits no alojaria la ventana completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

El autor unicamente reporta una comprobacion cualitativa: la primera generacion de tokens coincide con la del modelo original en 12 de 12 prompts de tool calling para cada uno de los cinco archivos. Ademas, en su estudio general sobre cuatro modelos, la cache KV en 8 bits escribio 1,2 a 3,4 veces mas rapido que la de 32 bits con la ventana casi llena, con mayores ganancias a mayor longitud de contexto, y con menor uso de memoria. Estos archivos concretos no se han cronometrado en telefono.

## Requisitos de hardware

- VRAM / RAM estimada: aproximadamente 1,78 a 1,81 GB para los pesos del archivo .pte (4 bits de pesos + 8 bits de cache KV), mas el overhead del runtime XNNPACK. El repositorio ocupa 9,0 GB en total por contener las cinco variantes.
- GPU recomendadas: el paquete es para CPU XNNPACK; no se reporta soporte de GPU. No se especifican GPU recomendadas.
- Compatibilidad con GPU consumer: no aplica; se ejecuta en CPU.
- Telefonos Android: el autor indica que usa el backend CPU (XNNPACK); no se detalla el minimo de RAM para cada variante.
- Opciones de despliegue: ExecuTorch 1.5.1 o superior con las custom ops de LLM (llama::custom_quantized_sdpa) y los kernels cuantizados; tambien ejecutado en 1.6.0 y 1.7.0 en x86 sobre cinco modelos distintos con cache de 8 bits. Se integra en las apps openweights y ExecuServe.
- Latencia y throughput: no se han medido en telefono para estos archivos. El autor solo reporta las mejoras relativas de 1,2x a 3,4x frente a la cache de 32 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| LFM2.5-2.6B-q8kv-ExecuTorch (este) | 2,6B | 2K a 32K segun archivo | Pesos 4 bits (8da4w-gptq), KV 8 bits | lfm1.0 | ExecuTorch (.pte) |
| experimentalmachines/LFM2.5-2.6B-ExecuTorch | 2,6B | No disponible | Pesos 4 bits, KV 32 bits | lfm1.0 | ExecuTorch (.pte) |
| LiquidAI/LFM2.5-2.6B (base) | 2,6B | No disponible en esta informacion | Pesos originales (no cuantizados) | lfm1.0 | No disponible |

Nota: la informacion disponible registra un apartado de "Downloads: 0" y "Likes: 0", por lo que el impacto diferencial del paquete no se ha podido medir. No hay datos de benchmarks comparativos frente al modelo base ni frente a versiones de 32 bits.

## Limitaciones y advertencias

- La arquitectura interna, los idiomas soportados y los datos de entrenamiento del modelo base no estan documentados en esta informacion; hay que consultar la model card original de LiquidAI/LFM2.5-2.6B para obtenerlos.
- La calidad solo se ha validado en unos pocos prompts de tool calling con coincidencia exacta del primer token; no se ha realizado una comparativa amplia con la version de cache de 32 bits.
- Los archivos no se han cronometrado en telefono; las cifras de 1,2x a 3,4x provienen de un estudio general sobre cuatro modelos, no de estos archivos concretos.
- La licencia lfm1.0 puede imponer restricciones para uso comercial o redistribucion; se adjuntan los ficheros de licencia upstream sin cambios en LICENSE. Es necesario revisar los terminos antes de un despliegue en produccion.
- Requiere ExecuTorch 1.5.1 o posterior y los kernels cuantizados especificos (llama::custom_quantized_sdpa); versiones anteriores del runtime o builds sin esas custom ops fallaran.
- La cache KV esta fijada en cada archivo: no se puede alargar la ventana en tiempo de ejecucion sin volver a exportar una variante distinta.
- El repositorio pesa 9,0 GB por incluir cinco variantes; conviene descargar solo el archivo .pte correspondiente al tamano deseado.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento multilingue; dado el tamano (2,6B) y el formato cuantizado a 4 bits, cabe esperar una calidad inferior a la del modelo original sin cuantizar, aunque no se ha cuantificado en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/experimentalmachines/LFM2.5-2.6B-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Release previa con cache de 32 bits: https://huggingface.co/experimentalmachines/LFM2.5-2.6B-ExecuTorch
- Estudio del autor sobre cache KV en apps: https://experimentalmachines.org/experiments/kv-cache-apps/
- Repositorio openweights: https://github.com/alpharomercoma/openweights
- Aplicacion ExecuServe para Android: no disponible como enlace directo en la informacion, mencionada en la model card
