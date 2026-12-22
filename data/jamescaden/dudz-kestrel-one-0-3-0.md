# jamescaden/DudZ-Kestrel-One-0.3.0

## Resumen

DudZ Kestrel One Compact 0.3.0 es un paquete multimodal empaquetado en un unico archivo de 3,840 GB con formato propietario `.dudz` v1, desarrollado por el autor independiente DudZ. Integra tres modelos base ya existentes: Qwen/Qwen3-4B-Instruct-2507 (comprimido a cuantizacion Q3_K_S para matematicas, codigo y chat), LiquidAI/LFM3-VL-2B (motor compacto de lenguaje y vision) y Lykon/dreamshaper-8 (generacion de imagenes). El paquete enruta automaticamente la peticion a la ruta adecuada o permite seleccionar el modo manualmente.

Su relevancia es practica: ofrece en un solo archivo de menos de 4 GB capacidades de chat local, resolucion de problemas matematicos, generacion de codigo Python, preguntas sobre imagenes (hasta dos fotografias simultaneas) y generacion de imagenes, todo orientado a ejecucion on-device. No obstante, no es un modelo entrenado desde cero: el autor selecciona, comprime e integra pesos preexistentes junto con adaptadores previamente entrenados, y no se realizo ningun fine-tuning nuevo para la version 0.3.0.

El formato `.dudz` es propietario y requiere un lector especifico de la misma version (0.3.0); no puede abrirse con cargadores GGUF genericos. El modelo esta probado exclusivamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete multimodal que integra Qwen3-4B-Instruct-2507 (transformer denso), LFM3-VL-2B (vision-lenguaje) y DreamShaper 8 (difusion) con enrutado automatico entre rutas |
| Parametros totales | No disponible de forma agregada; el componente principal es Qwen3-4B (4B) y el motor de vision-lenguaje LFM3-VL-2B (2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (se menciona una prueba con prompt de 2.048 tokens, pero no se declara la ventana maxima) |
| Tipos de cuantizacion | Q3_K_S para el componente Qwen3-4B; cuantizacion del resto de componentes no disponible |
| Idiomas soportados | Ingles (unico idioma probado) |
| Licencia | `dudz-kestrel-one-component-terms` (licencia "other" con terminos propios por componente) |
| Formato de pesos | `.dudz` v1 (paquete propietario de 3,840 GB); no compatible con GGUF generico |

## Arquitectura y entrenamiento

El paquete no constituye un modelo unico con arquitectura propia, sino una orquestacion de tres modelos base preexistentes mas adaptadores y herramientas: un Qwen3-4B-Instruct-2507 cuantizado a Q3_K_S compartido entre matematicas y programacion (y opcionalmente chat en Windows), un motor compacto de lenguaje y vision LFM3-VL-2B, adaptadores previamente entrenados, herramientas de hoja de calculo ("worksheet tools") y DreamShaper 8 Small para generacion de imagenes. Un enrutador decide automaticamente la ruta o el usuario puede forzar un modo. La version 0.2.1 usaba modelos separados de matematicas y codigo; la 0.3.0 unifica ambos en el Qwen3-4B cuantizado.

No se realizo ningun fine-tuning nuevo para la 0.3.0: el autor selecciono, comprimio e integro pesos existentes y actualizo los lectores. El paquete es 32,94 MB mas pequeno que la version anterior y el lector revisado completo mas tareas de programacion dentro del presupuesto comun de tokens. Las pruebas principales se ejecutaron sobre una preview firmada de 4B; los 20 payloads de modelo y enrutado coinciden byte a byte con esta release.

## Capacidades

- Generacion de texto y chat local en ingles.
- Razonamiento matematico: resolucion de problemas tipo GSM8K con respuesta unica y modo "Compare answers" que eleva la precision.
- Generacion de codigo Python: completado de funciones y programas (HumanEval, MBPP-Sanitized).
- Comprension de imagenes (image-text-to-text): lectura de hasta dos fotografias y calculo de respuestas a partir de ellas.
- Generacion de imagenes texto-a-imagen mediante DreamShaper 8 Small (512 x 512).
- Enrutado automatico entre tareas (matematicas, codigo, chat, vision, dibujo) o seleccion manual de modo.
- Capacidad combinada: leer dos imagenes, calcular un resultado y redactar una funcion para el mismo calculo.
- Herramientas de hoja de calculo integradas ("worksheet tools").
- Capacidades multilingues: solo ingles.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo agente multi-paso: no disponible en la informacion proporcionada.
- Etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de chat local en estaciones de trabajo Windows con GPU NVIDIA: el lector de Windows (ZIP de 51,9 MB, Python 3.13 de 64 bits con Tk) permite conversar en local sin salida a la nube, con el motor compacto LFM3-VL-2B alcanzando 649,5 tokens/s en una RTX 5090.
- Resolucion de problemas matematicos escolares o de calculo cotidiano: el modo matematicas sobre Qwen3-4B Q3_K_S obtiene 1.198/1.319 en GSM8K con respuesta unica, y 1.216/1.319 activando "Compare answers", adecuado para tutoria o verificacion de ejercicios.
- Generacion y completado de codigo Python en local: HumanEval de 137/164 y MBPP-Sanitized de 200/257 con el lector 0.3.0, con tiempos de 0,860 y 0,845 segundos por respuesta correcta respectivamente, util para autocompletado en un IDE sin conexion.
- Analisis de fotografias con calculo derivado: el modelo puede leer dos imagenes, extraer datos y calcular una respuesta, por ejemplo inventarios de prendas de ropa (las puntuaciones exactas de inventario subieron de 304 a 551 sobre 1.158 fotos con el lector de Windows).
- Generacion rapida de imagenes 512 x 512: DreamShaper 8 Small produce la primera imagen en 3,558 segundos en un worker nuevo sobre RTX 5090, con 32 renders emparejados identicos pixel a pixel respecto a la version anterior.
- Despliegue en hardware ARM64 o DGX Spark: el archivo portable de 10,5 MB incluye binarios CPU ARM64 y una compilacion CUDA opcional, pensado para entornos Linux ARM64 con verificaciones bajo QEMU.
- Automatizacion de tareas combinadas en un solo flujo: preguntar por una foto, obtener el calculo y generar la funcion Python correspondiente sin cambiar de herramienta, gracias al enrutado automatico.

## Benchmarks y rendimiento

Resultados medidos por el autor en aplicaciones locales de Windows sobre una RTX 5090, con los ajustes propios de cada lector. El tiempo por respuesta correcta incluye los intentos fallidos.

| Tarea Windows | 0.2.1 | 0.3.0 (pesos y lector) | Segundos por respuesta correcta (antiguo -> nuevo) |
|---|---:|---:|---:|
| HumanEval, un programa | 114/164 | 137/164 | 12,573 -> 0,860 |
| MBPP-Sanitized, un programa | 138/257 | 200/257 | 11,508 -> 0,845 |
| Conjunto de programacion separado, modo exhaustivo 0.3.0 | 77/115 | 75/115 | 11,810 -> 1,522 |
| GSM8K, una respuesta | 1.051/1.319 | 1.198/1.319 | 0,657 -> 0,760 |

Otros datos medidos:

- GSM8K con "Compare answers" activado: 1.216/1.319, con 5,310 segundos por respuesta correcta.
- Inventario exacto de ropa en vision: de 304 a 551 aciertos sobre 1.158 fotos con el lector de Windows; las puntuaciones de vision sin asistencia no cambiaron.
- Primera imagen 512 x 512 en un worker nuevo: 3,558 segundos (antes 3,961); los 32 renders emparejados coincidieron pixel a pixel.
- Rendimiento de decodificacion: el motor de 4B alcanzo 321,6 tokens/s tras un prompt de 2.048 tokens; el motor compacto de chat retenido alcanzo 649,5 tokens/s. Son tasas de generacion de longitud fija en RTX 5090, excluyendo carga y procesamiento del prompt.
- En una prueba separada con presupuesto igualado, la build de 4B igualo a Qwen3 4B Q8_0 en HumanEval con 139/164; otros modelos puntuaron mas alto en las siete tareas comunes restantes. La comparacion cubrio siete modelos externos con descargas entre 3,333 y 4,280 GB.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el paquete completo ocupa 3,840 GB en disco y debe caber en memoria para inferencia local.
- GPU recomendadas: RTX 5090 (unica GPU con resultados medidos y cubierta por el lector de Windows con CUDA); para ARM64 y DGX Spark existe compilacion CUDA opcional.
- Cabe en GPU de consumo: si, segun las pruebas del autor en una RTX 5090; no hay datos para otras GPU de consumo.
- Opciones de despliegue: lector propietario DudZ Kestrel 0.3.0 para Windows x64 con CUDA (ZIP de 51,9 MB, Python 3.13 de 64 bits con Tk) y archivo portable para Linux x86-64 (binarios CPU AVX2 y FMA mas codigo fuente) y Linux ARM64. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que un cargador GGUF generico no puede abrir el paquete `.dudz`.
- Latencia y throughput: 321,6 tokens/s para el motor de 4B y 649,5 tokens/s para el motor compacto de chat en RTX 5090; primera imagen 512 x 512 en 3,558 segundos; 0,860 segundos por respuesta correcta en HumanEval y 0,845 en MBPP-Sanitized.
- Espacio adicional: se necesita espacio para archivos temporales y dependencias del runtime; el lector de Windows requiere PyTorch con CUDA para la funcion de dibujo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DudZ Kestrel One Compact 0.3.0 | Qwen3-4B Q3_K_S + LFM3-VL-2B + DreamShaper 8 | No disponible | HumanEval 137/164; MBPP-Sanitized 200/257; GSM8K 1.198/1.319 | Terminos propios por componente | Paquete `.dudz` con lector propio |
| Qwen3 4B Q8_0 | 4B | No disponible | HumanEval 139/164 en la prueba igualada del autor | No disponible | Formato estandar |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible | Modelo base del componente de matematicas y codigo | No disponible | Hugging Face |
| LiquidAI/LFM3-VL-2B | 2B | No disponible | Motor de lenguaje y vision retenido | No disponible | Hugging Face |

En la prueba del autor con presupuesto igualado, la build de 4B de Kestrel igualo a Qwen3 4B Q8_0 en HumanEval (139/164), mientras que otros modelos superaron a Kestrel en las siete tareas comunes restantes. La comparacion incluyo siete modelos externos con descargas entre 3,333 y 4,280 GB; los detalles completos estan en el archivo BENCHMARKS.md del repositorio.

## Limitaciones y advertencias

- Formato propietario `.dudz` v1: requiere el lector especifico de la version 0.3.0; no funciona con GGUF, vLLM, llama.cpp, Ollama ni otros runtimes estandar.
- Solo ingles: el modelo esta probado unicamente en ingles; no hay datos de rendimiento en castellano ni en otros idiomas.
- Sin fine-tuning nuevo en 0.3.0: los pesos son seleccionados, comprimidos e integrados por el autor; las mejoras provienen en parte del lector revisado, no de entrenamiento adicional.
- Regresion conocida: en el conjunto de programacion separado en modo exhaustivo, la puntuacion bajo de 77/115 a 75/115, y en GSM8K el tiempo por respuesta correcta aumento de 0,657 a 0,760 segundos.
- Licencia restrictiva: `dudz-kestrel-one-component-terms` con terminos propios por componente; es obligatorio revisar el archivo LICENSE antes de cualquier uso, incluido el comercial.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion; al ser un paquete de modelos cuantizados (Q3_K_S en el componente de 4B), la perdida de precision respecto a Q8_0 es esperable.
- Rendimiento dependiente del hardware: todas las metricas se midieron en una RTX 5090; otros hardware y lectores pueden dar resultados distintos.
- Verificacion manual: el autor exige verificar ambos archivos (modelo y lector) segun VERIFY.md antes de abrirlos.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de terceros.
- Contexto no declarado: no se especifica la ventana maxima de contexto, lo que dificulta planificar cargas con prompts largos.
- Integracion con agentes y tool calling: no documentada en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamescaden/DudZ-Kestrel-One-0.3.0
- Descarga del archivo `.dudz` (3,840 GB): https://huggingface.co/jamescaden/DudZ-Kestrel-One-0.3.0/resolve/main/DudZ-Kestrel-One-Compact-0.3.0.dudz?download=true
- Benchmarks: https://huggingface.co/jamescaden/DudZ-Kestrel-One-0.3.0/blob/main/BENCHMARKS.md
- Resultados completos (ZIP de 13,3 MB): https://huggingface.co/jamescaden/DudZ-Kestrel-One-0.3.0/resolve/main/Kestrel-One-Results-0.3.0.zip?download=true
- Verificacion de archivos: https://huggingface.co/jamescaden/DudZ-Kestrel-One-0.3.0/blob/main/VERIFY.md
- Licencia: https://huggingface.co/jamescaden/DudZ-Kestrel-One-0.3.0/blob/main/LICENSE
- Lector Windows (ZIP de 51,9 MB): https://huggingface.co/jamescaden/DudZ-Kestrel-One-0.3.0/resolve/main/Kestrel-One-Windows-0.3.0.zip?download=true
- Lector Linux x86-64 y ARM64 (archivo portable de 10,5 MB): https://huggingface.co/jamescaden/DudZ-Kestrel-One-0.3.0/resolve/main/Kestrel-One-Reader-0.3.0.tar.gz?download=true
- Validacion de la release: https://huggingface.co/jamescaden/DudZ-Kestrel-One-0.3.0/blob/main/results/Release%20validation.md
- Version anterior 0.2.1: https://huggingface.co/jamescaden/DudZ-Kestrel-One
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Modelo base LFM3-VL-2B: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Modelo base DreamShaper 8: https://huggingface.co/Lykon/dreamshaper-8
