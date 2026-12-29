# Maxkuo/Qwen3-ASR-0.6B-zh-TW

## Resumen
Qwen3-ASR-0.6B-zh-TW es un modelo de reconocimiento automático del habla (ASR) obtenido mediante ajuste fino (fine-tuning) del modelo base Qwen/Qwen3-ASR-0.6B, desarrollado por el usuario Maxkuo. Está especializado en mandarín de Taiwán y en conversación con alternancia de código (code-switching) entre mandarín e inglés, un caso de uso habitual en contextos profesionales taiwaneses donde se mezclan ambos idiomas en una misma frase.

El modelo conserva exactamente el mismo tamaño, arquitectura y ruta de inferencia que el modelo base, por lo que actúa como sustituto directo en cualquier entorno donde ya se ejecute Qwen3-ASR-0.6B (vLLM o el paquete oficial qwen-asr). Se distribuye con 0,6B parámetros y un repositorio de 3,8 GB, e incluye variantes cuantizadas y formatos alternativos (W4, MLX q8, GGUF) publicadas por el mismo autor.

Su relevancia actual radica en la mejora declarada frente al modelo base y frente a alternativas de ASR para mandarín de Taiwán en varios conjuntos de evaluación públicos, además de una corrección específica del comportamiento ante silencios (evita generar frases inventadas cuando no hay voz). La licencia CC-BY-SA-4.0 permite uso comercial con obligación de compartir derivados bajo la misma licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_asr (transformer de reconocimiento del habla; misma arquitectura que el modelo base Qwen3-ASR-0.6B) |
| Parametros totales | 0,6B (según el ID del modelo y la documentación del autor; alcance del recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en este repositorio. El autor publica variantes separadas: W4 (4 bits) y GGUF (0,6 a 1,6 GB) |
| Idiomas soportados | zh (mandarín de Taiwán, chino tradicional) y en (inglés), con soporte de code-switching mandarín-inglés |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (variantes adicionales en GGUF y MLX) |

## Arquitectura y entrenamiento
El modelo es un ajuste fino del Qwen/Qwen3-ASR-0.6B de QwenLM. La model card indica que mantiene el mismo tamaño, arquitectura y ruta de inferencia que el modelo base. El tag `lora` presente en el repositorio sugiere que el ajuste se realizó mediante LoRA, aunque la model card no detalla la configuración de entrenamiento (rango, épocas, tasa de aprendizaje) en la información disponible.

El entrenamiento utiliza un conjunto de datos propio del autor (Maxkuo/Qwen3-ASR-zh-TW-train) junto con corpus públicos de mandarín de Taiwán, chino continental y evaluación de code-switching: Common Voice 19 zh-TW, NTUML2021 (ML2021_ASR_ST), ASCEND, TaiMECS, Common Voice 16 zh-CN y una muestra del dataset Taiwan-Tongues-ASR-CE. No se detalla el número de horas o tokens de audio utilizados, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en modelos ASR). El autor menciona una corrección específica del comportamiento en silencios, que reduce la generación de texto inventado cuando la entrada no contiene voz.

## Capacidades
- Transcripción de voz a texto en mandarín de Taiwán con salida preferente en chino tradicional.
- Reconocimiento de conversación con alternancia de código mandarín-inglés (code-switching), incluyendo vocabulario técnico y nombres propios en inglés dentro de frases en mandarín.
- Reconocimiento de inglés independiente.
- Manejo robusto de silencios: según el autor, no generó frases inventadas en 153 silencios reales bajo vLLM con fp8, frente al 6,5% del modelo base en las mismas condiciones.
- Sustitución directa del modelo base en los mismos pipelines (API compatible con OpenAI en vLLM, paquete qwen-asr).
- Soporte de decodificación acelerada mediante un modelo borrador complementario (Qwen3-ASR-0.6B-zh-TW-EchoDraft).
- No se documentan capacidades de visión, audio a texto con diarización, traducción ni tool calling.

## Casos de uso
- Transcripción de reuniones y llamadas en empresas taiwanesas: el modelo reconoce frases en mandarín con términos técnicos y nombres de producto en inglés intercalados, lo que evita errores sistemáticos de los modelos entrenados solo en chino continental.
- Subtitulado de contenido audiovisual en chino tradicional: adecuado para vídeos, pódcast y conferencias con acento taiwanés; el autor advierte que puede emitir caracteres simplificados en algunas entradas, por lo que conviene aplicar una conversión con OpenCC (s2tw) en la fase de postprocesado.
- Atención al cliente y call centers: transcripción por lotes o en tiempo real mediante vLLM con API compatible con OpenAI, integrándose en sistemas de análisis de calidad y resumen de llamadas.
- Actas de sesiones legislativas y administrativas: el autor ha evaluado el modelo con vídeo legislativo (Legislative Yuan IVOD) y reporta una tasa de error del 6,82% (solo sustituciones y eliminaciones), aunque Breeze-ASR-25 obtiene mejor resultado (5,50%) en ese dominio; el modelo es útil para borradores que se revisan manualmente.
- Investigación en ASR multilingüe y code-switching: el modelo y sus benchmarks (ASCEND, TaiMECS) permiten reproducir evaluaciones y entrenar variantes con el código publicado en GitHub.
- Despliegue en entornos sin GPU dedicada: las variantes GGUF (0,6 a 1,6 GB) y la variante MLX de 8 bits (0,8 GB) permiten inferencia en CPU, Windows, Linux y Apple Silicon; adecuado para portátiles y edge.
- Preprocesado de datos para LLM: transcripción masiva de corpus de audio taiwanés para alimentar pipelines de generación aumentada por recuperación (RAG) o análisis de sentimiento.

## Benchmarks y rendimiento
Los siguientes resultados están declarados por el autor (no verificados) en el model-index y la model card. Tasa de error en porcentaje: chino por carácter, inglés por palabra; cuanto menor, mejor.

| Conjunto de prueba | Este modelo | TEA-ASR-1.1-mini | Breeze-ASR-25 (1,5B) |
|---|---|---|---|
| Common Voice 19 zh-TW (5.013 enunciados) | 4,46 | 5,51 | 7,09 |
| NTUML2021 (subconjunto, 2.000 enunciados) | 5,78 | 8,72 | 8,66 |
| ASCEND (subconjunto, 439 enunciados) | 9,57 | 11,38 | 17,17 |
| GigaSpeechBench Mandarin (12 dominios) | 4,94 | 6,09 | 10,72 |
| Legislative Yuan IVOD (solo sustituciones y eliminaciones) | 6,82 | 8,97 | 5,50 |

Además, el autor reporta que en 153 silencios reales el modelo no generó frases inventadas bajo vLLM con fp8, mientras que el modelo base generó frases en el 6,5% de los casos bajo las mismas condiciones (0% con el paquete oficial qwen-asr en BF16).

## Requisitos de hardware
- VRAM estimada para inferencia en el repositorio principal (0,6B, pesos en safetensors): aproximadamente 1,3 a 1,9 GB según el formato. El autor indica 1,9 GB para la variante 0,6B en vLLM y 1,3 GB para la variante W4 (4 bits).
- Variantes ligeras: 0,8 GB para MLX q8 en Apple Silicon y 0,6 a 1,6 GB para GGUF (quantizaciones variables).
- GPU recomendadas: cualquier GPU NVIDIA con soporte de vLLM y capacidad de memoria igual o superior a la indicada; el tamaño permite ejecutar en GPUs de gama media y alta (por ejemplo, RTX 4090) con holgura.
- Cabe en GPU de consumo: sí, dadas las cifras de VRAM reportadas, aunque el fabricante no publica una lista de GPU validadas.
- Opciones de despliegue: vLLM (con soporte de Qwen3-ASR), paquete qwen-asr, llama.cpp o transcribe.cpp (GGUF), mlx-qwen3-asr (Apple Silicon).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER Common Voice 19 zh-TW | CER ASCEND | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-zh-TW (este) | 0,6B | No disponible | 4,46 | 9,57 | CC-BY-SA-4.0 | Hugging Face y derivados GGUF/MLX/W4 |
| TEA-ASR-1.1-mini | No disponible | No disponible | 5,51 | 11,38 | No disponible | No disponible |
| Breeze-ASR-25 | 1,5B | No disponible | 7,09 | 17,17 | No disponible | No disponible |
| Qwen/Qwen3-ASR-0.6B (base) | 0,6B | No disponible | No disponible | No disponible | No disponible en la información proporcionada | Hugging Face |

Los datos de TEA-ASR-1.1-mini y Breeze-ASR-25 provienen de la model card del autor y no han sido verificados. Breeze-ASR-25 obtiene mejor resultado que este modelo en el dominio legislativo (5,50 frente a 6,82).

## Limitaciones y advertencias
- Riesgo de alucinación en silencios y ruido: el autor reporta ausencia de frases inventadas en 153 silencios probados, pero no se han evaluado música, televisión ni voces de fondo.
- Salida en chino simplificado en algunas entradas: el modelo puede emitir caracteres simplificados; se recomienda postprocesar con OpenCC (s2tw) si se requiere chino tradicional estricto.
- Menor precisión que la versión 1.7B del mismo autor en dominios similares; para producción se recomienda evaluar ambas.
- En discurso legislativo, Breeze-ASR-25 supera a este modelo (CER 5,50 frente a 6,82), por lo que conviene revisar el dominio de uso concreto.
- Los benchmarks del model-index están marcados como no verificados (verified: false).
- Licencia CC-BY-SA-4.0: permite uso comercial, pero obliga a atribuir y a compartir obras derivadas bajo la misma licencia. Conviene revisar la compatibilidad con el producto antes de integrarlo.
- El tamaño de parámetros (0,6B) figura en el ID del modelo y la documentación, pero el recuento no está verificado; no debe inferirse el tamaño de los pesos a partir de esta cifra.
- No se documentan longitud de contexto máxima, cuantizaciones soportadas en el repositorio principal, ni datos de latencia/rendimiento.
- No se dispone de información sobre sesgos lingüísticos o demográficos más allá del ámbito declarado (mandarín de Taiwán e inglés).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Versión 1.7B: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW
- Variante W4: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-W4
- Variante MLX q8: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-mlx-q8
- Variante GGUF: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-GGUF
- Modelo borrador para decodificación: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-EchoDraft
- Demo comparativa (versión 1.7B): https://huggingface.co/spaces/Maxkuo/taiwan-mandarin-asr-comparison
- Metodología de fine-tuning y resultados: https://huggingface.co/spaces/Maxkuo/qwen3-asr-zh-tw
- Código en GitHub: https://github.com/maxkuo-gc/qwen3-asr-zh-tw
- README en chino tradicional del repositorio: https://github.com/maxkuo-gc/qwen3-asr-zh-tw/blob/main/README.zh-TW.md
- Qwen3-ASR oficial: https://github.com/QwenLM/Qwen3-ASR
- transcribe.cpp (GGUF): https://github.com/handy-computer/transcribe.cpp
- Dataset de entrenamiento: https://huggingface.co/datasets/Maxkuo/Qwen3-ASR-zh-TW-train
- Collegias de referencia: https://arxiv.org/abs/2109.01903, https://arxiv.org/abs/2210.15282, https://arxiv.org/abs/2410.17146
