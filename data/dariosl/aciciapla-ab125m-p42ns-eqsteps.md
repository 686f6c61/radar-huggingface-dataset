# DarioSL/aciciapla-ab125m-p42ns-eqsteps

## Resumen

aciciapla-ab125m-p42ns-eqsteps es un modelo de lenguaje de 135 millones de parámetros desarrollado por DarioSL como parte de un experimento de investigación controlado (E-008) sobre comparación de tokenizadores. No es un asistente ni un modelo destinado a producción: es una de las ramas de un test A/B en el que varios modelos comparten arquitectura y receta de entrenamiento idénticas y difieren únicamente en el tokenizador, de modo que las diferencias en bits por byte (BPB) puedan atribuirse de forma limpia al tokenizador empleado.

El modelo sigue una arquitectura transformer decoder de estilo Llama escrita desde cero, con 12 capas, dimensión oculta de 768, 12 cabezas de atención, MLP SwiGLU, RMSNorm y embeddings de entrada/salida atados, con una ventana de contexto de 2048 tokens y un vocabulario de 65.536 entradas. Se entrenó durante una única pasada sobre aproximadamente 4.000 millones de bytes de texto en polaco, inglés, código, trazas de agentes y matemáticas, lo que equivale a unos 946,5 millones de tokens por ejecución.

Su relevancia es estrictamente metodológica: sirve para estudiar cómo afecta la elección del tokenizador al rendimiento por byte en un presupuesto de datos fijado en bytes, no en tokens. Se publican dos semillas (seed 1 en la raíz del repositorio y seed 2 en el subdirectorio `seed2/`) con los pesos convertidos a formato Hugging Face y los checkpoints originales de entrenamiento. No ha recibido ajuste por instrucciones ni alineamiento de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (RMSNorm, RoPE, SwiGLU, embeddings atados, sin sesgos, MHA sin GQA) |
| Parametros totales | 135.285.504 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors fp32; no se documentan cuantizaciones) |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (Hugging Face) y `final.pt` (checkpoint original de PyTorch) |

Otras especificaciones: d_model 768, 12 capas, 12 cabezas, d_ff 2048, vocabulario 65.536, RoPE theta 10.000, RMSNorm eps 1e-5. De los 135,3 M de parámetros, 84.953.856 están fuera de la matriz de embeddings y 50.331.648 corresponden a embeddings compartidos con la capa de salida. Tamaño del repositorio: 2,2 GB.

## Arquitectura y entrenamiento

El modelo es un decoder autorregresivo escrito desde cero en `original/model.py`, con normalización RMSNorm, embeddings rotatorios con theta 10.000, activación SwiGLU en el MLP, atención multi-cabeza clásica (sin grouped-query attention), sin términos de sesgo y con la matriz de embeddings de entrada atada a la proyección de salida. La conversión a Hugging Face dividió las matrices fusionadas `qkv` y `gate_up` en `q_proj/k_proj/v_proj` y `gate_proj/up_proj`; la convención de RoPE coincide con `rotate_half` de Hugging Face, por lo que no fue necesario permutar pesos de q/k. La verificación en fp32 sobre CPU frente al modelo original arroja una diferencia máxima absoluta de logits de 2,6e-05 (seed 1) y 2,3e-05 (seed 2), con argmax idéntico en todas las posiciones.

El entrenamiento consistió en una sola época sobre 4.000.043.782 bytes de texto con la siguiente composición por bytes: polaco 35 % (FineWeb-2 `pol_Latn` al 65 % y FinePDFs-edu `pol_Latn` al 35 %), inglés 28 % (FineWeb-Edu), código 25 % (The Stack smol-xl, 25 lenguajes tras filtro de licencia permisiva y longitud), trazas de agentes 7 % (trayectorias de SWE-agent) y matemáticas 5 % (FineMath 4+). Los documentos se deduplicaron por hash y se filtraron por longitud; el texto de evaluación (3 MB por dominio) procede de ficheros distintos a los de entrenamiento. Se usó AdamW (betas 0,9/0,95, weight decay 0,1 sin decaimiento en embeddings ni normas), LR pico 6e-4, warmup lineal del 2 % seguido de coseno hasta el 10 % del pico, clipping de gradiente 1,0, 131.072 tokens por paso (64 secuencias de 2048), autocast bf16 sobre A100 y dos semillas. Esta rama concreta registra un BPB ponderado de 1,0317 (seed 1) y 1,0343 (seed 2), con 7.221 pasos por ejecución y 3,819 bytes por token sobre el texto de entrenamiento. Los documentos se empaquetan como `[BOS] + tokens` sin padding.

## Capacidades

- Generación de texto autorregresiva en polaco e inglés, con capacidad limitada por el tamaño y el entrenamiento breve.
- Modelado de código en 25 lenguajes de programación presentes en The Stack smol-xl.
- Exposición a texto matemático (FineMath 4+) y a trazas de agentes (SWE-agent), sin que ello implique habilidades de razonamiento fiables.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad funcional.
- Capacidades multilingües: limitadas a polaco e inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- No ha recibido ajuste por instrucciones ni alineamiento de seguridad.

## Casos de uso

- Investigación sobre tokenizadores: el modelo sirve como una de las ramas de un test A/B controlado para medir el efecto del tokenizador en bits por byte, manteniendo arquitectura, datos y receta constantes.
- Reproducción de experimentos de scaling a pequeña escala: con 135 M de parámetros y una receta documentada paso a paso, permite reproducir curvas de pérdida y comparar configuraciones en hardware asequible.
- Estudio de mezclas de datos multilingües: la composición por bytes (polaco 35 %, inglés 28 %, código 25 %, agentes 7 %, matemáticas 5 %) permite analizar el efecto de la proporción de cada dominio en el BPB por dominio.
- Evaluación de pipelines de conversión de checkpoints: el repositorio incluye el checkpoint original, el código que define el modelo y los pesos convertidos a Hugging Face, lo que lo convierte en un caso de prueba para validar conversiones con diferencias de logits del orden de 1e-05.
- Docencia y formación en entrenamiento de LLM: la receta completa (AdamW, warmup, coseno, empaquetado de documentos, presupuesto en bytes) es un ejemplo didáctico de un ciclo de entrenamiento reproducible.
- Pruebas de infraestructura de inferencia: al ser un `LlamaForCausalLM` estándar de 135 M, sirve para validar despliegues con vLLM, TGI o llama.cpp y comprobar la paridad numérica entre backends.
- Análisis de sesgos y seguridad en modelos sin alineamiento: útil para estudiar el comportamiento de salidas no filtradas en un entorno controlado de investigación.

## Benchmarks y rendimiento

Los únicos resultados publicados son métricas de entrenamiento internas del experimento E-008 (BPB ponderado sobre el texto de evaluación del corpus), no benchmarks estándar:

| Metrica | Seed 1 | Seed 2 |
|---|---|---|
| BPB ponderado | 1,0317 | 1,0343 |
| Pasos de entrenamiento | 7.221 | 7.221 |
| Tokens entrenados | 946,5 M | 946,5 M |
| Bytes por token (texto de entrenamiento) | 3,819 | 3,819 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 540 MB solo para pesos (135,3 M de parámetros × 4 bytes), más activaciones y caché KV; en la práctica cabe holgadamente en cualquier GPU consumer.
- En bf16/fp16: aproximadamente 270 MB de pesos; en cuantización de 8 bits, unos 135 MB; en 4 bits, unos 68 MB (estimaciones a partir del recuento de parámetros, no documentadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100, RTX 4090, RTX 3090, RTX 3060 o incluso CPU son suficientes. El autor entrenó con A100 en bf16.
- Cabe en cualquier GPU consumer y en CPU; la inferencia en CPU con llama.cpp es viable para textos cortos.
- Opciones de despliegue: transformers (probado por el autor en fp32 sobre CPU), text-generation-inference (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`), llama.cpp/Ollama si se convierte a GGUF (no documentado), vLLM (compatible al ser un `LlamaForCausalLM` estándar, no verificado por el autor).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| aciciapla-ab125m-p42ns-eqsteps | 135,3 M | 2048 | pl, en | MIT | Investigación de tokenizadores |
| SmolLM-135M (HuggingFaceTB) | 135 M | 2048 | en (principalmente) | Apache 2.0 | Modelo pequeño de propósito general |
| GPT-2 small | 124 M | 1024 | en | MIT | Referencia histórica de decoder |
| Qwen2.5-0.5B | 494 M | 32.768 | multilingüe | Apache 2.0 | Modelo pequeño instruido |

La comparación con SmolLM-135M y GPT-2 small es la más directa por tamaño y arquitectura (decoder estilo Llama el primero, GPT-2 el segundo), pero ninguno de ellos está pensado como rama de un experimento de tokenizadores ni se ha entrenado con la misma mezcla de datos. No se dispone de comparaciones de rendimiento publicadas entre este modelo y las alternativas en benchmarks estándar.

## Limitaciones y advertencias

- No es un asistente: no ha recibido ajuste por instrucciones ni alineamiento, por lo que las respuestas pueden ser erróneas, repetitivas u ofensivas.
- Entrenamiento muy breve (una época, 946,5 M de tokens) y tamaño reducido (135 M), lo que limita severamente la calidad y la coherencia de las generaciones.
- Riesgo elevado de alucinación y de degeneración en la salida, especialmente en generaciones largas.
- Ventana de contexto de solo 2048 tokens.
- Cobertura lingüística limitada a polaco e inglés; no hay soporte documentado de castellano.
- Sin ajuste de seguridad: no debe desplegarse en aplicaciones orientadas a usuarios finales.
- La licencia MIT permite uso comercial, pero el modelo no es apto para producción por su calidad y ausencia de alineamiento.
- El tokenizador no añade BOS automáticamente: es necesario prefijar `bos_token_id` (65281) manualmente para replicar las condiciones de entrenamiento.
- `eos_token_id` en la configuración del modelo apunta a 65281 (`<|bos|>`) porque los documentos se separaban con BOS en entrenamiento; el tokenizador conserva `<|eot|>` (65280) como eos, lo que puede provocar comportamientos inesperados si no se gestiona explícitamente.
- El corpus de entrenamiento no se redistribuye; solo se describen los manifiestos y especificaciones en el repositorio de experimentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DarioSL/aciciapla-ab125m-p42ns-eqsteps
- Repositorio de código y write-up del experimento: https://github.com/DarioRSL/tokenizer-pl-en-4b
- Dataset con los resultados crudos de todos los experimentos: `DarioSL/aciciapla-experiments` (https://huggingface.co/datasets/DarioSL/aciciapla-experiments)
