# mahiatlinux/LiquidLilly1

## Resumen

LiquidLilly1 es un modelo experimental de voz a voz en duplex completo (full-duplex) desarrollado por el usuario mahiatlinux sobre LFM3-Audio-2B de Liquid AI y Caramel-2 de naklecha. Su objetivo es habilitar conversaciones de voz locales en las que el asistente sigue escuchando mientras habla, permitiendo interrupciones a mitad de frase sin pasar por una tubería clásica de reconocimiento de voz, modelo de lenguaje y síntesis.

El sistema combina un "Thinker" basado en LFM3-Audio-2B, que procesa audio directamente y decide cuándo hablar, callar o pausar, con una "Voice" basada en Caramel-2 que convierte los tokens en habla en streaming. Dos adaptadores LoRA de rango 64 (65,9 M y 25,4 M de parámetros) adaptan ambos backbones, y una cabeza de interrupción causal de 57,8 M de parámetros estima cuándo ceder el turno al usuario.

Es relevante porque demuestra que es posible aproximar la dinámica de una llamada telefónica real en una sola GPU con pesos de código abierto, aunque el propio autor la califica como versión uno "muy experimental" y con numerosos problemas conocidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de voz a voz con dos backbones (LFM3-Audio-2B como Thinker y Caramel-2 como Voice), adaptadores LoRA de rango 64, interfaz de audio y cabeza de interrupción causal |
| Parametros totales | No disponible de forma agregada; adaptadores e interfaz suman 65,9 M + 25,4 M + 328 K + 57,8 M; el repo pesa 6,99 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; la ventana de la cabeza de interrupción mira 37 fotogramas de audio (a 80 ms por fotograma) |
| Tipos de cuantizacion | INT8 (variante LiquidLilly1-INT8); pesos base en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | component-specific (other), con enlace a LICENSE.md |
| Formato de pesos | safetensors (8 archivos, 6,99 GB) |

## Arquitectura y entrenamiento

LiquidLilly1 sustituye la tubería habitual de reconocimiento de voz, modelo de lenguaje y síntesis por un bucle directo de audio a audio. Cada 80 ms, un codificador procesa conjuntamente la señal del micrófono y el retorno del altavoz; una compuerta aprendida de rango 64 mezcla las características de reproducción en el embedding del micrófono. El Thinker (LFM3-Audio-2B) emite una decisión tras cada embedding de audio: esperar, generar un token, elegir un tono, pausar o terminar la respuesta. La Voice (Caramel-2) comienza a hablar tras dos palabras completas (o antes si la respuesta es más corta), actualiza su condicionamiento a medida que llegan palabras nuevas y emite paquetes de audio de 160 ms. Una cabeza de interrupción causal revisa 37 fotogramas de características de audio y estados del Thinker; cuando detecta una interrupción y el micrófono confirma actividad, la reproducción se desvanece y se descartan las palabras no dichas.

El entrenamiento se realizó con dos adaptadores LoRA de rango 64 que se fusionan en sus respectivos backbones en tiempo de carga: el adaptador del Thinker (65,9 M de parámetros) adapta las capas de lenguaje de LFM3 para diálogo y temporización con una escala LoRA de 128/64, y el adaptador de Voice (25,4 M) suma B @ A a los pesos objetivo de los modelos de lenguaje base y residual de Caramel para habla incremental. El código de entrenamiento no se ha publicado. No se dispone de datos sobre volumen de tokens, composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Voz a voz en duplex completo: el modelo sigue escuchando mientras habla y puede ser interrumpido a mitad de frase.
- Detección de interrupciones con confirmación por actividad del micrófono y descarte de palabras no pronunciadas.
- Generación de respuestas habladas en streaming con control de tono y pausas.
- Procesamiento directo de audio sin paso intermedio de transcripción a texto.
- Mezcla aprendida de las señales de micrófono y retorno del altavoz para evitar que el modelo se escuche a sí mismo.
- Conversación en inglés exclusivamente.
- Soporte de tool calling, agentes o razonamiento multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Asistente de voz local para conversaciones informales: el modelo mantiene el bucle de escucha y habla en una sola GPU, lo que permite desplegar un asistente conversacional sin depender de servicios en la nube.
- Pruebas de interacción con interrupciones: útil para investigar cómo los usuarios interrumpen y cómo el sistema decide ceder el turno, gracias a la cabeza de interrupción causal que mira 37 fotogramas de audio.
- Demostraciones educativas de arquitecturas full-duplex: el repositorio LiquidLilly-stack incluye cliente de navegador, inferencia y cuantización INT8, lo que facilita reproducir el sistema en Apple silicon o GPU NVIDIA con bfloat16.
- Evaluación de pipelines de voz a voz sin transcripción: sirve como banco de pruebas para medir latencia de respuesta y comportamiento ante solapamientos de audio en un entorno controlado.
- Prototipado de asistentes con control de tono y pausas: el Thinker emite decisiones de tono y pausa además de tokens, lo que permite experimentar con prosodia en respuestas generadas.
- Investigación sobre descarte de audio no pronunciado: la lógica de interrupción que descarta palabras no dichas puede estudiarse para mejorar sistemas de diálogo con cancelación de turno.
- Uso en entornos offline: tras la descarga inicial de pesos, tokenizadores y configuración, las llamadas pueden ejecutarse sin conexión, lo que resulta adecuado para pruebas en laboratorio o entornos aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona tiempos de respuesta medidos en una sección de evaluación, pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo de pesos ocupa 6,99 GB en safetensors, y existe una variante INT8 para reducir el tamaño de descarga.
- GPU recomendadas: el autor indica una sola GPU; en Linux x86-64 se requiere una GPU NVIDIA compatible con bfloat16 y un controlador compatible con CUDA 13.
- Compatibilidad con Apple silicon: soportada en macOS 15 o posterior con Python 3.13 y uv.
- Cabe en GPU de consumo: no se especifica el modelo exacto de GPU de consumo; la documentación solo menciona "Single GPU" y requisitos de bfloat16 y CUDA 13.
- Opciones de despliegue: el repositorio LiquidLilly-stack incluye servidor de inferencia y cliente de navegador (puerto 8765); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan cifras concretas; el bucle de escucha opera cada 80 ms y la Voice emite paquetes de audio de 160 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiquidLilly1 | Adaptadores LoRA de 65,9 M + 25,4 M + 57,8 M + 328 K sobre LFM3-Audio-2B y Caramel-2 | No disponible | Sí | component-specific | Hugging Face (mahiatlinux/LiquidLilly1) |
| LFM3-Audio-2B (Liquid AI) | 2B (base) | No disponible | Chat de voz con streaming, no full-duplex nativo | No disponible | Hugging Face (LiquidAI/LFM3-Audio-2B) |
| Caramel-2 (naklecha) | No disponible | No disponible | No (es componente de síntesis) | No disponible | Hugging Face (naklecha/caramel-2) |
| GPT-Realtime (OpenAI) | No disponible | No disponible | Sí | Propietaria | API de OpenAI |

## Limitaciones y advertencias

- El autor la describe como versión uno "muy experimental", con numerosos problemas esperables en uso real.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- El código de entrenamiento no está publicado, lo que limita la reproducibilidad y el ajuste fino.
- La licencia es component-specific y remite a LICENSE.md; es necesario revisar las condiciones de cada componente (LFM3-Audio-2B y Caramel-2) antes de cualquier uso comercial.
- Riesgo de alucinación y errores de diálogo no cuantificado; no hay benchmarks publicados que permitan estimar fiabilidad.
- No se documentan sesgos conocidos ni limitaciones específicas de contexto.
- El despliegue requiere Python 3.13, uv y, en Linux, CUDA 13 con GPU NVIDIA compatible con bfloat16, lo que restringe el hardware válido.
- La cabeza de interrupción puede fallar ante solapamientos ambiguos; la model card reconoce la dificultad de distinguir entre un "yeah" de confirmación y una corrección real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahiatlinux/LiquidLilly1
- Variante INT8: https://huggingface.co/mahiatlinux/LiquidLilly1-INT8
- Repositorio de la stack: https://github.com/mahiatlinux/LiquidLilly-stack
- Licencia: https://huggingface.co/mahiatlinux/LiquidLilly1/blob/main/LICENSE.md
- Modelo base LFM3-Audio-2B: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Blog de Liquid AI sobre LFM3: https://www.liquid.ai/blog/lfm3
- Modelo base Caramel-2: https://huggingface.co/naklecha/caramel-2
- Referencia GPT-Realtime: https://openai.com/index/introducing-gpt-realtime/
