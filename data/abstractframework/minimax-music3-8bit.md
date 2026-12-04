# AbstractFramework/minimax-music3-8bit

## Resumen

minimax-music3-8bit es una compilación cuantizada a 8 bits del modelo MiniMaxAI/MiniMax-Music3, un sistema de generación de música a partir de texto desarrollado por MiniMax. La cuantización la firma AbstractFramework (usuario @lpalbou) y está diseñada específicamente para el runtime MLX sobre Apple Silicon, dentro del ecosistema de la herramienta AbstractMusic. No es un checkpoint al uso de Diffusers o Transformers: el runtime de PyTorch no puede leerlo.

El modelo genera canciones con letra cantada o instrumentales de hasta 360 segundos, a 44,1 kHz en estéreo. La compilación reduce el paquete de descarga de 28,6 GB a 12,6 GB mediante cuantización afín de MLX (grupos de 64) aplicada a los bloques del modelo de lenguaje (8,6 B parámetros) y del transformer de flujo (2,4 B parámetros), manteniendo en bfloat16 la cabeza de salida, las capas de entrada/salida/tiempo del flujo y copiando sin cambios el decodificador de profundidad, el codificador de condición, el vocoder y el tokenizador.

Es relevante para desarrolladores que quieran ejecutar generación musical local en Macs con Apple Silicon sin depender de GPUs NVIDIA ni de servicios en la nube. La fidelidad medida frente a los pesos originales es alta (1,4 % de error relativo en logits y 0,985 de solapamiento top-50 en el modelo de lenguaje), y el consumo de memoria baja de 29,0 GB a 19,4 GB en modo residente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de generación musical: modelo de lenguaje (8,6 B) + transformer de flujo (2,4 B) + decodificador de profundidad + codificador de condición + vocoder |
| Parametros totales | Aproximadamente 11 B (8,6 B del LM + 2,4 B del flow transformer, más componentes auxiliares no cuantizados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la limitación práctica es la duración de audio: hasta 360 s) |
| Tipos de cuantizacion | 8 bits afín MLX con grupo de 64 en bloques del LM y del flow transformer; cabeza de salida y capas de entrada/salida/tiempo en bfloat16; resto de componentes sin cuantizar |
| Idiomas soportados | No disponible (la generación de letra cantada se ha evaluado con letras en inglés) |
| Licencia | minimax-music3-community-license (uso comercial permitido con condiciones) |
| Formato de pesos | safetensors (runtime MLX; no compatible con PyTorch) |

## Arquitectura y entrenamiento

El modelo subyacente es MiniMax-Music3, un pipeline de texto a audio compuesto por varias etapas. Un modelo de lenguaje de 8,6 B parámetros procesa la descripción textual y la letra para producir una representación intermedia; un transformer de flujo de 2,4 B parámetros (que en disco está en float32 y en ejecución en bfloat16) convierte esa condición en latentes de audio; un decodificador de profundidad, un codificador de condición y un vocoder completan la síntesis a 44,1 kHz estéreo. La compilación 8-bit no reentrena ningún peso: aplica cuantización afín de MLX sobre los bloques del LM y del flow transformer, manteniendo en bfloat16 la cabeza de salida (16.385 filas) que lee el sampler.

Los datos de entrenamiento originales (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La revisión del modelo fuente utilizada es `1b525ccb685ae809f33027c51c351eeb5833cf72`, y el paquete se generó con la herramienta `mlx_package` de AbstractMusic con la receta `8bit`.

## Capacidades

- Generación de música a partir de texto con letra cantada o instrumental.
- Control de duración hasta 360 segundos por petición.
- Salida de audio a 44,1 kHz en estéreo.
- Aceptación de letras estructuradas (se han evaluado letras densas, dispersas, con trabalenguas y con números y nombres propios).
- Generación condicionada por caption estructurado y semilla, reproducible con la misma entrada.
- Ejecución local en Apple Silicon mediante MLX, sin necesidad de GPU NVIDIA.
- No soporta tool calling, function calling ni razonamiento multi-paso; no es un modelo de agentes.
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Producción musical independiente: compositores y productores pueden generar maquetas instrumentales o con voz a partir de una descripción textual y una letra, iterando con distintas semillas hasta obtener el resultado deseado, todo en un Mac con Apple Silicon.
- Generación de bandas sonoras para vídeo y podcasts: el modelo produce clips de hasta 360 s en estéreo a 44,1 kHz, adecuados para insertar directamente en un flujo de edición sin re-muestreo.
- Prototipado rápido de jingles y cuñas publicitarias: la capacidad de fijar duración exacta (se comprobó que cada clip respetó la longitud solicitada) facilita encajar la pieza en un formato publicitario concreto.
- Creación de contenido para redes sociales: la ejecución local evita cuotas de API y permite generar variantes con distintas semillas para elegir la mejor toma.
- Investigación en generación musical: el paquete incluye métricas de fidelidad frente a los pesos originales (error relativo de logits, solapamiento top-50, SNR de forma de onda) que permiten estudiar el impacto de la cuantización en la calidad musical y en la inteligibilidad de la letra.
- Educación y demos: al reducir el requisito de memoria a 10,2 GB en modo staged, se puede ejecutar en equipos Apple Silicon de gama alta para talleres y demostraciones sin infraestructura dedicada.
- Evaluación de pipelines de letra cantada: con recuerdo mediano de 0,95 en palabras reconocidas por ASR, sirve para probar sistemas de alineación letra-audio o de transcripción musical.

## Benchmarks y rendimiento

Los datos publicados por el autor se centran en fidelidad frente a los pesos originales y en métricas de generación, no en benchmarks estándar de MMLU o HumanEval (no aplicables a un modelo de audio).

| Metrica | Pesos publicados | minimax-music3-8bit | minimax-music3-4bit |
|---|---|---|---|
| Error relativo de logits (LM, 753 posiciones) | Referencia bfloat16 | 1,4 % | No disponible |
| Solapamiento top-50 (LM) | Referencia bfloat16 | 0,985 | No disponible |
| SNR de forma de onda (flow transformer) | Referencia bfloat16 | 36 dB | No disponible |
| Recuerdo mediano de letra (12 clips) | 0,97 (rango 0,82-1,00) | 0,95 (rango 0,00-1,00) | 0,84 (8 clips) |
| Clips con recuerdo ≥ 0,8 | 12 de 12 | 11 de 12 | 5 de 8 |
| Clips sin canto reconocido | 0 de 12 | 1 de 12 | 1 de 8 |
| Tiempo total, 20 s, residente | 112 s | 105 s | 92 s |
| Memoria pico, residente | 29,0 GB | 19,4 GB | 16,4 GB |
| Tiempo total, 20 s, staged | 102 s | 98 s | 97 s |
| Memoria pico, staged | 17,4 GB | 10,2 GB | 9,7 GB |
| Frames por segundo (25 = tiempo real) | 9,0 | 11,0 | 13,6 |

Mediciones realizadas en un Apple M5 Max con 128 GB de RAM, mlx 0.31.2 y AbstractMusic 0.2.0. El propio autor advierte que son medidas de una sola máquina y no garantías.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 19,4 GB en modo residente y 10,2 GB en modo staged (cargando primero el LM y liberándolo antes de cargar la etapa de flujo).
- Hardware objetivo: Apple Silicon con runtime MLX. Las mediciones se hicieron en un M5 Max con 128 GB; no se han publicado cifras para otros chips.
- No cabe en GPUs de consumo NVIDIA ni en GPUs de datacenter: el paquete no es legible por PyTorch (CUDA, MPS o CPU). Para esas plataformas hay que usar los pesos publicados de MiniMaxAI/MiniMax-Music3.
- Despliegue: exclusivamente mediante AbstractMusic (versión ≥ 0.2.1), que incluye el backend `minimax-music3` y usa este paquete como modelo por defecto en Apple Silicon. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 105 s para un clip de 20 s en modo residente (11 fps, menos de la mitad del tiempo real); 98 s en modo staged. El modo staged reduce memoria a costa de tiempos similares.
- El paquete es autocontenido: no requiere tener descargados los pesos originales de MiniMax-Music3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/duracion | Memoria pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minimax-music3-8bit (este) | ~11 B (8,6 B LM + 2,4 B flow) | Hasta 360 s de audio | 19,4 GB residente / 10,2 GB staged | MiniMax-Music3 Community License | Hugging Face, runtime MLX |
| MiniMaxAI/MiniMax-Music3 (original) | ~11 B | Hasta 360 s de audio | 29,0 GB residente / 17,4 GB staged | MiniMax-Music3 Community License | Hugging Face, PyTorch y MLX |
| AbstractFramework/minimax-music3-4bit | ~11 B | Hasta 360 s de audio | 16,4 GB residente / 9,7 GB staged | MiniMax-Music3 Community License | Hugging Face, runtime MLX |

No se dispone de información sobre otros modelos comparables de texto a música en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación: el recuerdo mediano de letra baja de 0,97 a 0,95 y aparece un clip sin canto reconocido de 12 (frente a 0 de 12 con los pesos originales). El autor indica que las muestras son pequeñas y recomienda generar varias semillas cuando la letra importa.
- El paquete solo funciona en Apple Silicon con MLX; no es portable a CUDA, MPS ni CPU mediante PyTorch.
- El runtime, los anchos de bits y el dtype están fijados: opciones como `--runtime torch`, `--lm-bits` o `--dtype float32` se rechazan.
- Riesgo de alucinación en la letra: el modelo puede omitir palabras o producir clips sin voz aunque se solicite letra cantada.
- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible; al ser un modelo generativo de audio, puede reproducir estilos o voces con sesgos de los datos de entrenamiento originales.
- Restricciones de licencia: el uso comercial está permitido con condiciones. Un producto o servicio comercial debe mostrar de forma destacada "MiniMax-Music3" en su interfaz; por encima de 20 millones de USD de ingresos anuales se requiere autorización escrita de MiniMax; los productos o servicios alojados que permitan generar a terceros deben mantener salvaguardas contra usos que violen la licencia; se aplica la Acceptable Use Policy. El texto de la licencia es la autoridad.
- Idiomas soportados no documentados: la evaluación de letra se hizo con letras en inglés, por lo que el rendimiento en castellano u otros idiomas no está verificado.
- El modelo está pensado para generación de audio; no debe evaluarse con benchmarks de texto, código o razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractFramework/minimax-music3-8bit
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-Music3
- Variante 4-bit: https://huggingface.co/AbstractFramework/minimax-music3-4bit
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-Music3/blob/main/LICENSE
- Repositorio AbstractMusic: https://github.com/lpalbou/AbstractMusic
- Documentación de MiniMax-Music3 en AbstractMusic: https://github.com/lpalbou/AbstractMusic/blob/main/docs/minimax-music3.md
- Perfil del autor: https://huggingface.co/lpalbou
