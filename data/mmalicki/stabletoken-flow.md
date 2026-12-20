# mmalicki/stabletoken-flow

## Resumen

StableToken Flow es un modelo de destilación en PyTorch desarrollado por el usuario mmalicki que implementa un estudiante neuronal para convertir características acústicas nativas de FARGAN (20 dimensiones a 100 Hz) en 13 bits StableToken a 25 Hz, y reconstruir las características de 100 Hz a partir de esos bits. El modelo resuelve el problema de compresión y reconstrucción de representaciones acústicas para síntesis de voz en streaming, con una arquitectura causal que permite inferencia en tiempo real con una mirada hacia delante (lookahead) de 360 ms.

El estudiante tiene 4.735.646 parámetros totales, incluyendo una cabeza de proyección usada solo durante el entrenamiento. La arquitectura se basa en bloques de acoplamiento aditivo causal compartidos entre las dos direcciones (codificación y decodificación), con adaptadores de entrada y salida causales. El modelo está entrenado sobre el dataset EN500, que contiene características derivadas de LibriSpeech, AMI y VoxPopuli, y está pensado para integrarse en pipelines de síntesis de voz donde la generación de forma de onda FARGAN es externa.

Es relevante ahora porque propone una representación discreta compacta (13 bits por token a 25 Hz, 325 bits/s de carga útil empaquetada) para características acústicas, con un enfoque de destilación que combina pérdidas de bits duros, proyecciones continuas del profesor y reconstrucción acústica, todo con restricciones de causalidad y ventana de historia limitada (74 tokens) que lo hacen apto para despliegue en streaming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloques de acoplamiento aditivo causal compartidos entre codificador y decodificador, con adaptadores causales de entrada y salida |
| Parametros totales | 4.735.646 (incluye cabeza de proyección solo para entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Historia acotada de 74 tokens; lookahead de 6 tokens (240 ms) en codificación y 3 tokens (120 ms) en decodificación; lookahead total 360 ms |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en PyTorch .pt; no se mencionan formatos cuantizados) |
| Idiomas soportados | No disponible explícitamente; el dataset de entrenamiento es EN500 (inglés, derivado de LibriSpeech, AMI y VoxPopuli) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (.pt: last.pt, best.pt) |

## Arquitectura y entrenamiento

El modelo es un estudiante de destilación que mapea 20 características nativas de FARGAN a 100 Hz hacia 13 bits StableToken a 25 Hz, y reconstruye las características de 100 Hz desde esos bits. Las dos direcciones comparten diez bloques de acoplamiento aditivo causal, y solo estos bloques son invertibles. El codificador agrupa cuatro tramas en 80 canales y usa un adaptador de 192 canales con seis tokens futuros; la ruta inversa toma bits con signo a través de su propio adaptador con tres tokens futuros. Ambas direcciones usan historia acotada (74 tokens suficientes) y adaptadores de salida causales. La reconstrucción acústica a partir de IDs duros es con pérdida y no tiene canal lateral de hablante ni de tono.

El entrenamiento usa el dataset EN500 (revisión fijada en corpus.py), con una ejecución de referencia en PyTorch 2.8 sobre una RTX 4090 de 24 GB con BF16. El schedule de referencia usa 16 épocas, batch size 64, semilla 42, AdamW, weight decay 0.01, clipping de gradiente a 1, warmup lineal de 800 pasos hasta 0.00045 y decaimiento coseno hasta 0.000045. La función objetivo combina BCE de bits duros por token válido, 0.20 veces Smooth L1 sobre las 65 proyecciones continuas del profesor y 0.32 veces la pérdida de reconstrucción acústica. La reconstrucción añade error BFCC normalizado, 0.35 veces error de pitch ponderado por correlación, 0.15 veces error de correlación y 0.25 veces error de diferencia primera de BFCC, todos Smooth L1 con beta 0.5. La rama inversa comienza con IDs ground-truth duros y, entre los pasos 800 y 4.800, la fracción de enunciados decodificados a partir de predicciones duras del estudiante sube hasta el 30%, con gradiente straight-through escalado que conecta la reconstrucción con el codificador. La selección de checkpoint usa validación (exact token accuracy) excluyendo el split de test.

## Capacidades

- Conversión de características acústicas FARGAN (20 dimensiones a 100 Hz) a tokens discretos StableToken (13 bits a 25 Hz).
- Reconstrucción de características acústicas de 100 Hz a partir de tokens StableToken discretos.
- Inferencia en streaming con estado causal y ventana de historia acotada (74 tokens).
- Codificación y decodificación con lookahead configurable (6 y 3 tokens futuros respectivamente).
- Empaquetado de tokens en payload de 325 bits/s antes de framing, con cada token como entero en [0, 8191] en orden LSB primero.
- Soporte de entrenamiento con currículo de decodificación (de IDs ground-truth a predicciones propias).
- No se mencionan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Compresión de características acústicas para transmisión de voz en streaming: el modelo convierte características FARGAN de 100 Hz en un flujo de bits de 325 bits/s, adecuado para enlaces de bajo ancho de banda donde el vocoder FARGAN se ejecuta en el receptor.
- Integración en pipelines de síntesis de voz con vocoder externo: el modelo reconstruye características de 100 Hz que alimentan a un vocoder FARGAN, permitiendo separar la representación compacta de la generación de forma de onda.
- Investigación en destilación de representaciones acústicas discretas: el modelo sirve como referencia para estudiar el compromiso entre tasa de bits, lookahead y calidad de reconstrucción en tareas de tokenización de audio.
- Evaluación de arquitecturas invertibles causales: los bloques de acoplamiento aditivo compartidos entre codificador y decodificador permiten estudiar la invertibilidad parcial y el uso de gradientes straight-through en destilación.
- Prototipado de codecs neuronales de voz de baja tasa: los 13 bits por token a 25 Hz (325 bits/s) ofrecen un punto de partida para codecs de voz extremadamente compactos.
- Reproducción de experimentos de entrenamiento con currículo: el schedule y la mezcla de rutas (teacher IDs y predicciones propias) permiten reproducir y comparar estrategias de destilación en un entorno de una sola GPU de 24 GB.
- Análisis de latencia y lookahead en sistemas de voz en tiempo real: el modelo permite medir el impacto de 240 ms y 120 ms de lookahead en la latencia total del pipeline, aunque el autor indica que la latencia de navegador y audio no se ha medido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona métricas de validación (exact token accuracy, recon y loop_recon) pero no proporciona valores numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 4,7 M de parámetros, el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer, pero no se proporciona una cifra concreta.
- GPU recomendadas: el entrenamiento de referencia usa una RTX 4090 de 24 GB con BF16; para inferencia no se especifican GPU recomendadas.
- Cabe en GPU consumer: sí, por el tamaño reducido del modelo (4,7 M de parámetros), aunque no se detalla el modelo mínimo.
- Opciones de despliegue: PyTorch (código de referencia con `model.py`, `stream.py`, `test_model.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el autor indica que la latencia de navegador y audio no se ha medido, y que hay que contabilizar por separado el extractor de características, el batching, el cómputo, el transporte y el vocoder. La recolección de un grupo tarda hasta 40 ms.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (tokenizadores acústicos discretos o estudiantes de destilación FARGAN) con datos de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La reconstrucción acústica a partir de IDs duros es con pérdida y no tiene canal lateral de hablante ni de tono.
- Las métricas de validación (recon y loop_recon) miden características, no calidad perceptual de audio.
- El modelo no incluye generación de forma de onda; el vocoder FARGAN es externo.
- La latencia de navegador y audio no se ha medido; hay que contabilizar por separado extractor de características, batching, cómputo, transporte y vocoder.
- La recolección de un grupo tarda hasta 40 ms, lo que afecta al presupuesto de latencia en streaming.
- El lookahead total es de 360 ms (240 ms en codificación y 120 ms en decodificación), lo que limita la aplicabilidad en escenarios de latencia ultrabaja.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial.
- Los idiomas soportados no están disponibles explícitamente; el dataset de entrenamiento es EN500 (inglés).
- La rama inversa se entrena con una fracción creciente de predicciones propias (hasta el 30%), lo que puede introducir degradación acumulada en bucle cerrado.
- El checkpoint best.pt solo está disponible a partir de la época 1; durante la primera época debe usarse last.pt.
- No se han publicado resultados de benchmarks ni comparativas con modelos similares.
- El modelo se distribuye como código y checkpoints PyTorch (.pt), sin formatos cuantizados ni integración con runtimes de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmalicki/stabletoken-flow
- Checkpoints (runs/en500): https://huggingface.co/mmalicki/stabletoken-flow/tree/main/runs/en500
- Dataset EN500: https://huggingface.co/datasets/mmalicki/stabletoken-fargan-en500
- Baseline EN500 (train_en500.py): https://huggingface.co/mmalicki/stabletoken-students/blob/main/train_en500.py
- Licencia CC BY 4.0 (referenciada para el dataset): https://creativecommons.org/licenses/by/4.0/
