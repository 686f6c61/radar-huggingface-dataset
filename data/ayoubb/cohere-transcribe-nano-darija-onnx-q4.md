# ayoubb/cohere-transcribe-nano-darija-onnx-q4

## Resumen

Cohere Transcribe 2.0 Nano Darija es un ajuste fino del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano (450 millones de parámetros, licencia Apache 2.0), especializado en dariya marroquí tal como se habla realmente, es decir, con mezcla de francés en la misma frase. Lo desarrolla el usuario ayoubb y lo distribuye como build ONNX cuantizado a 4 bits, pensado para ejecutarse íntegramente dentro de una pestaña del navegador mediante ONNX Runtime Web, con aceleración WebGPU cuando está disponible y WebAssembly como alternativa.

El problema que resuelve es doble: por un lado, la baja cobertura de la dariya en los sistemas ASR comerciales; por otro, la necesidad de transcripción local sin enviar audio a servidores. El paquete completo pesa 294 MB (237 MB el codificador y 55 MB el decodificador), de modo que el audio nunca sale del dispositivo. El modelo conserva capacidad para francés, inglés y español, aunque con una ligera pérdida de precisión respecto al modelo base.

La relevancia actual radica en su enfoque de despliegue: un ASR multilingüe de 450M parámetros, cuantizado a 4 bits y ejecutable en el navegador, con latencia de aproximadamente 25 segundos para una grabación de 12,5 minutos en Chrome con WebGPU sobre Apple Silicon. Es un caso práctico de inferencia en el borde (edge) para contenido en lenguas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR (derivada de Cohere Transcribe 2.0 Nano), exportada a ONNX |
| Parametros totales | 450 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (pesos del encoder y del decoder) |
| Idiomas soportados | ary (dariya marroquí), ar, fr, en, es |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.onnx + encoder.onnx.data, decoder.onnx + decoder.onnx.data), más mel_filters.bin, browser_vocab.json y browser_meta.json |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del ASR Cohere Transcribe 2.0 Nano, de arquitectura encoder-decoder con 450M parámetros. El ajuste se realizó sobre aproximadamente 195 horas de radio marroquí (programas de tertulia, informativos y llamadas del público) en dariya con inserción de francés. Las etiquetas se generaron automáticamente con un modelo de voz de mayor tamaño, por lo que el modelo hereda los errores de esas transcripciones. El entrenamiento consistió en dos épocas sobre una única GPU A100.

Tras el ajuste, el modelo se exportó a ONNX y se cuantizó a 4 bits. El paquete incluye un banco de filtros mel de 128 bandas a 16 kHz para las características log-mel, el vocabulario del tokenizador y un manifiesto (browser_meta.json) con tamaños, hashes SHA-256, ajustes de características, prompts por idioma y guardas de decodificación. La decodificación aplica no_repeat_ngram_size = 8 y divide un segmento en dos cuando la salida sigue entrando en bucle, parámetros ambos registrados en el manifiesto. La inferencia se ejecuta con ONNX Runtime Web sobre WebGPU o WebAssembly.

## Capacidades

- Reconocimiento automático del habla en dariya marroquí escrita en alfabeto árabe, con mezcla de francés en alfabeto latino dentro de la misma frase.
- Transcripción también en árabe estándar, francés, inglés y español, con prompts específicos por idioma definidos en el manifiesto.
- Ejecución local en el navegador: el audio no abandona el dispositivo.
- Aceleración por WebGPU con retroceso automático a WebAssembly cuando no hay GPU disponible.
- Extracción de características log-mel integrada (128 bandas, 16 kHz).
- Guardas de decodificación contra repeticiones y bucles en segmentos largos.
- No incluye diarización: no identifica quién habla.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del propio ASR.

## Casos de uso

- Transcripción de radio y pódcasts marroquíes: el modelo está entrenado sobre programas completos de tertulia e informativos, por lo que maneja turnos largos y cambios de tema con las guardas de decodificación activadas.
- Subtitulado de contenido audiovisual en dariya: al ejecutarse en el navegador, un editor puede transcribir un vídeo sin subir el material a un servicio externo, algo útil por privacidad y derechos de emisión.
- Herramientas de accesibilidad para hablantes de dariya: transcripción en vivo de conversaciones o reuniones en una aplicación web, con el audio procesado en el propio dispositivo.
- Atención al cliente en centros de llamadas marroquíes: transcripción local de grabaciones con mezcla dariya-francés para revisión de calidad, sin coste de API y sin exportar datos personales.
- Investigación lingüística y creación de corpus: generación de transcripciones preliminares de grabaciones de campo en dariya que después se corrigen manualmente, dado que el modelo parte de etiquetas automáticas.
- Aplicaciones web offline o de bajo ancho de banda: al pesar 294 MB y funcionar con WebAssembly, puede desplegarse en entornos sin GPU y con conectividad limitada.
- Prototipado rápido de ASR multilingüe: sirve como base para comparar calidad entre dariya, francés, inglés y español en un mismo pipeline sin infraestructura de servidor.

## Benchmarks y rendimiento

Tasa de error de palabras (WER), menor es mejor. "Base" es el Cohere Transcribe 2.0 Nano original; "este" es este build de 4 bits.

| Prueba | Base | Este |
|---|---|---|
| Episodio de radio 1 (15,8 min) | 17,3 | 16,3 |
| Episodio de radio 2 (20,7 min) | 74,3 | 32,6 |
| Radio, programa de videojuegos (2,8 min) | 62,0 | 30,5 |
| Radio, narración (5,6 min) | 128,2 | 42,9 |
| Clips de test de Casablanca (dariya, 400 clips) | 63,6 | 56,3 |
| Clips de test MF (300 clips) | 46,3 | 38,3 |
| FLEURS francés (150 clips) | 5,0 | 7,5 |
| FLEURS inglés (150 clips) | 4,5 | 5,3 |
| FLEURS español (150 clips) | 3,3 | 3,8 |

En navegador (Chrome, WebGPU, Apple Silicon) una grabación de 12,5 minutos se transcribe en unos 25 segundos.

## Requisitos de hardware

- Tamaño de descarga: 294 MB en total (237 MB el codificador, 55 MB el decodificador, más filtros mel, vocabulario y manifiesto).
- Memoria: no se publica una cifra de VRAM o RAM necesaria; el modelo está pensado para ejecutarse en el navegador, no en GPU de servidor.
- GPU recomendadas: no aplica en el sentido habitual; el requisito es un navegador con WebGPU (por ejemplo, Chrome sobre Apple Silicon). Sin WebGPU, funciona por WebAssembly en CPU.
- Cabe en cualquier equipo de consumo moderno con navegador actualizado, dado el tamaño de 294 MB y la cuantización a 4 bits.
- Opciones de despliegue: ONNX Runtime Web (WebGPU o WebAssembly). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 25 segundos para 12,5 minutos de audio en Chrome con WebGPU sobre Apple Silicon; no se publican cifras para WebAssembly.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano Darija (este) | 450M | No disponible | ary, ar, fr, en, es | Apache 2.0 | ONNX 4 bits |
| CohereLabs/cohere-transcribe-2.0-nano | 450M | No disponible | No disponible | Apache 2.0 | Pesos originales |
| Whisper (variantes de tamano pequeño/mediano) | No disponible en la informacion proporcionada | No disponible | Multilingue | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |

No se dispone de datos comparativos de rendimiento con otros ASR en la información proporcionada; la única comparación documentada es contra el modelo base en la tabla de benchmarks.

## Limitaciones y advertencias

- Precisión limitada en audio difícil: en radio rápida y difícil aún falla aproximadamente una palabra de cada tres.
- El WER en clips de Casablanca (56,3) y MF (38,3) sigue siendo alto, por lo que la transcripción requiere revisión humana antes de usarse como fuente fiable.
- Los hablantes solapados, la música y las salas muy ruidosas empeoran el resultado.
- No realiza diarización: no indica quién habla en cada momento.
- Las etiquetas de entrenamiento son automáticas, generadas por un modelo mayor, por lo que el ajuste hereda sus errores.
- Ligera regresión en idiomas distintos de la dariya: el WER sube de 5,0 a 7,5 en francés, de 4,5 a 5,3 en inglés y de 3,3 a 3,8 en español respecto al modelo base.
- La cuantización a 4 bits puede introducir degradación adicional no medida de forma aislada en la información disponible.
- Licencia Apache 2.0, igual que el modelo base; los pesos derivan de Cohere y el ajuste y la conversión son de este repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayoubb/cohere-transcribe-nano-darija-onnx-q4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
