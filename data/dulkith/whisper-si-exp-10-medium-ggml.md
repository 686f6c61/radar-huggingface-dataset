# dulkith/whisper-si-exp-10-medium-ggml

## Resumen
`dulkith/whisper-si-exp-10-medium-ggml` es la conversion al formato GGML del adaptador LoRA `SPEAK-ASR/whisper-si-exp-10-medium-all`, fusionado sobre el modelo base `openai/whisper-medium` de OpenAI. El resultado es un modelo de reconocimiento automatico del habla (ASR) especializado en singales (`si`), empaquetado en un unico fichero `ggml-si.bin` de unos 1463 MB en precision f16, listo para su uso con `whisper.cpp` mediante el comando `whisper-cli -m ggml-si.bin -f audio.wav -l si`.

La relevancia de esta publicacion es practica: el modelo base `whisper-medium` dispone de 769 millones de parametros y una arquitectura encoder-decoder transformer con atencion, y el ajuste fino sobre singales mediante LoRA permite adaptar un modelo entrenado mayoritariamente con datos multilingue a un idioma de bajos recursos. La conversion a GGML facilita la inferencia en CPU y en hardware modesto, algo relevante para un idioma cuyas herramientas ASR comerciales son escasas.

El repositorio es minimo: no incluye model card extensa ni datos de entrenamiento, evaluacion o hiperparametros del ajuste fino. Toda la informacion disponible se limita a los metadatos de Hugging Face y a las instrucciones de uso en `whisper.cpp`.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium) |
| Parametros totales | 769 M (modelo base `openai/whisper-medium`); no disponible el recuento exacto tras el merge del LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos (son mel de 80 canales, equivalente a 1500 posiciones en el encoder); no disponible el contexto de texto |
| Tipos de cuantizacion | f16 en el fichero publicado; `whisper.cpp` permite conversiones adicionales a q4_0, q4_1, q5_0, q5_1 y q8_0 |
| Idiomas soportados | Singales (`si`) como idioma objetivo del ajuste fino; el modelo base soporta multilingue segun la especificacion de Whisper |
| Licencia | Apache 2.0 |
| Formato de pesos | GGML (`ggml-si.bin`, f16) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de `openai/whisper-medium`: un encoder que procesa el espectrograma mel del audio (ventanas de 30 segundos, 80 canales, 1500 posiciones) y un decoder autoregresivo que genera tokens BPE de texto. El entrenamiento original de Whisper se hizo sobre 680.000 horas de audio etiquetado multilingue y tareas de transcripcion, pero los detalles concretos del ajuste fino aqui publicado no estan disponibles en la informacion proporcionada.

Lo que si se conoce es el procedimiento de este artefacto: se parte de un adaptador LoRA (`SPEAK-ASR/whisper-si-exp-10-medium-all`), se fusiona en el checkpoint base `openai/whisper-medium` y se convierte el resultado a GGML en precision f16. El nombre del adaptador (`exp-10`) sugiere una decima iteracion experimental, pero no se documentan datos de entrenamiento, numero de tokens, composicion del dataset, uso de RLHF/DPO ni hiperparametros de LoRA (rank, alpha, learning rate). Tampoco se describe ningun uso de decodificacion especulativa ni de atencion lineal, ya que Whisper usa atencion estandar.

## Capacidades
- Reconocimiento automatico del habla (ASR) en singales, con salida de transcripcion en texto.
- Transcripcion de audio de hasta 30 segundos por segmento, con procesamiento en bloques para grabaciones mas largas.
- Soporte de idioma forzado mediante el flag `-l si` en `whisper-cli`.
- El modelo base Whisper soporta deteccion de idioma y transcripcion multilingue; el ajuste fino de este artefacto puede haber degradado esa capacidad fuera del singales, pero no esta documentado.
- No se documentan capacidades de traduccion, tool calling, function calling, agentes, vision, audio generativo ni modo de razonamiento (etiquetas think).

## Casos de uso
- Subtitulado de contenido audiovisual en singales: usar `whisper-cli` sobre pistas de audio extraidas con `ffmpeg` y combinar los segmentos con marcas de tiempo en un pipeline de generacion de subtitulos SRT/VTT.
- Digitalizacion de archivos orales de investigacion en singales: los investigadores pueden transcribir entrevistas o grabaciones de campo en CPU, sin depender de APIs comerciales con poca cobertura del idioma.
- Integracion en aplicaciones moviles o de escritorio mediante `whisper.cpp`: el fichero unico `ggml-si.bin` se puede cuantizar a q5_0 o q8_0 para reducir el peso a 200-500 MB y ejecutar en dispositivos con poca memoria.
- Asistencia a la transcripcion en centros sanitarios o administrativos que atienden a hablantes en singales, siempre que se revise el resultado por la tasa de error no publicada.
- Generacion de conjuntos de datos etiquetados para otros modelos: transcribir corpus en singales de forma automatizada y filtrar manualmente los mejores segmentos para reentrenar modelos posteriores.
- Inferencia en entornos sin GPU: al estar en formato GGML, el modelo corre en procesadores x86/ARM y Raspberry Pi, lo que permite montar un servicio de transcripcion offline en un servidor sin acelerador.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: el fichero f16 ocupa unos 1463 MB, por lo que se necesita del orden de 2-3 GB de RAM/VRAM en f16; cuantizado a q5_0 o q8_0 el consumo baja a unos 0,5-1 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM puede ejecutar el modelo en f16; se ha documentado el uso en GPUs NVIDIA via CUDA, Apple Silicon via Metal y AMD via ROCm en `whisper.cpp`. Una A100 o H100 no esta justificada para este tamano; una RTX 3060/4060 o RTX 4090 ofrece margen sobrado.
- Cabe en GPU consumer y en iGPU/CPU: si, sin problema, al ser un modelo de 769M en f16.
- Opciones de despliegue: `whisper.cpp` (referenciado explicitamente con `whisper-cli -m ggml-si.bin -f audio.wav -l si`), bindings de `whisper.cpp` para Python, Node.js, Android, iOS, Unity y aplicaciones web; tambien puede reconvertirse a otro formato si se dispone de las herramientas correspondientes.
- Latencia y throughput estimados: no disponibles; dependen en gran medida del hardware y de la duracion del audio.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| `dulkith/whisper-si-exp-10-medium-ggml` | 769 M (base) | 30 s por segmento | Singales (objetivo) | Apache 2.0 | GGML |
| `openai/whisper-medium` (base) | 769 M | 30 s por segmento | Multilingue | Apache 2.0 | PyTorch safetensors, GGUFs comunitarios |
| `openai/whisper-large-v3` | 1550 M | 30 s por segmento | Multilingue | Apache 2.0 | PyTorch safetensors, GGUFs comunitarios |
| `SPEAK-ASR/whisper-si-exp-10-medium-all` | 769 M (base) | 30 s por segmento | Singales (objetivo) | No disponible en esta ficha | No disponible (LoRA adapter original) |

En terminos de rendimiento real no se dispone de datos del modelo evaluado ni de los comparados en la informacion proporcionada; la comparativa se limita a parametros, formato, licencia e idioma.

## Limitaciones y advertencias
- No hay resultados de benchmarks publicados, ni tasa de error (WER/CER) en conjuntos como Common Voice o FLEURS, por lo que no se puede validar la fidelidad del ajuste fino frente al Whisper medium original.
- El repo tiene 0 descargas y 0 likes en la fecha de consulta, lo que indica un modelo recien publicado y sin validacion por la comunidad.
- La model card es minima y no documenta datos de entrenamiento, por lo que no se puede evaluar el sesgo de dominio, hablantes, acentos o genero cubiertos.
- Al ser un ajuste fino sobre un idioma concreto, puede haber perdido capacidad multilingue del Whisper base y no se recomienda usarlo como traductor ni en tareas fuera del singales.
- Riesgo de alucinacion tipico de Whisper: en audio con ruido, silencios largos o musica puede inventar frases; se recomienda control de segmentos y deteccion de silencio en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el adaptador LoRA original `SPEAK-ASR/whisper-si-exp-10-medium-all` no tiene fecha de subida ni documentacion visible en esta ficha; se recomienda verificar su licencia y atribuciones antes de integrarlo en un producto.
- El nombre `exp-10` sugiere un experimento, no un modelo de produccion estable.

## Enlaces
- https://huggingface.co/dulkith/whisper-si-exp-10-medium-ggml
- https://huggingface.co/SPEAK-ASR/whisper-si-exp-10-medium-all
- https://huggingface.co/openai/whisper-medium
- https://github.com/ggml-org/whisper.cpp
