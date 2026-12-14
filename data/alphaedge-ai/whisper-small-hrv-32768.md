# alphaedge-ai/whisper-small-hrv-32768

## Resumen

`whisper-small-hrv-32768` es una variante recortada (trimmed) de `openai/whisper-small`, publicada por el usuario `alphaedge-ai`, especializada en croata (`hr`) mediante reduccion de vocabulario. El modelo conserva la arquitectura encoder-decoder de Whisper (transformer) para reconocimiento automatico del habla, pero reduce el vocabulario de 51.865 a 32.768 tokens, lo que se traduce en un 36,82 % menos de entradas en la capa de embeddings y en un 6,07 % menos de parametros totales (227.068.416 frente a 241.734.912).

La reduccion se realizo con la tecnica de trimming descrita por Hugging Face, minando los tokens menos relevantes para el croata a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. El resultado es un checkpoint mas ligero (repo de 0,5 GB) pensado para despliegues de transcripcion en croata con menor huella de memoria, manteniendo un rendimiento esperado similar al original en ese idioma.

Es relevante ahora porque muestra una via practica de especializacion linguistica de modelos ASR ya entrenados: en lugar de reentrenar, se poda el vocabulario para adaptar el modelo a un idioma concreto y reducir costes de inferencia y almacenamiento, con licencia Apache 2.0 y compatibilidad con la libreria `transformers` y endpoints de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 227.068.416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | croata (`hr`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-small`: un encoder-decoder transformer disenado para reconocimiento automatico del habla, con entrada de audio remuestreada a 16 kHz y salida de tokens de texto. No se ha reentrenado el modelo; la unica modificacion es el recorte del vocabulario de 51.865 a 32.768 tokens, aplicado tras minar 200.000 textos en croata del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens poco relevantes en ese idioma.

La innovacion tecnica es precisamente el metodo de trimming: se eliminan del vocabulario los tokens no utilizados habitualmente en croata y se ajustan las dimensiones de las matrices de embeddings y de la cabeza de salida. Esto reduce el tamano del checkpoint en un 6,07 % y el vocabulario en un 36,82 %, con un impacto minimo esperado en la calidad de transcripcion en croata. No hay datos sobre datos de entrenamiento adicionales, RLHF/DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Reconocimiento automatico del habla (ASR) en croata, con tarea de transcripcion (`transcribe`) y, por herencia de Whisper, potencialmente traduccion (`translate`), aunque no se documenta explicitamente.
- Entrada de audio a 16 kHz mediante el `feature_extractor` de Whisper.
- Generacion de texto a partir de audio con el pipeline `automatic-speech-recognition` de `transformers`.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en los tags).
- Capacidad multilingue limitada: el recorte de vocabulario degrada el rendimiento en idiomas distintos del croata.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones y llamadas en croata: el modelo puede procesar audio de 16 kHz y generar transcripciones en un despliegue ligero, adecuado para entornos con recursos limitados gracias a su menor huella de memoria frente a `whisper-small`.
- Subtitulado de contenido audiovisual en croata: integrable en pipelines de postproduccion para generar subtitulos automaticos con un checkpoint de 0,5 GB.
- Atencion al cliente en croata: transcripcion de grabaciones de llamadas para analitica o generacion de actas, con despliegue en servidores modestos.
- Investigacion en ASR de bajo recurso: punto de partida para experimentos de especializacion linguistica mediante trimming de vocabulario.
- Aplicaciones de accesibilidad: dictado y transcripcion en tiempo casi real en dispositivos con GPU consumer, dado el reducido tamano del modelo.
- Procesamiento por lotes de archivos de audio en croata: el checkpoint cabe en memoria en GPUs de gama media y permite procesar volumenes grandes de audio con coste reducido.
- Evaluacion comparativa de tecnicas de poda de vocabulario: util como referencia para medir el impacto del trimming en calidad ASR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 227 millones de parametros en precision completa (fp32) rondaria 0,9 GB de pesos, y en fp16 aproximadamente 0,45 GB, mas overhead de activaciones.
- GPU recomendadas: no disponible; por tamano, cabe en GPUs consumer como RTX 3060, RTX 4060 o superiores, y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, por el tamano del checkpoint (0,5 GB en el repo).
- Opciones de despliegue: pipeline `automatic-speech-recognition` de `transformers`; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI (Whisper no es un modelo de texto generativo estandar).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-small-hrv-32768` | 227.068.416 | 32.768 | croata | apache-2.0 | Hugging Face |
| `openai/whisper-small` | 241.734.912 | 51.865 | multilingue | apache-2.0 | Hugging Face |
| `openai/whisper-base` | no disponible en la informacion | no disponible | multilingue | apache-2.0 | Hugging Face |
| `openai/whisper-medium` | no disponible en la informacion | no disponible | multilingue | apache-2.0 | Hugging Face |

La ventaja del modelo recortado es un checkpoint un 6,07 % mas pequeno y un vocabulario un 36,82 % menor, a cambio de perder cobertura multilingue. Frente a `whisper-base` o `whisper-medium`, la comparacion depende del equilibrio entre tamano y calidad, no documentado en la informacion disponible.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco usados en croata, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- No se han publicado benchmarks que confirmen que el rendimiento en croata sea equivalente al de `whisper-small` original; la model card solo lo "espera".
- Riesgo de alucinacion propio de los modelos Whisper en audio con ruido o silencios largos.
- La ventana de audio de Whisper es de 30 segundos; audios mas largos requieren segmentacion.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo base `openai/whisper-small`.
- El modelo tiene muy poca traccion (25 descargas, 0 likes) y fue creado en 2026; no hay validacion comunitaria ni soporte documentado.
- No se documentan cuantizaciones ni formatos alternativos a safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-hrv-32768
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
