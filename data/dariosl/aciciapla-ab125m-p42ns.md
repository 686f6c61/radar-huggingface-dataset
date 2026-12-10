# DarioSL/aciciapla-ab125m-p42ns

## Resumen

aciciapla-ab125m-p42ns es un modelo de lenguaje de 135 millones de parámetros desarrollado por DarioSL como parte de un experimento de investigación controlado (E-008) cuyo objetivo es aislar el efecto del tokenizador sobre la calidad del modelado del lenguaje. Se trata de una de las ramas de un test A/B en el que varios modelos comparten arquitectura y receta de entrenamiento idénticas y difieren únicamente en el tokenizador, de modo que las diferencias en bits por byte (BPB) puedan atribuirse de forma limpia a esa variable.

El modelo emplea una arquitectura decoder estilo Llama escrita desde cero (RMSNorm, RoPE, SwiGLU, embeddings atados, atención multi-cabeza sin GQA), con 768 dimensiones ocultas, 12 capas, 12 cabezas y una ventana de contexto de 2048 tokens. Se entrenó durante una sola pasada sobre aproximadamente 4.000 millones de bytes de texto en polaco (35%), inglés (28%), código (25%), trazas de agentes (7%) y matemáticas (5%).

Es relevante ahora como artefacto de investigación reproducible: la model card documenta con precisión el corpus, la receta, los hashes del tokenizador y las diferencias de logits frente al checkpoint original. No es un asistente ni está pensado para producción: no ha recibido ajuste por instrucciones ni alineamiento de seguridad, y el propio autor advierte de que las salidas pueden ser erróneas, repetitivas u ofensivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (RMSNorm, RoPE theta 10.000, SwiGLU, embeddings atados, sin biases, atención multi-cabeza sin GQA) |
| Parametros totales | 135.285.504 (84.953.856 fuera de la matriz de embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (solo se documenta carga en fp32; el autor no publica variantes cuantizadas) |
| Idiomas soportados | polaco (pl), inglés (en); el corpus incluye además código, matemáticas y trazas de agentes |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y checkpoint original `final.pt`; configuración `config.json` y `generation_config.json` |
| Dimensiones | d_model 768, 12 capas, 12 cabezas, d_ff 2048 |
| Vocabulario | 65.536 tokens (BPE byte-level sin superwords) |
| Tokens especiales | `<\|bos\|>` 65281, `<\|eot\|>` 65280, `<\|pad\|>` 65282 |
| Repositorio | 2.2 GB (incluye dos semillas y checkpoints originales) |

## Arquitectura y entrenamiento

El modelo es un decoder transformer autorregresivo escrito desde cero en `original/model.py`. Usa RMSNorm con epsilon 1e-5, embeddings rotatorios (RoPE) con theta 10.000, MLP SwiGLU, atención multi-cabeza estándar (sin GQA) y embeddings de entrada y salida atados, lo que explica que 50.331.648 de los 135 millones de parámetros sean compartidos entre ambas capas. La conversión a `LlamaForCausalLM` de Hugging Face no requirió permutar pesos de q/k porque la convención de rotación coincide con `rotate_half`; las matrices fusionadas `qkv` y `gate_up` se separaron en `q_proj/k_proj/v_proj` y `gate_proj/up_proj`. La verificación en fp32 sobre CPU reporta una diferencia máxima absoluta de logits de 2,6e-05 (semilla 1) y 2,4e-05 (semilla 2), con argmax idéntico en todas las posiciones.

El entrenamiento consistió en una única época sobre 4.000.043.782 bytes de texto, con mezcla por bytes de polaco 35% (FineWeb-2 `pol_Latn` 65% y FinePDFs-edu `pol_Latn` 35%), inglés 28% (FineWeb-Edu), código 25% (The Stack smol-xl, 25 lenguajes tras filtro de licencia permisiva y longitud), trazas de agentes 7% (trayectorias de SWE-agent) y matemáticas 5% (FineMath 4+). Se usó AdamW (betas 0,9/0,95, weight decay 0,1 sin decaer en embeddings ni normas), LR pico 6e-4 con warmup lineal del 2% y decaimiento coseno hasta el 10% del pico, clipping de gradiente 1,0, 131.072 tokens por paso (64 secuencias de 2048) y autocast bf16 en GPU A100. Se entrenaron dos semillas (1 y 2) que fijan el orden de los shards y la inicialización; cada ejecución supuso 7.992 pasos y 1.047,5 millones de tokens, con 3,819 bytes por token sobre el texto de entrenamiento. El BPB ponderado fue 1,0202 (semilla 1) y 1,0228 (semilla 2). No se aplicó RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto autorregresiva en polaco e inglés, limitada por el tamaño y el entrenamiento breve.
- Modelado de código en 25 lenguajes de programación presentes en The Stack smol-xl.
- Razonamiento matemático básico derivado de la mezcla FineMath 4+.
- Exposición a trazas de agentes (SWE-agent), aunque sin entrenamiento específico para tool calling ni function calling.
- Soporte de plantilla de conversación: no disponible; el modelo no está ajustado por instrucciones.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma fiable.
- Capacidades multilingües: limitadas a polaco e inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Uso principal como banco de pruebas para comparación de tokenizadores y medición de BPB.

## Casos de uso

- Comparación controlada de tokenizadores: el modelo sirve como una de las ramas de un A/B test donde la única variable es el tokenizador; los investigadores pueden medir BPB sobre corpus fijos y atribuir diferencias a la tokenización, no a la arquitectura ni a los datos.
- Reproducción de experimentos de scaling a pequeña escala: con 135 millones de parámetros y una receta documentada paso a paso, permite validar pipelines de entrenamiento (empaquetado de documentos, schedule por bytes, autocast bf16) antes de escalar a modelos mayores.
- Estudio de mezclas de datos multilingües: la proporción documentada de polaco, inglés, código, trazas de agentes y matemáticas permite analizar cómo afecta la composición del corpus al rendimiento por dominio en un modelo pequeño.
- Investigación sobre tokenización BPE byte-level sin superwords: el hash exacto del `tokenizer.json` y la verificación de logits permiten auditar el efecto de decisiones de tokenización concretas sobre la perplejidad.
- Generación de texto de dominio polaco para tareas de filtrado o etiquetado exploratorio: con 2048 tokens de contexto puede procesar documentos cortos, siempre que se valide la calidad de salida antes de cualquier uso.
- Docencia y formación: el repositorio incluye el código original del modelo y los checkpoints, lo que lo convierte en un material didáctico para entender la implementación de un decoder estilo Llama desde cero.
- Pruebas de infraestructura de inferencia: al ser un `LlamaForCausalLM` estándar, puede desplegarse en vLLM, TGI o llama.cpp para validar pipelines de serving a pequeña escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento reportados son el BPB ponderado sobre el texto de entrenamiento (1,0202 para la semilla 1 y 1,0228 para la semilla 2) y el número de pasos (7.992 por ejecución). No hay resultados de MMLU, HumanEval, GSM8K ni de otras evaluaciones estándar.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 540 MB solo para pesos (135,3 M × 4 bytes), más activaciones y caché KV; en la práctica cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en bf16/fp16: alrededor de 270 MB para pesos, más overhead de runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090 o incluso una GPU integrada moderna son suficientes. Para entrenamiento se documenta el uso de A100 con bf16.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales e incluso en CPU para inferencia lenta.
- Opciones de despliegue: transformers (verificado), text-generation-inference (tag `text-generation-inference`), endpoints compatibles, llama.cpp y Ollama si se convierte a GGUF (no se publican GGUF oficiales).
- Latencia y throughput estimados: no disponibles; al ser un modelo de 135 M, el throughput en una GPU moderna debería ser alto, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| aciciapla-ab125m-p42ns | 135,3 M | 2048 | MIT | Investigación de tokenizadores, sin ajuste por instrucciones |
| SmolLM-135M | 135 M | 2048 | Apache 2.0 | Modelo pequeño de propósito general con ajuste por instrucciones |
| Qwen2.5-0.5B | 494 M | 32.768 | Apache 2.0 | Modelo pequeño multilingüe con tool calling |
| Pythia-160M | 160 M | 2048 | Apache 2.0 | Investigación de interpretabilidad y scaling |

La comparación directa con estos modelos no es posible en términos de benchmarks porque aciciapla-ab125m-p42ns no publica evaluaciones estándar y no está ajustado por instrucciones. Su valor es metodológico: frente a SmolLM-135M o Pythia-160M, la diferencia clave es la documentación exhaustiva del tokenizador y la reproducibilidad del experimento, no el rendimiento en tareas. Los datos de los modelos comparados provienen de conocimiento general y no de la información proporcionada en esta ficha.

## Limitaciones y advertencias

- No es un asistente: no ha recibido ajuste por instrucciones ni alineamiento, por lo que no sigue instrucciones de forma fiable.
- Riesgo elevado de alucinación, repetición y salidas ofensivas, tal y como advierte el autor.
- Entrenamiento breve (una época, 1.047,5 M tokens) y tamaño reducido, lo que limita la calidad del modelado.
- Ventana de contexto de solo 2048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Cobertura lingüística limitada a polaco e inglés; no se documenta soporte para castellano.
- Sin tuning de seguridad: no debe desplegarse en entornos de producción orientados a usuarios finales.
- Licencia MIT permite uso comercial, pero el modelo no está pensado para ello y el autor lo desaconseja explícitamente.
- El tokenizador no añade BOS automáticamente; es necesario prefijar `<|bos|>` manualmente para replicar las condiciones de entrenamiento.
- `eos_token_id` en la configuración del modelo apunta a 65281 (`<|bos|>`), no a `<|eot|>`, lo que puede provocar comportamientos inesperados en pipelines que esperen el token de fin de texto estándar.
- El corpus no se redistribuye; la reproducibilidad depende de los manifiestos y hashes del repositorio de experimentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DarioSL/aciciapla-ab125m-p42ns
- Repositorio de código y write-up: https://github.com/DarioRSL/tokenizer-pl-en-4b
- Dataset de resultados de experimentos: https://huggingface.co/datasets/DarioSL/aciciapla-experiments
