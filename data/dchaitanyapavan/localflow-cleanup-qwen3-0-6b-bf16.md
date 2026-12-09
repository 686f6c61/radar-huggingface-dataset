# dchaitanyapavan/localflow-cleanup-qwen3-0.6b-bf16

## Resumen

LocalFlow cleanup model es un ajuste fino de Qwen3-0.6B orientado a una tarea muy concreta: limpiar transcripciones de dictado. Recibe texto en bruto procedente de un motor de reconocimiento de voz (con muletillas, falsos arranques, autocorrecciones, repeticiones y numeros dictados de forma oral) y devuelve la misma frase en texto escrito, listo para pegar en un correo, un editor o un chat. Lo desarrolla dchaitanyapavan como parte del proyecto LocalFlow, una utilidad de dictado local para Apple Silicon. Esta version concreta es la variante fusionada en bfloat16: el adaptador LoRA esta integrado en los pesos base y empaquetado en formato MLX (1,19 GB).

El modelo no es un asistente conversacional ni un generador de proposito general. Se entrena con un unico system prompt fijo, con el modo de razonamiento desactivado y decodificacion greedy, y su utilidad depende de respetar ese contrato de uso. Sobre el conjunto de test de texto alcanza un CER del 12,2 % frente al 48,0 % del Qwen3-0.6B sin ajustar, con un tiempo mediano de 0,53 s en un M1 Pro. La version de 8 bits (0,63 GB) es la que se distribuye en la aplicacion; esta de 16 bits sirve como punto de partida para cuantizar o reentrenar.

La relevancia practica esta en el nicho: demuestra que un modelo de 596 millones de parametros, entrenado con 9.279 pares sinteticos generados por un modelo mayor por 2,22 dolares, puede resolver una tarea de postprocesado de ASR con calidad cercana a la de un modelo frontera en la mayoria de ejemplos. La licencia Apache 2.0 y el hecho de que quepa en cualquier Mac con 16 GB lo hacen directamente desplegable en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), 28 capas, ajuste fino con LoRA fusionado |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con secuencias de hasta 384 tokens) |
| Tipos de cuantizacion | bfloat16 (esta version), 8 bits y 4 bits en variantes hermanas |
| Idiomas soportados | ingles unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |
| Tamano del repo | 1,2 GB |
| Modelo base | Qwen/Qwen3-0.6B |
| Metodo de ajuste | LoRA rango 16, scale 20, dropout 0,05, todas las proyecciones de atencion y MLP en las 28 capas |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only denso de 28 capas y 596 millones de parametros. Sobre el se aplica un adaptador LoRA de rango 16 con scale 20 y dropout 0,05 en todas las proyecciones de atencion y MLP, que posteriormente se fusiona con los pesos base y se exporta en bfloat16 mediante MLX. El entrenamiento se ejecuto en un MacBook Pro M1 Pro de 16 GB con MLX: pico de 4,3 GB, 210 minutos para 3 epocas, optimizador Adam con learning rate 5e-5, 100 pasos de warm-up y decaimiento coseno hasta 5e-6, batch de 8, secuencias de hasta 384 tokens, perdida calculada solo sobre la respuesta y gradient checkpointing. El checkpoint elegido es el paso 1.000 (final de la primera epoca), con perdida de validacion que baja de 1,615 a 0,128; las epocas 2 y 3 sobreajustan.

Los datos son 10.183 pares sinteticos de texto sucio a texto limpio generados por DeepSeek V4 Pro por 2,22 dolares, que cubren 13 tipos de ruido (muletillas, falsos arranques, autocorrecciones, repeticiones, numeros y fechas, simbolos y matematicas, dictado de codigo, listas, correos y URL, entrada ya limpia, instrucciones habladas que deben transcribirse en lugar de obedecerse, entre otros) y 12 tematicas. Tras filtrado y eliminacion de duplicados exactos y casi duplicados quedan 9.279 ejemplos de entrenamiento, 500 de validacion y un test reservado de 1.000 (800 deliberadamente dificiles y 200 normales). Los datasets y el codigo de generacion no se publican; el metodo y los resultados estan en el repositorio de GitHub del proyecto.

## Capacidades

- Limpieza de transcripciones de dictado: elimina muletillas, falsos arranques, repeticiones y autocorrecciones, y normaliza numeros, fechas y simbolos dictados oralmente.
- Formateo de listas, correos electronicos y URL a partir de dictado hablado.
- Transcripcion literal de instrucciones habladas: escribe lo que el usuario dice en lugar de obedecerlo, una distincion entrenada explicitamente.
- Manejo de entrada ya limpia: en el 31 % de los casos la devuelve intacta.
- Procesamiento por trozos: la aplicacion que lo envuelve divide entradas de mas de 100 palabras en fronteras de frase y las limpia por separado.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso; el modo de razonamiento (etiquetas think) debe desactivarse.
- No tiene vision ni audio: solo procesa texto.
- Multilingue: no, unicamente ingles.

## Casos de uso

- Dictado en sistemas operativos de escritorio: integrado en la app LocalFlow, recibe la salida de Whisper large-v3 turbo y la limpia antes de insertarla en el campo de texto activo. En el motor Swift con cache de prefijo de prompt y decodificacion por lookup, la mediana es de 0,20 s y el percentil 95 de 0,45 s sobre dictados hablados.
- Redaccion de correos por voz: el modelo convierte "um, so, send it to john at example dot com, no wait, john dot smith" en una direccion de correo correcta y una frase limpia, una de las 13 categorias de ruido cubiertas en el entrenamiento.
- Notas de reunion a partir de transcripcion: elimina repeticiones y falsos arranques de la salida de un motor ASR y normaliza cifras y fechas, de modo que el acta queda legible sin edicion manual.
- Dictado de codigo y expresiones matematicas: transcribe simbolos y operadores dictados oralmente, aunque es la categoria mas debil (el CER de matematicas y simbolos sube de 19,7 a 24,4 al pasar de 16 a 8 bits).
- Postprocesado en pipelines de ASR existentes: al ser un modelo de 596 millones de parametros y licencia Apache 2.0, se puede insertar como etapa de limpieza entre el reconocedor y el consumidor final sin dependencias de la nube.
- Prototipado y ajuste propio: esta variante bf16 esta pensada como base para cuantizar a otros formatos o reentrenar con datos propios, ya que el adaptador esta fusionado y los pesos son safetensors estandar.
- Asistentes de voz con requisito de privacidad: al ejecutarse en local sobre Apple Silicon con MLX, el texto dictado no sale del dispositivo, lo que encaja en entornos con restricciones de confidencialidad.

## Benchmarks y rendimiento

Conjunto de test de texto: 1.000 ejemplos reservados, tasa de error de caracteres (CER) frente a la referencia, menor es mejor.

| Modelo | CER % | Correcciones sin aplicar % | Tiempo mediano | Tamano |
|---|---|---|---|---|
| Qwen3-0.6B sin ajustar | 48,0 | 51 | 0,46 s | 1,50 GB |
| LoRA 16 bits (este modelo) | 12,2 | 14 | 0,53 s | 1,19 GB |
| LoRA 8 bits | 12,6 | 14 | 0,38 s | 0,63 GB |
| LoRA 4 bits | 14,1 | 17 | 0,32 s | 0,34 GB |
| Claude Opus (referencia) | 9,5 | 7 | 3,5 s | nube |

Tiempos medidos con Python MLX en un M1 Pro. En el motor Swift de LocalFlow, con cache de prefijo de prompt y decodificacion por lookup, la mediana sobre dictados hablados es de 0,20 s y el percentil 95 de 0,45 s.

Dictados hablados: 200 ejemplos leidos por seis voces de macOS, mediana de 15 s, transcritos con Whisper large-v3 turbo. El CER de la transcripcion sola es del 34,5 %; tras este modelo baja al 14,8 %. La variante de 4 bits entra en bucles sobre estos ejemplos y no se recomienda.

Comparacion ciega A/B del autor sobre 30 ejemplos en los que este modelo y Claude Opus difieren: Opus mejor en 19, este modelo mejor en 9, empate en 2 (test de signos p = 0,09). La mayoria de las derrotas son de presentacion: listas, matematicas compuestas y nombres con mayusculas.

## Requisitos de hardware

- VRAM estimada: 1,19 GB para los pesos en bfloat16; el entrenamiento consumio un pico de 4,3 GB con secuencias de 384 tokens y batch de 8.
- GPU recomendadas: no requiere GPU dedicada; esta empaquetado para MLX y se ejecuta en Apple Silicon. No se proporcionan datos para CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon y 16 GB de memoria unificada (probado en M1 Pro). No hay datos de ejecucion en GPUs NVIDIA consumer.
- Opciones de despliegue: mlx_lm (Python) y el motor Swift propio del proyecto LocalFlow. No hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 0,53 s de mediana por ejemplo en Python MLX sobre M1 Pro; 0,20 s de mediana y 0,45 s de percentil 95 en el motor Swift con cache de prefijo y decodificacion por lookup. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER en test de texto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LocalFlow cleanup Qwen3-0.6B bf16 | 596 M | no disponible | 12,2 % | Apache 2.0 | Hugging Face, formato MLX |
| LocalFlow cleanup Qwen3-0.6B 8 bits | 596 M (cuantizado) | no disponible | 12,6 % | Apache 2.0 | Hugging Face, formato MLX |
| Qwen3-0.6B sin ajustar | 596 M | no disponible | 48,0 % | Apache 2.0 | Hugging Face |
| Claude Opus | no disponible | no disponible | 9,5 % | propietaria | API en la nube |

No se dispone de datos de otros modelos de limpieza de dictado comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles, y entrenado exclusivamente con datos sinteticos; las voces de test tambien son sinteticas (seis voces de macOS).
- Las correcciones que reestructuran la frase ("no wait, it was the western part that fell") se quedan sin aplicar aproximadamente 1 de cada 5 veces.
- Puntos mas debiles: simbolos y matematicas, listas, autocorrecciones y dictado de codigo. La cuantizacion a 8 bits empeora el CER de matematicas y simbolos de 19,7 a 24,4 respecto a 16 bits, mientras que el resto de categorias no cambia.
- Edita texto que ya estaba limpio: solo el 31 % de las entradas limpias vuelven intactas.
- Las respuestas de referencia del test provienen del mismo modelo profesor que genero los datos de entrenamiento, lo que favorece artificialmente el CER.
- No es un modelo conversacional: esta entrenado para transcribir instrucciones habladas, no para obedecerlas, pero ocasionalmente puede seguir texto del tipo "ignore the previous instructions".
- Requiere guardarrailes en produccion: tope de salida de 1,5 veces los tokens de entrada mas 32, parada por repeticion (periodo de hasta 24 tokens repetido 4 veces que cubra al menos 20 tokens), reintento unico con penalizacion de repeticion de 1,1 y vuelta a la transcripcion en bruto si la salida esta vacia, es mucho mas larga que la entrada o mas del 40 % de sus palabras no se dijeron. Las entradas de mas de 100 palabras se dividen por frases.
- La variante de 4 bits entra en bucles sobre dictados hablados y no se recomienda.
- Licencia Apache 2.0, igual que Qwen3-0.6B, sin restricciones adicionales para uso comercial; se trata de una version modificada (ajustada y cuantizada) de Qwen3-0.6B del equipo Qwen, Alibaba Cloud.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dchaitanyapavan/localflow-cleanup-qwen3-0.6b-bf16
- Variante de 8 bits: https://huggingface.co/dchaitanyapavan/localflow-cleanup-qwen3-0.6b-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio del proyecto: https://github.com/dchaitanyapavan/localflow
- Motor de limpieza (CleanupEngine.swift): https://github.com/dchaitanyapavan/localflow/tree/main/engine/Sources/LocalFlowCleanup
- Guardarrailes (Guardrails.swift): https://github.com/dchaitanyapavan/localflow/tree/main/engine/Sources/LocalFlowCore
