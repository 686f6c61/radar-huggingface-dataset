# google/magenta-realtime-2

## Resumen

Magenta RealTime 2 es un modelo abierto de generacion musical de Google DeepMind disenado para sintesis de audio en streaming de baja latencia directamente en dispositivo. Es la continuacion del modelo Magenta RealTime y de la API Lyria RealTime, y anade un control mas rico (texto, audio de referencia y MIDI) manteniendo la generacion continua. El modelo se distribuye en formato TFLite y se integra mediante la libreria `magenta-realtime-2`, con pesos bajo licencia CC-BY-4.0 y codigo bajo Apache 2.0.

Tecnicamente no es un unico modelo, sino un sistema de tres componentes: el codec discreto SpectroStream (audio estereo 48 kHz a tokens), el modelo contrastivo MusicCoCa (que proyecta texto y audio a un espacio comun de embeddings) y un Transformer decoder-only que genera tokens de audio de forma autorregresiva frame a frame. El LLM se ofrece en dos configuraciones: `base` con 2.4B parametros y `small` con 230M parametros.

Su relevancia actual radica en que lleva la generacion musical generativa a un regimen de tiempo real con control por MIDI y estilo, algo historicamente reservado a APIs propietarias en la nube. El repositorio ocupa 19.1 GB y acumula mas de 25.000 descargas, lo que refleja interes practico en juegos, instalaciones interactivas e investigacion musical.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema de tres componentes: codec SpectroStream (RVQ), MusicCoCa (contrastivo) y Transformer decoder-only autorregresivo |
| Parametros totales | 2.4B (`base`) / 230M (`small`) en el LLM generador; el sistema completo incluye codec y MusicCoCa |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de atencion por capa de 25 frames (1 s) en `base` y 41 frames (~1.6 s) en `small`; campo receptivo efectivo de 20 s en ambos |
| Tipos de cuantizacion | no disponible (pesos distribuidos en TFLite) |
| Idiomas soportados | no disponible (las entradas de texto son descripciones de estilo musical) |
| Licencia | CC-BY-4.0 para pesos; Apache 2.0 para el codigo |
| Formato de pesos | TFLite |

## Arquitectura y entrenamiento

El sistema combina tres piezas. SpectroStream es un codec RVQ que convierte audio estereo a 48 kHz en tokens discretos a 25 Hz, con profundidad RVQ de 64 y codigos de 10 bits (16 kbps). MusicCoCa genera embeddings conjuntos de texto y audio de 768 dimensiones, cuantizados a 12 niveles RVQ con codigos de 10 bits; se entrena de forma contrastiva siguiendo los trabajos de Yu+ 22 y Huang+ 22. El generador es un Transformer decoder-only que, en cada frame, recibe los tokens de contexto de SpectroStream, los 12 tokens de estilo de MusicCoCa y un vector multihot de 128 dimensiones con el estado de cada nota MIDI (apagada, sostenida, ataque o ambas), y emite un frame de 12 tokens RVQ.

La innovacion principal frente a la version anterior es el paso de autorregresion por chunks a autorregresion frame a frame, lo que habilita control a nivel de frame y streaming en dispositivo. La atencion es ventaneada por capa, lo que limita el coste computacional manteniendo un campo receptivo efectivo de 20 segundos. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion musical continua en streaming con latencia baja, pensada para ejecucion en dispositivo.
- Control por prompt de texto mediante MusicCoCa (por ejemplo, descripciones de estilo como "heavy metal").
- Control por audio de referencia: el modelo toma un audio de ejemplo y lo proyecta al espacio de estilo.
- Control por MIDI: vector multihot de 128 pitches con estados de nota, lo que permite tocar el modelo como un instrumento.
- Generacion de audio estereo de alta fidelidad a 48 kHz gracias al codec SpectroStream.
- Adaptacion en tiempo real a cambios de contexto y estilo durante la generacion.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada distinto al descrito, ni modo de razonamiento explicito.

## Casos de uso

- Interpretacion musical en directo: un interprete puede manipular el embedding de estilo o el contexto de audio mientras el modelo genera acompanamiento continuo, gracias al control frame a frame y a la latencia reducida.
- Bandas sonoras dinamicas en videojuegos: el motor del juego puede enviar eventos MIDI y descripciones de estilo para que la musica reaccione a la accion y al entorno sin cortes.
- Creacion musical accesible y musicoterapia: personas con dificultades para tocar instrumentos tradicionales pueden participar en sesiones de improvisacion enviando MIDI o seleccionando estilos.
- Instalaciones artisticas interactivas: el modelo puede generar audio continuo condicionado por sensores que se traducen a MIDI o a cambios de prompt de texto.
- Prototipado rapido de ideas musicales: un compositor puede explorar variaciones de estilo y armonia en tiempo real antes de fijar una produccion.
- Investigacion en representaciones musicales: MusicCoCa y los tokens de Magenta RT 2 pueden reutilizarse para tareas de reconocimiento y analisis musical mediante transfer learning.
- Educacion musical: el modelo puede servir como acompanante reactivo que sigue al estudiante a traves de la entrada MIDI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo esta disenado para inferencia en dispositivo y se distribuye en TFLite, lo que sugiere despliegue en movil, navegador o hardware embebido; no se especifican requisitos minimos de memoria.
- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 19.1 GB, pero el peso efectivo en ejecucion depende de la configuracion (`base` o `small`) y del runtime TFLite.
- GPU recomendadas: no disponible. Para servidores, una GPU consumer moderna (RTX 4090 o similar) o profesional (A100, H100) podria alojar la configuracion `base`, pero no hay cifras publicadas.
- Cabe en GPU consumer: previsiblemente si para la configuracion `small` y para `base` con runtime TFLite, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: runtime TFLite y la libreria `magenta-realtime-2`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de texto.
- Latencia y throughput: no disponibles en cifras concretas; la model card enfatiza baja latencia y generacion en tiempo real como objetivo de diseno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Magenta RealTime 2 (`base`) | 2.4B (LLM) | Campo receptivo de 20 s | Generacion musical en streaming con control por texto, audio y MIDI | CC-BY-4.0 (pesos) / Apache 2.0 (codigo) | Hugging Face, TFLite |
| Magenta RealTime (version anterior) | no disponible | no disponible | Generacion musical con autorregresion por chunks | no disponible | Hugging Face |
| Lyria RealTime API | no disponible | no disponible | Generacion musical en tiempo real via API en la nube | Propietaria | API de Google |
| MusicGen (Meta) | 300M a 3.3B | no aplica (generacion offline) | Generacion musical a partir de texto | CC-BY-NC 4.0 (pesos) | Hugging Face |

La comparativa se limita a lo documentado; no hay cifras de rendimiento publicadas para confrontar directamente.

## Limitaciones y advertencias

- Riesgo de generar material que infrinja derechos de autor: la propia model card pide no producir contenido que vulnere derechos de terceros.
- Google no reclama derechos sobre las salidas, pero el usuario es el unico responsable de su uso posterior.
- No se documentan sesgos especificos ni evaluaciones de sesgo en la informacion disponible.
- La generacion musical autorregresiva puede producir artefactos o incoherencias en pasajes largos; no se aportan metricas de fidelidad.
- El control por texto se limita a descripciones de estilo musical; no es un modelo de lenguaje general ni soporta conversacion.
- La ventana de atencion por capa es corta (1 s en `base`, ~1.6 s en `small`), aunque el campo receptivo efectivo alcanza 20 s.
- No se especifican idiomas soportados para las entradas de texto.
- El uso comercial esta permitido por CC-BY-4.0 y Apache 2.0, pero con obligacion de atribucion y sin garantias.
- El despliegue esta atado al runtime TFLite y a la libreria `magenta-realtime-2`; no hay soporte documentado para otros motores de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/google/magenta-realtime-2
- Guia de inicio: https://magenta.withgoogle.com/mrt2
- Blog: https://magenta.withgoogle.com/magenta-realtime-2
- Repositorio: https://github.com/magenta/magenta-realtime
- Paper del modelo de musica en vivo: https://arxiv.org/abs/2508.04651
- Paper de SpectroStream: https://arxiv.org/abs/2508.05207
- Paper de MusicCoCa (Yu+ 22): https://arxiv.org/abs/2205.01917
- Paper de MusicCoCa (Huang+ 22): https://arxiv.org/abs/2208.12415
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/legalcode
- Modelo anterior: https://huggingface.co/google/magenta-realtime
- API Lyria RealTime: http://goo.gle/lyria-realtime
