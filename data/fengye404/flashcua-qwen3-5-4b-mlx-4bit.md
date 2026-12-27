# fengye404/FlashCUA-Qwen3.5-4B-MLX-4bit

## Resumen

FlashCUA-Qwen3.5-4B-MLX-4bit es un modelo vision-language compacto especializado en computer use, publicado por el usuario fengye404 y obtenido mediante post-entrenamiento de Qwen/Qwen3.5-4B sobre el dataset fengye404/FlashCUA-GUI-RIL-Dataset. Su proposito es operar interfaces graficas de escritorio y web a partir unicamente de capturas de pantalla, emitiendo comandos de accion en un lenguaje reducido propio (RIL, Reduced Instruction Language) que el autor denomina FlashCUA: `click!`, `double!`, `right!`, `move!`, `drag!`, `scroll!`, `type!`, `key!`, `noop!`, `done!` y `fail!`, con coordenadas unificadas en el rango 0..999.

El modelo sigue un enfoque zero-CoT: no genera razonamiento intermedio, sino una unica instruccion de accion por paso, lo que reduce la latencia por accion. Esta distribuido en formato MLX 4-bit selectivo para Apple Silicon, donde el vision tower y los embed_tokens se mantienen en BF16 y el resto de pesos se cuantiza a 4 bits, con un tamano de repositorio de 6.1 GB.

Es relevante ahora porque propone una alternativa local y de bajo coste frente a agentes GUI basados en modelos de decenas de miles de millones de parametros: segun la model card, alcanza 24/24 en grounding de botones, 8/8 en flujos de formulario y 21/24 en el benchmark de escritorio de accion completa, con un consumo activo de aproximadamente 3 GB en memoria unificada en Apple M5 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer derivado de Qwen/Qwen3.5-4B (detalles de capas no disponibles) |
| Parametros totales | 4B nominales segun el nombre y el modelo base; recuento exacto no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit selectiva MLX (vision tower y embed_tokens en BF16); existen variantes GGUF Q4_K_M, Q5_K_M, Q8_0 y F16 en repositorios hermanos |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio MLX); GGUF en la variante cruzada de plataformas |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un modelo multimodal de aproximadamente 4.000 millones de parametros, y lo post-entrena como operador GUI de vision pura. El entrenamiento se realizo en dos fases segun la model card: una etapa de SFT con 16.879 transiciones de 1280x736 visualmente auditadas y una etapa de RL en linea verificable con 8.706 prompts (DR-GRPO), todo ello sobre 29.417 capturas de pantalla que cubren macOS, Windows, Linux y interfaces web. El dataset de entrenamiento se declara sin solapamiento con el conjunto de evaluacion y con el 100% de las coordenadas unificadas en el rango 0..999.

La innovacion principal es la salida en RIL zero-CoT: en lugar de razonamiento en lenguaje natural, el modelo emite una unica instruccion atomica por paso, incluyendo combinaciones compuestas del tipo `type!"...">key!return`. La cuantizacion es selectiva: la torre de vision y la matriz de embeddings se preservan en BF16 para no degradar la localizacion espacial, mientras que el resto del modelo se comprime a 4 bits. La model card menciona tambien una autodefinida «visual self-correction» en tareas en vivo, sin detallar su implementacion.

## Capacidades

- Operacion de interfaces graficas mediante vision pura: grounding de botones y controles sobre capturas de 1280x736.
- Emision de acciones atomicas: `click!`, `double!`, `right!`, `move!`, `drag!`, `scroll!`, `type!`, `key!`, `noop!`, `done!` y `fail!`, con coordenadas normalizadas 0..999.
- Comandos compuestos, por ejemplo teclado mas texto (`type!"...">key!return`).
- Flujos multi-paso en bucle cerrado con sub-agentes, incluyendo lanzamiento de aplicaciones en arranque en frio, desplazamiento, arrastres y atajos de teclado.
- Vision-language: entrada de imagen mas texto (pipeline image-text-to-text).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a chino e ingles segun los metadatos.
- Modo thinking: el autor recomienda explicitamente desactivarlo (enable_thinking=False) y responder con una unica instruccion RIL.

## Casos de uso

- Automatizacion de escritorio en macOS: el modelo actua como agente local que recibe capturas de pantalla y ejecuta clics y atajos en un bucle cerrado con hasta 12-15 turnos, adecuado por su latencia de aproximadamente 322 ms por paso en Apple M5 Max.
- Rellenado de formularios web: la metrica de 8/8 en flujos de formulario lo respalda para tareas de seleccion de campos, cambio de valores y envio en paginas de reserva o tramitacion.
- Asistencia en configuracion de sistemas: por ejemplo, abrir ajustes del sistema, cambiar de pestana y desplazarse para localizar opciones de proxy, tal como aparece en los ejemplos de la model card.
- Agentes CLI integrados en herramientas de desarrollo: el paquete flashcua expone comandos `flashcua click` y `flashcua run`, de modo que puede invocarse desde scripts o habilidades de agentes de codigo.
- Automatizacion de QA visual de aplicaciones: verificacion de que un boton o estado de interfaz aparece en la pantalla y clic sobre el mismo con precision sub-pixel (3,1 px de error mediano en el benchmark de grounding).
- Pruebas de regresion de interfaces multiplataforma: el modelo se entreno sobre macOS, Windows, Linux y UI web, por lo que sirve para validar acciones sobre distintas plataformas siempre que se ejecute en Apple Silicon en esta variante.
- Ejecucion de tareas de busqueda en sitios publicos: la model card reporta 5/7 hitos en una consulta cero-shot de 12 pasos sobre un sitio de billetes de tren, lo que ilustra su uso en automatizacion de consultas web.

## Benchmarks y rendimiento

Datos de la model card evaluados a 1280x736 con vision pura, cuantizacion 4-bit y Apple M5 Max:

| Modelo | Memoria activa | Paso mediano | Grounding UI (24) | Flujos de formulario (8) | Accion completa desktop (24) | Aim 10 objetivos | 12306.cn en vivo (zero-shot) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (sin post-entrenar) | 34,71 GB | 690 ms | — | — | — | 5,43 s (10/10) | 7/7 (13,0 s) |
| Qwen3.5-4B (sin post-entrenar) | 3,03 GB | 388 ms | 14/24 (58,3%) | 6/8 | 9/24 (37,5%) | 4,17 s (10/10) | 0/7 |
| FlashCUA-0.8B | 0,99 GB | 111 ms | 24/24 (100,0%) | 2/8 | 14/24 (58,3%) | 1,78 s (10/10) | 0/7 |
| FlashCUA-2B | 2,45 GB | 218 ms | 24/24 (100,0%) | 2/8 | 20/24 (83,3%) | 2,34 s (10/10) | 2/7 |
| FlashCUA-4B (este modelo) | 3,03 GB | 322 ms | 24/24 (100,0%) | 8/8 (100,0%) | 21/24 (87,5%) | 3,49 s (10/10) | 5/7 |

Datos adicionales declarados por el autor para esta variante: error mediano de 3,1 px en grounding de botones (24 objetivos), 100,0% de progreso en hitos en flujos de formulario de 8 episodios y 3,49 s en la prueba de 10 clics continuos. No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 3,0 GB en 4-bit segun la tabla de la model card (3,03 GB activos medidos). El repositorio pesa 6,1 GB, por lo que conviene reservar ese espacio en disco.
- Plataforma recomendada: Apple Silicon con MLX; los datos de rendimiento se midieron en Apple M5 Max.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; en GPU NVIDIA no hay pesos MLX compatibles.
- Opciones de despliegue: daemon `flashcua serve` del paquete flashcua-mlx (instalacion via pip desde GitHub) y la API de Python `mlx-vlm` con `load` y `generate`. Existe la variante FlashCUA-Qwen3.5-4B-GGUF para plataformas cruzadas con llama.cpp.
- Latencia estimada: 319-322 ms por paso en Apple M5 Max; el daemon mantiene el modelo caliente en memoria (1-3 GB) para evitar arranques en frio en cada accion.
- Throughput no disponible mas alla de la latencia por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounding UI (24) | Flujos de formulario (8) | Accion completa (24) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| FlashCUA-Qwen3.5-4B-MLX-4bit | 4B | no disponible | 24/24 | 8/8 | 21/24 | Apache 2.0 | Hugging Face, formato MLX |
| FlashCUA-Qwen3.5-2B-MLX-4bit | 2B | no disponible | 24/24 | 2/8 | 20/24 | Apache 2.0 | Hugging Face, formato MLX |
| FlashCUA-Qwen3.5-0.8B-MLX-4bit | 0,8B | no disponible | 24/24 | 2/8 | 14/24 | Apache 2.0 | Hugging Face, formato MLX |
| Qwen3.5-4B (base, sin post-entrenar) | 4B | no disponible | 14/24 | 6/8 | 9/24 | no disponible | Hugging Face |

Frente a la familia FlashCUA, la version 4B es la unica que resuelve el 100% de los flujos de formulario y la que mejor rinde en accion completa; las variantes 0.8B y 2B son mas rapidas (111 y 218 ms por paso) a costa de esa capacidad. Frente al Qwen3.5-4B base, el post-entrenamiento multiplica el rendimiento en operacion GUI manteniendo el mismo consumo de memoria activa.

## Limitaciones y advertencias

- Alcance de plataforma: esta variante es MLX, exclusiva para Apple Silicon; en otros entornos hay que recurrir a la variante GGUF o al preciso BF16.
- Idiomas: solo chino e ingles; no hay soporte declarado de otras lenguas como el castellano en prompts o interfaces.
- Coordenadas: el modelo trabaja con normalizacion 0..999 y las metricas se midieron a 1280x736; la precision fuera de esa resolucion no esta documentada.
- Salida restringida: el modelo emite una unica instruccion RIL sin razonamiento; cualquier uso fuera de operacion GUI (generacion de texto libre, codigo, matematicas) no esta soportado y probablemente degrade el comportamiento.
- Riesgo de alucinacion en la localizacion: aunque las metricas son altas, se trata de evaluaciones propias del autor con conjuntos de su mismo dataset.
- Capacidades de tool calling y contexto largo: no documentadas.
- Trazabilidad y adopcion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el recuento de parametros no esta verificado; conviene auditar los pesos antes de usarlos en produccion.
- Licencia: Apache 2.0 permite uso comercial, pero no se detallan terminos adicionales ni garantias del autor.
- Despliegue en produccion: el agente ejecuta acciones reales sobre el escritorio; se recomienda sandbox, limites de turnos y supervision, dado que el modelo puede emitir `click!` o `key!` no deseados si el grounding falla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/fengye404/FlashCUA-GUI-RIL-Dataset
- Variante BF16: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B
- Variante GGUF: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B-GGUF
- Variante 2B MLX: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B-MLX-4bit
- Variante 0.8B MLX: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B-MLX-4bit
- Repositorio de codigo: https://github.com/fengye404/flashcua-mlx
