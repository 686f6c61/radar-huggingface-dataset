# bench-labs/cagliostro-v3

## Resumen

cagliostro-v3 es un modelo de lenguaje decoder-only de 146.352.000 parámetros desarrollado por bench-labs, entrenado desde cero sobre 75.000 millones de tokens de datos abiertos de web, libros de texto sintéticos y matemáticas. Es el tercer modelo de la familia cagliostro y el primero en superar un índice de 26 en la métrica del Open SLM Leaderboard, una puntuación agregada que combina HellaSwag, ARC, PIQA y ArithMark-3.

El modelo emplea una arquitectura transformer con atención de consultas agrupadas (GQA) y una innovación propia denominada atenuación de subespacio entre cabezas, activación SwiGLU, normalización RMSNorm y codificación posicional RoPE con theta 100.000. Con 30 capas, tamaño oculto de 640 y un vocabulario BPE de 32.768 tokens, está diseñado explícitamente como modelo base sin ajuste por instrucciones, orientado a completar texto y servir como punto de partida para experimentación a pequeña escala.

Su relevancia actual radica en la eficiencia del entrenamiento: alcanza 26,55 de índice con solo 75.000 millones de tokens, frente a los 2 billones de SmolLM2-135M (27,13), lo que supone un 0,58 de diferencia con aproximadamente 27 veces menos datos. Todo el entrenamiento se completó en unos 9 días sobre una única GPU RTX 5090, un dato poco habitual en modelos de esta categoría y que lo convierte en una referencia útil para estudiar dinámicas de entrenamiento, mezclas de datos y programaciones de tasa de aprendizaje en modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA y atenuación de subespacio entre cabezas |
| Parametros totales | 146.352.000 (85,7% no de embedding) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float32; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (float32) y ONNX; requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 30 capas con tamaño oculto 640 y tamaño intermedio 1.536. Usa 10 cabezas de atención y 5 cabezas clave/valor (GQA), activación SwiGLU, RMSNorm con epsilon 1e-6, RoPE con theta 100.000, embeddings de entrada y salida atados y un tope de logits de 15,0. La clase `CagliostroForCausalLM` no forma parte de transformers, por lo que es obligatorio cargar el modelo con `trust_remote_code=True`. La innovación arquitectónica declarada es la "atenuación de subespacio entre cabezas" dentro de la atención, aunque la model card no detalla su formulación matemática.

El entrenamiento cubrió 75.000 millones de tokens en 762.939 pasos (98.304 tokens por paso) con AdamW (weight decay 0,01), precisión bfloat16 con pesos maestros en float32 y una programación warmup-stable-decay: 2.000 pasos de calentamiento, fase estable hasta el paso 648.498 con tasa de aprendizaje máxima constante y un cooldown de 114.441 pasos con decaimiento coseno hasta cero. Se ejecutó en una única RTX 5090 a un rendimiento de 90.000 a 103.000 tokens por segundo, en aproximadamente 9 días. La mezcla de datos cambia al inicio del cooldown: FineWeb-Edu deduplicado pasa del 43,7% al 37,0%, DCLM-Baseline del 28,3% al 5,0%, Cosmopedia v2 del 16,0% al 25,0%, FineMath 3+ del 5,0% al 15,0%, OpenMathInstruct-2 del 3,0% al 13,0% y SmolTalk del 2,0% al 5,0%; InfiWebMath 3+ (2,0%) desaparece en el cooldown. La proporción de matemáticas sube del 10% al 28%. Ninguna fuente supera las 0,4 épocas en toda la ejecución. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva y completado de texto en inglés; es un modelo base sin plantilla de chat ni ajuste por instrucciones.
- Razonamiento aritmético y matemático básico, reforzado por la subida de la proporción de matemáticas durante el cooldown (ArithMark-3 de 43,70 frente a los modelos comparables de su franja).
- Comprensión lectora y sentido común a nivel de múltiples opciones (HellaSwag, ARC, PIQA).
- Capacidad de conocimiento enciclopédico limitada por los 146 millones de parámetros y los 2.048 tokens de contexto.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, visión ni audio.
- Multilingüismo: únicamente inglés declarado.

## Casos de uso

- Investigación sobre eficiencia de entrenamiento: el modelo sirve como caso reproducible de programación warmup-stable-decay con cooldown y cambio de mezcla de datos, ya que la model card publica curvas de pérdida, índice durante el entrenamiento y el desglose exacto de la mezcla; útil para estudiar por qué la precisión zero-shot se deprime con tasa de aprendizaje constante.
- Prototipado rápido en una sola GPU de consumo: con 146 millones de parámetros en float32 (unos 585 MB de pesos) cabe holgadamente en cualquier GPU consumer moderna, lo que permite iterar en local sin infraestructura dedicada.
- Completado de texto y autocompletado en herramientas de desarrollo: al ser un modelo base, puede integrarse en editores o scripts para sugerencias de continuación sobre texto en inglés, siempre con validación humana.
- Generación de datos sintéticos a pequeña escala: puede usarse para producir borradores de texto en inglés que luego se filtren o se usen como material de arranque en pipelines de destilación.
- Evaluación comparativa de modelos pequeños: su índice de 26,55 y sus resultados por tarea lo convierten en una línea base útil para medir nuevos modelos sub-150M en el Open SLM Leaderboard.
- Experimentación educativa con arquitecturas transformer: la definición de la arquitectura está incluida en el repositorio y la atención con atenuación de subespacio entre cabezas puede estudiarse como variante didáctica de GQA.
- Fine-tuning específico de dominio: al ser un modelo base con licencia Apache 2.0, es un punto de partida razonable para ajuste supervisado en tareas de clasificación o generación acotadas en inglés.

## Benchmarks y rendimiento

Resultados zero-shot medidos con lm-evaluation-harness y el script ArithMark-3 del leaderboard sobre los pesos float32 del repositorio.

| Benchmark | Métrica | Puntuación |
|---|---|---:|
| HellaSwag | acc_norm | 42,51 |
| ARC-Easy | acc_norm | 54,88 |
| ARC-Challenge | acc_norm | 28,75 |
| PIQA | acc_norm | 67,46 |
| ArithMark-3 | acc_norm | 43,70 |
| Open SLM Index | agregado | 26,55 |

Comparativa publicada por el autor en el Open SLM Leaderboard:

| Modelo | Parámetros | Tokens de entrenamiento | Index |
|---|---:|---:|---:|
| SmolLM2-135M | 135M | 2T | 27,13 |
| cagliostro-v3 | 146M | 75B | 26,55 |
| SmolLM-135M | 135M | 600B | 25,74 |
| GPT-X2.5-135M | 135M | 75B | 25,17 |
| Haidass1.5-143M | 143M | 400B | 25,07 |
| BananaMind-2-Pro | 139M | 100B | 24,96 |

El autor señala que cagliostro-v3 supera en más de 4 puntos a los modelos mostrados en ArithMark-3, pero queda por detrás de MobileLLM-R1-140M-base (65,70) y palmer-006 (52,70) en esa misma prueba. En PIQA, GPT-X2.5-135M obtiene 69,42 frente a 67,46, y esa tarea es la de mayor peso en el índice (0,548 por punto), lo que explica la mayor parte de la distancia restante con SmolLM2-135M.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 585 MB solo para pesos, más memoria para activaciones y caché KV; en la práctica, menos de 2 GB para contextos de 2.048 tokens.
- VRAM estimada en cuantizaciones de 8 y 4 bits: no disponible, ya que no se publican pesos cuantizados; una conversión manual a 8 bits rondaría los 150 MB y a 4 bits unos 75 MB, sin datos oficiales de calidad.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el propio autor entrenó el modelo en una RTX 5090, y para inferencia basta con una RTX 3060, RTX 4060 o superior.
- Cabe en GPU de consumo: sí, en toda la gama actual, incluidas GTX 1660, RTX 3050 y equivalentes.
- Opciones de despliegue: transformers con `trust_remote_code=True` (vía oficial documentada); también se publican pesos ONNX. No se documenta soporte verificado de vLLM, llama.cpp, Ollama ni TGI, y la clase personalizada puede requerir trabajo adicional para integrarse en esos motores.
- Latencia y throughput: no se publican cifras de inferencia; solo se documenta el throughput de entrenamiento (90.000 a 103.000 tokens por segundo en una RTX 5090).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tokens de entrenamiento | Open SLM Index | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| cagliostro-v3 | 146M | 2.048 | 75B | 26,55 | Apache 2.0 | Hugging Face, pesos safetensors y ONNX |
| SmolLM2-135M | 135M | 8.192 | 2T | 27,13 | Apache 2.0 | Hugging Face, amplio ecosistema |
| SmolLM-135M | 135M | 2.048 | 600B | 25,74 | Apache 2.0 | Hugging Face |
| GPT-X2.5-135M | 135M | No disponible | 75B | 25,17 | No disponible | No disponible |

SmolLM2-135M es el competidor más directo: supera a cagliostro-v3 en 0,58 de índice y ofrece 8.192 tokens de contexto frente a 2.048, pero requiere aproximadamente 27 veces más tokens de entrenamiento. GPT-X2.5-135M iguala el presupuesto de 75B tokens y queda 1,38 puntos por debajo en el índice, aunque supera a cagliostro-v3 en PIQA.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones ni plantilla de chat: no debe esperarse que siga instrucciones ni mantenga diálogos; solo completa texto.
- Contexto muy corto (2.048 tokens), insuficiente para documentos largos, conversaciones multi-turno extensas o tareas de recuperación sobre corpus grandes.
- Solo inglés: no hay soporte declarado de castellano ni de otros idiomas, y el vocabulario BPE de 32.768 tokens está orientado al inglés.
- Riesgo elevado de alucinación y de afirmaciones factuales incorrectas, habitual en modelos de 146 millones de parámetros con 75.000 millones de tokens de entrenamiento.
- Rendimiento lopsided: fuerte en aritmética relativa a su franja, pero por detrás en PIQA, la tarea con mayor peso en el índice; no debe generalizarse el resultado agregado a todas las capacidades.
- Los datos de entrenamiento incluyen corpus web (FineWeb-Edu, DCLM-Baseline) sin filtrado documentado de sesgos, por lo que puede reproducir estereotipos y sesgos presentes en esas fuentes.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene auditar la implementación antes de usarla en producción.
- No se documentan pesos cuantizados oficiales ni soporte verificado en motores de inferencia de alto rendimiento (vLLM, llama.cpp, TGI), lo que limita el despliegue en producción.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero no hay garantías del autor sobre idoneidad ni exactitud.
- El repositorio ocupa 651,4 GB, un tamaño desproporcionado para 146 millones de parámetros en float32 (unos 585 MB); conviene revisar qué artefactos adicionales contiene antes de descargarlo completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bench-labs/cagliostro-v3
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Vídeo del autor en el repositorio: https://huggingface.co/bench-labs/cagliostro-v3/resolve/main/cagliostro-v3.mp4
- Dataset HuggingFaceTB/smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset mlfoundations/dclm-baseline-1.0: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset HuggingFaceTB/finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset nvidia/OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset HuggingFaceTB/smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
