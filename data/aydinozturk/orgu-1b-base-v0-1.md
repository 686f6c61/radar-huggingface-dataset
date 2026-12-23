# aydinozturk/Orgu-1B-Base-v0.1

## Resumen

Örgü-1B Base v0.1 es un modelo de lenguaje causal de 1.082.083.328 parámetros entrenado desde cero por Aydın Öztürk para generar y continuar texto en turco. Utiliza la arquitectura LlamaForCausalLM (GQA, RoPE, RMSNorm y SwiGLU) con 20 capas, una dimensión oculta de 2048 y un vocabulario de 88.000 tokens definido por el tokenizador propio Örgü-88K v2. La ventana de contexto máxima es de 2048 tokens.

El modelo es relevante porque no parte de pesos preentrenados de Llama ni de Bilge: se ha entrenado íntegramente con 8.703.311.872 tokens repartidos en dos fases, la primera dominada por corpus sintéticos y de Wikipedia en turco de BİLGEM y la segunda con mayor peso de texto web natural turco (Cosmos, FineWeb2-HQ y Mogan). Es una versión base, sin ajuste de instrucciones ni entrenamiento de tool calling, pensada para investigación en modelos pequeños de idioma turco y como punto de partida para ajustes posteriores.

La ficha se basa únicamente en los metadatos del Hub y en la model card publicada; no se dispone de resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni de evaluaciones de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal) con GQA, RoPE, RMSNorm y SwiGLU |
| Parametros totales | 1.082.083.328 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan cuantizaciones GGUF ni otras) |
| Idiomas soportados | turco (`tr`) |
| Licencia | MIT para código y pesos; `models/lemmas.json` bajo CC BY-SA 4.0; condiciones de terceros en NOTICE.md |
| Formato de pesos | Safetensors (BF16, 2.164.187.624 bytes) |
| Capas ocultas | 20 |
| Dimension oculta | 2048 |
| Dimension intermedia | 5632 |
| Cabezas de atencion | 32 |
| Cabezas KV | 8 |
| Vocabulario | 88.000 tokens (tokenizador Örgü-88K v2) |
| Tokens BOS / EOS / PAD | 87997 / 87998 / 87999 |
| `tie_word_embeddings` | true |
| Tamano del repositorio | 2,2 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal de tipo Llama con 20 capas, `hidden_size` de 2048, `intermediate_size` de 5632, 32 cabezas de atención y 8 cabezas KV (GQA), normalización RMSNorm, RoPE y activación SwiGLU. Los embeddings de entrada y salida están atados (`tie_word_embeddings: true`), lo que explica que el recuento total de parámetros se sitúe en torno a 1.082 millones con un vocabulario grande de 88.000 tokens. El tokenizador es propio (Örgü-88K v2) y no es compatible con `AutoTokenizer` estándar: la model card indica que se debe usar el archivo `orgu.py` incluido en el repositorio junto con la carpeta `models/`.

El entrenamiento se realizó desde cero, sin inicializar desde Bilge ni desde Llama, con AdamW (betas 0.9 y 0.95, weight decay 0.1) y 131.072 tokens por paso. Se dividió en dos fases: la fase 1 consumió 51.142 pasos y 6.703.284.224 tokens con pico de learning rate 3e-4 y decaimiento coseno, con mayor peso de los conjuntos de BİLGEM (Wiki-Tr-Plus, Synthetic-Web, Synthetic-Math y Synthetic-Stories); la fase 2 continuó desde el mismo modelo durante 15.259 pasos y 2.000.027.648 tokens con learning rate de 3e-5 a 0 de forma lineal, aumentando la proporción de texto web turco natural procedente de Cosmos-Turkish-Corpus-v1.0, FineWeb2-HQ y Mogan Turkish Web. En total, 8.703.311.872 tokens. No se aplicó instruction tuning, RLHF, DPO ni entrenamiento de tool calling en esta versión.

## Capacidades

- Generación de texto y continuación de contexto en turco, con decodificación autoregresiva estándar (temperatura, top-k, etc.).
- Modelado de lenguaje causal puro: no incluye modo de razonamiento ni etiquetas think.
- No soporta tool calling ni function calling (no se entrenó para ello).
- No está ajustado para instrucciones ni para conversación multi-turno.
- Capacidades multilingües limitadas al turco; no se documenta soporte de otros idiomas.
- No dispone de visión, audio ni modalidades adicionales.
- El tokenizador propio requiere código auxiliar del repositorio (`orgu.py` y `models/`), no `AutoTokenizer` estándar.

## Casos de uso

- Investigación en modelos pequeños de idioma turco: sirve como línea base reproducible para estudiar el efecto de tokenizadores propios de gran vocabulario (88.000 tokens) y de mezclas de datos sintéticos frente a web natural en un modelo de ~1B parámetros.
- Punto de partida para ajuste supervisado (SFT): al ser una versión base, es adecuado como checkpoint inicial para fine-tuning con instrucciones en turco antes de desplegar un asistente conversacional.
- Evaluación de perplejidad y BPB en corpus turcos: el modelo publica métricas de bits per byte en cinco dominios (Wikipedia, noticias CNN, BOUN, IMST, subtítulos OPUS), por lo que puede usarse como referencia en experimentos de modelado de lenguaje turco.
- Generación de texto creativo breve en turco: la model card muestra continuaciones de cuentos a partir de un prompt ("Bir zamanlar küçük bir kasabada…"), un uso realista para prototipos de generación de relatos cortos con prompts controlados.
- Experimentos de decodificación y tokenización: útil para comparar estrategias de sampling y el comportamiento del tokenizador Örgü-88K v2 frente a otros tokenizadores turcos en tareas de continuación.
- Despliegue en entornos con recursos muy limitados: con ~1B parámetros en BF16 (2,2 GB de pesos) puede ejecutarse en CPU o en GPU de consumo para pruebas de concepto, siempre que se acepte la ventana de 2048 tokens y la ausencia de ajuste de instrucciones.
- Base para modelos derivados de menor tamaño: el autor publica también Örgü-405M Base, lo que sugiere su uso en estudios comparativos de escalado dentro del mismo ecosistema de datos y tokenizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta métricas de modelado de lenguaje (bits per byte, BPB, menor es mejor) en cinco dominios turcos no vistos durante el entrenamiento, comparando el final de la fase 1 con la versión v0.1:

| Dominio | Final fase 1 | v0.1 | Cambio |
|---|---:|---:|---:|
| Wikipedia | 1,1161 | 1,0847 | −2,8 % |
| Noticias (CNN) | 0,8572 | 0,8123 | −5,2 % |
| BOUN | 1,3676 | 1,3638 | −0,3 % |
| IMST | 1,4979 | 1,5169 | +1,3 % |
| Subtítulos (OPUS) | 1,6562 | 1,7046 | +2,9 % |
| **Media** | **1,2990** | **1,2965** | **−0,2 %** |

Como referencia, Örgü-405M Base obtuvo 1,5574 en la misma medición. En validaciones separadas de las fuentes de entrenamiento, la pérdida cayó entre un 2,3 % y un 3,7 %, mientras que la pérdida de validación de BİLGEM subió de 1,9640 a 2,1164 nats/token.

También se reportan 226 pares de comparación en turco (elección de la oración más probable entre una correcta y una incorrecta):

| Test | Final fase 1 | v0.1 |
|---|---:|---:|
| Concordancia de persona | 46/60 | 42/60 |
| Concordancia de persona a larga distancia | 34/60 | 56/60 |
| Concordancia de persona en plural | 51/60 | 46/60 |
| Posesivo | 64/64 | 64/64 |
| Caso | 64/64 | 64/64 |
| Color, primera persona | 17/48 | 23/48 |
| Color, segunda persona | 35/48 | 23/48 |
| Capital | 45/48 | 46/48 |

La propia model card advierte de que estas pruebas son pequeñas y hechas a mano, y no constituyen una medida de capacidad general; ambos modelos son débiles en las pruebas de color.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 3-4 GB en GPU para secuencias cortas.
- En cuantización de 8 bits o 4 bits (no publicada oficialmente, pero aplicable con herramientas estándar) los pesos bajarían a ~1,1 GB y ~0,6 GB respectivamente; no hay archivos GGUF oficiales en el repositorio.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16; RTX 3060/4060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está muy por debajo de la capacidad de estas últimas.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más en BF16 y en menos con cuantización.
- También se documenta ejecución en CPU con `transformers 4.57.3` y en Apple Silicon con MLX (`mlx==0.32.5` y `pyahocorasick==2.3.1`).
- Opciones de despliegue: el repositorio incluye `generate.py` (transformers), `local.py` (MLX) y un servidor vLLM en el proyecto `orgu-llm` que carga el modelo con `ORGU_MODEL=aydinozturk/Orgu-1B-Base-v0.1`; la model card indica que el uso con vLLM no se ha probado específicamente para esta versión. No se documentan integraciones con llama.cpp, Ollama ni TGI.
- Restricción operativa: `BOS + prompt + max_tokens` no puede superar los 2048 tokens.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma principal | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Örgü-1B Base v0.1 | 1.082.083.328 | 2048 | Turco | MIT (pesos y código); lemmas.json CC BY-SA 4.0 | Hugging Face (aydinozturk/Orgu-1B-Base-v0.1) |
| Örgü-405M Base v0.1 | ~405 M (según nombre) | no disponible | Turco | MIT (según el mismo autor) | Hugging Face (aydinozturk/Orgu-405M-Base-v0.1) |
| Llama 3.2 1B | ~1,2 B | 128K | Multilingüe | Llama 3.2 Community License | Hugging Face (meta-llama) |
| Qwen2.5 1.5B | ~1,5 B | 32K | Multilingüe | Apache 2.0 (según versión) | Hugging Face (Qwen) |

La comparación con Llama 3.2 1B y Qwen2.5 1.5B es solo estructural (tamaño y arquitectura transformer causal); no hay datos de benchmarks comunes en la información disponible para comparar rendimiento real. Frente a Örgü-405M, el modelo de 1B es la versión superior del mismo autor y obtuvo mejor BPB medio (1,2965 frente a 1,5574).

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: no sigue instrucciones de forma fiable ni mantiene conversaciones multi-turno.
- No se ha entrenado para tool calling ni function calling.
- Riesgo alto de alucinación: la model card advierte de que puede inventar información, confundir personas y repetir fragmentos de los textos de entrenamiento; en preguntas de capital, por ejemplo, puede acertar la ciudad y luego generar información incorrecta.
- Ventana de contexto corta: 2048 tokens, con la restricción adicional de que `BOS + prompt + max_tokens` no puede superar ese límite.
- Solo turco: no se documenta soporte de otros idiomas.
- No se ha completado una evaluación de seguridad ni de sesgos.
- El tokenizador propio (Örgü-88K v2) no es compatible con `AutoTokenizer` estándar; requiere el código `orgu.py` y la carpeta `models/` del repositorio, lo que complica la integración en pipelines convencionales.
- La licencia MIT cubre código y pesos del autor, pero `models/lemmas.json` está bajo CC BY-SA 4.0 y existen condiciones de terceros recogidas en NOTICE.md que deben revisarse antes de uso comercial.
- El uso con vLLM no está verificado para esta versión concreta según la model card.
- Los resultados de evaluación publicados son métricas de BPB y pruebas manuales pequeñas, no benchmarks estándar; no deben interpretarse como una medida de capacidad general.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo es experimental (v0.1), sin historial de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aydinozturk/Orgu-1B-Base-v0.1
- Modelo Örgü-405M Base: https://huggingface.co/aydinozturk/Orgu-405M-Base-v0.1
- Código de entrenamiento: https://github.com/aydinozturk/turkce-tokenizer/tree/main/lm/pretrain
- Uso y servidor vLLM: https://github.com/aydinozturk/orgu-llm
- Investigación del tokenizador: https://github.com/aydinozturk/turkce-tokenizer/tree/main/v2
- Conjuntos de datos citados: BILGEM-AI/BILGE-Wiki-Tr-Plus, BILGEM-AI/BILGE-Synthetic-Math, BILGEM-AI/BILGE-Synthetic-Stories, BILGEM-AI/BILGE-Synthetic-Web, ytu-ce-cosmos/Cosmos-Turkish-Corpus-v1.0, epfml/FineWeb2-HQ, moganai/mogan-turkish-web (todos en Hugging Face)
- Archivos de licencia y avisos en el repositorio: LICENSE, licenses/CC-BY-SA-4.0.txt, NOTICE.md, training.json
