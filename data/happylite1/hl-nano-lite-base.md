# HappyLite1/HL-Nano-Lite-Base

## Resumen

HL-Nano Lite Base es el checkpoint preentrenado de la familia de modelos compactos HL-Nano, desarrollado por Happy Lite y publicado bajo licencia Apache-2.0. Es un transformer decoder-only de 63.982.080 parametros (con embeddings atados) entrenado completamente desde cero sobre aproximadamente 3.300 millones de tokens procedentes de FineWeb-Edu, Cosmopedia-v2, CodeParrot-clean y FineMath-4+. Su proposito es servir como punto de partida limpio para fine-tuning supervisado, RL, cuantizacion e investigacion en modelos pequenos, no como modelo de chat listo para usar.

La relevancia radica en su tamano: 244 MB en FP32, 128 MB en FP16 y aproximadamente 35 MB en Q4, con una ventana de contexto de 2048 tokens y un vocabulario de 32.768 tokens (tokenizer HL-Code-Tokenizer-32K incluido en el repositorio). El repositorio empaqueta tokenizer, configuracion, pesos en safetensors y el codigo del modelo (hl_nano_model.py), de modo que la inferencia funciona completamente offline tras una unica descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con SwiGLU FFN, GQA y Pre-RMSNorm |
| Parametros totales | 63.982.080 (embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | FP32 (244 MB), FP16 (128 MB), Q4 (~35 MB) |
| Idiomas soportados | Ingles y Python |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

El modelo tiene 16 capas con d_model = 512 y FFN SwiGLU de dimension 1408. La atencion usa Grouped-Query Attention con 8 cabezas de query y 4 cabezas de key/value, QK-RMSNorm, codificacion posicional RoPE con theta = 10000 y normalizacion Pre-RMSNorm. Los embeddings de entrada y la lm_head estan atados. El vocabulario de 32.768 tokens corresponde al tokenizer HL-Code-Tokenizer-32K, incluido en el repositorio.

El preentrenamiento se realizo desde cero sobre aproximadamente 3.300 millones de tokens de cuatro fuentes publicas: FineWeb-Edu (texto web educativo), Cosmopedia-v2 (texto sintetico tipo libro de texto), CodeParrot-clean (codigo permisivo) y FineMath-4+ (matematicas). No hay informacion disponible sobre RLHF, DPO u otras etapas de alineacion en este checkpoint base. La model card indica que la evaluacion publicada se realizo con decodificacion greedy y sobre datos decontaminados.

## Capacidades

- Generacion de texto en ingles con ventana de contexto de 2048 tokens.
- Generacion de codigo Python, incluida la continuacion de funciones a partir de un prefijo (por ejemplo, `def is_prime(n):`).
- Razonamiento matematico elemental, entrenado con FineMath-4+.
- Modelo base: no esta instruido ni alineado con seguridad, por lo que no sigue instrucciones de forma fiable sin fine-tuning.
- No dispone de tool calling, function calling, modo thinking, vision ni audio.
- Multilingue limitado: la model card restringe el uso a ingles y Python; no esta pensado para chat multilingue general.

## Casos de uso

- Fine-tuning supervisado para tareas especificas: al ser un checkpoint base limpio con licencia Apache-2.0, es un punto de partida adecuado para adaptar el modelo a tareas de generacion o continuacion de codigo Python con datasets propios pequenos.
- Investigacion en modelos pequenos: permite experimentar con tecnicas de cuantizacion (Q4 hasta ~35 MB), destilacion desde modelos mayores y estudios de escalado de bajo coste computacional.
- Autocompletado de codigo Python en entornos con recursos muy limitados: el modelo puede continuar fragmentos de codigo en un rango de 2048 tokens y ejecutarse offline tras la descarga, lo que encaja en dispositivos sin acceso a red.
- Educacion y prototipado docente: su tamano de ~35 MB en Q4 permite ejecutarlo en CPU o en GPUs de gama de entrada para demostrar conceptos de entrenamiento e inferencia de transformers sin infraestructura de servidor.
- Generacion de texto educativo en ingles: dado su entrenamiento con FineWeb-Edu y Cosmopedia-v2, sirve para experimentos de continuacion de texto didactico, siempre con revisión humana por la tasa de alucinacion propia de un modelo de 64M.
- Pruebas de pipeline de despliegue: al empaquetar tokenizer, pesos y codigo del modelo en un unico repositorio, es util como caso de prueba para validar flujos de carga en PyTorch, cuantizacion y ejecucion offline en entornos aislados.
- Base para RL o DPO a pequena escala: la model card lo describe explicitamente como punto de partida para RL, lo que permite aplicar tecnicas de optimizacion por preferencias sobre un modelo cuyo coste de entrenamiento completo es bajo.

## Benchmarks y rendimiento

| Benchmark | HL-Nano Lite Base | HL-Nano Lite SFT |
|---|---:|---:|
| WikiText-2 test PPL (menor es mejor) | 45,82 | 67,54 |
| HumanEval (164, pass@1) | 0,61 % (1/164) | 4,88 % (8/164) |
| GSM8K (250, 0-shot) | 0,80 % (2/250) | 2,40 % (6/250) |
| MBPP-sanitized (257, pass@1) | 0,00 % (0/257) | 0,00 % (0/257) |

Los resultados provienen de la model card del repositorio y se obtuvieron con decodificacion greedy y datos decontaminados. No hay comparativas publicadas frente a modelos externos de tamano similar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~244 MB en FP32, ~128 MB en FP16 y ~35 MB en Q4, mas el overhead de activaciones para una ventana de 2048 tokens.
- GPU recomendadas: cualquier GPU CUDA con al menos 1 GB de memoria es suficiente; las pruebas del autor usan seleccion automatica `cuda` si esta disponible y CPU en caso contrario.
- Cabe en GPU de consumo: si, incluidas tarjetas como RTX 4090, RTX 3060 o incluso iGPUs modernas con CUDA o CPU.
- Opciones de despliegue: la carga oficial es mediante PyTorch y safetensors con huggingface_hub (codigo en hl_nano_model.py). No se documentan integraciones listas con vLLM, llama.cpp, Ollama o TGI, y no hay pesos GGUF publicados en este repositorio, aunque la model card menciona un tamano Q4 estimado de ~35 MB.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento publicado |
|---|---:|---:|---|---|---|
| HL-Nano Lite Base (este) | 63,98M | 2048 | Apache-2.0 | Hugging Face | HumanEval 0,61 %, GSM8K 0,80 %, WikiText-2 PPL 45,82 |
| HL-Nano Lite SFT | 63,98M | 2048 | Apache-2.0 | Hugging Face | HumanEval 4,88 %, GSM8K 2,40 %, WikiText-2 PPL 67,54 |
| HL-Nano Plus | 138,44M | no disponible | no disponible | En entrenamiento | no disponible |
| HL-Nano Max | 304,1M | no disponible | no disponible | Planificado | no disponible |

No hay datos publicados en la informacion disponible para comparar con modelos externos de la misma categoria.

## Limitaciones y advertencias

- Es un checkpoint base: no esta instruido ni alineado con seguridad, por lo que no responde de forma fiable a instrucciones conversacionales.
- Idiomas soportados restringidos a ingles y Python; no se recomienda para chat multilingue general.
- Con 63,98M de parametros, la model card advierte de alucinaciones factuales y errores de sintaxis en prompts complejos.
- Rendimiento muy bajo en benchmarks de codigo y matematicas (HumanEval 0,61 %, GSM8K 0,80 %, MBPP 0,00 %), por lo que no es apto para tareas de produccion sin fine-tuning previo.
- El PPL de WikiText-2 (45,82) corresponde al checkpoint base; el modelo SFT empeora a 67,54, lo que indica una perdida de calidad de modelado de lenguaje tras el ajuste.
- Licencia Apache-2.0: permite uso comercial y modificaciones con atribucion, pero no exime de revisar los terminos de los datasets de entrenamiento (FineWeb-Edu, Cosmopedia-v2, CodeParrot-clean, FineMath-4+) para usos concretos.
- No hay pesos GGUF publicados ni integraciones documentadas con servidores de inferencia como vLLM o TGI; la carga debe hacerse con el codigo incluido en el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HappyLite1/HL-Nano-Lite-Base
- Modelo SFT recomendado: https://huggingface.co/HappyLite1/HL-Nano-Lite
- Tokenizer: https://huggingface.co/HappyLite1/HL-Code-Tokenizer-32K
- Modelo en Kaggle: https://www.kaggle.com/models/happylite/hl-nano-lite
- Notebook de inicio rapido: https://www.kaggle.com/code/happylite/hl-nano-lite-quickstart
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset smollm-corpus (Cosmopedia-v2): https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset CodeParrot-clean: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
