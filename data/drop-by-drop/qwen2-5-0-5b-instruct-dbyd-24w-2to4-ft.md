# Drop-by-Drop/Qwen2.5-0.5B-Instruct-DbyD-24W-2to4-FT

## Resumen

Qwen2.5-0.5B-Instruct-DbyD-24W-2to4-FT es un checkpoint cuantizado del modelo Qwen2.5-0.5B-Instruct de Alibaba Qwen, publicado por el autor Drop-by-Drop. Aplica el método Drop-by-Drop (DbyD), una cuantizacion aditiva con codebooks multiples que permite ejecutar el mismo checkpoint a 2, 3 o 4 bits por peso sin recuantizar: las precisiones bajas son prefijos de las altas, de modo que se puede cambiar de bitwidth en tiempo de ejecucion con `set_bits()`.

El modelo resuelve el problema de desplegar LLMs en entornos con memoria muy limitada manteniendo flexibilidad de precision. El checkpoint ocupa 0.5 GB en el Hub y contiene 317.045.632 parametros. Es relevante porque demuestra una tecnica de cuantizacion any-precision publicada en ICLR 2027 (arXiv:2606.12876) aplicada a un modelo instruct pequeno, con licencia Apache 2.0 y compatibilidad con el ecosistema transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con cuantizacion aditiva DbyD |
| Parametros totales | 317.045.632 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (contexto usado en la evaluacion del checkpoint) |
| Tipos de cuantizacion | Any-precision: 2, 3 y 4 bits por peso en un unico checkpoint; 4 codebooks aditivos con codigos de 8 bits y grupos de 8 pesos |
| Idiomas soportados | no disponible (heredados del modelo base Qwen2.5-0.5B-Instruct) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, con cargador propio `load_dbyd`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0.5B parametros, y le aplica cuantizacion aditiva con 4 codebooks, codigos de 8 bits y grupos de 8 pesos. Antes de la cuantizacion se aplica una rotacion Block-Hadamard (bloque de 128 con signos aleatorios) para reducir valores atipicos. La calibracion se realiza sobre el conjunto de entrenamiento de WikiText-2 con 1024 secuencias de 4096 tokens.

Tras la calibracion por capas, se aplica fine-tuning con perdida KL estilo Matryoshka sobre 2 y 4 bits, lo que permite que el mismo conjunto de pesos sirva a distintas precisiones: al cargar con `bits=3, max_bits=4` se ejecuta a 3 bits manteniendo cargados 4, y `set_bits(2)` conmuta a 2 bits sin recargar. El metodo esta descrito en el paper "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks" (ICLR 2027, arXiv:2606.12876).

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones en un modelo de 0.5B parametros.
- Generacion de codigo y matematicas sencillas, limitada por el tamano del modelo base.
- Soporte multilingue heredado del modelo base (idiomas concretos no disponibles en la informacion proporcionada).
- Conmutacion dinamica de precision (2, 3 o 4 bits) en tiempo de ejecucion sin recuantizar.
- Compatibilidad con text-generation-inference y endpoints compatibles segun los tags del Hub.
- No se documentan capacidades de vision, audio, tool calling ni modo thinking en la informacion disponible.

## Casos de uso

- Despliegue en dispositivos con memoria muy reducida: el checkpoint a 2 bits ocupa aproximadamente 0.08 GB en pesos (2.04 bits/peso medidos), lo que permite ejecutar un modelo instruct en moviles, Raspberry Pi o microcontroladores con memoria limitada.
- Servicio con presupuesto de precision adaptable: en un mismo servidor se puede arrancar a 4 bits para peticiones de calidad y conmutar a 2 o 3 bits bajo carga alta con `set_bits()`, sin recargar el modelo.
- Prototipado rapido de aplicaciones conversacionales: al ocupar 0.5 GB el repo y cargarse con transformers, es adecuado para pruebas en portatiles sin GPU dedicada.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como referencia reproducible para comparar perplejidad a 2, 3 y 4 bits frente a otros metodos (GPTQ, AWQ, etc.) sobre WikiText-2 y C4.
- Generacion de texto en entornos edge con requisitos de latencia: al residir en cache y no requerir recuantizacion, se puede integrar en pipelines de inferencia locales con llama.cpp o transformers.
- Investigacion academica sobre any-precision quantization: permite reproducir los resultados del paper ICLR 2027 y extender el metodo a otros modelos base.
- Asistentes de bajo coste para tareas acotadas (resumen, clasificacion, reescritura) donde la calidad de un 0.5B es suficiente y el coste por token es critico.

## Benchmarks y rendimiento

Perplejidad del checkpoint (contexto 4096, valores menores son mejores), segun la model card:

| Bits | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 13.06 | 17.41 |
| 4 | 4.08 | 13.73 | 18.81 |
| 3 | 3.06 | 19.01 | 25.51 |
| 2 | 2.04 | 33.14 | 48.57 |

Los datos provienen de una unica ejecucion segun el autor. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.08 GB de pesos a 2 bits, 0.12 GB a 3 bits y 0.16 GB a 4 bits, mas overhead de activaciones y KV cache (contexto 4096).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien cabe en GPUs integradas y en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y en CPU con cuantizacion a 2-4 bits.
- Opciones de despliegue: transformers con el cargador `load_dbyd` del repositorio GitHub liza-babaoglu/Drop-by-Drop; text-generation-inference y endpoints compatibles segun los tags del Hub. No se documenta soporte en llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia |
|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-DbyD-24W-2to4-FT | 317 M | 4096 | 2-4 bits any-precision | Apache 2.0 |
| Qwen2.5-0.5B-Instruct (base) | 494 M (0.5B) | 32 768 | FP16/BF16 | Apache 2.0 |
| Qwen2.5-0.5B-Instruct-GPTQ-Int4 | ~0.5B | 32 768 | 4 bits fijo | Apache 2.0 |
| SmolLM2-360M-Instruct | 360 M | 8192 | FP16/BF16 | Apache 2.0 |

El checkpoint DbyD destaca frente a cuantizaciones fijas (GPTQ, AWQ) por permitir conmutar entre 2, 3 y 4 bits sin recargar; a cambio, el contexto documentado en la evaluacion es de 4096 tokens frente a los 32 768 del base. No se dispone de comparativas de rendimiento con los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- La perplejidad a 2 bits (33.14 en WikiText-2) es mas del doble que la del base en FP16 (13.06), por lo que la calidad cae de forma apreciable en la precision mas baja.
- Modelo de 0.5B parametros: capacidad limitada de razonamiento, codigo y matematicas complejas; riesgo de alucinacion elevado en tareas de conocimiento.
- Los resultados de perplejidad provienen de una unica ejecucion segun el autor; no hay evaluacion independiente publicada.
- El contexto evaluado es 4096 tokens; no se documenta el comportamiento a contextos mas largos.
- Requiere codigo externo (`hf.dbyd_hf.load_dbyd`) del repositorio GitHub del autor; no es un checkpoint estandar cargable solo con `AutoModelForCausalLM`.
- Licencia Apache 2.0, igual que el modelo base, permite uso comercial; los pesos han sido modificados por cuantizacion.
- No se documentan idiomas soportados ni sesgos especificos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen2.5-0.5B-Instruct-DbyD-24W-2to4-FT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio GitHub del metodo: https://github.com/liza-babaoglu/Drop-by-Drop
- Paper (arXiv): https://arxiv.org/abs/2606.12876
