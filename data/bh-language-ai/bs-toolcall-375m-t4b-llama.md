# BH-Language-AI/bs-toolcall-375m-t4b-llama

## Resumen

bs-toolcall-375m-t4b-llama es un modelo de lenguaje de 375 millones de parámetros desarrollado por BH-Language-AI, entrenado desde cero (from-scratch) y especializado en una única tarea: la generación de llamadas a herramientas (tool calling / function calling) en bosnio. El modelo recibe una petición del usuario y devuelve una estructura `<tool_call>{"name": ..., "arguments": {...}}</tool_call>`. No está pensado para conversación general, clasificación ni comprensión lectora; su diseño es deliberadamente estrecho y su valor reside en servir como componente especializado dentro de pipelines de agentes en bosnio.

La arquitectura subyacente es un transformer tipo Llama (la variante publicada en este repositorio usa la clase estándar `LlamaForCausalLM` de transformers), con un total de 375.440.384 parámetros según los pesos en safetensors. La longitud de contexto es de solo 1024 tokens, lo que limita su uso a peticiones cortas y plantillas de herramientas compactas. El entrenamiento se realizó sobre 4.000 millones de tokens (indicado por el sufijo t4b) y los datos de ajuste supervisado fueron 100 % tool-call, lo que explica su comportamiento monofuncional.

El modelo es relevante ahora por dos motivos: primero, demuestra que un modelo de menos de 400 millones de parámetros puede alcanzar un 77,9 % de precisión en el nombre de la herramienta dentro de un conjunto cerrado de seis herramientas en un idioma de bajos recursos como el bosnio; segundo, expone con transparencia sus límites (23 % de acierto de nombre al generalizar a 24 herramientas nunca vistas). Es una pieza útil para investigar la especialización extrema en modelos pequeños y para construir asistentes de voz o agentes ligeros en entornos con recursos de cómputo muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (`LlamaForCausalLM`) |
| Parametros totales | 375.440.384 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (el repositorio solo publica safetensors en precisión original) |
| Idiomas soportados | Bosnio (bs) e inglés (en) según metadatos; el entrenamiento funcional es en bosnio |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tokens de entrenamiento | 4.000 millones (sufijo t4b) |
| Herramientas en entrenamiento | 6 (`vremenska_prognoza`, `posalji_email`, `prevedi_tekst`, `otvori_aplikaciju`, `procitaj_fajl`, `kalkulator`) |
| Tamano del repositorio | 1,5 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con la configuración estándar de Llama, empaquetado como `LlamaForCausalLM`. Se entrenó desde cero, sin inicialización a partir de un modelo preentrenado existente, sobre un corpus de 4.000 millones de tokens (la familia incluye un modelo base `bs-base-375m-t2b` entrenado con 2.000 millones de tokens, del que este parece derivar tras una fase adicional). La fase de ajuste supervisado (SFT) se realizó exclusivamente con datos de tool-call, lo que explica tanto su alta precisión en el conjunto cerrado de seis herramientas como su nula capacidad en tareas generales.

El formato de salida es nativo: el modelo genera la llamada envuelta en las etiquetas `<tool_call>` y `</tool_call>`, y el autor recomienda usar `</tool_call>` como secuencia de parada porque el modelo puede continuar generando texto después de cerrar la llamada. No se documenta el uso de RLHF, DPO ni decodificación especulativa. Un detalle crítico de ingeniería: hasta el 5 de diciembre de 2026 el repositorio incluía un tokenizer incorrecto (otro BPE con distinto orden de vocabulario) que producía salidas incoherentes; la versión corregida reporta 0,735 bits por byte (bpb) y bosnio coherente. Cualquier descarga anterior a esa fecha debe repetirse.

## Capacidades

- Generación de llamadas a herramientas en formato JSON estructurado para seis funciones predefinidas: previsión meteorológica, envío de correo, traducción de texto, apertura de aplicaciones, lectura de ficheros y calculadora.
- Salida nativa con etiquetas `<tool_call>` y `</tool_call>`, apta para parseo directo con expresiones regulares o parsers JSON.
- Capacidad limitada de generalización a herramientas nuevas: con 24 herramientas en el conjunto de prueba, acierta el nombre un 23 % de las veces.
- Comprensión de instrucciones en bosnio para la selección de herramienta y extracción de argumentos.
- No soporta conversación general, clasificación de texto, lectura comprensiva ni identificación de tema (0 % en esas tareas del benchmark, por diseño).
- No dispone de modo de razonamiento (thinking), visión, audio ni capacidades multimodales.
- No se documenta soporte de agentes multi-paso ni de razonamiento encadenado; el modelo emite una única llamada por petición.

## Casos de uso

- Enrutamiento de intenciones en asistentes de voz en bosnio: el modelo recibe la transcripción de una frase corta y devuelve qué herramienta invocar y con qué argumentos; su contexto de 1024 tokens es suficiente para plantillas de herramientas compactas y peticiones de una o dos frases.
- Automatización de correo en aplicaciones empresariales: a partir de una orden como "envía un correo a Ana sobre la reunión", el modelo extrae destinatario y asunto y genera la llamada a `posalji_email`, que el backend ejecuta tras validar los campos.
- Integración en pipelines de CI/CD como clasificador de comandos: dado un texto de entrada, el modelo decide si corresponde a `otvori_aplikaciju`, `procitaj_fajl` o `kalkulator`, y el sistema aplica una lista blanca antes de ejecutar.
- Prototipado de agentes ligeros en dispositivos con poca memoria: con 375 millones de parámetros, el modelo cabe en CPU o en GPUs de gama baja, lo que permite desplegar un enrutador de herramientas local sin depender de APIs externas.
- Investigación sobre especialización en modelos pequeños: sirve como caso de estudio controlado para medir cuánto rendimiento se obtiene al entrenar desde cero con datos 100 % de una sola tarea y qué coste tiene en generalización fuera de distribución.
- Generación de datos sintéticos de tool-call para bosnio: el modelo puede producir pares petición-llamada que, tras filtrado y validación humana, alimenten el entrenamiento de modelos mayores o de un enrutador más robusto.
- Pruebas de robustez de parsers de function calling: al ser un modelo pequeño y rápido, es útil para generar cargas de prueba en formatos JSON con estructuras anidadas y verificar la tolerancia de los parsers del sistema.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (BosnianBench 2.0):

| Conjunto de evaluacion | Metrica | Resultado |
|---|---|---|
| 77 items con las 6 herramientas de entrenamiento | name_acc | 77,9 % |
| 77 items con las 6 herramientas de entrenamiento | exact match | 31,2 % |
| Test completo con 24 herramientas (18 nunca vistas) | name_acc | 23 % |
| Test completo con 24 herramientas (18 nunca vistas) | exact match | 8 % |
| Tareas de conversacion, clasificacion, lectura comprensiva y tema | todas las metricas | 0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 0,75 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, menos de 2 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,4 GB de pesos; en 4 bits, alrededor de 0,2 GB (no se publican GGUF oficiales, pero la conversión con llama.cpp es viable dado el tamaño).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); también funciona en CPU sin GPU dedicada.
- Cabe holgadamente en GPU consumer; el cuello de botella no es la memoria sino la latencia de arranque del proceso.
- Opciones de despliegue: transformers (referencia), text-generation-inference (el repositorio incluye la etiqueta `text-generation-inference`), vLLM y llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput: no se han publicado mediciones en la información disponible; por el tamaño, se espera un throughput alto en GPU y decenas de tokens por segundo en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bs-toolcall-375m-t4b-llama | 375 M | 1024 | Tool-call en bosnio, 6 herramientas | Apache 2.0 | Hugging Face |
| bs-base-375m-t2b (misma familia) | 375 M (aproximado) | No disponible | LM base en bosnio, 2 B tokens | Apache 2.0 (segun familia) | Hugging Face |
| bs-toolcall-375m-t4b (misma familia) | 375 M | 1024 | Tool-call en formato nativo | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento con alternativas externas.

## Limitaciones y advertencias

- Inventa argumentos que no aparecen en la petición (por ejemplo, fechas), por lo que no es fiable para ejecutar acciones sin validación previa del backend.
- Puede seguir generando texto después de cerrar la llamada; es obligatorio usar `</tool_call>` como secuencia de parada.
- Contexto de solo 1024 tokens: no admite conversaciones largas ni plantillas de herramientas extensas.
- Fuerte sobreajuste al conjunto cerrado de seis herramientas; con herramientas nuevas el acierto de nombre cae al 23 % y el exact match al 8 %.
- Rendimiento nulo en tareas generales (conversación, clasificación, lectura comprensiva, tema), por lo que no debe emplearse como modelo de propósito general.
- El tokenizer estuvo incorrecto hasta el 5 de diciembre de 2026; las descargas anteriores a esa fecha producen salidas incoherentes y deben repetirse.
- Riesgo de alucinación estructural: puede devolver nombres de herramientas o claves de argumentos con formato válido pero semánticamente incorrectos.
- Sesgos conocidos: no documentados por el autor; al entrenarse desde cero con datos de una sola tarea, no se han evaluado sesgos sociales ni de género.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, sin restricciones adicionales documentadas.
- Para producción se recomienda envolver el modelo con un validador de esquema JSON y una lista blanca de herramientas antes de ejecutar cualquier acción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-toolcall-375m-t4b-llama
- Modelo base de la familia: https://huggingface.co/BH-Language-AI/bs-base-375m-t2b
- Variante en formato nativo: https://huggingface.co/BH-Language-AI/bs-toolcall-375m-t4b
