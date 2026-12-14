# aramkris/fineweb-edu-124m-base-gptq-4bit

## Resumen

FineWeb-Edu 124M base GPTQ 4-bit es una versión cuantizada a 4 bits del modelo base `aramkris/fineweb-edu-124m-base`, un transformer tipo GPT de 124 millones de parámetros entrenado desde cero por el autor (aramkris) sobre datos educativos en inglés (Mini FineWeb-Edu y Cosmopedia). La cuantización se realizó con GPTQ mediante el `oneshot` de llm-compressor con esquema W4A16, reduciendo el fichero de pesos de 494 MB a 84 MB.

El modelo resuelve el problema de desplegar un LM pequeño en entornos con memoria muy limitada (CPU, dispositivos ARM, prototipos educativos) manteniendo una degradación de perplejidad controlada: +0,030 de pérdida media sobre 10 conjuntos de evaluación frente al modelo original en 32 bits. Es relevante ahora porque demuestra un flujo completo de cuantización GPTQ sobre un modelo entrenado from-scratch, con código propio de inferencia y comparativas reproducibles.

Se trata de un modelo de nicho, sin benchmarks estándar publicados sobre la versión cuantizada, pensado para experimentación e investigación más que para producción. El formato de pesos es propietario del proyecto (`best_model_params.pt`), no safetensors ni GGUF, y requiere el repositorio `tinystories-ARM-model` para cargarse.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT (decoder-only), entrenado from-scratch |
| Parámetros totales | 124M (modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GPTQ W4A16 (pesos 4 bits, activaciones 16 bits); capa de embedding/salida compartida a 8 bits con una escala por fila; escalas por grupo de 128 |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | `.pt` propietario (`best_model_params.pt`), enteros 4 bits empaquetados dos por byte + escalas + normas; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un GPT decoder-only de 124 millones de parámetros entrenado desde cero sobre `BaoMinhTran/mini-fineweb-edu` y `HuggingFaceTB/cosmopedia`. La cuantización se aplicó con `GPTQModifier(scheme="W4A16", targets="Linear", ignore=["re:.*lm_head"])` en pipeline secuencial, afectando a las 48 matrices de los bloques transformer. La calibración usó 256 ventanas de 512 tokens del split de entrenamiento de Mini FineWeb-Edu, con un coste de 44 segundos en CPU de Mac. Los enteros y escalas se cargan después en la capa cuantizada propia del proyecto; el embedding/salida compartido se almacena a 8 bits con una escala por fila.

La innovación técnica principal es el propio flujo de cuantización reproducible con llm-compressor y el wrapper Hugging Face del GPT original (`quantization/hf_wrapper.py`), que permite aplicar GPTQ a un modelo que no sigue la interfaz estándar de transformers. No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`).
- Modelo base sin ajuste instruccional: no está entrenado para seguir instrucciones ni para diálogo.
- Razonamiento y matemáticas limitados por su tamaño (124M) y por ser un modelo base.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- Sin modo thinking, visión ni audio.
- Inferencia en CPU mediante el código del proyecto (`inference.load_model`), con decodificación autoregresiva estándar (temperature, top_k).

## Casos de uso

- Experimentación educativa con cuantización GPTQ: el repositorio permite reproducir el pipeline completo (calibración, empaquetado, comparación de pérdidas) y sirve como material didáctico para entender W4A16 y escalas por grupo.
- Prototipos de generación de texto en dispositivos con poca memoria: al ocupar 84 MB, cabe en entornos embebidos o ARM donde un modelo de 494 MB sería inviable.
- Evaluación de degradación por cuantización: el fichero `quantize.json` incluye comparativas de pérdida entre original, round-to-nearest y GPTQ sobre 10 conjuntos, útil para estudiar el impacto de la calibración.
- Investigación sobre modelos pequeños entrenados from-scratch: permite analizar el comportamiento de un GPT de 124M sobre datos educativos sin depender de checkpoints comerciales.
- Integración en la app del proyecto (páginas Generate y Quantize) para comparar visualmente el modelo original frente al cuantizado.
- Base para fine-tuning posterior en tareas concretas de dominio en inglés, aprovechando la licencia MIT y el bajo coste de almacenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, HellaSwag, ARC-Easy) sobre la versión cuantizada. La model card indica que los benchmarks del modelo base están en su propia ficha. Sí se publican pérdidas held-out (menor es mejor) sobre 16.384 tokens por conjunto:

| Conjunto | Original (32-bit) | Round to nearest, 4-bit | GPTQ (este modelo) |
|---|---|---|---|
| Mini FineWeb-Edu | 3,296 | 3,326 | 3,319 |
| TinyStories | 2,751 | 2,793 | 2,774 |
| Cosmopedia (5 conjuntos) | 2,336–2,785 | +0,035 a +0,041 | +0,030 a +0,037 |
| WikiText-2 | 5,047 | 5,069 | 5,072 |
| Tiny Shakespeare | 5,446 | 5,472 | 5,481 |
| Cambio medio (10 conjuntos) | — | +0,034 | +0,030 |

Tamaño de fichero: 494 MB (original) frente a 87 MB (round-to-nearest) y 84 MB (GPTQ).

## Requisitos de hardware

- VRAM/RAM estimada: 84 MB de pesos en disco; en inferencia se descomprimen a floats en cada token, por lo que el pico de memoria es mayor que el tamaño del fichero.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU (probado en CPU de Mac).
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y en CPU convencional; también en dispositivos ARM.
- Opciones de despliegue: exclusivamente mediante el código del repositorio `tinystories-ARM-model` (`load_model`, `load_model_config`); no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque el formato de pesos es propietario.
- Latencia y throughput: aproximadamente 30 tokens/s en Mac con el modelo cuantizado, frente a 80–100 tokens/s del modelo en float; la cuantización ahorra memoria, no tiempo, porque los pesos se reconvierten a floats en cada token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| fineweb-edu-124m-base-gptq-4bit (este) | 124M | No disponible | MIT | `.pt` propietario GPTQ 4-bit | 84 MB, requiere código del proyecto |
| fineweb-edu-124m-base (original) | 124M | No disponible | MIT | `.pt` del proyecto | 494 MB, float 32-bit, 80–100 tok/s en Mac |
| Round-to-nearest 4-bit (variante sin calibrar) | 124M | No disponible | MIT | `.pt` propietario | 87 MB, +0,034 de pérdida media frente a +0,030 de GPTQ |

No hay modelos comparables estándar de Hugging Face con el mismo pipeline y formato; las alternativas de 124M tipo GPT-2 no comparten ni dataset de entrenamiento ni flujo de cuantización.

## Limitaciones y advertencias

- Modelo base sin ajuste instruccional: no responde a instrucciones ni mantiene diálogo; genera continuaciones de texto.
- Solo inglés; no hay capacidades multilingües documentadas.
- Riesgo de alucinación alto por tamaño reducido (124M) y ausencia de RLHF/DPO.
- Sesgos desconocidos: no se documenta análisis de sesgos en la model card.
- Longitud de contexto no disponible; no se especifica la ventana máxima soportada.
- Formato de pesos propietario: no es compatible con ecosistemas estándar (transformers sin el wrapper, llama.cpp, vLLM); obliga a usar el repositorio del autor.
- La cuantización degrada ligeramente la pérdida (+0,030 medio), con empeoramiento en WikiText-2 y Tiny Shakespeare.
- En inferencia los pesos se descomprimen a floats en cada token, por lo que el ahorro es de memoria y no de velocidad (30 tok/s frente a 80–100 del original en Mac).
- Licencia MIT permite uso comercial, pero la ausencia de benchmarks y de contexto documentado desaconseja su uso en producción sin evaluación previa.
- Descargas y likes a cero en el momento de la consulta; proyecto de nicho sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/aramkris/fineweb-edu-124m-base-gptq-4bit
- Modelo base: https://huggingface.co/aramkris/fineweb-edu-124m-base
- Repositorio del proyecto: https://github.com/a-ramakrishnan/tinystories-ARM-model
- Dataset Mini FineWeb-Edu: https://huggingface.co/datasets/BaoMinhTran/mini-fineweb-edu
- Dataset Cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
