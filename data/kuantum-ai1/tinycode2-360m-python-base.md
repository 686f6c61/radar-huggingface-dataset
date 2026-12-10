# Kuantum-ai1/TinyCode2-360M-Python-Base

## Resumen

TinyCode2-360M-Python-Base es un ajuste fino (full fine-tune) del modelo HuggingFaceTB/SmolLM2-360M-Instruct, desarrollado por Kuantum-ai1 y especializado en la generacion de codigo Python a partir de instrucciones en lenguaje natural. Con 361.821.120 parametros, se posiciona como un modelo ultraligero orientado a tareas de generacion de codigo en entornos con recursos muy limitados, respondiendo a cada peticion con un unico bloque de codigo Python delimitado por vallas.

El modelo parte de la arquitectura transformer decoder-only de SmolLM2 y ha sido entrenado sobre 30 millones de tokens de datos de instrucciones Python, codigo plano y texto tecnico relacionado, en una sola epoca. Su propuesta de valor es clara: ofrecer una mejora medible sobre el modelo base en benchmarks de generacion de codigo (MBPP pass@1 de 25,4 frente a 22,4 del base) manteniendo un tamano que cabe en cualquier GPU de consumo e incluso en CPU.

Es relevante ahora porque demuestra que el ajuste fino dirigido sobre modelos pequenos puede producir mejoras tangibles en tareas acotadas, con un coste de entrenamiento minimo (2x NVIDIA T4) y una licencia permisiva (Apache 2.0) que facilita su uso comercial. No obstante, su ventana de contexto de 1024 tokens y su tamano limitan su aplicabilidad a escenarios simples.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (basado en SmolLM2-360M-Instruct) |
| Parametros totales | 361.821.120 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | GGUF: Q4_0, Q4_K_M, Q4_K_S, Q5_K_M, Q6_K, Q8_0; safetensors en fp16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de SmolLM2-360M-Instruct, un modelo denso de 362M de parametros. Sobre esta base se realizo un ajuste fino completo (todos los parametros, no LoRA ni adaptadores) durante una epoca sobre 30 millones de tokens, con secuencia de 1024 tokens, batch efectivo de 32k tokens, LR pico de 3e-05 con schedule coseno, precision mixta fp16 y DDP sobre 2x NVIDIA T4.

La composicion del dataset de entrenamiento es la siguiente: 12,0M tokens de pares instruccion-respuesta (donde la respuesta es el bloque de codigo Python de la solucion, con perdida calculada solo sobre la respuesta) procedentes de bigcode/self-oss-instruct-sc2-exec-filter-50k (ODC-By) y nvidia/OpenCodeInstruct (CC BY 4.0); 9,0M tokens de Python plano de jon-tow/starcoderdata-python-edu (CC BY 4.0) para preservar la capacidad de completado; 6,0M tokens de pares concepto-a-programa (peticiones tipo "Make me a tic tac toe game in Python" respondidas con un programa completo real); y 3,0M tokens de texto explicativo relacionado con codigo de smollm-corpus (cosmopedia-v2) y FineWeb-Edu, filtrado por palabras clave.

El pipeline de filtrado es notablemente riguroso para un modelo de este tamano: validacion de Python valido mediante `ast.parse`, limites de longitud y longitud de linea, comprobacion de ratio alfabetico, deduplicacion exacta y eliminacion de cualquier muestra que comparta una linea normalizada (40+ caracteres, importaciones excluidas) con HumanEval, cualquier split de MBPP o MBPP+, o que contenga una descripcion de tarea MBPP (33 muestras candidatas eliminadas). Los datos empaquetados se reescanearon tras la tokenizacion como comprobacion final, lo que reduce el riesgo de contaminacion de benchmarks.

## Capacidades

- Generacion de codigo Python a partir de instrucciones en lenguaje natural, devolviendo un unico bloque de codigo delimitado por vallas.
- Completado de codigo Python plano (capacidad preservada mediante 9,0M tokens de codigo sin instruccion).
- Generacion de programas completos a partir de descripciones conceptuales (juegos, utilidades, scripts).
- Respuesta a peticiones de explicacion de codigo en formato de codigo (el modelo solo responde con codigo, sin explicaciones en prosa).
- Soporte de plantilla de chat mediante `tokenizer.apply_chat_template`, con formato `### Instruction:` / `### Response:`.
- Capacidad de parada en EOS tras cerrar la valla de codigo.
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento (thinking) ni capacidades de vision o audio.
- Multilingue limitado: solo ingles para las instrucciones; el codigo generado es Python.

## Casos de uso

- Generacion de snippets Python en entornos de desarrollo con recursos limitados: el modelo puede ejecutarse en CPU o en GPUs de gama baja para autocompletar funciones simples, util en portatiles o entornos CI sin acelerador. Su tamano de 362M parametros y sus versiones GGUF de 229-386 MB lo hacen viable en dispositivos modestos.
- Prototipado rapido de scripts y utilidades: para peticiones como "Make me a tic tac toe game in Python", el modelo genera un programa completo real, lo que acelera la creacion de borradores que el desarrollador revisa y refina.
- Asistente de codigo embebido en editores ligeros: integrable mediante transformers o llama.cpp para sugerencias de codigo en linea, con la ventaja de una huella de memoria minima (Q4_0 de 229 MB) que no compite con el resto del entorno.
- Generacion de ejercicios y ejemplos educativos: el modelo puede producir soluciones Python a problemas planteados, util para crear material didactico o bancos de ejercicios que luego se validan manualmente.
- Filtrado y clasificacion de codigo en pipelines de datos: dado su entrenamiento en Python valido, puede emplearse como generador de candidatos en tareas de aumento de datos o como baseline en experimentos de investigacion sobre modelos pequenos.
- Despliegue en entornos con restricciones de privacidad: al poder ejecutarse localmente en CPU con cuantizacion Q4, permite generar codigo sin enviar datos a servicios externos, adecuado para entornos con requisitos de confidencialidad.
- Baseline para investigacion en ajuste fino: su pipeline de filtrado y su evaluacion reproducible (MBPP, MBPP+ con EvalPlus) lo convierten en un punto de partida documentado para experimentos de fine-tuning de modelos pequenos en codigo.

## Benchmarks y rendimiento

Los resultados publicados en la model card emplean decodificacion greedy para pass@1 (%), con un harness identico para todas las filas y maximo de 200 tokens nuevos. MBPP (500 problemas de test) es zero-shot con la tarea y el primer test en el prompt; MBPP pass@3 usa el estimador no sesgado de Chen et al. (2021) a partir de 5 completados muestreados por problema (temperatura 0,8, top_p 0,95); MBPP+ (378 problemas) se ejecuta con el harness oficial de EvalPlus.

| Modelo | Parametros | MBPP pass@1 | MBPP pass@3 | MBPP+ (tests base) | MBPP+ (base + extra) |
|---|---|---|---|---|---|
| TinyCode2-360M-Python-Base (plantilla instruct) | 362M | 25,4 | 32,36 | 37,3 | 30,95 |
| TinyCode2-360M-Python-Base (prompt crudo) | 362M | 25,2 | 26,1 | 35,45 | 29,63 |
| SmolLM2-360M-Instruct (base) | 362M | 22,4 | 25,82 | 32,54 | 27,51 |

La mejora de la plantilla instruct frente al modelo base es de +3,00 puntos en MBPP pass@1, +6,54 en pass@3 y +3,44 en MBPP+. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,7-0,8 GB para los pesos (362M parametros x 2 bytes), mas overhead de activaciones y KV cache; en la practica cabe en cualquier GPU con 2 GB o mas.
- VRAM con cuantizacion: Q4_0 (229 MB), Q4_K_M (271 MB), Q4_K_S (260 MB), Q5_K_M (290 MB), Q6_K (367 MB), Q8_0 (386 MB); todas las versiones caben en GPUs de consumo muy basicas e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; NVIDIA T4, RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo esta sobredimensionado para estas ultimas. En CPU es plenamente viable.
- Cabe en GPU de consumo: si, en cualquier GPU con 1-2 GB de VRAM libre; tambien en CPU y en dispositivos de borde.
- Opciones de despliegue: transformers (safetensors), llama.cpp y Ollama (GGUF), text-generation-inference (el modelo incluye el tag `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput: no se han publicado mediciones de latencia o throughput en la informacion disponible; por el tamano del modelo, se espera una latencia muy baja en GPU y aceptable en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MBPP pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyCode2-360M-Python-Base | 362M | 1024 | 25,4 | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| SmolLM2-360M-Instruct | 362M | 1024 (entrenamiento) | 22,4 | Apache 2.0 | Hugging Face |
| StarCoder2-3B | 3B | 16.384 | no disponible en esta ficha | BigCode OpenRAIL-M | Hugging Face |
| Qwen2.5-Coder-0.5B | 0,5B | 32.768 | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparacion directa con SmolLM2-360M-Instruct es la mas relevante, ya que es el modelo base y comparte arquitectura y tamano; TinyCode2 mejora sus resultados en MBPP de forma consistente. Frente a alternativas mayores como StarCoder2-3B o Qwen2.5-Coder-0.5B, TinyCode2 ofrece un tamano mucho menor y menor contexto, a costa de capacidad general; no se dispone de datos de benchmarks de esos modelos en la informacion proporcionada para una comparacion numerica directa.

## Limitaciones y advertencias

- Modelo pequeno: comete errores frecuentes y no debe usarse como codigo de produccion sin revision. La propia model card lo advierte explicitamente.
- Solo responde con codigo Python, sin explicaciones en prosa; no es adecuado para tareas de explicacion, documentacion o dialogo general.
- Ventana de contexto de 1024 tokens: peticiones mas largas cuentan como fallidas en la evaluacion y no se procesan correctamente.
- Entrenado unicamente en ingles para las instrucciones; no soporta instrucciones en castellano de forma fiable.
- Riesgo de alucinacion en APIs, funciones de libreria y logica de negocio; el codigo generado debe revisarse y probarse.
- Posibles sesgos heredados del modelo base SmolLM2 y de los datasets de codigo (bigcode, OpenCodeInstruct, starcoderdata), que pueden reflejar practicas de programacion y sesgos de la web.
- Licencia Apache 2.0 permisiva para uso comercial, pero los datasets subyacentes tienen sus propias atribuciones (NVIDIA OpenCodeInstruct CC BY 4.0, BigCode self-oss-instruct ODC-By, starcoderdata-python-edu CC BY 4.0, FineWeb-Edu ODC-By) que conviene respetar.
- Sin soporte de tool calling, function calling ni agentes multi-paso.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no hay validacion de la comunidad ni reportes independientes de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kuantum-ai1/TinyCode2-360M-Python-Base
- Modelo base SmolLM2-360M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset bigcode/self-oss-instruct-sc2-exec-filter-50k: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
- Dataset nvidia/OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset jon-tow/starcoderdata-python-edu: https://huggingface.co/datasets/jon-tow/starcoderdata-python-edu
- Dataset HuggingFaceTB/smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset HuggingFaceFW/fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Harness EvalPlus (MBPP+): https://github.com/evalplus/evalplus
