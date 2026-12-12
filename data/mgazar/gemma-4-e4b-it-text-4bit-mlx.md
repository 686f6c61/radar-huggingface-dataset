# mgazar/gemma-4-E4B-it-text-4bit-mlx

## Resumen

Gemma 4 E4B it text 4-bit MLX es una derivacion del modelo Gemma 4 E4B instruct de Google, publicada por el usuario mgazar en Hugging Face. No es un modelo entrenado desde cero, sino una cuantizacion y poda selectiva del checkpoint original: elimina los codificadores de audio e imagen y re-cuantiza a 4 bits las capas feed-forward que el checkpoint de origen mantenia a 8 bits. El resultado es un modelo unicamente de texto, de 7.463.013.418 parametros, que ocupa 4,2 GB en disco frente a los 6,8 GB del checkpoint del que se deriva (`mlx-community/gemma-4-E4B-it-qat-4bit`).

La motivacion declarada por el autor es practica: ejecutar un asistente de voz en arabe egipcio sobre un Mac de 16 GB de memoria unificada, conviviendo con modelos de reconocimiento y sintesis de voz, sin que el sistema operativo recurra al swap. Para ello se recorta el modelo hasta que su pico de memoria medido baja a 4,85 GB, y se acelera la generacion hasta 42 tokens por segundo en un Apple M5.

Es relevante para desarrolladores que trabajan en inferencia local sobre Apple Silicon con `mlx-lm`, porque demuestra una tecnica de re-cuantizacion selectiva (dequantizar las capas a 8 bits y volver a cuantizarlas a 4 bits con grupos de 64 y modo affine) que reduce el peso y mejora el throughput a costa de una posible perdida de precision que el autor no ha medido en benchmarks. El modelo conserva la licencia Apache 2.0 del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E4B, derivado del checkpoint oficial de Google); solo texto tras eliminar los codificadores de audio y vision |
| Parametros totales | 7.463.013.418 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits affine, group_size 64, en todas las capas (las feed-forward se dequantizan desde 8 bits y se re-cuantizan a 4 bits) |
| Idiomas soportados | ar (arabe, con enfasis en arabe egipcio), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint `google/gemma-4-E4B-it`, cargado a traves de `mlx-lm` (que carga unicamente el modelo de texto). Sobre esa base se aplican dos transformaciones: se eliminan del `config.json` las claves `audio_config` y `vision_config`, descartando el codificador de audio (0,6 GB) y el de imagen (0,34 GB); y se recorren todos los modulos `QuantizedLinear` cuyo numero de bits no sea 4, se dequantizan a bfloat16 y se vuelven a cuantizar con `QuantizedLinear.from_linear(..., group_size=64, bits=4)`. El resto de capas se deja intacta. No hay entrenamiento adicional, ni RLHF, ni DPO: es puramente un proceso de compresion post-entrenamiento.

La innovacion tecnica es la re-cuantizacion selectiva de las capas feed-forward, que en el checkpoint de origen estaban a 8 bits. Al homogeneizar todo el modelo a 4 bits se consigue una reduccion de tamano del 38 % (de 6,8 GB a 4,2 GB) y un aumento de velocidad del 55 % (de 27 a 42 tokens/s) en el hardware medido. El autor advierte explicitamente de que bajar esas capas de 8 a 4 bits puede costar algo de precision, y que no lo ha medido en benchmarks. El modelo conserva la capacidad de modo thinking del original, que se puede desactivar en el servidor con `--chat-template-args '{"enable_thinking": false}'` (etiquetas think).

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat instruct.
- Razonamiento y modo thinking (etiquetas think), desactivable por argumento del template.
- Conversacion en arabe egipcio, idioma para el que fue ajustado el asistente original; el autor reporta que en evaluaciones ciegas las respuestas del modelo base se prefirieron a las de Gemma 4 E2B.
- Ingles como segundo idioma soportado.
- Servido mediante API compatible con OpenAI a traves de `mlx_lm.server`.
- Generacion por streaming, con primera frase emitida en 0,34 s (mediana) en el hardware de referencia.
- No admite audio ni imagen: los codificadores correspondientes han sido eliminados.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de voz local en arabe egipcio: es el caso para el que se construyo. El modelo se ejecuta junto a un modelo de speech-to-text y otro de text-to-speech en un Mac de 16 GB, con un pico de 4,85 GB que deja margen para el resto del pipeline sin entrar en swap.
- Inferencia en Apple Silicon con memoria limitada: cualquier aplicacion que necesite un modelo de ~7.500 millones de parametros en un equipo de 16 GB puede usar este checkpoint, que ocupa 4,2 GB en disco y 4,85 GB de pico en memoria.
- Servicio de chat con API compatible con OpenAI: `mlx_lm.server` expone el modelo como endpoint, lo que permite integrarlo en aplicaciones existentes que ya hablan el protocolo de OpenAI sin cambiar el cliente.
- Prototipado rapido de conversacion en arabe: la velocidad de 42 tokens/s y la primera frase en 0,34 s hacen viable una experiencia de streaming fluida para pruebas de producto y demos.
- Despliegue en portatiles para desarrollo offline: al ser un modelo local sin dependencia de red, sirve para entornos con conectividad restringida o requisitos de privacidad en los que los datos no pueden salir del equipo.
- Base para experimentos de cuantizacion: el script de creacion documentado en la model card sirve como referencia reproducible para re-cuantizar otros checkpoints de MLX con mezcla de precisiones.

## Benchmarks y rendimiento

El autor no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Solo reporta mediciones de eficiencia en un Apple M5 con 16 GB y `mlx-lm` 0.32.2, comparando con el modelo de origen:

| Metrica | Este modelo | `gemma-4-E4B-it-qat-4bit` |
|---|---|---|
| Tamano en disco | 4,2 GB | 6,8 GB |
| Velocidad de generacion | 42 tokens/s | 27 tokens/s |
| Memoria pico | 4,85 GB | 6,5 GB |
| Primera frase en streaming (mediana) | 0,34 s | no disponible |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: 4,85 GB de pico medido en inferencia con `mlx-lm`; el checkpoint ocupa 4,2 GB en disco.
- Hardware de referencia medido: Apple M5 con 16 GB de memoria unificada.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4, M5 y variantes Pro/Max/Ultra), ya que el formato es MLX. No es compatible con CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con al menos 8 GB de memoria unificada en teoria, aunque el autor lo valida en 16 GB para convivir con otros modelos del pipeline de voz.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate` y servidor `mlx_lm.server` con API compatible con OpenAI). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato de pesos.
- Latencia y throughput: 42 tokens/s de generacion y 0,34 s hasta la primera frase en streaming, medidos en M5 de 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Tamano | Velocidad | Licencia |
|---|---|---|---|---|---|---|
| Este modelo (Gemma 4 E4B text 4-bit MLX) | 7.463.013.418 | no disponible | MLX safetensors 4-bit | 4,2 GB | 42 tok/s (M5) | apache-2.0 |
| `mlx-community/gemma-4-E4B-it-qat-4bit` | no disponible | no disponible | MLX safetensors (FF a 8 bits) | 6,8 GB | 27 tok/s (M5) | apache-2.0 |
| Gemma 4 E2B | no disponible | no disponible | no disponible | no disponible | no disponible | apache-2.0 |

El modelo de origen es mas pesado y mas lento pero conserva las capas feed-forward a 8 bits, por lo que previsiblemente tiene mayor precision, aunque el autor no lo ha medido. Gemma 4 E2B es la alternativa mas pequena de la familia, preferida en las evaluaciones ciegas de arabe egipcio segun el autor, pero sin datos de tamano ni velocidad en la informacion disponible.

## Limitaciones y advertencias

- Solo texto: no procesa audio ni imagen, ya que los codificadores fueron eliminados del checkpoint.
- Posible perdida de precision por la re-cuantizacion de las capas feed-forward de 8 a 4 bits; el autor no ha medido el impacto en benchmarks.
- No se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K) de esta copia concreta.
- El enfasis linguistico es el arabe egipcio y el ingles; el rendimiento en otras lenguas no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, permite uso comercial, pero conviene verificar los terminos del modelo base de Google (`google/gemma-4-E4B-it`) por si imponen condiciones adicionales.
- Dependencia exclusiva del ecosistema MLX y de hardware Apple Silicon; no hay pesos GGUF ni compatibilidad con CUDA.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mgazar/gemma-4-E4B-it-text-4bit-mlx
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Checkpoint de origen de la cuantizacion: https://huggingface.co/mlx-community/gemma-4-E4B-it-qat-4bit
- Libreria `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Documentacion de MLX: https://ml-explore.github.io/mlx/
