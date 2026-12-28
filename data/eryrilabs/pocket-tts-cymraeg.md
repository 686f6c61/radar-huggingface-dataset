# EryriLabs/pocket-tts-cymraeg

## Resumen

Pocket TTS Cymraeg es un modelo de síntesis de voz (text-to-speech) en galés desarrollado por EryriLabs, una comunidad que ha entrenado el modelo desde cero sobre 173 horas de habla galesa con licencia abierta. Se presenta como el primer TTS en galés capaz de clonar una voz personalizada a partir de unos pocos segundos de audio de referencia y de ejecutarse localmente en CPU, sin depender de GPU ni de servicios en la nube.

El modelo emplea la receta Pocket TTS de Kyutai y su códec Mimi congelado (20 M de parámetros), pero el núcleo generativo —un FlowLM de 24 capas y dimensión 1024 con 316 M de parámetros— está entrenado íntegramente por EryriLabs desde una inicialización gaussiana. En total suma 336.068.290 parámetros en float32, lo que ocupa 1,34 GB en `model.safetensors`. La salida es audio mono a 24 kHz.

Es relevante porque cubre un hueco poco atendido: TTS de calidad para una lengua de bajos recursos como el galés, con clonación de voz cero-shot y despliegue en hardware modesto. El modelo se distribuye con licencia CC-BY-4.0 y admite cuantización dinámica int8 para reducir el consumo de memoria en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FlowLM (transformer de 24 capas, d_model 1024) con códec Mimi congelado de Kyutai como representación de audio |
| Parametros totales | 336.068.290 (316.013.953 FlowLM + 20.054.337 Mimi congelado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | float32 nativo; int8 dinámico (FBGEMM) mediante `quantize=True` o `apply_dynamic_int8` |
| Idiomas soportados | Galés (cy) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (model.safetensors, float32); build GGUF disponible en el repo `EryriLabs/pocket-tts-GGUF`, carpeta `welsh/` |
| Tokenizador | SentencePiece BPE propio, 4.000 piezas, entrenado en texto galés |
| Frecuencia de muestreo | 24 kHz, mono |
| Librería | pocket-tts 3.0.2 |

## Arquitectura y entrenamiento

El modelo sigue el esquema de Pocket TTS: un FlowLM autorregresivo de 24 capas y d_model 1024 (316 M de parámetros) que genera latentes de audio, acoplado a un códec Mimi congelado de Kyutai (20 M de parámetros) que los decodifica a forma de onda a 24 kHz. El FlowLM se entrenó desde cero con inicialización gaussiana sobre 173 horas de habla galesa con licencia abierta; según la model card, no contiene pesos de idioma de Kyutai, solo su receta y el códec Mimi congelado (CC-BY-4.0). El tokenizador es propio: SentencePiece BPE con 4.000 piezas entrenado en texto galés.

La condicionamiento de voz se realiza codificando unos segundos de audio de referencia mediante `get_state_for_audio_prompt`, lo que permite clonación zero-shot. El modelo incluye generación en streaming (`generate_audio_stream`). La configuración por defecto fija temperatura a 0,3, y la model card advierte de que la API pública de inferencia no aplica classifier-free guidance, por lo que las métricas medidas a través de `generate_audio` no son directamente comparables con las cifras de las gates de evaluación (que usaron `cfg_coef=2.0` por la ruta de entrenamiento).

## Capacidades

- Síntesis de voz en galés a partir de texto, con salida mono a 24 kHz.
- Clonación de voz zero-shot a partir de unos segundos de audio de referencia PCM.
- Generación en streaming por chunks (`generate_audio_stream`), permitiendo reproducir antes de completar la frase.
- Ejecución local en CPU, con soporte de cuantización dinámica int8 para reducir el uso de memoria.
- Inferencia más rápida que tiempo real incluso en un solo hilo (RTF mediano de 0,71 en float32 a 1 hilo; 0,31 en int8 a 8 hilos).
- Compatible con despliegue mediante la librería `pocket-tts` y con `llama-tts` a través del build GGUF.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada general ni multilingüismo fuera del galés.

## Casos de uso

- Lectura de noticias y artículos en galés: el modelo puede convertir texto galés en audio con una voz propia obtenida desde una muestra corta, y su RTF inferior a 1 permite procesar lotes de artículos más rápido que tiempo real en CPU.
- Accesibilidad para usuarios galoparlantes: generación de audiolibros y contenido educativo con voces personalizadas para personas con discapacidad visual o dificultades de lectura.
- Asistentes de voz embebidos en dispositivos sin GPU: con int8 y 1,4 GB de RSS tras la carga, el modelo cabe en un portátil o mini-PC y puede servir a una interfaz de voz local sin conectividad.
- Doppelganger de voz para locuciones y marketing: clonación de la voz de un locutor a partir de un audio de referencia de unos segundos para generar avisos, jingles hablados o variantes de una locución sin regrabar.
- Doblaje y subtitulado automatizado de contenido en galés: integración en un pipeline de postproducción que recibe texto y produce audio sincronizable por chunks gracias al streaming.
- Prototipado de aplicaciones de aprendizaje de idiomas: generación de ejercicios auditivos en galés con distintas voces de referencia para practicar comprensión oral, con despliegue local sin costes de API.
- Sistemas de megafonía y señalética hablada en espacios públicos bilingües: anuncios en galés generados bajo demanda y almacenados en caché, aprovechando la velocidad de inferencia en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u equivalentes) en la información disponible. La model card sí documenta métricas propias de evaluación de voz:

| Variante | Hilos | RTF mediano | Rango | Primer audio | RSS tras carga |
|---|---:|---:|---|---:|---:|
| float32 | 1 | 0,71 | 0,70-0,73 | 0,23 s | 2.019 MB |
| float32 | 8 | 0,48 | 0,47-0,48 | 0,10 s | 2.020 MB |
| int8 | 1 | 0,40 | 0,39-0,41 | 0,10 s | 1.388 MB |
| int8 | 8 | 0,31 | 0,30-0,32 | 0,06 s | 1.462 MB |

Medido en Intel Core i9-13900K de 13ª generación, torch 2.13.0, motor de cuantización FBGEMM, seis prompts de evaluación en galés y tres ejecuciones por celda. La calidad se evaluó con ASR congelado (`techiaith/whisper-large-ft-cy-en`, revisión `014eacd4`) tras una voicing gate: el WER mediano fue 0,050 y 0,000 para float32 a 1 y 8 hilos, y 0,182 y 0,091 para int8, con una dispersión entre ejecuciones de aproximadamente 0,13 dentro de cada celda. La model card indica que las diferencias entre celdas son menores que esa dispersión, por lo que interpreta el resultado como paridad (con la salvedad de que seis prompts y tres ejecuciones son una comprobación de sanidad, no un test de equivalencia).

## Requisitos de hardware

- VRAM estimada: el modelo es de CPU-first; en memoria del sistema, RSS tras la carga de 2.019 MB en float32 y 1.388-1.462 MB en int8. El pico durante la carga ronda los 3,3 GB en todas las variantes porque se construye en float32 antes de cuantizar.
- GPU: no se documentan requisitos ni soporte GPU; el diseño está orientado a CPU.
- Cabe en cualquier portátil o mini-PC moderno con al menos 4 GB de RAM libre; no requiere GPU dedicada.
- Opciones de despliegue: librería `pocket-tts==3.0.2` (PyTorch), y build GGUF para `llama-tts` disponible en `EryriLabs/pocket-tts-GGUF`, carpeta `welsh/`.
- Latencia y throughput: RTF mediano de 0,31 a 0,71 según cuantización e hilos; primer audio entre 0,06 y 0,23 s. Se recomienda ejecutar `torch.set_num_threads(n)` después de importar `pocket_tts`, ya que la librería fija un solo hilo por defecto.
- No hay ruta bfloat16 en CPU soportada por `pocket_tts` sin parchear el código.

## Comparativa con modelos similares

| Modelo | Idioma | Parámetros | Ejecución local en CPU | Licencia | Clonación zero-shot |
|---|---|---|---|---|---|
| EryriLabs/pocket-tts-cymraeg | Galés | 336 M | Sí (RTF 0,31-0,71) | CC-BY-4.0 | Sí (unos segundos de audio) |
| Kyutai Pocket TTS (receta original) | Inglés / otros | Similar base | Sí, es la base de esta receta | No disponible en la información | Sí |
| Otros TTS en galés | Galés | No disponible | No disponible | No disponible | No disponible |

La model card sitúa este modelo como el primer TTS en galés con clonación de voz personalizada desde unos segundos y ejecución local en CPU, según las búsquedas de los autores. No se ofrecen comparaciones numéricas frente a otras alternativas.

## Limitaciones y advertencias

- Aproximadamente el 40 % de las generaciones fallan la voicing gate de evaluación, sobre todo en frases largas: en el conjunto de 40 frases retenidas, 73 de 120 generaciones fueron puntuables (39 % no puntuables). Es la debilidad principal documentada.
- La API pública de inferencia no aplica classifier-free guidance, por lo que los números medidos con `generate_audio` no son directamente comparables con los de las gates de entrenamiento (hechas con `cfg_coef=2.0`).
- La temperatura por defecto es 0,3, fijada en la configuración; no coincide con el valor por defecto del paquete.
- La entrada de audio de referencia debe ser PCM en un wav legible por el módulo estándar `wave`; un wav float32 o un mp3 provoca `wave.Error: unknown format: 3` y hay que convertir antes.
- `pocket_tts` ejecuta `torch.set_num_threads(1)` al importarse; si no se ajusta, la inferencia queda monohilo.
- No hay ruta bfloat16 soportada en CPU sin modificar el código.
- El modelo solo cubre galés; no se documenta soporte multilingüe.
- La evaluación de calidad se hizo con seis prompts y tres ejecuciones por celda, lo que la model card describe como comprobación de sanidad y no como prueba de equivalencia.
- Licencia CC-BY-4.0: permite uso comercial con atribución a EryriLabs y al códec Mimi de Kyutai; hay que cumplir los términos de atribución.
- El número de descargas y "likes" en el Hub es 0 en el momento de la consulta y el repositorio es muy reciente (creado en septiembre de 2026), por lo que aún no hay evidencia amplia de la comunidad sobre su robustez en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EryriLabs/pocket-tts-cymraeg
- Demo en el navegador (Space): https://huggingface.co/spaces/EryriLabs/pocket-tts-cymraeg-demo
- Build GGUF para `llama-tts`: https://huggingface.co/EryriLabs/pocket-tts-GGUF (carpeta `welsh/`)
- Web de EryriLabs (Welsh AI): https://asiant.ai/
- Artículo de referencia citado en los tags: arxiv:2509.06926
