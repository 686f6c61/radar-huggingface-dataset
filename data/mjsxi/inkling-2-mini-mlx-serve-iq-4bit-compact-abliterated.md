# mjsxi/Inkling-2-Mini-MLX-Serve-iQ-4bit-Compact-Abliterated

## Resumen

Inkling-2-Mini-MLX-Serve-iQ-4bit-Compact-Abliterated es una cuantizacion mixta de 4 bits del modelo orcarouter/Inkling-2-Mini-abliterated, publicada por el usuario mjsxi para su uso con MLX-Serve en Apple Silicon. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE (mixture of experts) que acepta texto e imagenes, soporta llamadas a herramientas estructuradas e incluye decodificacion especulativa nativa DSpark. El paquete ocupa 13,98 GB y esta disenado para ejecutarse localmente en Macs con chip de la serie M.

La relevancia de esta ficha radica en que es una cuantizacion de precision mixta (3 y 4 bits) que reduce el tamano del checkpoint original de 20,20 GB a 13,98 GB manteniendo una concordancia top-1 del 90,21% con el modelo fuente y una perplexidad de 5,655. Incluye calibracion sobre 246.771 tokens y un head MTP (multi-token prediction) que habilita la decodificacion especulativa DSpark, con un rendimiento medido de 173 tok/s en un M5 Max de 128 GiB.

El modelo deriva de un fine-tune "abliterated" (con salvaguardas reducidas) de Thinking Machines' Inkling 2 Mini, por lo que sus respuestas y politicas de seguridad pueden diferir del modelo original. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con loop de capas (inkling2_loop), vision tower y head MTP para decodificacion especulativa DSpark |
| Parametros totales | no disponible (el recuento de parametros no esta verificado y no se debe inferir del tamano de pesos) |
| Parametros activos | no disponible (se seleccionan 8 de 128 expertos por capa y se realizan 48 visitas de capa por token) |
| Longitud de contexto | 16.384 tokens configurados en las pruebas; maximo configurable de 1.048.576 tokens sin probar |
| Tipos de cuantizacion | Mixta: 3-bit y 4-bit en expertos, 4-bit en atencion y convolucion dinamica, 8-bit en embeddings y output head; grupos afines MLX de 64 con escalas y offsets BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con archivo mtp.safetensors para el head de decodificacion especulativa |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE con un mecanismo de loop de capas: las capas 6 a 17 se ejecutan tres veces por token, reutilizando sus pesos en cada pasada, mientras que las capas 0-5 y 18-23 se ejecutan una sola vez. Cada token selecciona 8 de 128 expertos por capa, con un total de 48 visitas de capa por token. La cuantizacion es de precision mixta: las capas de una pasada usan 3 bits en las proyecciones de experto (gate, up y down), las capas con tres pasadas usan 4 bits, la atencion y las proyecciones de convolucion dinamica usan 4 bits, y los embeddings de token y el output head usan 8 bits. El enrutamiento, la normalizacion, los controles de loop, la torre de vision y el head DSpark conservan sus valores originales sin cuantizar.

La calibracion se realizo con 246.771 tokens distribuidos en 512 ventanas de texto extraidas de codigo, documentacion, interacciones con herramientas y matematicas. El colector registro activaciones de entrada al cuadrado y conteos de enrutamiento en cada pasada del modelo fuente, cubriendo los 3.072 pares capa-experto. El cuantizador ajusto escalas y offsets mediante minimos cuadrados ponderados. El modelo fuente es el fine-tune abliterated de OrcaRouter sobre Thinking Machines' Inkling 2 Mini, con salvaguardas reducidas respecto al original.

## Capacidades

- Generacion de texto multimodal: acepta entradas de texto e imagen (pipeline image-text-to-text).
- Razonamiento y generacion de codigo, con verificacion funcional de 95/108 checks superados con DSpark activado y desactivado.
- Llamadas a herramientas estructuradas (tool calling): 12/12 llamadas a herramientas y 12/12 acciones de seguimiento dependientes superadas en las pruebas del autor.
- Capacidades de agente y razonamiento multi-paso, con soporte de acciones dependientes encadenadas.
- Decodificacion especulativa nativa DSpark mediante el head MTP, con una tasa de aceptacion media del 91,4% y 3,11 tokens aceptados por ronda.
- Verificacion de color en imagenes: 8/8 checks de color de imagen superados.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento configurable (reasoning effort), con valor "none" usado en las mediciones de rendimiento.

## Casos de uso

- Asistente local en Apple Silicon: el modelo esta optimizado para MLX-Serve en chips de la serie M, con un paquete de 13,98 GB y un pico de RSS de 13,16 GB, lo que permite ejecutarlo en un Mac con 32 GiB o mas de memoria unificada sin depender de la nube.
- Atencion al cliente automatizada con contexto largo: la ventana configurada de 16.384 tokens (ampliable hasta 1.048.576 sin probar) permite gestionar conversaciones multi-turno extensas con historial e imagenes adjuntas.
- Generacion de codigo en produccion: el soporte de tool calling y las 12/12 llamadas a herramientas superadas lo hacen adecuado para integrarse en pipelines que requieran invocar funciones externas o APIs, aunque el autor advierte de un error conocido en division entera con entradas negativas (`int(x / n)` en lugar de `x // n` en cuatro prompts relacionados).
- Analisis de imagenes con verificacion de color: las 8/8 comprobaciones de color de imagen superadas lo habilitan para tareas de inspeccion visual basica, como verificar el color de productos o elementos en capturas.
- Agentes multi-paso con acciones dependientes: las 12/12 acciones de seguimiento dependientes superadas permiten construir flujos donde la salida de una herramienta alimenta la siguiente llamada.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse localmente con MLX-Serve y licencia Apache 2.0, es apto para escenarios donde los datos no pueden salir del dispositivo.
- Prototipado rapido de aplicaciones multimodales: la decodificacion DSpark a 173 tok/s en M5 Max reduce la latencia en iteraciones interactivas de desarrollo.

## Benchmarks y rendimiento

Datos medidos el 14 de diciembre de 2026 en un M5 Max de 128 GiB con MLX-Serve 26.12.3, contexto de 16.384, temperatura cero, reasoning effort none y prompt lookup desactivado:

| Medicion | Serial | DSpark nativo |
|---|---:|---:|
| Bytes de modelo reportados por el servidor (GB) | 13,314 | 13,314 |
| Pico de RSS del proceso muestreado (GB) | 13,019 | 13,155 |
| Prefill mediano de prompt largo (tok/s) | 2.577 | 2.573 |
| Decode en caliente mediano (tok/s) | 92,2 | 173,0 |

DSpark nativo proporciono una velocidad de decode 1,88x mayor, aceptando 445 tokens de borrador en 143 intentos (3,11 por ronda) con una aceptacion media del 91,4%. Cinco prompts en caliente produjeron 640 tokens por modo.

Comparativa de calidad frente al checkpoint fuente de Thinking Machines y frente a la version Compact deprecada:

| Metrica | Fuente Thinking Machine | iQ Compact | Compact (deprecada) |
|---|---:|---:|---:|
| Tamano del paquete (GB) | 20,20 | 13,98 | 16,52 |
| Perplexidad | 5,816 | 5,655 | 5,906 |
| Checks funcionales superados, DSpark off | 98/108 | 95/108 | no disponible |
| Checks funcionales superados, DSpark on | 98/108 | 95/108 | no disponible |
| Concordancia top-1 con la fuente | referencia | 90,21% | 87,00% |
| Divergencia KL media (nats) | referencia | 0,10360 | 0,18072 |
| Decode serial (tok/s) | no disponible | 92,2 | 81,5 |
| Decode DSpark (tok/s) | no disponible | 173,0 | 122,4 |

La evaluacion de calidad se realizo con MLX-LM sobre 54.589 posiciones de siguiente token en 141 entradas retenidas con decodificacion especulativa desactivada. El primer token de eleccion de la fuente aparecio en el top-5 de iQ Compact en el 98,33% de las posiciones y ambos modelos predijeron correctamente los 32 tokens de parada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 13,16 GB de pico de RSS con DSpark en las mediciones del autor; el paquete en disco ocupa 13,98 GB.
- GPU recomendadas: Apple M5 Max de 128 GiB (medicion de referencia). El modelo esta disenado para Apple Silicon con MLX-Serve; no se proporcionan datos para GPUs NVIDIA (A100, H100, RTX 4090).
- Cabe en GPU de consumo: si, en chips de Apple Silicon con memoria unificada suficiente (al menos 16-24 GiB recomendables dado el pico de 13,16 GB mas el contexto).
- Opciones de despliegue: MLX-Serve (libreria principal), MLX Core y MLX-LM para evaluacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 2.577 tok/s y decode de 92,2 tok/s en serial o 173,0 tok/s con DSpark en M5 Max de 128 GiB.
- Comando de despliegue local: `mlx-serve --model "$MODEL" --serve --host 127.0.0.1 --port 11497 --ctx-size 16384 --mtp --no-pld`, manteniendo `mtp.safetensors` junto a los shards del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-MLX-Serve-iQ-4bit-Compact-Abliterated | no disponible (MoE, 8/128 expertos activos) | 16.384 configurado; 1.048.576 maximo sin probar | Perplexidad 5,655; 95/108 checks; 173 tok/s DSpark en M5 Max | Apache 2.0 | Hugging Face (mjsxi) |
| Inkling-2-Mini-MLX-4bit-Compact (deprecado) | no disponible | no disponible | Perplexidad 5,906; 122,4 tok/s DSpark | Apache 2.0 (heredada) | Hugging Face |
| OrcaRouter Inkling-2-Mini-abliterated (fuente) | no disponible | no disponible | Referencia de calidad; 90,21% concordancia top-1 con iQ Compact | Apache 2.0 (heredada) | Hugging Face (orcarouter) |
| Thinking Machines Inkling 2 Mini (fuente original) | no disponible | no disponible | Perplexidad 5,816; 98/108 checks; paquete 20,20 GB | Apache 2.0 | Hugging Face (thinkingmachines) |

## Limitaciones y advertencias

- Salvaguardas reducidas: iQ Compact hereda las salvaguardas reducidas del fine-tune abliterated de OrcaRouter sobre Inkling 2 Mini; las respuestas y politicas de seguridad pueden diferir del modelo original.
- Riesgo de alucinacion y errores de codigo: tanto la fuente OrcaRouter como iQ Compact usaron `int(x / n)` en lugar de `x // n` en cuatro prompts relacionados, lo que produce resultados distintos para entradas negativas. Con DSpark desactivado, iQ Compact supero 38/40 checks de codigo frente a 39/40 de la version Compact deprecada. Se recomienda probar los scripts generados antes de cambiar de version.
- Limitaciones de contexto: el prompt mas largo probado contenia 12.979 tokens en una ventana de 16.384; el uso de memoria y la precision en el maximo configurable de 1.048.576 tokens no han sido probados.
- Variabilidad de rendimiento: la velocidad varia segun la carga de trabajo y la actividad concurrente; el muestreo de RSS cada 0,5 segundos puede perder picos cortos y excluye algunas asignaciones de memoria unificada; el recuento de bytes del servidor puede omitir los pesos de borrador.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivar de un modelo abliterated conviene revisar las implicaciones de seguridad antes de desplegarlo en produccion.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Plataforma: disenado exclusivamente para Apple Silicon con MLX-Serve; no hay soporte documentado para CUDA ni GPUs NVIDIA.

## Enlaces

- Hugging Face: https://huggingface.co/mjsxi/Inkling-2-Mini-MLX-Serve-iQ-4bit-Compact-Abliterated
- Modelo base (OrcaRouter): https://huggingface.co/orcarouter/Inkling-2-Mini-abliterated
- Modelo original (Thinking Machines): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio MLX-Serve: https://github.com/ddalcu/mlx-serve
- Licencia Apache 2.0 incluida en el repositorio (archivo LICENSE)
