# BuilderHelm/Cadence-Masubi-V2-Multilingual-CoreML

## Resumen

Cadence Masubi V2 Multilingual Core ML es un modelo de reconocimiento automático del habla (ASR) para dictado sin conexión en Apple Silicon, desarrollado por BuilderHelm. Continúa el entrenamiento desde Parakeet Ultra de Moondream, que a su vez es un ajuste fino de Parakeet TDT 0.6B v3 de NVIDIA, y conserva las 25 lenguas europeas originales y el tokenizador de 8.192 piezas. Es relevante porque ofrece una implementación lista para producción en formato Core ML con cuantización INT8 que reduce el tamaño de descarga casi a la mitad sin pérdida de precisión.

El modelo se distribuye en dos builds (INT8 por defecto y FP16 de referencia) que comparten el mismo checkpoint ajustado, el frontend de audio FP32 y el vocabulario. La arquitectura subyacente es Parakeet TDT (Token-and-Duration Transducer) con encoder FastConformer dividido en dos etapas secuenciales, predictor y joint en FP16. El entrenamiento se realizó sobre 104,3 horas de audio en 25 idiomas con verificación de fugas y normalización de vocabulario.

La propuesta de valor está en el despliegue: ambos builds corren a través de BuilderHelmAudio sobre el Neural Engine de Apple (CPU_AND_NE), con velocidades medidas de 180,2× y 171,0× tiempo real en un Apple M5. El modelo está pensado para integrarse en aplicaciones de dictado y transcripción local, no para servidores GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Token-and-Duration Transducer) con encoder FastConformer en dos etapas |
| Parametros totales | 0,6 mil millones (heredados de Parakeet TDT 0.6B v3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | funciones de 15 y 30 segundos en el encoder; sin ventana de contexto textual |
| Tipos de cuantizacion | INT8 simetrico por canal en el encoder (predictor y joint en FP16); build FP16 sin cuantizar |
| Idiomas soportados | 25: búlgaro, checo, danés, alemán, griego, inglés, español, estonio, finés, francés, croata, húngaro, italiano, lituano, letón, maltés, neerlandés, polaco, portugués, rumano, ruso, eslovaco, esloveno, sueco y ucraniano |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML (.mlpackage): Preprocessor, Encoder, EncoderTail, Predictor y Joint |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Parakeet TDT, un transductor token-and-duration que combina predicción de tokens con predicción de duración, sobre un encoder FastConformer. En el empaquetado Core ML el encoder se divide en dos etapas secuenciales (Encoder y EncoderTail) con funciones de 15 y 30 segundos, y se acompaña de un frontend de audio FP32 que calcula características log-mel con normalización de ventana. El predictor y la red joint se mantienen en FP16 en ambos builds.

El checkpoint publicado se entrenó en una NVIDIA L4 con la función de pérdida TDT de NeMo sobre 104,3 horas de audio en 25 idiomas, con verificación de fugas y normalización de vocabulario. El conjunto de evaluación es google/fleurs. La innovación práctica está en la cuantización: INT8 simétrico por canal solo en el encoder, que reduce la descarga un 48,1% (658 MB frente a 1,27 GB) sin pérdida de precisión medible (12,73% frente a 12,74% de WER macro en 25 idiomas).

## Capacidades

- Reconocimiento automático del habla multilingüe en 25 lenguas europeas con un único modelo.
- Transcripción de audio con marcas de tiempo a nivel de token gracias al mecanismo TDT.
- Ejecución completamente offline sobre Apple Silicon mediante el Neural Engine.
- Dos modos de precisión intercambiables (INT8 por defecto y FP16 de referencia) con el mismo vocabulario y frontend.
- Integración nativa con Swift a través de BuilderHelmAudio (`SpeechRecognizer`).
- Soporte de audio de hasta 30 segundos por función del encoder.
- No dispone de tool calling, capacidades de agente, visión ni audio generativo: es exclusivamente ASR.

## Casos de uso

- Dictado por voz en aplicaciones macOS: el modelo transcribe en local sin enviar audio a la nube, con latencia inferior al tiempo real (180× RT en M5) y un tamaño de 658 MB que cabe en el bundle de una app.
- Subtitulado y transcripción de reuniones: las funciones de 15 y 30 segundos del encoder permiten procesar segmentos de audio de forma secuencial y generar transcripciones con marcas temporales.
- Asistentes de voz integrados en el sistema: la ejecución sobre el Neural Engine libera la CPU y permite mantener el reconocimiento activo en segundo plano con bajo consumo.
- Herramientas de accesibilidad: transcripción en tiempo real para personas con dificultades auditivas o motoras, sin dependencia de conectividad.
- Procesamiento por lotes de archivos de audio multilingües: al cubrir 25 idiomas con un solo modelo, se evita mantener un pipeline distinto por lengua.
- Aplicaciones de notas de voz y periodismo: transcripción de entrevistas y grabaciones de campo en dispositivos Apple sin conexión, con verificación de integridad mediante SHA-256 de los pesos descargados.

## Benchmarks y rendimiento

| Metrica | INT8 | FP16 |
|---|---:|---:|
| WER macro FLEURS (25 idiomas) | 12,73% | 12,74% |
| Velocidad en Apple M5 | 180,2× RT | 171,0× RT |
| Tamano de descarga | 658 MB | 1,27 GB |
| Mejora frente a Cadence Masubi v1 FP16 | −1,51 pp WER macro; −2,99 pp en los 10 idiomas mas dificiles | no disponible |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de los datos de FLEURS y velocidad recogidos en la model card.

## Requisitos de hardware

- Ejecución exclusiva en Apple Silicon (probado en Apple M5); no hay soporte para GPU NVIDIA ni CPU x86 en este empaquetado.
- Memoria: el build INT8 ocupa 658 MB en disco; el FP16, 1,27 GB. La carga en memoria es proporcional al tamaño del build más el estado del runtime.
- No requiere GPU dedicada: utiliza el Neural Engine mediante `CPU_AND_NE`.
- Despliegue mediante BuilderHelmAudio (Swift); no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Throughput medido: 180,2× tiempo real (INT8) y 171,0× tiempo real (FP16) en M5.
- Core ML compila los `.mlpackage` localmente en el primer uso y reutiliza la caché en cargas posteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Cadence Masubi V2 (este) | 0,6 B | 25 | Core ML INT8/FP16 | CC BY 4.0 | WER macro 12,73%, 180× RT en M5 |
| Cadence Masubi v1 | 0,6 B | 25 | Core ML FP16 | CC BY 4.0 | Versión previa; V2 mejora −1,51 pp de WER macro |
| NVIDIA Parakeet TDT 0.6B v3 | 0,6 B | 25 | NeMo | no disponible en la informacion proporcionada | Modelo base original; sin empaquetado Core ML |
| Moondream Parakeet Ultra | 0,6 B | 25 | no disponible | no disponible en la informacion proporcionada | Ajuste fino intermedio del que parte V2 |

## Limitaciones y advertencias

- Solo funciona en Apple Silicon a través de BuilderHelmAudio; no hay pesos en safetensors ni GGUF para otros runtimes.
- Es un modelo exclusivamente ASR: no genera texto libre, no razona, no ejecuta código ni soporta tool calling.
- El WER macro del 12,73% implica errores de transcripción no triviales; en dominios con vocabulario especializado o acentos no cubiertos el rendimiento puede degradarse.
- La cobertura se limita a 25 lenguas europeas; no incluye otras familias lingüísticas.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero conviene revisar las condiciones heredadas de los modelos base (NVIDIA Parakeet y Moondream Parakeet Ultra) antes de distribuir productos derivados.
- El entrenamiento se realizó sobre 104,3 horas de audio, un volumen reducido que puede limitar la robustez ante ruido, solapamientos de hablantes o audio de baja calidad.
- La compilación de los `.mlpackage` en el primer arranque introduce una latencia inicial que debe gestionarse en la experiencia de usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuilderHelm/Cadence-Masubi-V2-Multilingual-CoreML
- Modelo base Parakeet Ultra (Moondream): https://huggingface.co/moondream/parakeet-ultra
- Modelo base Parakeet TDT 0.6B v3 (NVIDIA): https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Versión previa Cadence Masubi v1: https://huggingface.co/BuilderHelm/Cadence-Masubi-Multilingual-CoreML
- Modelo en inglés de la familia Cadence Sae: https://huggingface.co/BuilderHelm/Cadence-Sae-EN
- Repositorio BuilderHelmAudio: https://github.com/BuilderHelm/BuilderHelmAudio
- Perfil del autor en Hugging Face: https://huggingface.co/BuilderHelm
- ZenVoice (homepage): https://getzenvoice.com
- ZenVoice para Mac (descarga): https://getzenvoice.com/download
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
