# aungzaythant/Raj-0.6B-v2

## Resumen

Raj 0.6B v2 es un modelo de reconocimiento automático del habla (ASR) especializado en birmano con alternancia de código birmano-inglés, desarrollado por el usuario de Hugging Face aungzaythant como ajuste fino (fine-tune) de Qwen/Qwen3-ASR-0.6B. Resuelve la transcripción de voz birmana en condiciones realistas, incluyendo palabras, nombres y frases en inglés que aparecen de forma natural en el habla cotidiana birmana.

La versión v2 se centra en la estabilidad frente a audio del mundo real: elimina los bucles de alucinación de texto en segmentos solo musicales, intros instrumentales y pausas, y mejora la transcripción sobre música de fondo, voces cantadas y habla en voz baja. El modelo se distribuye en BF16 safetensors, GGUF (Q8_0 y Q4_K_M) y MLX de 8 bits, lo que facilita su despliegue tanto en servidores como en Apple Silicon y equipos con recursos limitados.

Su relevancia radica en cubrir un idioma de bajos recursos como el birmano con un modelo compacto de 0,6B parámetros, licencia Apache 2.0 y formatos cuantizados listos para producción local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (modelo base Qwen/Qwen3-ASR-0.6B, ajuste fino) |
| Parámetros totales | 0,6B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (safetensors), GGUF Q8_0, GGUF Q4_K_M, MLX 8-bit |
| Idiomas soportados | birmano (my), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-ASR-0.6B, un modelo de reconocimiento automático del habla de la familia Qwen3, y se ha ajustado (finetune) para transcripción de birmano con alternancia de código birmano-inglés. La model card no detalla la arquitectura interna concreta (transformer, encoder-decoder, etc.), el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; todos esos datos se consideran no disponibles.

La innovación principal de la v2 respecto a Raj 0.6B es el refuerzo del entrenamiento para audio ruidoso y musical: según el autor, se eliminan los bucles de alucinación en segmentos sin voz (intros instrumentales, pausas, música sola) y se mejora la transcripción sobre música de fondo y voces cantadas, manteniendo la alternancia birmano-inglés. No se proporcionan detalles sobre el método de ajuste ni sobre la decodificación.

## Capacidades

- Reconocimiento automático del habla (ASR) en birmano con palabras y frases en inglés intercaladas (code-switching).
- Transcripción de habla leída y habla espontánea cotidiana.
- Estabilidad mejorada en audio con música de fondo, voces cantadas y habla en voz baja.
- Reducción de bucles de alucinación en segmentos solo musicales, intros instrumentales y pausas.
- Distribución en múltiples formatos para inferencia local (GGUF, MLX) y servidor (safetensors BF16).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio generativo; el pipeline es exclusivamente automatic-speech-recognition.

## Casos de uso

- Transcripción de podcasts y vídeos birmanos con música de fondo: la v2 está optimizada para mantener la precisión cuando hay camas musicales o voces cantadas, un escenario habitual en contenido de YouTube y redes sociales birmanas.
- Subtitulado automático de contenido birmano-inglés: el soporte de code-switching permite generar subtítulos que respetan las palabras en inglés que aparecen en el habla birmana sin forzar traducción.
- Atención al cliente y centros de llamadas en birmano: el modelo puede transcribir conversaciones telefónicas o grabaciones de soporte para su posterior análisis, búsqueda o cumplimiento normativo.
- Archivado y búsqueda de audio histórico: transcripción de grabaciones de radio, entrevistas o material de archivo en birmano para hacerlos indexables y consultables.
- Herramientas de accesibilidad: generación de subtítulos en tiempo real o diferido para personas con discapacidad auditiva en contenido birmano.
- Investigación lingüística y sociolingüística: análisis de corpus orales birmanos con alternancia de código para estudiar el uso del inglés en el habla cotidiana.
- Despliegue en dispositivos Apple Silicon: gracias a los pesos MLX de 8 bits, puede integrarse en aplicaciones locales de transcripción en Mac sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0,6B parámetros, el BF16 ocupa aproximadamente 1,2 GB de pesos y las cuantizaciones GGUF Q8_0 y Q4_K_M reducen ese requisito, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible; por tamaño, el modelo es apto para GPU de consumo, aunque no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: previsiblemente sí por el tamaño de 0,6B, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: GGUF (compatible con llama.cpp y derivados), MLX para Apple Silicon, safetensors BF16 para PyTorch/Transformers; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formatos |
|---|---|---|---|---|---|
| Raj 0.6B v2 | 0,6B (no verificado) | no disponible | my, en | Apache 2.0 | safetensors, GGUF, MLX |
| Raj 0.6B (versión anterior) | 0,6B (no verificado) | no disponible | my, en | Apache 2.0 | no disponible |
| Qwen/Qwen3-ASR-0.6B (base) | 0,6B (no verificado) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card.
- Riesgo de alucinación: la v2 reduce los bucles de alucinación en música y pausas, pero sigue siendo un modelo ASR y puede fabricar texto en audio ambiguo o de baja calidad.
- Limitaciones de idioma: solo cubre birmano e inglés; no está pensado para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los materiales originales de Qwen conservan su licencia upstream (UPSTREAM-LICENSE.txt), que debe respetarse.
- Caveats para producción: el recuento de parámetros no está verificado; no hay benchmarks publicados ni datos de latencia; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa.
- El tamaño del repositorio (3,8 GB) incluye todos los formatos, no solo un conjunto de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/aungzaythant/Raj-0.6B-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Versión anterior: https://huggingface.co/aungzaythant/Raj-0.6B
- Archivos GGUF: https://huggingface.co/aungzaythant/Raj-0.6B-v2/tree/main/gguf
- Archivos MLX: https://huggingface.co/aungzaythant/Raj-0.6B-v2/tree/main/mlx
