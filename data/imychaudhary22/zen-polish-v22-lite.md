# imYChaudhary22/zen-polish-v22-lite

## Resumen

ZenPolish v2.2 Lite (rebautizado comercialmente como Kanso Koi 1.0) es un modelo especializado en la limpieza y formateo de transcripciones de voz a texto (dictado), desarrollado por BuilderHelm para la aplicación ZenVoice. No es un modelo de propósito general: toma la salida cruda de un sistema ASR y restaura puntuación, mayúsculas, elimina muletillas y falsos reinicios, aplica normalización inversa de texto (números, importes, fechas, horas, porcentajes, correos, URL y teléfonos) y repara la gramática sin alterar el significado.

Técnicamente se compone de una base cuantizada a 4 bits de Qwen3-1.7B (968 MB) más un adaptador LoRA en bf16 (70 MB) que se aplica en tiempo de inferencia, sin fusionar, porque la fusión degrada mediblemente el comportamiento (normalización de importes y eliminación de muletillas). El conjunto pesa unos 1,05 GB y está pensado para ejecutarse íntegramente en local sobre Apple Silicon mediante MLX, con un pico de memoria de 1,19 GB y 73 tok/s en un Apple M5.

Su relevancia radica en que demuestra que un ajuste LoRA pequeño sobre un modelo de 1.7B puede superar a un modelo de 4B en una tarea acotada de post-procesado de ASR: en la suite de 234 filas obtiene un WER del 9,9% frente al 17,2% de la variante de 4B y un exact match del 50,4% frente al 5,0% del Qwen3-1.7B sin ajustar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-1.7B) con adaptador LoRA sobre la base; inferencia con MLX |
| Parametros totales | 1,7B en la base Qwen3 (recuento del modelo base, no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en 4 bits (968 MB); adaptador LoRA en bf16 (70 MB) |
| Idiomas soportados | No disponibles (la model card no los declara; el entrenamiento usa corpus en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (base MLX 4-bit + adaptador LoRA en `adapters/`) |

## Arquitectura y entrenamiento

El modelo parte de `mlx-community/Qwen3-1.7B-4bit` y añade un adaptador LoRA de rango 32, alpha 64 y escala 2.0. El entrenamiento usó decaimiento coseno de 1e-4 a 1e-6 sin warmup, dropout de 0,05 y 3.500 iteraciones sobre un corpus de 90.000 pares procedente de 10 fuentes: pares de limpieza de dictado y ASR real, muletillas en mitad de frase de DisfluencySpeech, entonación interrogativa de Hansard y otras fuentes no detalladas en la información disponible.

La innovación principal es de despliegue, no de arquitectura: el adaptador se mantiene separado de la base y se carga en vivo con `LoRAContainer` (mlx-swift-lm) o `adapter_path` en mlx-lm. La model card advierte explícitamente de que fusionar el adaptador en los pesos daña el comportamiento, en particular la normalización inversa de importes y la eliminación de muletillas. La versión Lite sustituye la base de 6 bits de la versión original v2.2 (1,40 GB) por la base de 4 bits limpia sobre la que se entrenó el adaptador, con el adaptador en bf16 en lugar de fp32: 32% menos de tamaño, alrededor de un 40% más de velocidad de decodificación y mejor precisión.

## Capacidades

- Limpieza de dictado: restauración de puntuación y mayúsculas sobre texto ASR crudo.
- Eliminación de muletillas, tanto al inicio como en mitad de frase, y de falsos reinicios.
- Normalización inversa de texto (ITN): números, importes monetarios, fechas, horas, porcentajes, correos electrónicos, URL y números de teléfono.
- Reparación gramatical que preserva el significado y la redacción original del hablante.
- Adaptación de estilo: si se proporciona una línea `app:` en el prompt de sistema, ajusta mayúsculas y tono al contexto indicado.
- Generación de texto conversacional con plantilla de chat de Qwen3 y modo de razonamiento desactivable (`enable_thinking=False`).
- Ejecución completamente local y offline mediante MLX en Apple Silicon.
- No dispone de tool calling, capacidades de agente, visión, audio ni razonamiento multi-paso documentadas.

## Casos de uso

- Post-procesado de dictado en aplicaciones de escritorio: integrado en el pipeline de ZenVoice para Mac, el modelo transforma la salida del ASR en texto limpio con una latencia media de 0,23 s por dictado y un pico de memoria de 1,39 GB en el runtime de la aplicación.
- Procesado por lotes de transcripciones de reuniones: al aplicar ITN y puntuación sobre salidas de Whisper u otro ASR, se obtienen actas legibles sin revisión manual de fechas, importes y horas.
- Limpieza de notas clínicas o de campo dictadas: la reparación gramatical conservadora, con preservación del significado, permite convertir dictados rápidos en notas estructuradas sin reescritura semántica.
- Normalización de datos para pipelines downstream: la conversión de "two thousand five hundred dollars and fifty cents" a "$2,500.50" facilita la extracción posterior de entidades numéricas y monetarias.
- Transcripción de consultas con entonación interrogativa: el entrenamiento con datos de Hansard mejora la restauración de signos de interrogación en preguntas dictadas.
- Formateo condicionado por aplicación: la línea `app:` del prompt de sistema permite ajustar tono y mayúsculas según el destino (correo, chat, documento), útil en asistentes de escritura multimodo.
- Evaluación de calidad de ASR: al medir WER y exact match antes y después de la limpieza, el modelo sirve como referencia para comparar motores de reconocimiento de voz.

## Benchmarks y rendimiento

Suite de 500 dictados (`eval_v500`, control de fuga), decodificación greedy, Apple M5, MLX 0.32.2. "Original v2.2" es Kanso-Koi-0.9 en la revisión `53bd03b`:

| Metrica | Lite | Original v2.2 |
|---|---|---|
| WER | 5,5% | 6,7% |
| Exact match | 65,8% | 53,6% |
| Punct F1 | 0,863 | 0,759 |
| Sentence-start | 94,4% | 91,6% |
| Tamano del paquete | 1,05 GB | 1,55 GB |
| Memoria pico | 1,19 GB | 1,77 GB |
| Velocidad de decodificacion | 73 tok/s | 51 tok/s |

Runtime de la aplicación ZenVoice (mlx-swift-lm, eval_v500), con el original v2.2 entre paréntesis: WER 4,0% (4,7%), exact match 65,4% (43,2%), tiempo medio 0,23 s por dictado (0,27 s), memoria pico 1,39 GB (1,94 GB).

Suite de 234 filas con control de fuga, publicada para v2.2:

| Metrica | v2.2 | v3 (4B) | v2.1 | v2 | Qwen3-1.7B sin ajustar |
|---|---|---|---|---|---|
| WER | 9,9% | 17,2% | 12,6% | 30,5% | 11,0% |
| Exact match | 50,4% | 41,0% | 29,9% | 23,1% | 5,0% |
| Punct F1 | 0,832 | 0,750 | 0,573 | 0,649 | 0,634 |
| Casing acc | 98,3% | 95,6% | 97,0% | 92,4% | 96,3% |
| Sent-start | 90,9% | 80,7% | 86,2% | 62,1% | 74,9% |
| Hallucination | 0,0–7,2% | 10,8% | 7,2% | 23,0% | 0,9% |

Lite con el adaptador bf16 obtiene WER 9,7%, exact match 50,4% y Punct F1 0,831 en las mismas 234 filas.

## Requisitos de hardware

- VRAM equivalente (memoria unificada en Apple Silicon): 1,19 GB de pico en decodificación con MLX en M5; 1,39 GB de pico en el runtime completo de ZenVoice.
- GPU recomendadas: Apple M5 para las cifras publicadas; cualquier Apple Silicon con al menos 2 GB libres de memoria unificada debería poder cargarlo, aunque no se publican mediciones en otros chips.
- GPU de consumo NVIDIA/AMD: no soportadas por la librería MLX; no hay pesos GGUF ni versión para llama.cpp publicados en la información disponible.
- Despliegue: `mlx-lm` en Python (`load(path, adapter_path=...)`) y `mlx-swift-lm` con `LoRAContainer` en aplicaciones Swift para macOS. No hay soporte documentado para vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: 73 tok/s en decodificación greedy sobre Apple M5; 0,23 s de media por dictado en el pipeline de la aplicación.
- Advertencia de despliegue: cargar siempre base y adaptador por separado; no fusionar el LoRA en los pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (234 filas) | Exact match | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ZenPolish v2.2 Lite | 1,7B (4-bit) + LoRA | No disponible | 9,7% | 50,4% | Apache 2.0 | Hugging Face, MLX |
| Kanso Satori 1.0 (v3.2 4B) | 4B | No disponible | 17,2% (v3) | 41,0% (v3) | No disponible | Hugging Face, MLX |
| Qwen3-1.7B sin ajustar | 1,7B | No disponible | 11,0% | 5,0% | Apache 2.0 | Hugging Face, MLX |
| ZenPolish v2.1 | 1,7B | No disponible | 12,6% | 29,9% | No disponible | Hugging Face, MLX |

La comparativa se limita a variantes de la misma familia porque no hay datos de modelos externos de limpieza de dictado en la información disponible. El resultado más llamativo es que la variante Lite de 1,7B supera en WER y exact match a la variante de 4B, con menos de la mitad de tamaño.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; el corpus de entrenamiento es mayoritariamente en inglés, por lo que el comportamiento en castellano u otros idiomas no está evaluado.
- Riesgo de alucinación: la model card reporta una tasa de alucinación de entre 0,0% y 7,2% en la suite de 234 filas, superior al 0,9% del Qwen3-1.7B sin ajustar; en producción conviene validar el texto limpio en dominios sensibles.
- Idioma: los idiomas soportados no están declarados; la normalización inversa (importes, fechas, formatos) está entrenada para convenciones en inglés.
- Licencia: Apache 2.0, permisiva para uso comercial, con enlace a la licencia de Qwen3-1.7B; no obstante, el modelo está diseñado y validado para el pipeline de ZenVoice y no como modelo de propósito general.
- Fusión del adaptador: fusionar el LoRA en los pesos de la base daña mediblemente la normalización de importes y la eliminación de muletillas; debe cargarse en vivo.
- Plataforma: la librería MLX restringe la inferencia a Apple Silicon; no hay pesos GGUF ni safetensors estándar para CUDA.
- Contexto: la longitud de contexto no está declarada, lo que impide planificar dictados muy largos sin partir el texto en fragmentos.
- Adopción: 56 descargas y 0 likes en el momento de la consulta; es un modelo nicho con poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/imYChaudhary22/zen-polish-v22-lite
- Repositorio de BuilderHelm en Hugging Face: https://huggingface.co/BuilderHelm
- Variante de 4B (Kanso-Satori-1.0): https://huggingface.co/BuilderHelm/Kanso-Satori-1.0
- Revisión original v2.2 (Kanso-Koi-0.9): https://huggingface.co/BuilderHelm/Kanso-Koi-0.9
- Modelo base: https://huggingface.co/mlx-community/Qwen3-1.7B-4bit
- Licencia de Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
- Página de ZenVoice: https://getzenvoice.com
- Descarga de ZenVoice para Mac: https://getzenvoice.com/download
