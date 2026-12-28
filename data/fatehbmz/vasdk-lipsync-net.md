# fatehbmz/vasdk-lipsync-net

## Resumen

LipSyncNet es una red neuronal convolucional muy pequena (64 000 pesos, archivo ONNX de 306 KB) desarrollada por fatehbmz para generar pesos de visemas a partir de audio de voz. Su funcion es animar la boca de un avatar o talking-head: recibe muestras de audio mono a 16 kHz y devuelve, cada 20 ms, los pesos de los 15 visemas Oculus/Meta (`sil PP FF TH DD kk CH SS nn RR aa E I O U`) que suman 1.

El modelo se creo para VASDK, un framework en C++ para asistentes de voz, donde sincroniza la boca del asistente con su voz sintetizada. Al operar sobre sonido y no sobre texto, funciona con cualquier voz y cualquier alfabeto, y al incluir el espectrograma mel dentro del propio modelo no requiere calculo de caracteristicas externo. Segun el autor, es unas 120 veces mas rapido que la voz en un solo hilo de CPU Apple M-series, con 80 ms de look-ahead y comportamiento identico independientemente del tamano de los fragmentos de audio.

Es relevante porque ofrece una solucion ligera y autocontenida de lip-sync basada solo en audio (sin transcripcion ni fonemas), entrenada con datos de FLEURS y voz sintetica de Kokoro en ingles, mandarin y japones, publicada bajo Apache 2.0 y con un conjunto de evaluacion publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional sobre el tiempo (CNN temporal) con espectrograma mel integrado |
| Parametros totales | 64 000 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como contexto textual; ventana de audio de 11 872 muestras (0,742 s) con paso de 320 muestras (20 ms) y 1 280 muestras (80 ms) de look-ahead |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX float32) |
| Idiomas soportados | Ingles, mandarin y japones (entrenado y evaluado en esos tres) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`lipsync_net.onnx`, 306 KB) |
| Entrada | `audio` `[1, 11872 + 320 x (n - 1)]`, float32, mono, 16 kHz, en [-1, 1] |
| Salida | `weights` `[1, n, 15]`, float32, pesos de 15 visemas por cada 20 ms |
| Orden de visemas | `sil PP FF TH DD kk CH SS nn RR aa E I O U` |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

LipSyncNet es una red convolucional pequena sobre el eje temporal. Incluye como parte del propio modelo el calculo del espectrograma mel a partir de las muestras de audio de 16 kHz, de modo que la entrada es audio crudo y no se necesitan caracteristicas externas. La salida son 15 pesos por paso de 20 ms, normalizados para sumar 1, que corresponden a los 15 visemas Oculus/Meta. El modelo usa una ventana de 11 872 muestras con un paso de 320 muestras y 1 280 muestras de look-ahead (80 ms), lo que permite procesar en streaming manteniendo un contexto fijo entre llamadas.

El entrenamiento se realizo con 14,4 horas de grabaciones y 3,9 horas de voz sintetica. Los datos de grabacion proceden del split de entrenamiento de FLEURS (English: 1 808 clips, 4,9 h; Mandarin: 1 923 clips, 5,4 h; Japanese: 1 351 clips, 4,1 h) y la voz sintetica de Kokoro-82M (English: 570 clips, 1,3 h, 23 voces; Mandarin: 590 clips, 1,3 h, 6 voces; Japanese: 440 clips, 1,3 h, 4 voces). Las etiquetas temporales de las grabaciones se obtuvieron con el Montreal Forced Aligner; para la voz sintetica se usaron las duraciones de sonido propias de Kokoro. Una unica tabla mapea los sonidos de los tres idiomas a los 15 visemas, y se excluyo el 10 % de las grabaciones con menor confianza del alineador. No se menciona uso de RLHF o DPO; el entrenamiento y los scripts estan publicados en el repositorio de VASDK.

## Capacidades

- Generacion de pesos de visemas (15 formas de boca) a partir de audio de voz, cada 20 ms.
- Sincronizacion labial (lip-sync) para avatares y talking-heads animados por audio.
- Funciona sin texto: no requiere transcripcion ni fonemas, por lo que es independiente de la voz y del alfabeto.
- Streaming con 80 ms de look-ahead y salida estable independientemente del tamano de los fragmentos de audio.
- Modelo autocontenido: el espectrograma mel esta integrado; la entrada son muestras de 16 kHz en float32.
- Soporte multilingue limitado a ingles, mandarin y japones (entrenado y evaluado en esos idiomas).
- Integracion con VASDK como proveedor `lipsync-net`, con eventos `lip_sync` temporizados con la reproduccion en C++, C, Python, Kotlin y navegador.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni capacidades de agente.

## Casos de uso

- Avatares de asistente de voz en tiempo real: integrar `lipsync_net.onnx` en el pipeline de un asistente para convertir la voz sintetizada en formas de boca sincronizadas, aprovechando su bajo coste computacional (64 000 pesos) y su ejecucion a unas 120 veces la velocidad de la voz en una CPU M-series.
- Talking-heads en navegador: emitir eventos `lip_sync` temporizados con la reproduccion para animar un personaje web, como en la demo de VASDK, gracias a la ventana de 80 ms de look-ahead y a la salida estable con cualquier tamano de bloque de audio.
- Personajes virtuales en videojuegos o aplicaciones interactivas: usar los 15 visemas para controlar blendshapes faciales de un rig con un coste de inferencia minimo y sin depender de transcripcion.
- DoBlaje o locucion automatizada multiidioma (ingles, mandarin, japones): alimentar voces TTS en esos idiomas y obtener movimientos de boca consistentes con el audio, sin conocer la voz de antemano.
- Tuberias en C++/embebido con limitaciones de memoria: desplegar el archivo ONNX de 306 KB en dispositivos con recursos reducidos mediante ONNX Runtime, al no necesitar calculo externo de caracteristicas.
- Evaluacion o investigacion en sincronizacion labial: usar el conjunto de 60 clips etiquetados (CC BY 4.0) y la guia de evaluacion para reproducir las metricas F1 y de cierres de labios en nuevos modelos o voces.
- Telefonia o asistencia vocal sobre audio a 8 kHz: aunque con perdida de distincion entre s, f y th, puede servir para animacion aproximada en llamadas de baja calidad.

## Benchmarks y rendimiento

El autor publica resultados en 20 grabaciones de test de FLEURS por idioma y en voces sinteticas no vistas en entrenamiento. F1 es la media sobre los 15 visemas; "cierres mostrados" mide cuantos cierres de labios (p, b, m) y sonidos labio-dientes (f, v) muestra realmente la boca, y "cierres correctos" la proporcion de esos cierres que son correctos.

| Voz | F1 | Cierres mostrados | Cierres mostrados que son correctos |
|---|---|---|---|
| Ingles, grabado | 50 % | 79 % | 49 % |
| Mandarin, grabado | 60 % | 88 % | 41 % |
| Japones, grabado | 52 % | 63 % | 30 % |
| Ingles, Kokoro | 68 % | 96 % | 83 % |
| Mandarin, Kokoro | 69 % | 94 % | 84 % |
| Japones, Kokoro | 80 % | 98 % | 83 % |
| Ingles, Pocket TTS | 50 % | 79 % | 62 % |
| Ingles, NeuTTS Mini | 58 % | 81 % | 80 % |

Las etiquetas de referencia provienen de un alineador automatico con una precision de aproximadamente 20 ms, por lo que el 100 % no es alcanzable. No se comparan resultados con otros modelos de lip-sync en la informacion disponible. Como dato de rendimiento adicional, el autor indica aproximadamente 120 veces mas rapido que la voz en un hilo de CPU Apple M-series.

## Requisitos de hardware

- VRAM estimada: minima; el archivo ONNX pesa 306 KB y tiene 64 000 pesos en float32, por lo que cabe en cualquier GPU consumer y en CPU sin problema.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (incluso integrada) es suficiente.
- Cabe en consumer GPU: si, en todas las GPU actuales y en CPUs de escritorio y moviles.
- Opciones de despliegue: ONNX Runtime (libreria `onnxruntime` de Python, C++, C, Kotlin y navegador), integracion como proveedor en VASDK (`providers { lip_sync { id: "lipsync-net" fallback: ["headaudio"] } }`). No se indica soporte nativo para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 80 ms de look-ahead; el autor indica unas 120 veces la velocidad de la voz en un hilo de CPU Apple M-series. No se publican cifras de latencia absoluta ni throughput en otras plataformas.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de lip-sync en la informacion proporcionada para una comparativa cuantitativa. Se incluyen como referencia los modelos de voz sintetica mencionados en la model card, que no son comparables en tarea pero si en el ecosistema de uso:

| Modelo | Tipo | Parametros | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LipSyncNet | Generador de visemas desde audio | 64 000 | en, zh, ja | Apache 2.0 | ONNX en Hugging Face; integrado en VASDK |
| Kokoro-82M | TTS (fuente de voz sintetica del entrenamiento) | 82 M | no disponible | Apache 2.0 | Hugging Face |
| Phonon 31M English | TTS usado en la demo | 31 M | en | Apache 2.0 | Hugging Face |
| Pocket TTS | TTS (evaluado como voz de prueba) | no disponible | en | no disponible | no disponible |
| NeuTTS Mini | TTS (evaluado como voz de prueba) | no disponible | en | no disponible | no disponible |

Datos de benchmarks comparativos con otros modelos de lip-sync: no disponibles.

## Limitaciones y advertencias

- Cuando una voz se detiene bruscamente, el modelo puede prolongar el ultimo sonido hasta 0,4 s; es recomendable cerrar la boca manualmente en silencios, como hace VASDK.
- Cierra los labios con demasiada frecuencia en grabaciones, especialmente en audio con ruido.
- No puede inferir fenomenos no audibles, como el cierre de labios en silencio antes de una "p".
- Solo se entreno y evaluo en ingles, mandarin y japones; otros idiomas funcionaran en la medida en que compartan esos sonidos.
- No se incluyeron en entrenamiento canto, susurros ni voces infantiles. En audio a 8 kHz, s, f y th suenan igual.
- FLEURS no identifica al hablante, por lo que algunos hablantes grabados pueden estar tanto en entrenamiento como en test.
- Las etiquetas de referencia tienen una precision de unos 20 ms, por lo que las metricas F1 tienen un techo practico por debajo del 100 %.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los datos de entrenamiento (FLEURS CC BY 4.0, Kokoro-82M Apache 2.0) si se redistribuye el modelo derivado.
- El repositorio tiene 0 descargas y 0 likes, y no se ha publicado pipeline en la ficha de Hugging Face; el modelo es muy reciente (creado el 2026-12-25) y carece de adopcion contrastada en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fatehbmz/vasdk-lipsync-net
- Demo en video: https://huggingface.co/fatehbmz/vasdk-lipsync-net/resolve/main/demo.mp4
- Repositorio VASDK: https://github.com/fatehmtd/VASDK
- Documentacion del proveedor LipSyncNet: https://github.com/fatehmtd/VASDK/blob/master/docs/providers/lipsync-net.md
- Configuracion del motor (lip-sync): https://github.com/fatehmtd/VASDK/blob/master/docs/reference/engine-config.md#lip-sync
- Aplicacion demo: https://github.com/fatehmtd/VASDK/blob/master/docs/apps/pipeline.md
- Guia de evaluacion: https://github.com/fatehmtd/VASDK/blob/master/docs/evaluation.md#the-lip-sync-set
- Conjunto de evaluacion publico (CC BY 4.0): https://github.com/fatehmtd/VASDK/releases/tag/eval-lipsync-v1
- Guia y scripts de entrenamiento: https://github.com/fatehmtd/VASDK/tree/master/tools/lipsync-training
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Montreal Forced Aligner (modelos): https://huggingface.co/MontrealCorpusTools
- Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Phonon 31M English: https://huggingface.co/gradium/phonon-31m-en
