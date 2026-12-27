# anton96vice/Nemotron-3.5-ASR-Streaming-0.6B-Blazer-GGUF

## Resumen

Nemotron 3.5 ASR Streaming 0.6B Blazer GGUF es una conversión cuantizada con precisión mixta del modelo de reconocimiento automático del habla (ASR) en streaming Nemotron 3.5 ASR Streaming 0.6B de NVIDIA, publicada por el usuario anton96vice bajo el framework transcribe.cpp. El objetivo es reducir el uso de memoria en Apple Silicon para transcripción local: recompresión de las 96 matrices de proyección feed-forward del codificador de Q8_0 a Q4_0, manteniendo el resto de tensores byte a byte idénticos al original.

El modelo conserva la arquitectura de streaming del original (codificador de audio más decodificador RNN-T) y los 637.991.968 parámetros de pesos completos según los metadatos del Hub. El repositorio ocupa 0,5 GB y el archivo principal, Nemotron-3.5-ASR-Streaming-0.6B-Blazer-FFN-Q4_0.gguf, pesa 549,8 MB frente a los 751,1 MB del Q8_0 de referencia.

Su relevancia radica en una mejora medida de memoria: en un Apple M4 con 32 GB de memoria unificada, el pico de memoria del worker baja de 1.223 MiB a 1.036 MiB (187 MiB menos), a costa de un aumento del WER global del 11,36 % al 12,55 % en el conjunto de evaluación. El autor recomienda Q8 cuando la precisión es prioritaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio + decodificador RNN-T en streaming (arquitectura del modelo base NVIDIA Nemotron 3.5 ASR Streaming 0.6B) |
| Parametros totales | 637.991.968 (pesos completos, metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 en las 96 matrices de proyeccion feed-forward del codificador; resto de tensores (557) identicos a Q8_0; archivo Blazer FFN Q4_0 de 549,8 MB |
| Idiomas soportados | Ingles y ruso evaluados; deteccion automatica de idioma por defecto en Blazer (opcion `--language auto` para quitar la restriccion); otros idiomas sin evaluar |
| Licencia | openmdw-1.1 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (libreria transcribe.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Nemotron 3.5 ASR Streaming 0.6B de NVIDIA, un sistema ASR en streaming con codificador de audio y decodificador RNN-T. La intervencion de Blazer se limita a recomprimir a Q4_0 las 96 matrices de proyeccion feed-forward del codificador a partir de la conversion Q8_0 de handy-computer; los 557 tensores restantes (atencion, convolucion y pesos del decodificador) son byte a byte identicos al origen. No se aplico fine-tuning ni cambio de arquitectura.

No se dispone de informacion sobre datos de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) ni sobre innovaciones tecnicas del modelo base en la informacion proporcionada. El autor solo documenta la metodologia de cuantizacion y la evaluacion en Google FLEURS (30 clips de ingles y 30 de ruso, voz humana leida, deteccion automatica de idioma, un worker a la vez).

## Capacidades

- Reconocimiento automatico del habla en streaming con arquitectura RNN-T.
- Transcripcion de archivos de audio (por ejemplo, WAV) en local; la CLI de Blazer admite salida JSON.
- Deteccion automatica de idioma entre ingles y ruso por defecto.
- Divisor de codificador y decodificador propio de transcribe.cpp: no es un modelo de lenguaje y no puede cargarse con los loaders GGUF de LLM.
- Evaluado unicamente con habla leida en ingles y ruso; no hay informacion sobre tool calling, agentes, vision ni otras capacidades.

## Casos de uso

- Transcripcion local en Mac: uso directo con `./blazer transcribe --device metal` sobre archivos WAV, aprovechando la reduccion de pico de memoria (1.036 MiB en M4 de 32 GB) para procesar audio en equipos Apple Silicon.
- Aplicaciones limitadas por memoria unificada: escenarios en los que Q8_0 no cabe con holgura y la perdida de precision (12,55 % frente a 11,36 % de WER global) es aceptable.
- Notas de voz en ingles y ruso: transcripcion de grabaciones personales o de reuniones con salida JSON para procesado posterior.
- Pipelines de subtitulado o actas en streaming: el modelo conserva la arquitectura de streaming del original, aunque las mediciones publicadas son sobre archivos completos.
- Investigacion sobre cuantizacion: el repositorio incluye codigo y mediciones en GitHub (blazer/research/asr/real) para reproducir el trade-off memoria/precision.
- Evaluacion comparativa de motores ASR en edge devices: permite medir huella de memoria y WER con FLEURS como banco reproducible.
- Prototipos de asistente bilingue ingles-ruso: la deteccion automatica de idioma permite un único modelo para las dos lenguas evaluadas.

## Benchmarks y rendimiento

Mediciones del autor en un Apple M4 con 32 GB de memoria unificada, con 30 clips de ingles y 30 de ruso de Google FLEURS (voz leida, deteccion automatica de idioma, sin modelo de correccion):

| Worker Blazer | Tamano de archivo | Pico de memoria | WER ingles | WER ruso | WER global |
|---|---:|---:|---:|---:|---:|
| Original Q8_0 | 751,1 MB | 1.223 MiB | 9,89 % | 12,91 % | 11,36 % |
| Blazer FFN Q4_0 | 549,8 MB | 1.036 MiB | 10,82 % | 14,38 % | 12,55 % |

El modelo reducido comete 15 errores de palabra adicionales sobre 1.259 palabras de referencia. No se publican datos de velocidad (el autor evita afirmaciones por actividad variable de la GPU) ni resultados en MMLU, HumanEval o similares, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- Pico de memoria del worker medido: 1.036 MiB para el archivo Blazer FFN Q4_0 (frente a 1.223 MiB del Q8_0) en un Apple M4 de 32 GB de memoria unificada.
- Recomendado para Apple Silicon con backend Metal; probado en Apple M4.
- La huella de memoria (~1 GiB) es compatible con equipos de 16 GB o menos; no se especifican requisitos minimos oficiales.
- Despliegue: CLI de Blazer (`setup-asr`, `transcribe --device metal --json`) en macOS; no aplica vLLM, Ollama, llama.cpp o TGI, ya que requiere el motor transcribe.cpp.
- Latencia y throughput: no disponibles (el autor no publica mediciones de velocidad).
- No se han publicado requisitos para GPU NVIDIA/AMD ni estimaciones de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| Nemotron 3.5 ASR Streaming 0.6B Blazer GGUF | 637,99 M | 549,8 MB (FFN Q4_0) | No disponible | openmdw-1.1 | Hub (repo anton96vice), transcribe.cpp |
| Nemotron 3.5 ASR Streaming 0.6B Q8_0 (handy-computer) | 637,99 M | 751,1 MB | No disponible | openmdw-1.1 | Hub (handy-computer) |
| NVIDIA Nemotron 3.5 ASR Streaming 0.6B (original) | 637,99 M | No disponible | No disponible | openmdw-1.1 | Hugging Face (nvidia) |

Los tres modelos son variantes del mismo original; las diferencias se limitan al formato y la cuantizacion. No se dispone de otros ASR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se evaluo en habla leida en ingles y ruso; conversacion espontanea, entornos ruidosos y otros idiomas requieren pruebas adicionales.
- El WER empeora en ~1,2 puntos porcentuales respecto a Q8_0 (9,89 % -> 10,82 % en ingles; 12,91 % -> 14,38 % en ruso).
- No incluye modelo de correccion; nombres propios y numeros conviene verificarlos contra el audio.
- No es un modelo de lenguaje: los loaders GGUF de LLM no pueden ejecutar el codificador de audio y el decodificador RNN-T; requiere transcribe.cpp/Blazer.
- Las mediciones son sobre archivos completos, no sobre streaming en tiempo real.
- Sin datos publicados de velocidad, latencia ni throughput; la actividad de fondo de la GPU afecto a las mediciones.
- Licencia openmdw-1.1: revisar sus terminos y las obligaciones de aviso de modificacion (LICENSE y NOTICE del repositorio) antes de uso comercial.
- El autor desaconseja esta cuantizacion cuando la precision es prioritaria y recomienda Q8_0.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/anton96vice/Nemotron-3.5-ASR-Streaming-0.6B-Blazer-GGUF
- Descarga del GGUF: https://huggingface.co/anton96vice/Nemotron-3.5-ASR-Streaming-0.6B-Blazer-GGUF/resolve/main/Nemotron-3.5-ASR-Streaming-0.6B-Blazer-FFN-Q4_0.gguf
- Repositorio Blazer: https://github.com/antonvice/blazer
- Mediciones y codigo: https://github.com/antonvice/blazer/tree/main/research/asr/real
- Instrucciones de compilacion en Mac: https://github.com/antonvice/blazer#build-and-reproduce-on-the-mac
- Modelo original NVIDIA: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Conversion Q8_0 de handy-computer: https://huggingface.co/handy-computer/nemotron-3.5-asr-streaming-0.6b-gguf/tree/6d44e540bc31b0de1dbe174a3cea87f53a7f22fb
- Dataset Google FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
