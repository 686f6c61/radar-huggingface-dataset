# imYChaudhary22/zen-polish-v32-4bit

## Resumen

Zen Polish v3.2 4-bit es un modelo de lenguaje especializado en la limpieza y el formateo de texto dictado, es decir, en transformar la salida cruda de un sistema de reconocimiento automático del habla (ASR) en texto escrito correcto. Lo desarrolla BuilderHelm (ZenVoice) y se distribuye bajo el identificador `imYChaudhary22/zen-polish-v32-4bit`, aunque su nombre canónico en la familia es Kanso Satori 1.0. El modelo parte de Qwen3-4B-Instruct-2507, sobre el que se aplicó un ajuste LoRA y una cuantización de 4 bits con la técnica DWQ (distilled weight quantization).

La tarea que resuelve es concreta y acotada: restaurar puntuación y mayúsculas, eliminar muletillas y falsos arranques, aplicar normalización inversa de texto (números, importes, fechas, horas, porcentajes, correos, URL y teléfonos) y reparar la gramática sin alterar el significado ni las palabras del hablante. Está pensado para ejecutarse íntegramente en local sobre Apple Silicon mediante MLX, con un peso de 2,26 GB y unos 47 tokens por segundo en un Apple M5.

Su relevancia actual radica en que demuestra que un modelo de 4.000 millones de parámetros, cuantizado a 4 bits, puede igualar en precisión a su versión bf16 sin adaptador adicional y con un consumo de memoria contenido, lo que lo hace viable para aplicaciones de dictado en dispositivo. La ventana de contexto entrenada es de 1.024 tokens, suficiente para dictados de extensión media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Instruct-2507), ajuste LoRA fusionado y cuantizado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | 4 bits DWQ (distilled weight quantization); existe variante de 3 bits DWQ |
| Idiomas soportados | no disponible (la model card no los declara; hereda los del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX) |
| Tamano de pesos | 2,26 GB (4 bits) |
| Modelo base | BuilderHelm/Kanso-Satori-1.0-bf16 (a su vez derivado de Qwen3-4B-Instruct-2507) |
| Libreria | mlx |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 4.000 millones de parámetros basado en Qwen3-4B-Instruct-2507. Sobre esa base se entrenó un adaptador LoRA de rango 32, alpha 64 y escala 2,0, con dropout 0,05, aplicado a las 36 capas y a todos los módulos lineales. El entrenamiento usó un schedule de decaimiento coseno de 1e-4 a 1e-6 durante 3.400 pasos, con batch de 2, 3.500 iteraciones, longitud máxima de 1.024 y gradient checkpointing. El adaptador se fusionó posteriormente en los pesos bf16, dando lugar a `Kanso-Satori-1.0-bf16`.

La innovación técnica principal es la cuantización DWQ (distilled weight quantization), que ajusta las escalas de cuantización para que la distribución de tokens del modelo de 4 bits coincida con la del modelo bf16 sobre los prompts de entrenamiento de Kanso. El resultado es un modelo plano, sin adaptador que cargar, cuya precisión es equivalente a la de la versión sin cuantizar. Un detalle crítico de uso es que el modelo se entrenó con un bloque think vacío al inicio de cada respuesta, por lo que debe emplearse la plantilla `chat_template.jinja` incluida en el repositorio; con la plantilla estándar de Qwen3-4B-Instruct-2507 el primer token se vuelve impredecible y las compilaciones de menor precisión pueden desviarse hacia tokens de tool call.

## Capacidades

- Limpieza de dictado: restauración de puntuación y mayúsculas en texto ASR crudo.
- Eliminación de muletillas, tanto al inicio como en mitad de frase.
- Eliminación de falsos arranques (repeticiones y reformulaciones incompletas).
- Normalización inversa de texto: números, importes monetarios, fechas, horas, porcentajes, correos electrónicos, URL y números de teléfono.
- Reparación gramatical que preserva el significado y las palabras del hablante.
- Adaptación de mayúsculas y tono al contexto de aplicación indicado mediante una línea `app:`.
- Generación de texto conversacional (pipeline text-generation).
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido; el bloque think se usa vacío por diseño.

## Casos de uso

- Dictado en dispositivo para aplicaciones de notas: el modelo transforma la transcripción ASR en texto con puntuación y mayúsculas correctas, con un coste medio de 0,32 s por dictado y un pico de memoria de 2,65 GB en el pipeline de la app ZenVoice.
- Correo y mensajería por voz: convierte expresiones habladas como "arroba" o "punto" en direcciones de correo y URL reales, y restaura fechas y horas en su forma escrita, gracias a su normalización inversa de texto.
- Redacción de actas y apuntes de reunión: elimina muletillas y falsos arranques de transcripciones largas de hasta 1.024 tokens, dejando un texto limpio listo para revisión.
- Integración en pipelines de ASR existentes: se puede encadenar como postprocesador de cualquier motor de reconocimiento de voz, ya que su única entrada es texto y su salida es texto limpio.
- Aplicaciones de accesibilidad: personas con movilidad reducida que dictan en lugar de teclear obtienen texto publicable sin correcciones manuales, ejecutándose todo en local sin enviar audio ni transcripciones a la nube.
- Asistentes de escritura en macOS: al ejecutarse con MLX sobre Apple Silicon y pesar 2,26 GB, puede empaquetarse dentro de una app de escritorio con inferencia totalmente offline.
- Formateo contextual por aplicación: la línea `app:` permite ajustar mayúsculas y tono según si el texto va a un cliente de correo, un chat o un editor de documentos.

## Benchmarks y rendimiento

Resultados con decodificación greedy en Apple M5 con MLX 0.32.2. El conjunto eval_v500 contiene 500 dictados con control de fuga de datos y un máximo de 200 tokens.

| Metrica | v3.2 4-bit DWQ | v3.2 3-bit DWQ | v2.2 Lite (1.7B) | v3.1 (4B anterior) |
|---|---|---|---|---|
| WER | 4,7% | 4,7% | 5,5% | 13,3% |
| Exact match | 67,2% | 64,2% | 65,8% | 49,8% |
| Punct F1 | 0,859 | 0,838 | 0,863 | 0,772 |
| Sentence-start | 95,1% | 93,4% | 94,4% | 82,3% |
| Pesos | 2,26 GB | 1,76 GB | 1,05 GB | 2,26 GB |
| Velocidad de decodificacion | 47 tok/s | 58 tok/s | 73 tok/s | 47 tok/s |

Datos retenidos de v2.2 (500 filas no usadas ni en entrenamiento ni en DWQ):

| Metrica | v3.2 4-bit DWQ | v3.2 3-bit DWQ | v2.2 Lite | v3.1 |
|---|---|---|---|---|
| WER | 8,0% | 9,0% | 8,9% | 26,9% |
| Exact match | 40,6% | 37,0% | 37,0% | 10,4% |

Dictados medios (150 dictados de 50 a 99 palabras, máximo 400 tokens):

| Metrica | v3.2 4-bit DWQ | v3.2 3-bit DWQ | v2.2 Lite | v3.1 |
|---|---|---|---|---|
| WER | 10,3% | 15,1% | 11,0% | 13,9% |
| Punct F1 | 0,815 | 0,796 | 0,795 | 0,695 |

En el runtime de la app ZenVoice (mlx-swift-lm, eval_v500), el modelo obtiene WER del 3,9% y exact match del 64,6%, frente al 4,0% y 65,4% de Lite, con 0,32 s de media por dictado y 2,65 GB de pico de memoria. Frente a Lite, la ganancia en exact match del modelo de 4 bits es de +3,6 puntos (IC 95%: +0,4 a +6,8).

## Requisitos de hardware

- VRAM o memoria unificada estimada: 2,26 GB de pesos en 4 bits; pico de 2,65 GB medido en el pipeline de la app.
- Hardware objetivo: Apple Silicon (MLX), probado en Apple M5. No se distribuyen pesos GGUF ni versiones para CUDA.
- GPU consumer: cabe en cualquier Mac con Apple Silicon y memoria unificada suficiente; no está pensado para GPU NVIDIA ni AMD.
- Despliegue: `mlx_lm` en Python o `mlx-swift-lm` en Swift. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 47 tok/s en decodificación con Apple M5; 0,32 s de media por dictado en el pipeline de la app.
- Requisito de plantilla: es obligatorio usar el `chat_template.jinja` incluido, con el bloque think vacío al inicio de la respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (eval_v500) | Exact match | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Zen Polish v3.2 4-bit DWQ | 4,0B | 1.024 | 4,7% | 67,2% | Apache 2.0 | MLX, safetensors |
| Zen Polish v3.2 3-bit DWQ | 4,0B | 1.024 | 4,7% | 64,2% | Apache 2.0 | MLX, safetensors |
| Kanso Koi 1.0 (v2.2 Lite) | 1,7B | no disponible | 5,5% | 65,8% | Apache 2.0 | MLX |
| Zen Polish v3.1 (4B anterior) | 4,0B | no disponible | 13,3% | 49,8% | Apache 2.0 | MLX |

La comparación con alternativas de propósito general (Qwen3-4B-Instruct-2507 sin ajustar u otros modelos de limpieza de dictado) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de tarea única: no es un asistente general; fuera del formateo de dictado su comportamiento no está validado.
- Contexto limitado a 1.024 tokens: los dictados muy largos deben fragmentarse.
- Idiomas no declarados: la model card no especifica qué lenguas soporta; hereda las del modelo base, pero no hay garantía documentada para el castellano.
- Dependencia estricta de la plantilla de chat: usar la plantilla estándar de Qwen3 puede provocar desviaciones hacia tokens de tool call, especialmente en la variante de 3 bits.
- Riesgo de alucinación: como todo modelo generativo, puede introducir cambios no solicitados en el texto; la reparación gramatical debe revisarse en contextos sensibles.
- Sesgos: no se documentan sesgos conocidos, pero al derivar de Qwen3-4B-Instruct-2507 puede heredar los de su modelo base.
- Licencia Apache 2.0: permite uso comercial, pero la licencia enlazada remite a la de Qwen3-4B-Instruct-2507, por lo que conviene verificar las condiciones del modelo base.
- Solo MLX: no hay pesos GGUF, ONNX ni versiones para CUDA, lo que limita el despliegue fuera del ecosistema Apple.
- Sin datos de benchmarks en idiomas distintos del inglés ni en dominios especializados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/imYChaudhary22/zen-polish-v32-4bit
- Modelo base bf16: https://huggingface.co/BuilderHelm/Kanso-Satori-1.0-bf16
- Organización BuilderHelm en Hugging Face: https://huggingface.co/BuilderHelm
- Página de ZenVoice: https://getzenvoice.com
- Descarga de ZenVoice para Mac: https://getzenvoice.com/download
- Licencia del modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
