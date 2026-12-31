# amesianx/s2-pro

## Resumen

Fish Audio S2 Pro es un modelo de texto a voz (TTS) de Fish Audio con control en línea de prosodia y emoción mediante etiquetas de texto libre. Se publica en el Hub bajo el identificador `amesianx/s2-pro` y combina una arquitectura dual-autorregresiva (Dual-AR) con un códec de audio RVQ de 10 codebooks a unos 21 Hz de tasa de trama. El modelo se entrenó con más de 10 millones de horas de audio en más de 80 idiomas y suma 4.561.852.416 parámetros totales, repartidos entre un módulo Slow AR de 4B y un módulo Fast AR de 400M.

Su relevancia actual radica en dos factores: por un lado, el control fino mediante sintaxis de corchetes (`[tag]`) admite descripciones de texto libre —más de 15.000 etiquetas únicas— en lugar de un conjunto cerrado de estilos; por otro, la arquitectura Dual-AR es isomorfa a un transformer autorregresivo estándar, lo que permite reutilizar optimizaciones de serving de LLM en SGLang: batching continuo, KV cache paginada, replay de grafos CUDA y caché de prefijos mediante RadixAttention.

En una GPU NVIDIA H200 única, el modelo reporta un factor de tiempo real (RTF) de 0,195, un tiempo hasta el primer audio de unos 100 ms y más de 3.000 tokens acústicos por segundo manteniendo el RTF por debajo de 0,5. La licencia es la Fish Audio Research License: uso de investigación y no comercial gratuito, con licencia comercial separada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con códec de audio RVQ (10 codebooks, ~21 Hz) y arquitectura Dual-Autoregressive (Dual-AR): Slow AR + Fast AR |
| Parámetros totales | 4.561.852.416 (4B Slow AR + 400M Fast AR) |
| Parámetros activos | No aplica (no es MoE; ambos módulos se ejecutan, con reparto asimétrico 4B/400M) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Más de 80 idiomas; nivel 1: ja, en, zh; nivel 2: ko, es, pt, ar, ru, fr, de; resto: sv, it, tr, no, nl, cy, eu, ca, da, gl, ta, hu, fi, pl, et, hi, la, ur, th, vi, jw, bn, yo, sl, cs, sw, nn, he, ms, uk, id, kk, bg, lv, my, tl, sk, ne, fa, af, el, bo, hr, ro, sn, mi, yi, am, be, km, is, az, sd, br, sq, ps, mn, ht, ml, sr, sa, te, ka, bs, pa, lt, kn, si, hy, mr, as, gu, fo y otros |
| Licencia | Fish Audio Research License (código de licencia en el Hub: `other`); uso de investigación y no comercial gratuito, uso comercial bajo licencia separada de Fish Audio |
| Formato de pesos | safetensors |
| Pipeline en el Hub | text-to-speech |
| Tamaño del repositorio | 11,0 GB |
| Modalidad de salida | Audio (texto a voz) |
| Inferencia en el Hub | Desactivada (`inference: false`) |

## Arquitectura y entrenamiento

S2 Pro se construye sobre un transformer decoder-only acoplado a un códec de audio de cuantización vectorial residual (RVQ) con 10 codebooks y una tasa de trama cercana a 21 Hz. La arquitectura Dual-Autoregressive separa la generación en dos módulos asimétricos: un Slow AR de 4B parámetros que avanza a lo largo del eje temporal y predice el codebook semántico principal, y un Fast AR de 400M parámetros que, en cada paso temporal, genera los 9 codebooks residuales restantes encargados del detalle acústico fino. Este reparto desbalanceado mantiene el coste de inferencia contenido sin sacrificar fidelidad de audio.

Al ser estructuralmente isomorfa a un LLM autorregresivo convencional, la arquitectura hereda las optimizaciones nativas de serving de SGLang: batching continuo, KV cache paginada, replay de grafos CUDA y caché de prefijos basada en RadixAttention. El entrenamiento se realizó sobre más de 10 millones de horas de audio en más de 80 idiomas y combinó alineamiento mediante refuerzo (reinforcement learning alignment) con el modelado Dual-AR. La card no detalla la composición exacta del dataset ni si hubo etapas adicionales de RLHF o DPO diferenciadas.

El mecanismo de control en línea permite insertar instrucciones en lenguaje natural dentro del texto mediante sintaxis de corchetes, sin depender de un vocabulario cerrado de etiquetas. Ejemplos citados por el autor incluyen `[whisper in small voice]`, `[professional broadcast tone]` o `[pitch up]`, además de etiquetas de pausa, énfasis, risa, suspiro, inhalación, canto, volumen arriba/abajo, eco o acento marcado, con más de 15.000 etiquetas únicas soportadas.

## Capacidades

- Síntesis de voz multilingüe en más de 80 idiomas, con calidad prioritaria (nivel 1) en japonés, inglés y chino.
- Control fino de prosodia y emoción mediante etiquetas en línea de texto libre con sintaxis de corchetes, aplicables a nivel de palabra.
- Más de 15.000 etiquetas únicas soportadas, incluyendo pausas, énfasis, risa, suspiro, volumen, acento, canto y ruido de fondo.
- Generación multi-hablante y multi-turno, según la información gráfica de la card (overview).
- Streaming de baja latencia para producción: tiempo hasta el primer audio de unos 100 ms en H200.
- Inferencia de contexto largo documentada como capacidad del modelo (sin cifra concreta de ventana).
- Seguimiento de instrucciones (instruction-following) en la síntesis, no solo valores fijos de estilo.
- Compatibilidad con el motor de streaming basado en SGLang incluido en la release.
- No se documentan capacidades de visión, audio de entrada, tool calling ni razonamiento agéntico.

## Casos de uso

- Audiolibros y narración de larga duración: la inferencia de contexto largo y las etiquetas en línea permiten insertar pausas, enfáticos y cambios de emoción dentro del flujo de texto, manteniendo consistencia entre capítulos sin reentrenar un modelo de voz por obra.
- Doblaje y localización multilingüe: con más de 80 idiomas y control de acento marcado o tono de locutor profesional, el modelo sirve para generar pistas de voz localizadas desde un mismo guion, incluyendo español, portugués, francés y alemán en nivel 2.
- Agentes conversacionales por voz en tiempo real: el RTF de 0,195 y el tiempo hasta el primer audio de ~100 ms en H200 encajan con diálogos donde la latencia perceptible debe quedar por debajo del umbral de espera humana, con streaming mediante el motor SGLang incluido.
- Generación de voces para producción de video y publicidad: las 15.000+ etiquetas de texto libre permiten marcar emoción, volumen y estilo a nivel de palabra, reduciendo el número de tomas y de revisiones humanas en piezas con guion cerrado.
- Sistemas de accesibilidad (lectura de pantallas y contenido): la salida con prosodia controlada y pausas explícitas mejora la comprensión de documentos largos y de contenido técnico frente a una voz plana.
- Prototipado de asistentes multi-hablante multi-turno: la capacidad multi-hablante documentada permite simular conversaciones con varias voces dentro de un mismo flujo, útil para pruebas de experiencia de usuario antes de contratar locuciones.
- Investigación en TTS y alineamiento: las etiquetas de texto libre abiertas son un banco de pruebas para medir el seguimiento de instrucciones acústicas y las técnicas de RL aplicadas a la síntesis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La card únicamente aporta métricas de rendimiento de streaming en una NVIDIA H200 única:

| Métrica | Valor | Entorno |
|---|---|---|
| Real-Time Factor (RTF) | 0,195 | NVIDIA H200, GPU única |
| Tiempo hasta el primer audio | ~100 ms | NVIDIA H200, GPU única |
| Throughput | 3.000+ tokens acústicos/s | NVIDIA H200, con RTF < 0,5 |
| RTF sostenido | < 0,5 | NVIDIA H200, GPU única |

No hay cifras de MMLU, HumanEval, GSM8K ni de evaluaciones subjetivas de calidad de voz (MOS/CMOS) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada. Como referencia de tamaño, el repositorio ocupa 11,0 GB en safetensors, lo que sitúa la carga de pesos en ese orden de magnitud antes de contabilizar KV cache y buffers.
- GPU recomendada documentada: NVIDIA H200 (métricas de RTF, latencia y throughput reportadas en GPU única de ese modelo). No se documentan mediciones en A100, H100 ni GPU de consumo.
- GPU de consumo: no disponible; no se indica si cabe en tarjetas como RTX 4090 ni con qué cuantización. No hay tipos de cuantización documentados.
- Opciones de despliegue: motor de streaming basado en SGLang incluido en la release; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (la card marca `inference: false`, por lo que no hay inferencia remota en el Hub).
- Latencia y throughput: RTF 0,195, ~100 ms hasta el primer audio y más de 3.000 tokens acústicos por segundo en H200 único.
- El acceso a los pesos está ligado a un formulario con control de país, fecha y una casilla de aceptación de uso exclusivamente no comercial.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Fish Audio S2 Pro | 4.561.852.416 (4B Slow AR + 400M Fast AR) | No disponible | Fish Audio Research License (no comercial gratuita, comercial con licencia) | safetensors | RTF 0,195 y 3.000+ tokens acústicos/s en H200 |
| Alternativas de la categoría TTS | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han facilitado datos de modelos comparables en la información disponible; la ficha no puede establecer una comparación numérica con otras alternativas de TTS.

## Limitaciones y advertencias

- Licencia restrictiva: la Fish Audio Research License permite investigación y uso no comercial de forma gratuita; cualquier uso comercial requiere una licencia separada de Fish Audio (contacto: business@fish.audio).
- Acceso condicionado: el formulario de acceso exige aceptar explícitamente el uso exclusivamente no comercial, además de declarar país y fecha, y comprometerse a no generar contenido que vulnere la DMCA o legislación local.
- Calidad desigual entre idiomas: la propia card jerarquiza los idiomas en niveles 1 (ja, en, zh) y 2 (ko, es, pt, ar, ru, fr, de), con el resto de las más de 80 lenguas sin garantía de calidad equivalente. No hay métricas objetivas por idioma.
- Riesgo de uso indebido de voz: no se documentan mecanismos de marca de agua, detección de clonación ni salvaguardas técnicas en la información disponible; la responsabilidad se traslada al usuario mediante el acuerdo de acceso.
- Ausencia de datos públicos de evaluación: no hay benchmarks de calidad de voz ni comparativas publicadas en la card, lo que impide validar externamente las afirmaciones de rendimiento.
- Documentación incompleta de despliegue: no se especifican cuantizaciones, requisitos de VRAM por configuración ni rendimiento fuera de H200, por lo que el dimensionamiento en otras GPU puede requerir pruebas propias.
- Sin inferencia en el Hub (`inference: false`): la evaluación rápida exige descarga de pesos y montaje propio del entorno, incluido el motor SGLang.
- Longitud de contexto no publicada: aunque se anuncia inferencia de contexto largo, no hay cifra de ventana máxima que permita planificar la longitud de audios o guiones por petición.
- Dependencias futuras: el identificador `s2-pro` y el tag `fish_qwen3_omni` indican una base de modelo Qwen3 Omni, pero sus limitaciones y sesgos subyacentes hereditarios no se detallan en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amesianx/s2-pro
- Informe técnico (arXiv): https://arxiv.org/abs/2603.08823
- Página del paper en Hugging Face: https://huggingface.co/papers/2603.08823
- Repositorio GitHub (Fish Speech): https://github.com/fishaudio/fish-speech
- Playground de Fish Audio: https://fish.audio
- Blog de Fish Audio: https://fish.audio/blog/fish-audio-open-sources-s2/
