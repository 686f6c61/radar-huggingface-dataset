# kamalaitbrahim/nassem-fihria-asr-0.6b

## Resumen

nassem-fihria-asr-0.6b es una conversión empaquetada del modelo de reconocimiento automático del habla fihrIA-ASR-0.6B, desarrollado originalmente por fihriaLab y basado en la arquitectura Qwen3-ASR. Se trata de un modelo de 531.603.456 parámetros orientado a la transcripción de darija marroquí con mezcla de francés e inglés (code-switching), un caso de uso poco cubierto por los sistemas ASR convencionales. La versión publicada por kamalaitbrahim no reentrena el modelo: únicamente cambia el formato de los pesos para que las aplicaciones Nassem puedan ejecutar la inferencia en el dispositivo.

El paquete incluye dos distribuciones distintas: una conversión MLX para dispositivos Apple (aproximadamente 0,78 GB de descarga) y un conjunto de ficheros GGUF para Android dentro de la carpeta `android/`, ejecutable con llama.cpp a partir de la versión b11669. El modelo está pensado para dispositivos con poca memoria que no pueden cargar la variante de 1.7B del mismo proyecto. La licencia Apache 2.0 se mantiene igual que en el modelo original.

Su relevancia actual radica en que ofrece una alternativa abierta y cuantizada para ASR multilingüe en árabe marroquí, un idioma con recursos escasos, y en que documenta de forma explícita los ajustes necesarios (tokens de fin, extracción de características mel y límites de duración del audio) para que la integración funcione correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (encoder de audio más modelo de lenguaje tipo transformer) |
| Parametros totales | 531.603.456 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (valor usado en el comando de ejemplo con llama.cpp) |
| Tipos de cuantizacion | MLX 4 bits (group size 32) con capas a 8 bits; GGUF Q4_K_M para el modelo de lenguaje y F16 para el proyector de audio |
| Idiomas soportados | ary (darija marroquí), ar, fr, en |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (raíz del repositorio), GGUF (carpeta `android/`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3-ASR: un codificador de audio que alimenta a un modelo de lenguaje de tipo transformer, con un proyector multimodal (llamado `mmproj` en el empaquetado GGUF) que conecta las representaciones acústicas con el espacio de tokens del modelo de lenguaje. En la conversión MLX, los pesos del modelo de lenguaje provienen del GGUF `Q4_K_M` original de fihriaLab: las capas de 4 bits se almacenan como pesos MLX de 4 bits con tamaño de grupo 32, y las capas que el build original mantiene en 6 bits se almacenan a 8 bits. El codificador de audio se conserva en bfloat16. El tokenizador y el `config.json` son los originales, a los que se añaden los parámetros de cuantización.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La model card indica únicamente que el modelo original fue entrenado por fihriaLab y que esta versión solo cambia el formato de los ficheros, sin reentrenamiento. Un detalle técnico crítico documentado es que los tokens de fin son `2` y `0`, mientras que parte del código de Qwen3-ASR fija `151645` y `151643`, lo que provocaría que el modelo nunca se detuviese si no se ajusta la configuración.

## Capacidades

- Reconocimiento automático del habla en darija marroquí con mezcla de palabras en francés e inglés (code-switching).
- Transcripción en árabe estándar, francés e inglés según los idiomas declarados.
- Inferencia en el dispositivo en Apple (MLX) y en Android (llama.cpp/GGUF).
- Ejecución con decodificación codiciosa (`temperature = 0`) y prompt de sistema vacío.
- Compatibilidad con el pipeline `automatic-speech-recognition` del Hub y con endpoints compatibles.
- Procesamiento de audio en fragmentos de hasta 30 segundos; no está validado para grabaciones más largas.
- No se documentan capacidades de tool calling, agentes, visión ni razonamiento multi-paso.

## Casos de uso

- Transcripción de consultas médicas en darija: el modelo permite pasar a texto conversaciones entre paciente y profesional sanitario en marroquí con términos en francés, algo habitual en el ámbito clínico marroquí. Dada la advertencia sobre nombres de medicamentos y dosis, el resultado debe revisarlo siempre un facultativo.
- Atención al cliente en centros de llamadas marroquíes: transcripción de llamadas grabadas de hasta 30 segundos por fragmento para generar resúmenes o alimentar sistemas de análisis de calidad, aprovechando que el modelo cubre darija, francés e inglés en una sola pasada.
- Aplicaciones móviles offline de notas de voz: gracias al paquete GGUF de 342 MB para el modelo de lenguaje y 379 MB para el proyector de audio, puede integrarse en apps Android que transcriban dictados sin conexión en dispositivos con memoria limitada.
- Accesibilidad y subtitulado en contenido audiovisual marroquí: generación de subtítulos en darija para vídeos cortos o clips de redes sociales, segmentando el audio en bloques de 30 segundos para evitar repeticiones.
- Digitalización de entrevistas y encuestas de campo: investigadores que recogen testimonios en darija pueden transcribir grabaciones con un modelo abierto bajo Apache 2.0, sin depender de servicios en la nube con restricciones de privacidad.
- Integración en pipelines de análisis de audio con llama.cpp: el comando `llama-mtmd-cli` con `--audio`, `--jinja` y `-c 8192` permite incorporar la transcripción a flujos de procesamiento por lotes en servidores o equipos de escritorio.
- Prototipado en Apple Silicon: la conversión MLX de 0,78 GB facilita pruebas rápidas en Mac con memoria unificada para validar la calidad de transcripción antes de desplegar la variante de 1.7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni WER sobre conjuntos públicos) en la información disponible. La model card solo reporta una evaluación interna de Nassem sobre 13 clips ficticios (12 con voces sintéticas): el paquete MLX acertó 54 de 129 términos clave y 17 de 30 números. Estos datos no equivalen a una evaluación ASR convencional y no permiten comparar con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete MLX ocupa aproximadamente 0,78 GB en disco; el paquete GGUF suma 342 MB (modelo de lenguaje Q4_K_M) más 379 MB (proyector de audio F16), es decir, unos 721 MB de pesos. El consumo real en memoria es algo superior por el contexto y los buffers de audio.
- GPU recomendadas: no se especifican GPU concretas. El modelo está orientado a Apple Silicon (MLX) y a dispositivos Android (llama.cpp), no a GPU de datacenter.
- Cabe en GPU de consumo: sí, por tamaño; cualquier GPU con al menos 2 GB de memoria libre puede cargar los pesos GGUF, y el paquete MLX funciona en Mac con memoria unificada. No hay datos de rendimiento en A100, H100 o RTX 4090.
- Opciones de despliegue: MLX en Apple; llama.cpp (versión b11669 o superior) con `llama-mtmd-cli` en Android y escritorio; el pipeline `automatic-speech-recognition` del Hub. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.
- Configuración recomendada: prompt de sistema vacío, decodificación greedy (`--temp 0`), `--jinja`, contexto de 8.192 tokens y audio en fragmentos de como máximo 30 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nassem-fihria-asr-0.6b | 531.603.456 | 8.192 tokens (configuración de ejemplo) | ary, ar, fr, en | Apache 2.0 | Hugging Face (MLX y GGUF) |
| nassem-fihria-asr-1.7b | no disponible | no disponible | no disponible | no disponible | Hugging Face (kamalaitbrahim/nassem-fihria-asr-1.7b) |
| fihriaLab/fihrIA-ASR-0.6B | no disponible | no disponible | ary, ar, fr, en | Apache 2.0 | Hugging Face (modelo original) |

La comparativa se limita a las variantes del mismo proyecto, ya que la información disponible no incluye resultados de benchmarks frente a otros sistemas ASR. La diferencia documentada entre la variante de 0.6B y la de 1.7B es que la primera está pensada para dispositivos sin memoria suficiente para cargar la segunda.

## Limitaciones y advertencias

- Riesgo alto en terminología médica: la model card advierte explícitamente de que los nombres de medicamentos y las dosis pueden ser incorrectos y que un médico debe revisar cada resultado.
- Calidad limitada en la evaluación interna: 54 de 129 términos clave y 17 de 30 números correctos sobre 13 clips, 12 de ellos con voces sintéticas, lo que indica una fiabilidad insuficiente para usos críticos sin revisión humana.
- Repeticiones en audio largo: el modelo tiende a repetirse con grabaciones de más de 30 segundos, por lo que es obligatorio segmentar el audio.
- Alucinación en restos de audio: inventa texto en fragmentos residuales de uno o dos segundos.
- Configuración frágil: si el código fija los tokens de fin en `151645` y `151643` en lugar de `2` y `0`, la generación no se detiene. Además, debe usarse extracción de características tipo Whisper (128 bandas mel en escala Slaney), prompt de sistema vacío y decodificación greedy.
- No es una versión oficial de fihriaLab: el empaquetado lo realiza kamalaitbrahim para las aplicaciones Nassem y solo modifica el formato de los ficheros.
- Cobertura lingüística restringida: el modelo está orientado a darija con mezclas de francés e inglés; no hay datos de rendimiento en árabe estándar, francés o inglés por separado.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los ficheros `LICENSE` y `NOTICE` del repositorio.
- Sin métricas de latencia ni throughput publicadas, lo que dificulta dimensionar despliegues en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kamalaitbrahim/nassem-fihria-asr-0.6b
- Modelo base: https://huggingface.co/fihriaLab/fihrIA-ASR-0.6B
- Variante de 1.7B: https://huggingface.co/kamalaitbrahim/nassem-fihria-asr-1.7b
- Organización fihriaLab: https://huggingface.co/fihriaLab
- llama.cpp: https://github.com/ggml-org/llama.cpp
