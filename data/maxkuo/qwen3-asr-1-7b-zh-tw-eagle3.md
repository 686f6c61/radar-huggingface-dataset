# Maxkuo/Qwen3-ASR-1.7B-zh-TW-eagle3

## Resumen

Qwen3-ASR-1.7B-zh-TW-eagle3 es un modelo borrador (draft model) basado en EAGLE-3, desarrollado por el usuario Maxkuo, diseñado para acelerar la decodificación de Maxkuo/Qwen3-ASR-1.7B-zh-TW mediante decodificación especulativa. No es un modelo de reconocimiento automático del habla por sí mismo: adivina los siguientes tokens y el modelo Qwen base los verifica en una sola pasada, de modo que Qwen sigue decidiendo cada token final. Con 71,31 millones de parámetros en float16, el borrador resulta muy ligero frente al modelo base de 1,7B.

El modelo se entrenó sobre 122,6 horas de audio (98.245 segmentos transcritos por el propio Qwen) sin post-norm. Su relevancia radica en que reduce la latencia de transcripción de ASR sobre el modelo base sin modificar la salida: en float32 los resultados son idénticos, y en bfloat16 solo pueden variar ligeramente en elecciones casi empatadas. Forma parte de un ecosistema de borradores EAGLE-3 y del informe técnico EchoDraft, que explora la decodificación especulativa sin caché en ASR basado en LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EAGLE-3 (una capa decoder con self-attention causal y caché KV propia; lee los estados ocultos de las capas 2, 14 y 25 de Qwen3-ASR-1.7B-zh-TW, normalizados por RMS antes de concatenar) |
| Parametros totales | 71,31 M (float16) en `model.safetensors` |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la atención cubre la secuencia completa, incluidas las posiciones de audio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en |
| Licencia | cc-by-sa-4.0 (CC BY-SA 4.0), con LICENSE-APACHE-2.0 para el Qwen3-ASR original |
| Formato de pesos | safetensors (float16), plus checkpoint para vLLM (`vllm/`, 277.116.560 bytes) |

## Arquitectura y entrenamiento

El borrador sigue la estructura estándar de EAGLE-3: los estados ocultos de Qwen tras las capas 2, 14 y 25 en una posición se concatenan y se proyectan de vuelta al ancho del modelo. Una única capa decoder con self-attention causal lee, en cada posición, el embedding del siguiente token junto con ese estado; su atención cubre toda la secuencia, incluidas las posiciones de audio, y mantiene su propia caché key/value. Cada conjetura se puntúa con los embeddings de tokens de Qwen, limitada a los 32.768 tokens que Qwen escribe con más frecuencia; la verificación sigue usando el vocabulario completo.

La innovación respecto al EAGLE-3 original es que, antes de concatenar las tres capas, cada una se divide por su raíz del error cuadrático medio (en float32, sin pesos aprendidos). Las capas profundas del modelo de 1,7B contienen valores mucho mayores que las del 0,6B (en la capa 25, unas 3,3 veces mayores de media, con dos canales muy por encima del resto), lo que ralentizaba el entrenamiento con entradas sin normalizar. El entrenamiento usó las transcripciones de Qwen sobre 98.245 segmentos (122,6 horas), AdamW a 3e-4, 10 épocas, inicialización aleatoria, en una RTX 4090. Se despliegan 5 pasos con pesos 0,9^(j−1), y el paso j usa la posición t+j; las conjeturas forman una única cadena, sin árbol de borradores. Existe una variante con post-norm retrenada sobre 223 horas: Qwen3-ASR-1.7B-zh-TW-eagle3-postnorm.

## Capacidades

- Predicción de tokens para decodificación especulativa sobre Qwen3-ASR-1.7B-zh-TW (no transcribe por sí solo).
- Verificación conjunta de hasta 5 conjeturas por ronda en una sola pasada del modelo base.
- Funciona con el modelo base Qwen3-ASR-1.7B-zh-TW exclusivamente; no es un `assistant_model` compatible tal cual con transformers ni vLLM.
- Recorte automático de archivos de más de 30 segundos en fragmentos de voz (vía `qwen3-asr-draft[vad]` / `example.py`).
- Soporte de checkpoint específico para vLLM (`LlamaForCausalLMEagle3`) con `fc_norm` equivalente (pesos a 1) y `d2t` para mapear tokens al vocabulario de Qwen.
- Idiomas: chino (zh) e inglés (en), heredados del modelo base.
- No dispone de tool calling, función de agente, visión ni modo de razonamiento.

## Casos de uso

- Transcripción de audio en producción con menor latencia: usar el borrador junto a Qwen3-ASR-1.7B-zh-TW con 5 conjeturas por ronda para acelerar la decodificación sin alterar la transcripción resultante (en float32 es idéntica), útil en servicios de subtitulado en tiempo real en chino e inglés.
- Procesamiento por lotes de archivos largos de audio: el script `example.py` trocea audios de más de 30 segundos en fragmentos de voz y compara tiempos con y sin borrador, permitiendo evaluar la ganancia antes de desplegar en un pipeline de archivado o podcasting.
- Servicios de atención telefónica o call centers: integrar el borrador en el despliegue de ASR para reducir la latencia por turno en conversaciones en zh/en, donde el modelo base de 1,7B fija la calidad y el borrador acelera la salida.
- Investigación en decodificación especulativa: el modelo actúa como línea base EAGLE-3 de 1,7B del informe técnico EchoDraft, permitiendo reproducir comparativas frente a EchoDraft (que no usa self-attention ni caché creciente) y frente a la variante post-norm.
- Despliegue con vLLM en servidores con GPU: utilizar el checkpoint de `vllm/` para cargar el borrador como EAGLE-3 en vLLM (probado en 0.35.0rc1.dev208) y servir transcripciones con decodificación especulativa a escala.
- Benchmarking interno de ASR: medir tokens por ronda, tiempo y número de fragmentos idénticos frente a la decodificación sin borrador para decidir si compensa añadir el borrador al stack de transcripción en una GPU dada.
- Ajuste de entornos con memoria limitada: al ocupar 0,4 GB el repositorio (142,9 MB el safetensors en float16), el borrador apenas añade VRAM sobre Qwen3-ASR-1.7B-zh-TW, lo que facilita su adopción en GPU de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí menciona una métrica de entrenamiento interna: con entradas sin normalizar, tras la primera época, un borrador sin normalización escribió 2,91 tokens por ronda sobre segmentos reservados (5 conjeturas) frente a 3,25 del modelo con normalización RMS; tras 10 épocas, la diferencia en los cuatro conjuntos de test fue de 0,10 a 0,23. No hay datos de WER, MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para el borrador: 142,9 MB de pesos en float16 (`model.safetensors`); el checkpoint vLLM ocupa 277,1 MB. La VRAM total dependiente de la inferencia queda dominada por Qwen3-ASR-1.7B-zh-TW, no disponible como cifra exacta.
- GPU recomendadas: RTX 4090 (usada para el entrenamiento según la model card); para inferencia conjunta se requiere la GPU que soporte el modelo base de 1,7B.
- Cabe en GPU consumer: sí, el borrador es muy pequeño (0,14 GB en float16); el modelo base determina si cabe.
- Opciones de despliegue: script `example.py` con `qwen3-asr-draft` (paquete de `github.com/maxkuo-gc/echodraft`); checkpoint para vLLM 0.35.0rc1.dev208 (nightly `9bf3920`). No es un `assistant_model` enchufable en transformers ni vLLM sin los pesos/mapeos propios.
- Latencia y throughput: la model card menciona el número de tokens por ronda (2,91 vs 3,25 en segmentos reservados durante el entrenamiento); no se dan cifras de latencia o throughput en producción. Se ejecutó en bfloat16 y float32, con salidas idénticas solo en float32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maxkuo/Qwen3-ASR-1.7B-zh-TW-eagle3 (este) | 71,31 M | no disponible | 2,91–3,25 tokens/ronda en validación durante entrenamiento (sin cifras finales publicadas) | cc-by-sa-4.0 | Hugging Face, 127 descargas |
| Maxkuo/Qwen3-ASR-1.7B-zh-TW-eagle3-postnorm | no disponible | no disponible | versión con post-norm retrenada en 223 h; diferencia de 0,10–0,23 en los cuatro test frente a este | cc-by-sa-4.0 (según su card) | Hugging Face |
| Maxkuo/Qwen3-ASR-1.7B-zh-TW-draft (EchoDraft) | no disponible | no disponible | sin self-attention ni caché creciente; modelo de referencia del informe | no disponible | Hugging Face |
| Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3 | no disponible | no disponible | mismo entrenamiento aplicado al 0,6B | no disponible | Hugging Face |

No se dispone de comparativas con borradores de terceros (Medusa, EAGLE-3 estándar para LLM de texto) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de ASR: no puede transcribir por sí solo; solo funciona con Qwen3-ASR-1.7B-zh-TW y no es un `assistant_model` directo para transformers o vLLM genérico.
- Sesgos: no se documentan sesgos específicos, pero la calidad final hereda el comportamiento y los sesgos del modelo base en chino e inglés.
- Alucinación: el riesgo real recae en el modelo base; el borrador no introduce tokens que Qwen no verifique, aunque en bfloat16 pueden aparecer diferencias menores (palabras de relleno, comas) por redondeo. En float32 la salida es idéntica.
- Limitaciones de contexto/idioma: solo zh y en; autodocumentada para audio en esos idiomas. El script trocea audios de más de 30 segundos en fragmentos de voz, lo que puede afectar a la continuidad de la transcripción.
- Licencia CC BY-SA 4.0: obliga a atribución y a compartir derivados con la misma licencia; hay que revisar la compatibilidad con el uso comercial deseado. Se incluye LICENSE-APACHE-2.0 del Qwen3-ASR original.
- Advertencia de producción: los pesos del safetensors principal (71,31 M) y del checkpoint vLLM (277,1 M) difieren en tamaño; hay que verificar la integridad (SHA-256 indicados en la card). El soporte de vLLM se probó solo con una nightly concreta (0.35.0rc1.dev208, `9bf3920`), sin distribución estable verificada.
- El recuento de parámetros del repo no está verificado por Hugging Face; las cifras provienen de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-eagle3
- Modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW
- Variante post-norm: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-eagle3-postnorm
- Borrador EchoDraft: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-draft
- Informe técnico (PDF): https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-EchoDraft/blob/265afee390c64dbb9d46249de53aff763d5510aa/EchoDraft-report.pdf
- Borrador EAGLE-3 para 0.6B: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3
- Paper EAGLE-3: https://arxiv.org/abs/2503.01840 (arXiv:2503.01840)
- Repositorio de código: https://github.com/maxkuo-gc/echodraft
