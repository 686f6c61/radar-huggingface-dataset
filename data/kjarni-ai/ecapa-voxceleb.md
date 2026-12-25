# kjarni-ai/ecapa-voxceleb

## Resumen

ECAPA-TDNN es un modelo de extracción de embeddings de voz (speaker embeddings) desarrollado originalmente por el equipo de SpeechBrain y distribuido aquí por kjarni-ai en formato `safetensors` para su uso dentro de la librería Kjarni. El modelo no genera texto ni etiquetas: convierte un fragmento de voz de 16 kHz en un vector de 192 dimensiones que representa la identidad del hablante, de modo que dos grabaciones de la misma persona producen vectores cercanos en espacio euclídeo.

La relevancia práctica en 2026 viene de su integración en pipelines de transcripción con diarización: Kjarni lo invoca automáticamente cuando la opción de hablantes está activada, de forma que cada transcripción incluye un embedding por voz detectada. Esos vectores se pueden guardar, asociar a nombres y reutilizar en grabaciones posteriores para reconocer a las mismas personas sin reentrenamiento.

Con unos 20,8 millones de parámetros y un repositorio de 0,1 GB, es un modelo pequeño que cabe en cualquier máquina y funciona en CPU, lo que lo hace útil como componente de infraestructura en transcripción de reuniones, atención al cliente o archivado de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (red convolucional con atención de canal, squeeze-and-excitation y agregación estadística) |
| Parametros totales | 20.805.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; opera sobre fragmentos de voz (se mencionan clips de 3 segundos para la evaluación del umbral) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | no disponible; el modelo es independiente del idioma en la medida en que modela características de locutor, pero no se publica lista de idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |
| Dimension del embedding | 192 |
| Frecuencia de muestreo esperada | 16 kHz |
| Umbral de similitud | 0.30 (`SAME_SPEAKER_THRESHOLD`) |
| Libreria | kjarni (requiere Kjarni 0.9.5 o superior) |
| Modelo base | speechbrain/spkrec-ecapa-voxceleb |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ECAPA-TDNN (Emphasized Channel Attention, Propagation and Aggregation Time Delay Neural Network) descrita en el artículo arXiv:2106.04624. Se trata de una red convolucional unidimensional sobre el espectrograma de entrada que apila bloques TDNN con conexiones residuales, aplica mecanismos de squeeze-and-excitation para recalibrar los canales y termina con agregación estadística (medias y desviaciones típicas ponderadas por atención) que produce un vector único de 192 números. No hay decoder ni cabeza generativa: la salida es directamente el embedding.

Las descargas de kjarni-ai son una conversión tensor a tensor del checkpoint `embedding_model.ckpt` original de SpeechBrain, conservando los nombres de tensor; solo se omiten los contadores de paso de BatchNorm, que no se usan en inferencia. El autor indica que la implementación de Kjarni coincide con `encode_batch` de SpeechBrain a precisión de coma flotante. El entrenamiento original se realizó sobre VoxCeleb 1 y VoxCeleb 2. No se documentan en la ficha disponible detalles adicionales sobre composición del dataset, número de tokens o fases de ajuste.

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones a partir de audio de 16 kHz.
- Verificación de hablante: comparación de dos embeddings mediante similitud (por ejemplo, coseno) con umbral recomendado de 0.30.
- Reconocimiento de hablantes conocidos: se asocian nombres a embeddings y se etiquetan voces coincidentes en transcripciones posteriores.
- Integración con diarización: si se solicita un número de hablantes (`num_speakers`) mayor que el detectado, los embeddings se usan para separar voces agrupadas.
- Ejecución automática dentro de Kjarni cuando la opción de hablantes está activa.
- API accesible desde línea de comandos y desde Python, Rust, C#, C++ (C++23) y Go a través de los bindings de Kjarni.
- No soporta generación de texto, razonamiento, visión, tool calling ni agentes: es un extractor de características, no un modelo de lenguaje.

## Casos de uso

- Transcripción de reuniones con identificación de participantes: se transcribe con `--speakers`, se guardan los embeddings por voz y, en reuniones posteriores del mismo equipo, `--known-voices` asigna automáticamente nombres a los hablantes.
- Atención al cliente y control de calidad: se generan embeddings de las llamadas entrantes y se comparan contra la base de clientes registrados para verificar identidad o detectar rellamadas del mismo usuario sin panel de contraseñas.
- Archivado y búsqueda de audio por locutor: indexar horas de entrevistas, pódcast o material de archivo con un vector de 192 números por intervención permite localizar todos los fragmentos de una misma voz sin transcripción manual.
- Verificación biométrica de hablante en flujos de acceso telefónico: comparación de embedding de referencia con el de una grabación de pocos segundos, evaluando la distancia contra el umbral 0.30.
- Edición y postproducción de pódcast y vídeo: etiquetado automático de quién habla en cada segmento para generar subtítulos con nombre y recortar o extraer las intervenciones de un invitado concreto.
- Investigación en habla y lingüística forense: extracción masiva de embeddings sobre corpus anotados para entrenar clasificadores aguas abajo (género, dialecto, estado emocional) o estudiar variabilidad intra-locutor.
- Pipelines de vigilancia de contenido: detección de que un mismo locutor aparece en múltiples grabaciones en procesos de moderación o cumplimiento, sin necesidad de GPU dedicada gracias al tamaño reducido del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica citada en la ficha del modelo es de calibración del umbral: en LibriSpeech test-clean, el 1 % de clips de 3 segundos de hablantes distintos supera una similitud de 0.30.

## Requisitos de hardware

- Con 20,8 millones de parámetros el modelo ocupa del orden de decenas de megabytes en `safetensors` (el repositorio completo pesa 0,1 GB), por lo que la inferencia cabe en memoria de CPU sin problema.
- VRAM estimada en GPU: muy reducida; inferior a 1 GB en cualquier cuantización disponible no documentada en la ficha.
- Cabe en cualquier GPU de consumo, incluidas las integradas y las dedicadas de gama baja (por ejemplo, series GTX 16xx o superiores); también funciona en CPU.
- Opciones de despliegue: la vía documentada es la librería Kjarni (CLI, Python, Rust, C#, C++ y Go). No se documentan exportaciones a llama.cpp, Ollama, vLLM ni TGI para este modelo.
- Latencia y throughput: no disponible. El modelo procesa fragmentos concretos de voz; las voces con menos de un segundo habladas en solitario no reciben embedding.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension del embedding | Contexto / unidad de procesamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/ecapa-voxceleb | 20.805.952 | 192 | clips de voz a 16 kHz | Apache-2.0 | Hugging Face, integrado en Kjarni |
| speechbrain/spkrec-ecapa-voxceleb | mismo checkpoint original | 192 | clips de voz a 16 kHz | Apache-2.0 | Hugging Face, librería SpeechBrain |
| Modelos comparables de otras familias (por ejemplo, x-vector o WavLM embeddings) | no disponible en la busqueda web proporcionada | no disponible | no disponible | no disponible | no disponible |

El único comparable documentado con datos es el checkpoint original de SpeechBrain, del que esta versión es una conversión tensor a tensor; la diferencia es operativa: kjarni-ai/ecapa-voxceleb se carga dentro de Kjarni y se ejecuta automáticamente al activar la diarización.

## Limitaciones y advertencias

- El modelo no produce etiquetas ni texto por sí solo: necesita una etapa de comparación (similitud y umbral) o un clusterizado para obtener decisiones de identidad.
- El umbral de 0.30 es una recomendación calibrada sobre LibriSpeech test-clean; el 1 % de hablantes distintos de clips de 3 segundos la supera, por lo que existen falsos positivos. En dominios ruidosos, canales telefónicos o audios muy comprimidos la calibración debería revalidarse.
- Las intervenciones inferiores a un segundo habladas en solitario no generan embedding, lo que puede dejar sin identificar a hablantes que participan en turnos muy cortos.
- La entrada debe estar a 16 kHz; audios con otra frecuencia deberían remuestrearse antes de su uso.
- Riesgo de degradación con cambio de canal, micrófono, distancia o códec: los embeddings reflejan también esas condiciones, no solo la identidad del hablante.
- Sesgos: no existe análisis publicado de sesgo por edad, género, acento o idioma; en un uso biométrico conviene auditar el comportamiento por subgrupos antes de producción.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución; el modelo original es del equipo de SpeechBrain, que exige el reconocimiento correspondiente en la bibliografía.
- Requiere Kjarni 0.9.5 o superior; no es un artefacto autónomo para otras herramientas sin conversión adicional.
- Uso biométrico: el reconocimiento de voz está sujeto a normativa de protección de datos (por ejemplo, RGPD) y, en la Unión Europea, a las restricciones del Reglamento de IA para identificación biométrica; el desarrollador debe evaluar la base legal aplicable.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/ecapa-voxceleb
- Modelo base en Hugging Face: https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb
- Artículo de referencia (arXiv:2106.04624): https://arxiv.org/abs/2106.04624
- Sitio del proyecto Kjarni: https://kjarni.ai
- Repositorio Kjarni: https://github.com/kjarni-ai/kjarni
- Última release de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Cliente Go: https://github.com/kjarni-ai/kjarni-go
- Fixture de audio de ejemplo: https://github.com/kjarni-ai/kjarni/raw/main/crates/kjarni/tests/fixtures/two_speakers.flac
